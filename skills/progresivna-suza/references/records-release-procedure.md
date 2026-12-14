# Suza Records: new-release procedure

Saved November 24, 2026. Source: after reviewing the procedure, the user requested “Save this procedure in the Suza skill, and clearly mark what we have not yet defined as open”, repeating: **“Sales go through Proton first, Bandcamp later.”**

Updated December 2, 2026 from the SUZA040 master delivery, private SoundCloud upload, Proton preparation, expense entry and promo draft, including the user’s corrections. The operational steps below were exercised in that session; release-specific results belong in the [SUZA040 brief](dated-briefs.md#suza040-andrewzvee). Open items below are not adopted deadlines, responsibilities or rules and do not block independent preparation. Saving the procedure does not authorize a new campaign, public write, sending or recurring update; apply specific authorization and current operator rules.

## Sequence and release record

Basic flow: project record and metadata → mastering → private SoundCloud promo, promo-email draft and Proton preparation → final title and authorized contracts → completed assets, approved contracts and Proton scheduling → distribution and sales launch → monitoring → Bandcamp later → sales and finances. Artwork can be prepared in parallel. Private promotion and public announcements may precede sales when materials are ready and dates confirmed; this map does not impose nonexistent deadlines.

For each release, connect catalog number, artist, exact title, tracklist with order/versions/guests/remixers, confirmed dates, Drive folder, verified bio and official profiles. Track actual status, source/evidence, gaps and next step per phase. Planned, prepared, approved, sent and publicly available are distinct.

Preserve the existing Audio/Graphics/Reels folder organization. Put our content, versions and exports in a dedicated Promo Content subfolder under the [Drive rule](working-formats.md#google-drive-delivery). Do not impose a new tracking system or duplicate spreadsheet without a task-specific need.

## 1. Audio and mastering

Collect agreed versions and match names to the tracklist. For Henri Hurtig / Cid Inc mastering, follow the [saved correspondence approach](suza-records.md): catalog number, private SoundCloud link, Luka signature and actual deadline; if none is given, ask when he can fit it in. Preparing an email does not prove sending.

When final masters arrive:

1. Locate the delivery message, invoice and actual files, including Downloads when the user identifies that location. Match the catalog, artist and every delivered version; record transfer expiry if relevant.
2. Extract into a release-specific master folder. Check archive integrity and that every audio data block is readable. Record filename, format, channels, sample rate, bit depth, duration, size and checksum; retain technical-check results with the project record. If checking sample peaks, distinguish them from true peak and listening approval. The SUZA040 files' 44.1 kHz / 16-bit format is observed evidence, not a universal mastering specification.
3. Keep final masters on Drive under Audio/Masters, separate from premasters and previews. Inspect existing files before uploading, verify each upload and report an incomplete archive precisely. A created folder does not prove all masters were archived.
4. Record invoice number, date, original amount/currency and due date. Keep payment status separate from the delivered audio and from the Proton expense amount.
5. Prepare the private SoundCloud promo, Proton entry and promo-email draft as authorized. Do not wait for artwork to begin independent preparation.

### Drive audio filenames and MP3 versions

Direct user instructions, December 2, 2026: remove **MASTERED** from delivered master filenames and append **[Suza Records]** before the extension. Use **Artist - Track Title (Mix Version) [Suza Records].wav** and the same base name for `.mp3`. Preserve the exact artist/title/version spelling and original WAV audio bytes. Rename an existing Drive file in place to retain its ID and link; upload missing tracks without duplicating those already present.

Keep original lossless masters in **Audio/Masters** (or the release’s existing WAV folder), and MP3 listening copies in **Audio/MP3**. Keep premasters and previews separate. Reuse existing release folders; do not reorganize historical releases during a current-release upload. On December 2 the user explicitly postponed the older-release archive work.

Use **Audacity** for the requested maximum-quality MP3 conversion. Verified in Audacity 4.0: import the final WAVs, then File → Export audio → **Tracks as separate audio files**, Format **MP3 Files**, Bit Rate Mode **Preset**, Quality **Excessive, 320 kbps**, Channels **Stereo**, Sample rate **44100 Hz** for 44.1 kHz masters. Leave filename numbering/prefix off unless requested. Export each track separately rather than mixing the release together. Verify actual exported bitrate, channels, sample rate and duration; encoder padding can slightly change the container duration. Preserve the source sample rate when it differs instead of assuming every master is 44.1 kHz.

After upload, verify that every expected track has both WAV and MP3, correct names and destination folders, matching byte sizes and matching MD5 checksums from local files and Drive metadata. Record actual IDs and verification results in the release record. A folder listing can lag behind known files: verify a previously recorded file ID through metadata before creating another copy. The Drive connector’s observed single-file limit was **100 MiB**; for larger originals use an authorized supported upload route, not a lossy substitute for the lossless master.

A sent mastering request does not establish delivered or approved mastering. **OPEN:** agreed delivery specifications, listening approval procedure and final sound approver.

## 2. Metadata and artwork

Start from the existing canonical Google Sheets release table. Reconcile artist names, title, catalog number, track names/versions/order, guests, writers, remixers and confirmed credits. Record confirmed dates, preorder and any exclusivity.

### UPC/EAN and ISRC: Proton to Google Sheets

Direct user instructions, December 2 and December 14, 2026: the existing canonical Google Sheets Records table is the reusable metadata database. Once Proton assigns the codes, recording them in that table is part of completing the release metadata, not an optional parallel catalog.

1. Open the existing Proton release and match catalogue, artist, release title and exact track versions/order. The release details show **UPC Code**; the tracklist's **Expand Settings** reveals each track's **ISRC**. Verify every code independently, including consecutive-looking ISRCs.
2. Read the current spreadsheet headers, release/track rows and target cells. Use its existing **UPC/EAN** and **ISRC** columns. Store the release UPC/EAN in the release-level cell according to the table's existing grouping, and each ISRC beside its corresponding track/version. Do not duplicate the release UPC across rows unless that is the table's established structure.
3. Write identifiers as plain text, preserving exact digits, leading zeros and the table's ISRC display convention. A UPC is not a track code. Do not generate a second EAN, pad a UPC, invent missing codes or infer one track's ISRC from another. Preserve unrelated cells, formulas, validation, formatting and permissions; flag conflicting pre-existing codes before replacing them.
4. Record the Proton source, verification date and exact track mapping in cell notes or the existing private release record. Download a metadata/code export if the current UI offers one. Do not treat **Download Release** audio downloads as a code export; if no dedicated export is exposed, verified on-screen identifiers and a saved source record support the entry. Never claim an export was downloaded without evidence.
5. Re-read the saved cells, including their text values and formats, and confirm all expected tracks are mapped once. Reconcile name/version differences before mapping; flag spelling/date/status discrepancies outside the requested edit scope rather than silently rewriting them. Use these verified table values for later WordPress/platform metadata, promotion and reporting.

Missing or not-yet-assigned codes remain explicitly unresolved in the release record. A prepared release or a reusable procedure does not establish that its identifiers have been assigned, downloaded or entered.

Check original artwork contents and actual dimensions and requested adaptations. Resolve discrepancies between spreadsheet, artwork and Proton using confirmed sources and keep a note; do not propagate them unnoticed or independently rewrite every source. Known examples/exceptions are in the [Bandcamp reference](records-bandcamp.md).

**OPEN:** how rights approvals, author/remix agreements and shares are documented, responsible people and location of confirmed documentation. Do not invent rights, percentages or contract terms.

## 3. Proton distribution and sales launch

**Sales go through Proton distribution first; Bandcamp is added later.** Proton does not replace a store's direct sales link.

### Prepare and verify the Proton release

1. Open Suza Records in SoundSystem and check the catalog for an existing release before creating one. Save the actual release URL/ID in its project record so later work resumes that release.
2. Fill catalog number, confirmed release title and type, artist and exact track names, versions and order. A catalog-based working title may identify an unfinished draft; mark it temporary and replace it with the final title before sending contracts. Do not invent an EP title.
3. Upload the final WAV for each track. Wait for processing and verify each track's audio/duration, not merely the file-chooser or upload action. Rounded display durations can differ from the precise file measurements. Resume incomplete uploads without duplicating tracks.
4. Set **Progressive House** on each track for the progressive-house release. SoundCloud's Custom genre setting is separate and does not set Proton's genre. Verify each saved track setting.
5. Select the correct existing artist profile. Verify store-profile matches against reliable artist evidence; a suggested name match alone does not establish identity. Leave an uncertain mapping unresolved and record it instead of confirming the wrong profile or creating an unnecessary duplicate artist.
6. Enter only confirmed royalty shares per track and verify the saved total is 100%. Do not reuse another release's split. Inspect existing writer/producer credits and preserve their source; do not invent legal names, rights ownership or contact details. Proton may hide an existing artist's email until signing; that is not a request to overwrite it.
7. Add sourced liner notes: short artist introduction, exact tracklist where appropriate and confirmed mastering credit. Do not infer musical characteristics from titles. Set the release type correctly and inspect other settings without treating defaults as agreed terms.
8. Add mastering expenses **before sending contracts**, following [Proton mastering expenses](records-sales-and-finances.md#proton-mastering-expenses). In Advances & Expenses, check for existing entries, choose Create → Mastering, select Pay Back To, the specific track, engineer and confirmed USD amount. Continue to the deductions preview, inspect the affected track and artist deduction, complete the authorized confirmations, then save. Repeat for the other tracks and verify the saved expense count, overall expenses and overall deductions. Do not convert an EUR invoice by simply relabeling its amount USD. The saved invoice and the agreed Proton recoupment amount remain separate records.

### Contracts, assets and scheduling

**The final release title is required before sending Proton contracts. Artwork is not required for sending contracts and may follow later.** Direct user clarification, December 2, 2026. Missing artwork must not be presented as a contract-sending blocker.

Prepare all available fields, royalties and expenses first. Review the contract participants and actual status. Sending contracts, signing them and distributing the release are separate actions; a request to fill everything but not send means leave SEND CONTRACT untouched. Do not sign on the artist's behalf. When sending is authorized, use the final title and correct participants, and report actual sent/signature statuses.

For completing distribution, supply the original artwork and verify the upload requirements shown by Proton (SUZA040's UI requested 3000 × 3000 px), confirmed metadata and processed WAVs. Update Status can reveal remaining requirements; a percentage or Not Ready state is diagnostic, not proof of delivery. Record the actual blockers separately: final title, artwork, profile mapping, contracts or scheduling.

In the December 2 session, Proton's No Release Date control stated that dates are set at the end of development once contracts are approved, WAVs uploaded and other requirements complete. Record spreadsheet dates as **planned** until SoundSystem accepts them. Studio's 14-day preorder default aids preparation; actual SoundSystem/Beatport dates and availability take precedence. Do not treat a default exclusivity period as a confirmed agreement.

After authorized scheduling/submission, verify acceptance, actual dates, assigned codes and store links. Distinguish announced preorder, active preorder and available purchase in public copy. Follow [Records rules](suza-records.md#release-announcements) for Beatport CTA and channel format. A Proton release link is not itself a working Beatport purchase link.

**OPEN:** delivery deadlines, store-selection policy, exclusivity terms/duration and the remaining final scheduling/submission workflow. These were not established by preparing SUZA040; recheck current UI requirements when that phase is authorized.

## 4. Private promotion

As soon as final masters arrive, prepare a new private final-master SoundCloud EP/playlist, separate from the mastering-request premasters. Upload every final WAV, set exact metadata and track order, keep the EP and each track private, and obtain the actual Share secret link. Follow the [private SoundCloud procedure](suza-records.md#private-soundcloud-promo) for **Custom → Progressive House** on the EP and every track, plus **Enable direct downloads** on every track. Reopen saved editors to verify persisted genre/download values; successful input or save clicks alone are insufficient.

Prepare the promo email using the [approved HTML template](records-promo-email-template.md), preserving the original Records logo, layout, dark colors, red CTA and readable mobile styling. Replace release data, private URL, tracklist, sourced artist bio and eventual original artwork. Include the existing Proton invitation; it does not itself enroll recipients.

A missing final title or artwork does not block an **unsent working draft**. Identify it by artist/catalog without inventing the final title, mark missing assets in working notes and retain an unsent Gmail draft with no campaign recipients until ready. Save its draft ID and deliverables in Promo Content; a local HTML/EML/ZIP package is supporting material, not evidence of sending. Replace placeholders and confirm all release data before the final campaign review. Verify actual Gmail rendering where available and distinguish desktop review from mobile/inbox testing.

Use the current Promo List, verified personalization and deduplicated addresses. Sender, tests, individual emails, campaign approval, Sent checks and logging follow the [promo email rules](suza-records.md#promo-email). Keep private links/tokens out of public content.

**OPEN:** possible follow-up and the operational process for adding interested contacts to Proton's promo list. An email invitation does not itself add a contact.

Public audio previews are a separate step from private full-master promotion. When requested, follow [public SoundCloud previews](suza-records.md#public-soundcloud-previews) for cutting, metadata, upload and verification.

## 5. Public promotion

Prepare the main announcement with a short verified artist introduction, a separate Reel caption per track and requested platform descriptions/visuals. Match the Beatport CTA to actual status and purchase route. Follow [Records content and voice](suza-records.md).

A Canva carousel, website article and feedback graphics are not automatic parts of every Records package. Add them when requested; an explicit “complete the content” invokes the main skill's separately defined scope.

**OPEN:** minimum required package, publication schedule and team responsibilities per release. Do not derive a fixed calendar from an earlier example.

## 6. Feedback and release verification

Collect full email replies and the specific Proton release's Feedback under the [feedback procedure](records-promo-feedback.md). Keep quote, rating, artist, track and source. Distinguish support, ratings, thanks and promises to listen; deduplicate people across sources. Graphics are a separate requested format.

On release day, check the public store page, title, artwork, tracklist and purchasing before confirmed “out now” copy.

**OPEN:** feedback refresh times and criteria for an additional promotional post.

## 7. Bandcamp later

This phase follows the Proton sales launch. Verify any Beatport exclusivity expiry before posting; do not assume duration. Preserve release-specific exceptions in the [Bandcamp reference](records-bandcamp.md), including no SUZA039 draft without a new appropriate instruction and verification.

Use Drive lossless masters and original artwork. Complete release and track info, About, credits, tags, catalog number, UPC/ISRC, original release date and agreed prices. After authorized publication, verify public URL, title, tracklist, date, prices and catalog visibility. Detailed workflow and current prices remain in the Bandcamp reference.

**OPEN:** exact delay before Bandcamp without exclusivity, and whether later Bandcamp publication gets separate promotion. Do not schedule it yourself.

## 8. Sales and finances

Use the existing canonical spreadsheet and [sales/finance procedure](records-sales-and-finances.md). Sales tracks Proton sales/streams, Bandcamp sales converted to tracks and frozen Label Engine history. Finances tracks royalties, paid/unpaid amounts, Bandcamp revenue/fees and recorded costs.

Do not add currencies together, duplicate old and new all-time totals, or equate accrued revenue with money received. Do not routinely recheck Label Engine.

Follow the confirmed [quarterly accounting cadence](records-sales-and-finances.md#quarterly-accounting-cadence), aligned with Proton statements.

**OPEN:** artist payment/accounting calculations, cost allocation beyond explicitly confirmed Proton expenses and scope of individual release results. Do not calculate profit or liabilities from unknown agreements.

## Priorities for completing the procedure

Next document final Proton scheduling/submission and delivery deadlines, listening approval, rights documentation, promotion schedule/responsibilities, later Bandcamp timing and artist accounting/payments. These are open learning tasks, not instructions to execute or define them now. When the user confirms a decision, replace the corresponding open item with date/source and link the detailed procedure without duplicating rules.

## Handoff and completion record

Before ending a release task, record the actual completed work and links/IDs, remaining items and the next authorized step in its existing project record. Check each deliverable separately: Drive archive, private SoundCloud with original downloads, Proton audio/metadata/shares/expenses, contract status, final title, artwork, scheduling and unsent/sent email. Preserve source discrepancies until an authorized correction is made. Do not call the release distributed because uploads are complete, or call a campaign sent because a draft exists.
