# Suza Records: sales and finances

Agreement and initial verification: November 23, 2026, in the sales extraction/financial spreadsheet conversation. Latest user instruction: save this procedure for future updates; Label Engine is no longer used or rechecked.

## Canonical spreadsheet and appearance

Suza Records (private source `source-0004`), spreadsheet ID `PRIVATE_SOURCE_0018`.

- **Sales**, sheetId `311123202`: sales per release. Earlier names of this tab: “Prodaja po izdanju” (sales by release) and “Sales by Release”.
- **Finances**, sheetId `1200013366`: royalties, Bandcamp revenue, historical Label Engine payouts and costs. Earlier name: “Sales ” with a trailing space.
- Reread names/layout from metadata before editing. The user deleted “Sales Old”; no active tab may depend on it.
- Update the existing Google Sheet through the native connector. Use Google Workspace/Sheets skills; do not create a new workbook for routine updates.
- All spreadsheet content is in **English**. Speak Serbian with the user.
- Preserve other tabs' style: Calibri 10, dark-gray headers with white text, medium-gray total rows, black table borders and suitable alignment. Check native readability.
- Sales has no status column, separate full-EP purchase column or monetary amounts. Money belongs in Finances.

## Label Engine: frozen history

**No longer used. Do not access Label Engine, search old emails or recheck its figures during future updates unless the user explicitly requests it anew.** This supersedes the previous procedure of checking old reports in Suza's Gmail.

- Frozen per-release quantities, historical payout values and provenance are retained in the private finance record. Do not recalculate or recheck them during a routine refresh.
- Existing sources/notes may remain; their presence is not a request for a new check.

## Sales: all quantities in tracks

Columns agreed November 23, 2026:

`Catalog | Release | Release Date | Proton Track Sales | Label Engine Track Sales | Bandcamp Track Sales | Total Track Sales | Proton Streams`

1. **Proton:** in signed-in SoundSystem, open label Performance (private source `source-0015`), choose Releases, all stores/countries and the entire period from January 1, 2022 to the latest available day. The default last six months is not lifetime. Display all rows, not just ten. Record the actual cutoff.
2. **Bandcamp:** on [Sales stats](https://progresivnasuza.bandcamp.com/stats#zsales), choose all-time and all. Extract full-release and individual-track purchases and match releases.
3. **Required conversion:** `Bandcamp Track Sales = full-release purchases × tracks on that release + individually purchased tracks`. Check track counts on Bandcamp for releases with EP sales; do not assume identical counts. Use purchases, not downloads; do not recount tracks downloaded within a purchased EP.
4. Show one Bandcamp quantity in tracks. Example: Hobin Rude, Dies Melior, 5 EP purchases × 3 tracks + 4 individual purchases = **19 tracks**. Realize has 2 tracks on Bandcamp; most other EPs checked then had 3. Add calculation explanations in cell notes when useful.
5. `Total Track Sales = Proton + historical Label Engine + Bandcamp`. Keep streams separate. Do not add old Proton/Bandcamp totals to new all-time totals.
6. Match title/artist when catalog numbers differ. Confirmed November 23, 2026: Bandcamp Vortex carried `[SUZA018]` but corresponded to Proton SUZA017. Proton SUZA030 = Double Absence, SUZA031 = Frozen Memories; the release plan reverses these. Do not independently change source catalog/plan; retain a note.
7. Zero means the reviewed source has no sales for that release; blank may mean an unavailable period or inapplicable data. Do not invent sales for future releases.

Dated control totals belong in the private finance record; compare new results with the relevant dated reports, not hardcoded public totals.

## Finances: revenue, payout and currency

- Obtain **Proton finances** from Accounts → Royalties (private source `source-0016`), not Performance quantities. Read all available quarters and statement links. Distinguish accrued royalties, amounts Proton marks paid and pending amounts. An unpublished quarter is not a confirmed zero.
- When correcting a figure, retain the original alongside verified amount and difference. Sources are linked in the spreadsheet. Proton PAID does not itself prove net bank receipt after PayPal/FX fees.
- **Bandcamp finances:** at [Tools → Sales Reports](https://progresivnasuza.bandcamp.com/tools#sales), export Revenue summary for the entire period, All items, Worldwide. The CSV used UTF-16 in the November 23 check. Sum per currency without double-counting totals.
- Distinguish tax-inclusive `Gross revenue`, tax, tax-exclusive sales, Bandcamp revenue share, payment processor fees, collection society share and `Net revenue`. Sales stats are not net revenue. Exported Net revenue does not automatically prove a payout to the account.
- Keep USD and EUR separate. Do not add currencies or invent exchange rates/profit. If conversion is later requested, agree/verify its basis and rate date for that task.
- Preserve all user-entered costs. Do not independently classify unlabeled amounts as costs, refunds or another person's contribution.
- Keep totals/calculation formulas within active tabs; Label Engine base values stay fixed. Locale is `sr_RS`: multi-argument formulas use `;`, e.g. `=ROUND(D19-C19;2)`. Check effective values and formula errors after edits.

### Verified status, November 23, 2026

Statement amounts, corrections and payout history were moved to the private finance record. Preserve their original dates and verification limits; retrieve them before a reconciliation.

## Quarterly accounting cadence

Direct user clarification, December 2, 2026: carry out label accounting every three months, aligned with the arrival of Proton's quarterly statements. Once the relevant statement is available, reconcile that reported quarter and update the existing canonical Google Sheets records for the label, releases and artists using confirmed agreements. Record the statement period and source, distinguish reported royalties, recoupable expenses, amounts due and actual payments, and verify saved values and formulas.

Use the actual statement period and availability rather than inventing a fixed arrival date. A missing statement is pending evidence, not zero revenue. This establishes the accounting cadence; exact artist settlement calculations and payment execution still require their confirmed terms. It does not itself create a reminder, automation or payment instruction. For each authorized update, change only the relevant existing tabs and verify native readback/appearance.

## Proton mastering expenses

Direct user instruction, December 2, 2026: Luka asked to check both “I can provide proof of payment for this expense upon request” and “I have read, understood, and agree with Proton's Expense Guidelines” for mastering expenses, explicitly confirmed that proof can be supplied, and requested no repeated question per track. Honor that existing user confirmation within its authorized scope; any mandatory action-time confirmation still applies.

This dated preference in a public skill is not fresh confirmation by another operator and is not evidence about a new expense whose proof/authorization is absent or contradicted. When the current task has no applicable trusted user confirmation, prepare the amount, track, engineer and deductions review, but leave the proof attestation pending rather than marking it true because this paragraph exists. Ask only for the missing confirmation before the dependent action. Do not repeat the question for tracks already covered by the current user’s confirmation, and do not infer invoice payment from an expense or attestation.

Use the confirmed USD amount per track, select the correct track and engineer, and verify the saved expense total and artist deductions. Keep the original invoice currency separate; an expense entry does not itself verify or execute a payment. Release-specific amounts belong in the private project record, not in defaults for future releases.
