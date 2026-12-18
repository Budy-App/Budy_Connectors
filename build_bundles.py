"""Build the public Budy POS connector packages."""

from __future__ import annotations

import argparse
import hashlib
import ipaddress
import json
from pathlib import Path
import re
from urllib.parse import urlsplit
import zipfile

ROOT = Path(__file__).resolve().parent
PACKAGE = ROOT / "budy-business"
BUDY_MCP = json.loads((ROOT / "mcp/servers.json").read_text(encoding="utf-8"))["budy"]
DEFAULT_MCP_URL = BUDY_MCP["url"]
GROK_BOT_CLIENT_ID = BUDY_MCP["oauth"]["clients"]["grok-bot"]["clientId"]
SKILLS = ("shop-reports", "shop-management", "shop-expenses")
SKILL_FILES = tuple(
    f"skills/{skill}/{name}" for skill in SKILLS for name in ("SKILL.md", "references/tools.md")
)
CHATGPT_SKILL_FILES = tuple(name for name in SKILL_FILES if "/shop-management/" in name)
SHARED_FILES = ("README.md", "assets/icon.png", *SKILL_FILES)


def validate_endpoint(value: str) -> str:
    """Accept an explicit public deployment target, never credentials in a URL."""
    if not value or any(c.isspace() or ord(c) < 32 for c in value):
        raise ValueError("Use a public HTTPS MCP URL without whitespace.")
    parsed = urlsplit(value)
    host = parsed.hostname or ""
    try:
        is_ip = bool(ipaddress.ip_address(host))
    except ValueError:
        is_ip = False
    if (
        parsed.scheme != "https"
        or parsed.username is not None
        or parsed.password is not None
        or parsed.query
        or parsed.fragment
        or parsed.path != "/mcp"
        or parsed.port not in (None, 443)
        or is_ip
        or not re.fullmatch(r"(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]*[a-zA-Z0-9])?\.)+[a-zA-Z]{2,}", host)
        or host.endswith((".localhost", ".local", ".internal"))
    ):
        raise ValueError("Use a public HTTPS hostname at /mcp, without credentials, query or fragment.")
    return value


def read_source(source: Path, relative: str) -> bytes:
    path = source / relative
    if not path.resolve().is_relative_to(source.resolve()):
        raise ValueError("Plugin source file resolves outside the package.")
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"Missing or linked plugin file: {relative}")
    return path.read_bytes()


def json_bytes(value: object) -> bytes:
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def read_shared(source: Path, endpoint: str) -> dict[str, bytes]:
    files = {name: read_source(source, name) for name in SHARED_FILES}
    files |= {name: content.replace(b"\r\n", b"\n") for name, content in files.items() if name.endswith(".md")}
    files["README.md"] = files["README.md"].replace(DEFAULT_MCP_URL.encode(), endpoint.encode())
    return files


