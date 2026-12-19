# Budy reporting tools

Follow the connected server's live tool schemas. Reporting tools read the shop
and change nothing; `report_capability_gap` records product feedback when
enabled on the server.

`list_connected_shops` takes no arguments and returns a `shops` list with the
`shopId` and `name` of each shop. When more than one shop is connected, each
shop-scoped call requires the `shopId` of one approved shop. A single-shop connection can omit it. Older servers that lack
`list_connected_shops` and `shopId` use the shop bound to the connection.

| Tool | Arguments | Purpose |
|---|---|---|
| `list_connected_shops` | `{}` | Shops the current connection can access |
| `get_business_context` | Shop selection | Shop currency, timezone, cutoff, definitions and freshness |
| `get_sales_summary` | `from`, `to` | Sales, processing-date refunds, tax and cost/profit completeness |
| `get_sales_breakdown` | `from`, `to`, `dimension`, optional `limit`, `offset` | Paginated product, category, staff, register or supplier groups |
| `get_sales_trend` | `from`, `to`, `groupBy` | Sales, refunds, tax and payments by day or month |
| `export_sales_csv` | `from`, `to`, optional `documentType`, `detail`, `limit`, `offset` | CSV pages of signed receipt totals by default. With `detail: lines`, returns recorded item names, quantities, units and amounts. Pages use document offsets. `exportedRows` counts CSV rows excluding the header. Requires export permission and consent. |
| `get_product_performance` | `from`, `to`, optional `ranking`, `limit`, `offset` | Best sellers, slow movers or both, with current stock. Requires sales and inventory permissions. |
| `get_inventory_status` | optional `query`, `stockFilter`, `batchFilter`, `limit`, `offset` | Current stock, sellability, expiry and valuation. Filters apply to matching lists and counts. |
| `export_inventory_csv` | optional `detail`, `query`, `stockFilter`, `batchFilter`, `limit`, `offset` | Current variant quantities and thresholds or current batches with their locations, expiry and costs. Requires inventory view and export permissions and consent. |
| `list_invoices` | `from`, `to`, optional `documentType`, `limit`, `offset` | Bounded transaction listing without contact or medical details |
| `get_invoice` | `invoiceGuid` or exact `receiptNumber` and `tradingDate` | Explain one transaction |
| `get_cash_summary` | `from`, `to` | Shift cash and count completeness; separate cash permission |
| `get_user_summary` | Shop selection | Counts of synced staff and members by role |
| `list_shop_staff` | optional `staffRole`, `limit`, `offset` | Staff display names, roles and Budy IDs. Requires separate consent. |
| `list_shop_offers` | optional `limit`, `offset` | Saved offer names, status codes, dates and usage. Requires separate consent. |
| `get_variant_cost` | `variantGuid` | Exact current catalogue cost with pricing permission and separate consent |
| `report_capability_gap` | `category`, `topic`, optional `details`, `attemptedTools` | Record a generic capability gap when enabled on the server, without personal data or financial amounts |

`from`/`to` are inclusive `YYYY-MM-DD` trading dates, maximum 366 days.
`tradingDate` uses the shop's timezone and business-day cutoff. If a receipt
number matches several invoices on that trading date, use `list_invoices` for
the same date and pass the selected `invoiceGuid`.
`dimension` is one of `product`, `category`, `staff`, `register`, `supplier`.
`groupBy` accepts `day` (1–92 trading days) or `month` (up to 366 trading days).
`ranking` accepts `best`, `slow` or `both`. The last-known-sale lookback is
365 days. Use variant-level inventory quantities for a product that has stock
in mixed units.
`stockFilter` accepts `tracked`, `low`, `unavailable` or `sellable`.
`batchFilter` accepts `expired`, `expiringSoon` or `heldForDisposal`.
The response returns `nextVariantOffset` for variants and `nextOffset` for batches.
For inventory CSV, omit `detail` or choose `variants` for variant rows. Choose
`batches` for batch rows. Use the matching filter and continue with
`nextOffset`. The file uses the same units and availability rules as
`get_inventory_status`. Blank quantities or costs represent unavailable
values. Each page has its own `asOf` and is read from the current cloud view.
Page limits are 1–100; offsets are 0–100000. A broader question can need several
calls, but cannot bypass source-size limits by adding unknown query arguments.

Results include decimal money strings, currency, reporting timezone, calculation
version, generation time and warnings. Date-dependent results include their
resolved reporting range. Unknown values must remain unknown. Stock quantities
carry units; do not add grams and pieces into one quantity.

Sales summaries recognize refunds on the refund processing date; product/category
breakdowns attribute net refunds to the original sale. Supplier grouping uses
stock-adjustment event prices before tax. Respect the returned accounting basis.

`report_capability_gap` is listed only when the server enables capability
feedback. `category` accepts `missing_report`, `missing_write_action`,
`unsupported_filter`, `data_limit_or_timeout`, `permission_or_scope`,
`ambiguous_tool` or `other`. Keep `topic` and `details` generic, omitting
financial figures, names, emails, receipt numbers, notes and credentials.

Each selected shop is checked against the OAuth grant and current membership,
entitlement and permissions. User counts and the staff list require the Budy
user-management permission. Catalogue costs require the pricing permission and
the offer list requires the discount permission. Inventory CSV requires both the
inventory view and inventory export permissions.
