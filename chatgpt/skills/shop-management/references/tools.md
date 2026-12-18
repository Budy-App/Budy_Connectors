# Budy management tools

Follow the connected server's live tool schemas. Each change tool takes the
`shopId`, a UUID `requestId` and `confirm: true`, sent only after the owner
confirms; `set_inventory_low_stock_threshold` is the exception and takes no
`requestId` or `confirm`. Copy identifiers, revisions and expected values from
the read tool in the same row. `get_customer_command` returns the result of a
change from this connection by its `requestId`.

## Products and variants

| Task | Read first | Change |
|---|---|---|
| Find a product or variant | `find_catalogue_variants` | |
| Create a simple product | | `request_product_creation` |
| Create a standard product with variants | `get_standard_product_creation_context` | `request_standard_product_creation` |
| Add a variant | `get_variant_creation_context` | `request_variant_creation` |
| Remove a variant | `get_variant_removal_context` | `request_variant_removal` |
| Rename a product | `find_catalogue_variants` | `request_product_rename` |
| Edit a variant's name, SKU, barcode, flags, order or unit | `find_catalogue_variants` | `request_variant_details_change` |
| Edit a variant attribute | `get_variant_attributes` | `request_variant_attribute_change` |
| Edit localized product text | `get_product_text_attributes` | `request_product_text_change` |
| Archive or restore a product | `list_archived_products`, `get_product_archive_context` | `request_product_archive_status_change` |
| Hide or show a product online | `get_product_shop_visibility` | `request_product_shop_visibility_change` |

## Prices, costs and stock

| Task | Read first | Change |
|---|---|---|
| Change one variant's price | `find_catalogue_variants` | `request_price_change` |
| Change several prices of one product | `get_variant_price_change_context` | `request_variant_price_changes` |
| Change a variant's catalogue cost | `find_catalogue_variants`, `get_variant_cost` | `request_variant_cost_change` |
| Correct a counted lot | `get_inventory_status` | `request_stock_adjustment` |
| Add the first lot | `get_inventory_status` | `request_opening_stock` |
| Change a low-stock threshold | `get_inventory_status` | `set_inventory_low_stock_threshold` |

## Offers and strains

| Task | Read first | Change |
|---|---|---|
| Create an offer | `search_shop_offer_targets` | `request_offer_creation` |
| Edit an offer | `list_shop_offers`, `get_shop_offer`, `search_shop_offer_targets` | `request_edit_offer` |
| Pause or activate an offer | `get_shop_offer` | `request_offer_status_change` |
| Remove an offer | `get_shop_offer` | `request_offer_removal` |
| Create a strain and its flower product | `get_standard_product_creation_context` with `newStrain` | `request_standard_product_creation` with `newStrain` |
| Create a flower product for a saved strain | `get_product_profile`, `get_standard_product_creation_context` with `savedStrain` | `request_standard_product_creation` with `savedStrain` |
| Change a strain's description | `get_product_profile` | `request_product_profile_change` with `description` |
| Change a strain's type, sativa or THC | `get_product_profile` | `request_product_profile_change` with `basics` |
| Change a listing's flavors and effects | `get_product_profile` | `request_product_profile_change` with `flavorsAndEffects` |
| Research a strain's published profile | `research_product_profile` | |

## Staff

| Task | Read first | Change |
|---|---|---|
| Add a staff member | | `request_staff_membership_creation` |
| Remove a staff member's shop access | `list_shop_staff_visibility` | `request_staff_membership_removal` |
| Show or hide staff on the till | `list_shop_staff_visibility` | `request_staff_visibility_change` |
| Reset a staff PIN | `list_staff_pin_reset_targets` | `request_staff_pin_reset` |
| Revoke a staff NFC card | `list_staff_nfc_cards` | `request_staff_nfc_card_revocation` |

## Shop settings

| Task | Read first | Change |
|---|---|---|
| Shop name, welcome message, contact, business and fiscal details | `get_shop_setting` | `request_shop_identity_setting_change` |
| Shop operations: timezone, switches, tax, weighing tolerance, labels | `get_shop_setting` | `request_shop_operations_setting_change` |
| Shop profile contact and feature settings | `get_shop_profile_setting` | `request_shop_profile_setting_change` |
| Currency | `get_shop_preference` | `request_shop_currency_change` |
| Add a shop language | `get_shop_preference` | `request_shop_language_change` |
| Card and QR fees | `get_card_fee_settings` | `request_card_fee_settings_change` |
| Owner approvals, refund and void delivery, low-stock alerts, shift write-offs | `get_shop_access_controls` | `request_shop_access_control_change` |
| Membership quotas and loyalty points | `get_membership_settings` | `request_membership_settings_change` |
| Checkout weight step and trim | `get_checkout_weight_settings` | `request_checkout_weight_setting_change` |
| Shift closing counts | `get_shift_closing_settings` | `request_shift_closing_settings_change` |
| Weigh List locations | `get_shift_inventory_scope` | `request_shift_inventory_scope_change` |
| Stash pack sizes and tolerances | `get_stash_packing_rules` | `request_stash_packing_rule_change` |
| Online catalogue categories | `list_shop_catalogue_categories` | `request_shop_catalogue_visibility_change` |
| Add a virtual cash register | `list_cash_registers` | `request_virtual_cash_register_creation` |
| Rename a register or change its opening float | `list_cash_registers`, `get_cash_register_settings` | `request_cash_register_settings_change` |
| Tax collections | `get_shop_collection_workspace`, `preview_shop_collection_change` | `request_shop_collection_change` |

## Invoice voids and refunds

| Task | Read first | Change |
|---|---|---|
| Void an unrefunded paid sale | `get_invoice_reversal_context` | `request_invoice_void` |
| Refund all or part of a sale | `get_invoice_reversal_context`, `preview_invoice_refund` | `request_invoice_refund` |

Each tool needs its own OAuth permission and the matching Budy permission, and
only a current owner of the selected shop can use the change tools. A tool that
is missing from the connection is not available to it.