def make_bundles(source: Path, endpoint: str) -> dict[str, dict[str, bytes]]:
    validate_endpoint(endpoint)
    shared = read_shared(source, endpoint)
    openai = json.loads(read_source(source, ".codex-plugin/plugin.json"))
    claude = json.loads(read_source(source, ".claude-plugin/plugin.json"))
    if openai["name"] != "budy-business" or claude["name"] != "budy-pos" or claude["version"] != openai["version"]:
        raise ValueError("Use the registered Budy package names and a shared version.")
    if not re.fullmatch(r"\d+\.\d+\.\d+", openai["version"]):
        raise ValueError("Use a numeric major.minor.patch package version.")

    oauth = BUDY_MCP["oauth"]
    chatgpt = oauth["clients"]["chatgpt"]
    origin = endpoint.removesuffix("/mcp")
    openai_mcp = {
        "$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json",
        "mcpServers": {"budy": {
            "type": BUDY_MCP["transport"],
            "url": endpoint,
            "extensions": {"com.openai": {"auth": {
                "type": "oauth",
                "client": {"mode": chatgpt["mode"]},
                "authorizationUrl": origin + urlsplit(oauth["authorizationUrl"]).path,
                "tokenUrl": origin + urlsplit(oauth["tokenUrl"]).path,
                "resource": endpoint,
                "oidcEnabled": chatgpt["oidcEnabled"],
                "defaultScopes": chatgpt["defaultScopes"],
            }}},
        }},
    }
    public_openai = {"$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"} | {
        key: openai[key] for key in ("name", "version", "description", "author", "homepage", "keywords")
    } | {"extensions": {"com.openai": {"interface": openai["interface"]}}}
    grok_manifest = {"name": "budy-pos"} | {
        key: openai[key] for key in ("version", "description", "author", "homepage", "keywords")
    } | {"logo": "assets/icon.png"}

    skill_files = {name: shared[name] for name in SKILL_FILES}
    chatgpt_files = {
        name: read_source(source, f"chatgpt/{name}").replace(b"\r\n", b"\n") for name in CHATGPT_SKILL_FILES
    }
    license_file = read_source(source, "LICENSE").replace(b"\r\n", b"\n")
    directory_icon = read_source(source, "assets/directory-icon.png")
    readmes = {
        provider: (
            read_source(source, f"{provider}/README.md")
            .replace(b"\r\n", b"\n")
            .replace(DEFAULT_MCP_URL.encode(), endpoint.encode())
        )
        for provider in ("chatgpt", "claude", "grok-bot")
    }
    return {
        "openai-public": shared | chatgpt_files | {
            "README.md": readmes["chatgpt"],
            "LICENSE": license_file,
            "plugin.json": json_bytes(public_openai),
            "mcp.json": json_bytes(openai_mcp),
        },
        # The Claude directory reads the listing icon from .claude-plugin/icon.png.
        "claude": skill_files | {
            "README.md": readmes["claude"],
            "LICENSE": license_file,
            ".claude-plugin/icon.png": directory_icon,
            ".claude-plugin/plugin.json": json_bytes(claude),
            ".mcp.json": json_bytes({"mcpServers": {"budy": {"type": "http", "url": endpoint}}}),
        },
        "grok-bot": skill_files | {
            "README.md": readmes["grok-bot"],
            "LICENSE": license_file,
            "assets/icon.png": directory_icon,
            ".cursor-plugin/plugin.json": json_bytes(grok_manifest),
            "mcp.json": json_bytes({"mcpServers": {"budy": {
                "url": endpoint, "auth": {"CLIENT_ID": GROK_BOT_CLIENT_ID},
            }}}),
        },
    }


def write_archives(
    bundles: dict[str, dict[str, bytes]], source: Path, destination: Path,
) -> list[Path]:
    source = source.resolve()
    destination = destination.resolve()
    if destination == source or destination.is_relative_to(source):
        raise ValueError("Build output must be outside the source package.")
    destination.mkdir(parents=True, exist_ok=True)
    version = json.loads(bundles["openai-public"]["plugin.json"])["version"]
    archives = []
    checksums = []
    for provider, files in bundles.items():
        folder = destination / provider / "budy-business"
        archive = destination / f"budy-business-{provider}-{version}.zip"
        targets = [archive, *(folder / name for name in files)]
        for target in targets:
            if not target.resolve().is_relative_to(destination) or target.is_symlink():
                raise ValueError("Build output resolves outside the selected destination.")
        with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as output:
            for name, content in sorted(files.items()):
                target = folder / name
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(content)
                info = zipfile.ZipInfo("budy-business/" + name, date_time=(1980, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o100644 << 16
                output.writestr(info, content)
        archives.append(archive)
        checksums.append(f"{hashlib.sha256(archive.read_bytes()).hexdigest()}  {archive.name}")
    checksum_path = destination / "SHA256SUMS.txt"
    if checksum_path.is_symlink() or not checksum_path.resolve().is_relative_to(destination):
        raise ValueError("Checksum output resolves outside the selected destination.")
    checksum_path.write_text("\n".join(checksums) + "\n", encoding="utf-8")
    return archives


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mcp-url", default=DEFAULT_MCP_URL, help="Override the public HTTPS MCP endpoint for this build.")
    parser.add_argument("--out", type=Path, default=ROOT / "build")
    args = parser.parse_args()
    try:
        bundles = make_bundles(PACKAGE, args.mcp_url)
        for archive in write_archives(bundles, PACKAGE, args.out):
            print(archive)
    except (ValueError, OSError, KeyError) as error:
        parser.exit(1, f"Plugin build failed: {error}\n")


if __name__ == "__main__":
    main()
