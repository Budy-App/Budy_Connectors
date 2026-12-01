# Budy business tools

Follow the connected server's live tool schemas.

`list_connected_shops` takes no arguments and returns
`{ "shops": [{ "shopId": "<UUID>", "name": "<shop name>" }] }`. When more than
one shop is connected, each shop-scoped call requires the `shopId` of one
approved shop. A single-shop connection can omit it. Older servers that lack
`list_connected_shops` and `shopId` use the shop bound to the connection.

| Tool | Arguments | Purpose |
|---|---|---|
| `list_connected_shops` | `{}` | Shops the current connection can access |
| `get_business_context` | Shop selection | Shop currency, timezone, cutoff, definitions and freshness |
| `get_sales_summary` | `from`, `to` | Sales, processing-date refunds, tax and cost/profit completeness |
| `get_sales_breakdown` | `from`, `to`, `dimension` | Product/category/staff/register/supplier grouping |
| `get_product_performance` | `from`, `to`, optional `limit`, `offset` | Product movement with current stock; sales and inventory permissions |
| `get_inventory_status` | optional `limit`, `offset` | Current stock, sellability, expiry and valuation |
| `list_invoices` | `from`, `to`, optional `limit`, `offset` | Bounded transaction listing without contact or medical details |
| `get_invoice` | `invoiceGuid` or exact `receiptNumber` and `tradingDate` | Explain one transaction |
| `get_cash_summary` | `from`, `to` | Shift cash and count completeness; separate cash permission |
| `get_user_summary` | Shop selection | Counts of synced staff and members by role |
| `set_inventory_low_stock_threshold` | `variantGuid`, `expectedThreshold`, `newThreshold` | Confirm a new threshold for one active tracked variant in its existing units |

`from`/`to` are inclusive `YYYY-MM-DD` trading dates, maximum 366 days.
`tradingDate` uses the shop's timezone and business-day cutoff. If a receipt
number matches several invoices on that trading date, use `list_invoices` for
the same date and pass the selected `invoiceGuid`.
`dimension` is one of `product`, `category`, `staff`, `register`, `supplier`.
Page limits are 1–100; offsets are 0–100000. A broader question can need several
calls, but cannot bypass source-size limits by adding unknown query arguments.

Results include decimal money strings, currency, reporting timezone, calculation
version, generation time and warnings. Date-dependent results include their
resolved reporting range. Unknown values must remain unknown. Stock quantities
carry units; do not add grams and pieces into one quantity.

Sales summaries recognize refunds on the refund processing date; product/category
breakdowns attribute net refunds to the original sale. Supplier grouping uses
stock-adjustment event prices before tax. Respect the returned accounting basis.

Each selected shop is checked against the OAuth grant and current membership,
entitlement and permissions. User counts require the Budy user-management
permission. Threshold changes require both inventory read and threshold write
OAuth scopes and their matching Budy permissions. Product identities and
observed thresholds come from `get_inventory_status` for the same shop.
