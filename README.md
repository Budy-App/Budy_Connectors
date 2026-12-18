# Budy Connectors

Budy POS connects Claude, Grok Bot and ChatGPT to the same authenticated
Budy service for shop reports and owner-confirmed shop changes. Sign in with
Budy and approve access to the shops you want to connect. Packages built from
this source include the `shop-reports`, `shop-management` and `shop-expenses`
skills. The Grok Bot folder keeps the earlier version its directory submission
uses.

| Provider | Package | MCP configuration | Version |
| --- | --- | --- | --- |
| Claude | [Claude package](claude/) | [`.mcp.json`](claude/.mcp.json) | 0.4.1, published from [Budy Claude Connector](https://github.com/Budy-App/Budy_Claude_Connector) |
| Grok Bot | [Grok Bot package](grok-bot/) | [`mcp.json`](grok-bot/mcp.json) | [0.2.4](https://github.com/Budy-App/Budy_Grok_Bot_Connector/tree/8bd38d08159cc84565dd564f54cb9222803d4f04) |
| ChatGPT | [ChatGPT package](chatgpt/) | [`mcp.json`](chatgpt/mcp.json) | 0.4.1, built from this source; the ChatGPT directory serves 0.4.0 |

## Public MCP configuration

[The server catalog](mcp/servers.json) records the Budy POS endpoint, transport,
OAuth discovery URLs and public client settings. [The tool catalog](mcp/tools.json)
lists every tool the server can offer, with its OAuth scopes; a connection sees
the tools its shop, role and approved scopes allow. Use `https://api.budy.app/mcp`
as the remote server URL for an MCP client that supports Streamable HTTP and
the matching OAuth registration. The package configuration files use each
provider's format.

## Build the packages

Edit the shared skills, manifests and assets in [`budy-business/`](budy-business/).
Edit public endpoint and OAuth settings in [`mcp/servers.json`](mcp/servers.json).
The ChatGPT package uses its own management skill from
[`budy-business/chatgpt/skills/`](budy-business/chatgpt/skills/) and requests no
strain scopes. Run with Python 3.9 or later. The tests check that the skills name
only tools in the tool catalog, that together they cover every tool, and that the
ChatGPT package requests exactly the scopes its own tools need.

```sh
python -m unittest -v
python build_bundles.py
claude plugin validate build/claude/budy-business
python check_live_server.py
```

`check_live_server.py` reads the server's published OAuth metadata and fails
when the ChatGPT package requests a scope the server does not offer. The
server refuses the whole sign-in in that case, so run it against the release
endpoint before uploading a ChatGPT package.

The builder writes extracted packages, ZIPs and checksums under `build/`.
It uses the production URL by default. For a different configured HTTPS
endpoint, pass `--mcp-url`. For a provider release, compare the generated
package with the corresponding directory and promote the intended version
after validation. The source version can be ahead of an individual package.

The [`claude/`](claude/) folder is the built Claude package; the tests fail when
it differs from the sources. The Claude Directory follows the `main` branch of
[Budy Claude Connector](https://github.com/Budy-App/Budy_Claude_Connector), which
holds the same files at its root. To release a version, raise it in both
`budy-business` manifests, rebuild, copy the package to both places and push.
The Grok Bot submission uses the [existing root-level package](https://github.com/Budy-App/Budy_Grok_Bot_Connector).
Use the Budy submission workflow for the ChatGPT review ZIP and provider
review materials. [Claude Directory instructions](https://claude.com/docs/plugins/submit)

[Contact Budy](https://budy.app/contact) · [Privacy](https://budy.app/privacy#budy-pos-ai) · [Terms](https://budy.app/terms) · [MIT License](LICENSE)
