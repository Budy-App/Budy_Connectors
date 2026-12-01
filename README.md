# Budy Connectors

Budy POS connects Claude, Grok Bot and ChatGPT to the same authenticated
reporting service. Sign in with Budy and approve access to the shops you want
to connect. Each provider package includes the `business-reports` skill.

| Provider | Package | MCP configuration | Imported version |
| --- | --- | --- | --- |
| Claude | [Claude package](claude/) | [`.mcp.json`](claude/.mcp.json) | [0.2.4](https://github.com/Budy-App/Budy_Claude_Connector/tree/5dcdc9e091d2dbc607f979bd4123a2e27e111061) |
| Grok Bot | [Grok Bot package](grok-bot/) | [`mcp.json`](grok-bot/mcp.json) | [0.2.4](https://github.com/Budy-App/Budy_Grok_Bot_Connector/tree/8bd38d08159cc84565dd564f54cb9222803d4f04) |
| ChatGPT | [ChatGPT package](chatgpt/) | [`mcp.json`](chatgpt/mcp.json) | [0.3.0](https://github.com/Budy-App/Budy_ChatGPT_Connector/tree/14279b3b3d4772245410e8efba0153a38050c3e7) |

## Public MCP configuration

[The server catalog](mcp/servers.json) records the Budy POS endpoint, transport,
OAuth discovery URLs and public client settings. Use `https://api.budy.app/mcp`
as the remote server URL for an MCP client that supports Streamable HTTP and
the matching OAuth registration. The package configuration files use each
provider's format.

## Build the packages

Edit the shared reporting skill, manifests and assets in [`budy-business/`](budy-business/).
Edit public endpoint and OAuth settings in [`mcp/servers.json`](mcp/servers.json).
Run with Python 3.9 or later.

```sh
python -m unittest -v
python build_bundles.py
claude plugin validate build/claude/budy-business
```

The builder writes extracted packages, ZIPs and checksums under `build/`.
It uses the production URL by default. For a different configured HTTPS
endpoint, pass `--mcp-url`. For a provider release, compare the generated
package with the corresponding directory and promote the intended version
after validation. The source version can be ahead of an individual package.

For a new Claude Directory submission, use `Budy-App/Budy_Connectors` with
plugin path `claude`. Existing submissions keep their recorded source links.
The Grok Bot submission uses the [existing root-level package](https://github.com/Budy-App/Budy_Grok_Bot_Connector).
Use the Budy submission workflow for the ChatGPT review ZIP and provider
review materials. [Claude Directory instructions](https://claude.com/docs/plugins/submit)

[Contact Budy](https://budy.app/contact) · [Privacy](https://budy.app/privacy#budy-pos-ai) · [Terms](https://budy.app/terms) · [MIT License](LICENSE)
