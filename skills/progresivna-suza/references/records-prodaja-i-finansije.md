# Suza Records: sales and finances

Agreement and initial verification: November 23, 2026, in the sales extraction/financial spreadsheet conversation. Latest user instruction: save this procedure for future updates; Label Engine is no longer used or rechecked.

## Canonical spreadsheet and appearance

[Suza Records](https://docs.google.com/spreadsheets/d/1gmI6im5SiPCN-lu4_INZ8XUZ1TCUIkqy5kD7WTICvMY/edit), spreadsheet ID `1gmI6im5SiPCN-lu4_INZ8XUZ1TCUIkqy5kD7WTICvMY`.

- **Sales**, sheetId `311123202`: sales per release. Earlier names of this tab: “Prodaja po izdanju” (sales by release) and “Sales by Release”.
- **Finances**, sheetId `1200013366`: royalties, Bandcamp revenue, historical Label Engine payouts and costs. Earlier name: “Sales ” with a trailing space.
- Reread names/layout from metadata before editing. The user deleted “Sales Old”; no active tab may depend on it.
- Update the existing Google Sheet through the native connector. Use Google Workspace/Sheets skills; do not create a new workbook for routine updates.
- All spreadsheet content is in **English**. Speak Serbian with the user.
- Preserve other tabs' style: Calibri 10, dark-gray headers with white text, medium-gray total rows, black table borders and suitable alignment. Check native readability.
- Sales has no status column, separate full-EP purchase column or monetary amounts. Money belongs in Finances.

## Label Engine: frozen history

**No longer used. Do not access Label Engine, search old emails or recheck its figures during future updates unless the user explicitly requests it anew.** This supersedes the previous procedure of checking old reports in Suza's Gmail.

- SUZA001–SUZA007 quantities are plain numbers: **42, 73, 69, 10, 132, 35, 11**, totaling **372 tracks**. No formulas referencing an archive tab.
- Finances retains **EUR 296.56** as a fixed historical value. Do not link it to another tab or add it again when refreshing Proton/Bandcamp.
- Preserve the provenance note: four recorded EUR payouts are 53.00 + 161.96 + 61.52 + 20.08. The last three were confirmed November 23, 2026; the first EUR 53.00 equivalent was unconfirmed, while email confirmed USD 56.69. Do not present the frozen EUR total as fully verified or total earned royalties.
- Existing sources/notes may remain; their presence is not a request for a new check.

## Sales: all quantities in tracks

Columns agreed November 23, 2026:

`Catalog | Release | Release Date | Proton Track Sales | Label Engine Track Sales | Bandcamp Track Sales | Total Track Sales | Proton Streams`

1. **Proton:** in signed-in SoundSystem, open [label Performance](https://soundsystem.protonradio.com/main.php?tab=labels&label_id=3111#performance), choose Releases, all stores/countries and the entire period from January 1, 2022 to the latest available day. The default last six months is not lifetime. Display all rows, not just ten. Record the actual cutoff.
2. **Bandcamp:** on [Sales stats](https://progresivnasuza.bandcamp.com/stats#zsales), choose all-time and all. Extract full-release and individual-track purchases and match releases.
3. **Required conversion:** `Bandcamp Track Sales = full-release purchases × tracks on that release + individually purchased tracks`. Check track counts on Bandcamp for releases with EP sales; do not assume identical counts. Use purchases, not downloads; do not recount tracks downloaded within a purchased EP.
4. Show one Bandcamp quantity in tracks. Example: Hobin Rude, Dies Melior, 5 EP purchases × 3 tracks + 4 individual purchases = **19 tracks**. Realize has 2 tracks on Bandcamp; most other EPs checked then had 3. Add calculation explanations in cell notes when useful.
5. `Total Track Sales = Proton + historical Label Engine + Bandcamp`. Keep streams separate. Do not add old Proton/Bandcamp totals to new all-time totals.
6. Match title/artist when catalog numbers differ. Confirmed November 23, 2026: Bandcamp Vortex carried `[SUZA018]` but corresponded to Proton SUZA017. Proton SUZA030 = Double Absence, SUZA031 = Frozen Memories; the release plan reverses these. Do not independently change source catalog/plan; retain a note.
7. Zero means the reviewed source has no sales for that release; blank may mean an unavailable period or inapplicable data. Do not invent sales for future releases.

Dated control totals, not permanent targets: Proton through November 22, 2026 **2,721 tracks**, Bandcamp all-time through November 23 **135 tracks**, Label Engine **372**, total **3,228**; Proton Performance showed **241,610 streams**. Verify new results against new reports, without reverting to these old numbers.

## Finances: revenue, payout and currency

- Obtain **Proton finances** from [Accounts → Royalties](https://soundsystem.protonradio.com/main.php?tab=accounts#royalties-tab), not Performance quantities. Read all available quarters and statement links. Distinguish accrued royalties, amounts Proton marks paid and pending amounts. An unpublished quarter is not a confirmed zero.
- When correcting a figure, retain the original alongside verified amount and difference. Sources are linked in the spreadsheet. Proton PAID does not itself prove net bank receipt after PayPal/FX fees.
- **Bandcamp finances:** at [Tools → Sales Reports](https://progresivnasuza.bandcamp.com/tools#sales), export Revenue summary for the entire period, All items, Worldwide. The CSV used UTF-16 in the November 23 check. Sum per currency without double-counting totals.
- Distinguish tax-inclusive `Gross revenue`, tax, tax-exclusive sales, Bandcamp revenue share, payment processor fees, collection society share and `Net revenue`. Sales stats are not net revenue. Exported Net revenue does not automatically prove a payout to the account.
- Keep USD and EUR separate. Do not add currencies or invent exchange rates/profit. If conversion is later requested, agree/verify its basis and rate date for that task.
- Preserve all user-entered costs. Do not independently classify unlabeled amounts as costs, refunds or another person's contribution. The initial spreadsheet had 38 costs totaling **EUR 1,807**; another **EUR 171** was unlabeled and excluded from costs.
- Keep totals/calculation formulas within active tabs; Label Engine base values stay fixed. Locale is `sr_RS`: multi-argument formulas use `;`, e.g. `=ROUND(D19-C19;2)`. Check effective values and formula errors after edits.

### Verified status, November 23, 2026

- Proton: 17 quarters, 2022 Q3–2026 Q3, total **USD 1,696.47**. PAID **USD 1,442.13**, PENDING **USD 254.34** for Q3 2026.
- Initial-entry corrections: 2023 Q4 **59.98 → 56.98 USD**, 2024 Q3 **119.15 → 119.03 USD**, total correction **−3.12 USD**. Next refresh uses current sources; do not apply the correction twice.
- Bandcamp, December 1, 2021–November 23, 2026, 43 items, all EUR: gross including tax **294.90**, tax **25.90**, sales excluding tax **269.00**, Bandcamp share **40.05**, processing **17.36**, collection society **0.00**, net **211.59**. Earlier **EUR 185** retained only for comparison because its period/basis were undocumented.
- These are dated results, not fixed values for future Proton/Bandcamp reports. Only Label Engine remains frozen by user instruction.

Saving this procedure does not authorize automatic/periodic updates. When the user requests the next refresh, change only requested tabs and verify native readback/appearance.

## Proton mastering expenses

Direct user instruction, December 2, 2026: when entering mastering expenses for each track, check both “I can provide proof of payment for this expense upon request” and “I have read, understood, and agree with Proton's Expense Guidelines”. The user explicitly confirmed that proof of payment can be supplied and requested that the same question not be repeated for every track. Apply this standing instruction within the authorized expense task; any mandatory action-time confirmation still applies.

Use the confirmed USD amount per track, select the correct track and engineer, and verify the saved expense total and artist deductions. Keep the original invoice currency separate; an expense entry does not itself verify or execute a payment. Release-specific amounts belong in the private project record, not in defaults for future releases.
