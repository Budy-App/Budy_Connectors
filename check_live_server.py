"""Check that a Budy MCP server offers every scope the ChatGPT package requests.

The server refuses the whole sign-in when a client requests a scope it does not
offer, so run this against the release endpoint before uploading a package.
"""

from __future__ import annotations

import argparse
import json
import sys
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

from build_bundles import BUDY_MCP, DEFAULT_MCP_URL, ROOT, validate_endpoint

OFFLINE_ACCESS = "offline_access"


def requested_scopes() -> list[str]:
    return BUDY_MCP["oauth"]["clients"]["chatgpt"]["defaultScopes"]


def offered_scopes(endpoint: str, timeout: float = 10) -> set[str]:
    parsed = urlsplit(validate_endpoint(endpoint))
    url = f"{parsed.scheme}://{parsed.netloc}/.well-known/oauth-protected-resource{parsed.path}"
    request = Request(url, headers={"Accept": "application/json", "User-Agent": "budy-connectors-check"})
    with urlopen(request, timeout=timeout) as response:
        metadata = json.load(response)
    if metadata.get("resource") != endpoint:
        raise ValueError(f"The server describes {metadata.get('resource')!r}, not {endpoint!r}.")
    return set(metadata.get("scopes_supported", []))


def compare(requested: list[str], offered: set[str], tools: list[dict]) -> tuple[list[str], list[str]]:
    missing = [scope for scope in requested if scope != OFFLINE_ACCESS and scope not in offered]
    unavailable = [tool["name"] for tool in tools if not set(tool["scopes"]) <= offered]
    return missing, unavailable


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mcp-url", default=DEFAULT_MCP_URL, help="Public HTTPS MCP endpoint to check.")
    args = parser.parse_args()
    tools = json.loads((ROOT / "mcp/tools.json").read_text(encoding="utf-8"))["tools"]
    try:
        offered = offered_scopes(args.mcp_url)
    except (OSError, ValueError) as error:
        parser.exit(2, f"Could not read the server's OAuth metadata: {error}\n")
    missing, unavailable = compare(requested_scopes(), offered, tools)
    print(f"{len(tools) - len(unavailable)} of {len(tools)} catalog tools are offered by {args.mcp_url}.")
    if missing:
        print("The ChatGPT package requests scopes this server does not offer:", file=sys.stderr)
        for scope in missing:
            print(f"  {scope}", file=sys.stderr)
        sys.exit(1)
    print("The server offers every scope the ChatGPT package requests.")


if __name__ == "__main__":
    main()
