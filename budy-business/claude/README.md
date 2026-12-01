# Budy POS

![Budy POS logo](assets/icon.png)

Ask Claude about sales, inventory, invoices, shift cash and staffing across
your Budy shops. The business-reports skill helps Claude choose the right
shop, use its trading dates and currency, and explain gaps in synced records.
An authorized owner can confirm a change to one product variant's
low-stock threshold.

## Connect your shops

Open **Customize → Connectors** in Claude and add Budy POS. For a custom
connection, use `https://api.budy.app/mcp` with Claude's published OAuth
identity. Sign in with your Budy password or a linked Google or Apple Account.
Select the shops you want Claude to access, then review the permissions and
approve. Budy checks the selected shop and your current permissions on every
call.

With the plugin installed, choose **business-reports** from Claude's skills
and try one of these prompts.

- Which Budy shops are connected?
- How were sales yesterday at my shop?
- Which products are below their low-stock threshold?
- Export a CSV of batch quantities, units, locations and recorded costs.
- Compare shift cash for two of my shops using each shop's trading dates.

## Data and support

The connector reads shop reporting data and uses your OAuth grant to scope
access. Staff breakdowns can include staff names. The low-stock action updates
one setting after your confirmation. Reports reflect synced records and show
gaps that can affect totals. You can disconnect Budy POS in Claude and manage
the grant in Budy Connected apps where available.

[Privacy policy](https://budy.app/privacy#budy-pos-ai) · [Terms](https://budy.app/terms) · [Contact Budy](https://budy.app/contact)
