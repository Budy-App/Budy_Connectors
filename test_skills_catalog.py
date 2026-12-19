import hashlib
import json
import re
import unittest

from build_bundles import BUDY_MCP, PACKAGE, ROOT, SKILLS, make_bundles, DEFAULT_MCP_URL
from check_live_server import compare

TOOLS = json.loads((ROOT / "mcp/tools.json").read_text(encoding="utf-8"))["tools"]
TOOL_NAMES = {tool["name"] for tool in TOOLS}
TOOL_NAME = re.compile(r"`((?:get|list|find|search|research|request|report|set|export|preview)_[a-z_]+)`")

PUBLISHED_ICON_SHA256 = "a8ac9659bc35703da74cd8a7901ce3dc0aa832e2c371cc2b232372e078aa0be0"

STRAIN = re.compile(r"strain|flower|cannabis|\bthc\b|_product_profile", re.I)
STRAIN_TOOLS = {tool["name"] for tool in TOOLS if tool["name"].endswith(("_product_profile", "_product_profile_change"))}


def skill_text(skill: str, name: str) -> str:
    return (PACKAGE / "skills" / skill / name).read_text(encoding="utf-8")


class SkillCatalogTests(unittest.TestCase):
    def test_skills_name_only_catalog_tools(self):
        for skill in SKILLS:
            for name in ("SKILL.md", "references/tools.md"):
                with self.subTest(skill=skill, file=name):
                    unknown = set(TOOL_NAME.findall(skill_text(skill, name))) - TOOL_NAMES
                    self.assertEqual(unknown, set())

    def test_skill_references_cover_every_tool(self):
        covered = set()
        for skill in SKILLS:
            covered |= set(TOOL_NAME.findall(skill_text(skill, "references/tools.md")))
        covered.add("list_connected_shops")
        self.assertEqual(TOOL_NAMES - covered, set())

    def test_skill_front_matter_matches_its_folder(self):
        for skill in SKILLS:
            with self.subTest(skill=skill):
                text = skill_text(skill, "SKILL.md")
                match = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", text)
                self.assertIsNotNone(match)
                self.assertEqual(match.group(1), skill)
                description = match.group(2)
                self.assertLessEqual(len(description), 1024)
                self.assertNotIn(": ", description)
                self.assertIn("(references/tools.md)", text)

    def test_skills_have_no_text_the_claude_directory_reads_as_an_address(self):
        # It refuses an update whose changed text looks like a link, command or variable.
        flagged = re.compile(r"https?:|\b[a-z_]+(?:\.[a-z_]+){2,}|<[A-Za-z ]+>|\$\{|&#|```")
        for name, content in make_bundles(PACKAGE, DEFAULT_MCP_URL)["claude"].items():
            if name.startswith("skills/"):
                with self.subTest(file=name):
                    self.assertEqual(flagged.findall(content.decode("utf-8")), [])

    def test_chatgpt_package_leaves_out_the_strain_tools(self):
        requested = BUDY_MCP["oauth"]["clients"]["chatgpt"]["defaultScopes"]
        self.assertEqual(len(requested), len(set(requested)))
        needed = {scope for tool in TOOLS for scope in tool["scopes"] if not STRAIN.search(scope)} | {"offline_access"}
        self.assertEqual(set(requested), needed)
        bundle = make_bundles(PACKAGE, DEFAULT_MCP_URL)["openai-public"]
        auth = json.loads(bundle["mcp.json"])["mcpServers"]["budy"]["extensions"]["com.openai"]["auth"]
        self.assertEqual(auth["defaultScopes"], requested)
        text = {name: content.decode("utf-8") for name, content in bundle.items() if name.endswith((".md", ".json"))}
        self.assertEqual([name for name, content in text.items() if STRAIN.search(content)], [])
        covered = {name for content in text.values() for name in TOOL_NAME.findall(content)} | {"list_connected_shops"}
        self.assertEqual(TOOL_NAMES - covered, STRAIN_TOOLS)
        for name, content in text.items():
            if name.startswith("skills/"):
                checked_in = (ROOT / "chatgpt" / name).read_text(encoding="utf-8")
                self.assertEqual(checked_in, content)

    def test_checked_in_claude_package_is_the_built_one(self):
        bundle = make_bundles(PACKAGE, DEFAULT_MCP_URL)["claude"]
        folder = ROOT / "claude"
        checked_in = {
            path.relative_to(folder).as_posix(): path.read_bytes().replace(b"\r\n", b"\n")
            if path.suffix != ".png" else path.read_bytes()
            for path in folder.rglob("*") if path.is_file()
        }
        self.assertEqual(sorted(checked_in), sorted(bundle))
        for name, content in bundle.items():
            with self.subTest(file=name):
                self.assertEqual(checked_in[name], content)
        # The Claude directory refuses an update that adds, moves or changes an image.
        images = {name: hashlib.sha256(content).hexdigest() for name, content in bundle.items() if name.endswith(".png")}
        self.assertEqual(images, {"assets/icon.png": PUBLISHED_ICON_SHA256})

    def test_live_check_reports_scopes_the_server_does_not_offer(self):
        tools = [{"name": "a", "scopes": ["x"]}, {"name": "b", "scopes": ["x", "y"]}]
        self.assertEqual(compare(["x", "y", "offline_access"], {"x"}, tools), (["y"], ["b"]))
        self.assertEqual(compare(["x", "offline_access"], {"x", "y"}, tools), ([], []))


if __name__ == "__main__":
    unittest.main()
