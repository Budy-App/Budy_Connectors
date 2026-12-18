# Budy POS for Grok Bot

Ask about your Budy shop's sales, inventory, invoices, shift cash, staff and
expenses, and confirm changes to the shop as its owner. Budy checks your
current permissions on every call. Reports use the shop's currency, trading
dates and synced records.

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
   **shop-reports**, **shop-management** or **shop-expenses** skill. Name a
   connected shop in each request. Start by checking the shop, currency and
   trading timezone.

## Try a report

- How were sales at `Shop name` yesterday?
- Which products are low in stock at `Shop name`?
- Export the expiring batches at `Shop name` as a CSV.
- How did the cash drawers at `Shop name` reconcile yesterday?
- Raise the price of the 250 g House Blend at `Shop name` to 180.

Data from offline or still-syncing tills can be incomplete. Check the dates,
sync status and any missing-cost warnings in your reports. Changes need the
applicable Budy permissions and consent. Grok Bot shows the exact shop, item,
current value and new value, and Budy applies the change only after you
confirm it.

Disconnect Budy POS in **Connect apps** to stop using it from Grok Bot. If your
Budy build has **Settings → Connected apps**, you can revoke its Budy grant there.

[Contact Budy](https://budy.app/contact) · [Privacy](https://budy.app/privacy#budy-pos-ai) ·
[Terms](https://budy.app/terms)

The connector package is available under the [MIT license](LICENSE).
