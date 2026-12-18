# Budy expense tools

Follow the connected server's live tool schemas. Each change tool takes the
`shopId`, a UUID `requestId` and `confirm: true`, sent only after the owner
confirms.

## Reads

| Tool | Purpose |
|---|---|
| `get_expense_context` | Currency, today's trading day, expense groups and category codes, the shop's own categories, payroll staff and payment methods. Call it first |
| `get_expense_summary` | Totals for inclusive `from` and `to` trading dates: net, gross and VAT, paid and still to pay, by group, category and month, overdue and coming up |
| `list_expenses` | A page of expense lines in a date range, including recurring costs not yet recorded; `section` chooses the period, overdue or coming up |
| `get_expense` | One line in full with its `revision` and open actions, by `expenseGuid` or by `seriesGuid` and `periodKey` |
| `list_recurring_expenses` | Recurring schedules with their next date and `revision`; pass `seriesGuid` for every version of one |
| `list_till_pay_outs` | Cash pay-outs from the till in a date range that no expense is linked to yet |
| `get_profit_and_loss` | Revenue, gross profit, expenses, net profit and margin for a date range, with `costsComplete` |
| `export_expenses_csv` | A CSV ledger of expense lines and totals by category for a date range |

## Changes

| Tool | Change |
|---|---|
| `request_expense_creation` | Record a one-off expense |
| `request_expense_edit` | Edit an expense line, or mark a due one-off cost as paid |
| `request_expense_removal` | Remove a one-off or till expense line |
| `request_expense_occurrence_change` | Mark one recurring month paid, not paid or skipped |
| `request_till_pay_out_expense` | Record a till pay-out as an expense |
| `request_recurring_expense_creation` | Create 1 to 20 recurring schedules together |
| `request_recurring_expense_edit` | Change a schedule from a month onwards |
| `request_recurring_expense_stop` | Stop a schedule after its last charged month |
| `request_expense_category_save` | Create, rename or regroup a custom category |
| `request_expense_category_archive` | Archive a custom category |

The reads need the sales-report permission and expense read access; the
profit and loss also needs sales read access, and the CSV needs export access.
The changes need expense change access as well.
