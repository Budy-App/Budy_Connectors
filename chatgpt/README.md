# Budy POS for ChatGPT

![Budy POS logo](assets/icon.png)

Ask ChatGPT about sales, inventory, invoices, shift cash and user counts
across your Budy shops. The `business-reports` skill uses each shop's currency
and trading dates and explains gaps in synced records. An authorized owner
can confirm a change to one product variant's low-stock threshold.

## Connect your shops

Open Budy POS when it is available in your ChatGPT workspace and start the
connection. The connector uses `https://api.budy.app/mcp`. Sign in with your
Budy password or a linked Google or Apple Account. Select the shops you want
to connect, review the permissions and approve. Budy checks access to the
selected shop on every request.

Try these prompts in a chat with Budy POS.

- Which Budy shops are connected?
- How were yesterday's sales at each of my connected shops?
- Which products are below their low-stock threshold at my shop?
- Export a CSV of low-stock variants with on-hand and sellable quantities.

Disconnect Budy POS in ChatGPT or revoke its grant in Budy Connected apps
where available.

[Privacy](https://budy.app/privacy#budy-pos-ai) · [Terms](https://budy.app/terms) · [Contact Budy](https://budy.app/contact)

The connector package uses the [MIT license](LICENSE).
