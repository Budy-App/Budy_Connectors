# Budy POS for Grok Bot

Ask about your Budy shop's sales, inventory, invoices, shift cash and user
counts. Budy checks your current permissions on every call. Reports use the
shop's currency, trading dates and synced records.

## Connect a shop

1. Open **Connect apps** in Grok Bot and select **Budy POS** when it is available
   in your marketplace. You need a Budy owner account and a
   reporting timezone set in each shop you want to connect.
2. Select **Connect** and sign in. If you use a Budy password, enter your shop's
   Budy name when prompted. Choose Google or Apple when the option is available
   and enabled for your Budy account.
3. Select the shops you want to connect and review the requested permissions.
   The connector uses `https://api.budy.app/mcp`.
4. Attach **Budy POS** to your task with `@` and ask for the
   **business-reports** skill. Name a connected shop in each report request.
   Start by checking the shop, currency and trading timezone.

## Try a report

- How were sales at `Shop name` yesterday?
- Which products are low in stock at `Shop name`?
- Export the expiring batches at `Shop name` as a CSV.
- How did the cash drawers at `Shop name` reconcile yesterday?

Data from offline or still-syncing tills can be incomplete. Check the dates,
sync status and any missing-cost warnings in your reports. To change one
variant's low-stock threshold, you need the applicable Budy permissions and
consent. Confirm the exact variant and the new threshold before applying it.

Disconnect Budy POS in **Connect apps** to stop using it from Grok Bot. If your
Budy build has **Settings → Connected apps**, you can revoke its Budy grant there.

[Contact Budy](https://budy.app/contact) · [Privacy](https://budy.app/privacy#budy-pos-ai) ·
[Terms](https://budy.app/terms)

The connector package is available under the [MIT license](LICENSE).
