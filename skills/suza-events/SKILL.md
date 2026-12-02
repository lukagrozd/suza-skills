---
name: suza-events
description: Plan Suza events, Avanturija and Turija, including tasks, booking, hospitality, production, camping, promotion, tickets, bars and final reconciliation. Use for event plans, schedules, budgets or execution; label finances belong to suza-records.
---

# Suza Events

## Shared foundation

Load the [shared Suza rules](../progresivna-suza/SKILL.md), [context](../progresivna-suza/references/context.md) and [workflow](../progresivna-suza/references/shared-workflow.md); for writing, also load [voice](../progresivna-suza/references/writing-voice.md). Do not add the Tales footer to events. Resolve relative paths from the file's real directory (realpath). Do not loop between the router and this skill.

## Inputs and sources

Establish the event, year, requested scope and existing project record. For all four supplied spreadsheets, load the [source map and review limits](references/event-sources.md). Do not ask users to reenter data available in spreadsheets and Drive. Do not automatically create a new tracker or database.

Distinguish a new event from a historical example. Dates, lineups, contacts, prices, suppliers, technical specifications and agreements from 2022/2023 do not confirm the next edition. A name in a visual concept is not a confirmed booking. Check current sources first; do not invent unknown information.

## Choose a workflow

- For tasks, hospitality, production, camping, entrance, promotion and partners, use the [operations workflow](references/event-operations.md).
- For budgets, funding, costs, tickets, bars, stock and final reconciliation, use the [financial workflow](references/event-finances.md).
- For status across domains, use the [main Suza skill](../progresivna-suza/SKILL.md) with the same event record. Preserve confirmed event responsibilities; do not impose a generic team structure on a festival.
- For promotion, use [suza-social-design](../suza-social-design/SKILL.md); for articles, [suza-editorial](../suza-editorial/SKILL.md). An event plan request does not automatically include publication; for “complete the content”, apply the shared skill's scope.

## Execution and completion

For the requested scope, find existing tasks, actual owner, deadline, dependency, latest status, next step and completion evidence. Mark unknowns as unknown; distinguish a proposal from an accepted responsibility. Do not impose every domain when the user requests one correction.

Read Sheets metadata and exact tabs before bounded range reads. For calculations, check relevant formulas and the entire required range before concluding. “Update the skill” authorizes saving the procedure, not changing source spreadsheets, contacting partners, accepting a quote, booking, paying or publishing. Apply existing authorization to actual execution; preparation is not sending.

Return the requested plan, brief, review or reconciliation. Identify completed work, next actions, blockers and only necessary decisions. Call a financial result reconciled only after checking sources and formulas; state limits of a partial review. Do not claim the entire event is ready because marketing or one tab is complete.

## Maintenance

Keep durable rules here and in these references, operational data in the event record. Do not copy private phone numbers, addresses, guest lists, voucher codes, bank details or individual debts into a shareable skill. Preserve source links and field mappings. Record each new confirmed agreement with date and origin; do not present an improvement proposal as an existing adopted rule.
