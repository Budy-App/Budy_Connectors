import json
import unittest

from build_bundles import DEFAULT_MCP_URL, PACKAGE, ROOT, make_bundles


class PublicConfigTests(unittest.TestCase):
    def test_provider_mcp_configs_match_the_server_catalog(self):
        bundles = make_bundles(PACKAGE, DEFAULT_MCP_URL)
        for provider, bundle, config in (
            ("chatgpt", "openai-public", "mcp.json"),
            ("claude", "claude", ".mcp.json"),
            ("grok-bot", "grok-bot", "mcp.json"),
        ):
            with self.subTest(provider=provider):
                checked_in = json.loads((ROOT / provider / config).read_text(encoding="utf-8"))
                self.assertEqual(checked_in, json.loads(bundles[bundle][config]))


if __name__ == "__main__":
    unittest.main()
