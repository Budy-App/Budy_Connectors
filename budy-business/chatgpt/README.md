# Budy POS for ChatGPT

![Budy POS logo](assets/icon.png)

Run your Budy shops from ChatGPT. Ask about sales, inventory, invoices, shift
cash and expenses, and confirm changes to products, prices, stock, offers,
staff, shop settings, expenses, and invoice voids and refunds. Three skills
guide ChatGPT:

- `shop-reports` uses each shop's currency and trading dates and explains gaps
  in synced records.
- `shop-management` reads the current value, shows you the exact change and
  sends it only after you confirm.
- `shop-expenses` records and reports expenses, recurring bills and profit
  after expenses.

## Connect your shops

Open Budy POS when it is available in your ChatGPT workspace and start the
connection. The connector uses `https://api.budy.app/mcp`. Sign in with your
Budy password or a linked Google or Apple Account. Select the shops you want
to connect, review the permissions and approve. Budy checks access to the
selected shop on every request, and only a shop owner can make changes.

If you connected an earlier version of Budy POS, disconnect it and connect
again to approve the new permissions. A reconnect keeps the permissions of the
existing connection.

Try these prompts in a chat with Budy POS.

- Which Budy shops are connected?
- How were yesterday's sales at each of my connected shops?
- Which products are below their low-stock threshold at my shop?
- Export a CSV of low-stock variants with on-hand and sellable quantities.
- Raise the price of the 250 g House Blend to 180.
- Record this month's rent as paid and show my profit after expenses.

Disconnect Budy POS in ChatGPT or revoke its grant in Budy Connected apps
where available.

[Privacy](https://budy.app/privacy#budy-pos-ai) · [Terms](https://budy.app/terms) · [Contact Budy](https://budy.app/contact)

The connector package uses the [MIT license](LICENSE).
