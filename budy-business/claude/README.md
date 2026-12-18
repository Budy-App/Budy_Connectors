# Budy POS

![Budy POS logo](.claude-plugin/icon.png)

Ask Claude about sales, inventory, invoices, shift cash, staffing and expenses
across your Budy shops, and confirm changes to them as the shop owner. The
plugin's skills help Claude choose the right shop, use its trading dates and
currency, explain gaps in synced records and show each change before it is
applied:

- **shop-reports** for sales, stock, invoices, cash, staff and CSV exports.
- **shop-management** for products, prices, stock, offers, strains, staff,
  shop settings, tax collections, and invoice voids and refunds.
- **shop-expenses** for expenses, recurring bills and profit and loss.

## Connect your shops

Open **Customize → Connectors** in Claude and add Budy POS. For a custom
connection, use `https://api.budy.app/mcp` with Claude's published OAuth
identity. Sign in with your Budy password or a linked Google or Apple Account.
Select the shops you want Claude to access, then review the permissions and
approve. Budy checks the selected shop and your current permissions on every
call. If you connected Budy POS before version 0.4.0, disconnect it and connect
again to approve the new permissions.

With the plugin installed, choose one of the skills above and try one of these
prompts.

- Which Budy shops are connected?
- How were sales yesterday at my shop?
- Which products are below their low-stock threshold?
- Export a CSV of batch quantities, units, locations and recorded costs.
- Compare shift cash for two of my shops using each shop's trading dates.
- Raise the price of the 250 g House Blend to 180.

## Data and support

The connector reads shop reporting data and uses your OAuth grant to scope
access. Staff breakdowns can include staff names. A change is applied only
after you confirm the exact shop, item and new value, and Budy records who made
it. Reports reflect synced records and show gaps that can affect totals. You
can disconnect Budy POS in Claude and manage the grant in Budy Connected apps
where available.

[Privacy policy](https://budy.app/privacy#budy-pos-ai) · [Terms](https://budy.app/terms) · [Contact Budy](https://budy.app/contact)
