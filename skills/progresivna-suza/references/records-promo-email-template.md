# Approved Records promo email template

Direct user instruction, November 24, 2026: “Save this as a template in Suza's skill so all future Records promo emails are sent this way.” After TEST v2, Luka said “Excellent” and requested the same email to Aleksandar. This preserves the accepted format, not authorization for a new campaign.

## Canonical materials

- [HTML template](../assets/records-promo-email/template.html), without previous-release data or private SoundCloud token.
- [Original horizontal Records email logo](../assets/records-promo-email/suza-records-email.png), white transparent PNG, 600 × 123 px. Header display: 198 px desktop, 156 px mobile.
- [Larger transparent logo](../assets/records-promo-email/suza-records-white.png) and [extracted vector source](../assets/records-promo-email/suza-records-logo-source.pdf). Source: the user's `My Drive/Progresivna Suza/Press Kit/Logo/suza2.0-logo.pdf`. Do not replace it with a generic drop and text in another font.
- [SUZA039 desktop visual reference](../assets/records-promo-email/suza039-approved-desktop-mockup.jpg). This is a design mockup, not a screenshot of actual Gmail rendering; the delivered email uses supported fallback fonts.

## Format and appearance

Order: Records logo and PRIVATE PROMO/catalog number; artist, title, date and remix information; artwork; personalized greeting/introduction; **LISTEN & DOWNLOAD HERE**; centered two-line note; tracklist; short verified artist bio; Proton promo block; signature; contact, Website/Instagram and unsubscribe-by-reply option.

Follow Suza's website: background `#101010`, content `#18191b`, light text `#f0ede6`, red accents. Main button: `#e00000`, bold white text and rounded ends. Center button and both note lines on the same horizontal axis. Align artwork and text margins. Keep artwork authentic, complete and unredrawn.

Desktop direction: Monument Extended heading and Telegraf body. Retain Arial/Helvetica fallbacks in sent HTML; Gmail may not display custom fonts. Do not promise mockup-identical typography. Critical backgrounds/colors must be inline, with template `bgcolor` and solid `linear-gradient`. Preserve the full HTML head and the mobile rules below; follow the always-dark delivery procedure when sending or repairing drafts.

On mobile up to 620 px: main text 17 px; tracklist/Proton text 16 px; supporting text, remix labels and footer 14 px; CTA 15 px; title 28 px. Do not restore tiny 10–12 px mobile values. Preserve template leading and enlarged tracklist spacing. Introduction, bio and tracklist stay left-aligned; a centered CTA does not mean centering the whole email.

Proton block: **Prefer Proton promos?** Interested recipients reply with their Proton email to join Suza's promo list. Use saved English template copy and replies to `records@progresivnasuza.com`. The invitation does not automatically add anyone to Proton.

## Filling and sending

Fill `{{CATALOG}}`, `{{CATALOG_NUMBER}}`, `{{ARTIST}}`, `{{ARTIST_UPPER}}`, `{{RELEASE_TITLE_HTML}}`, `{{RELEASE_DATE}}`, `{{RELEASE_SUBTITLE}}`, `{{PREHEADER}}`, `{{ARTWORK_ALT}}`, `{{GREETING}}`, `{{INTRO_HTML}}`, `{{ARTIST_BIO_HTML}}`, `{{TRACKLIST_ROWS_HTML}}` and `{{PRIVATE_PROMO_URL}}`. HTML-escape plain text and attribute URLs. `_HTML` fields contain only controlled HTML: title breaks, paragraphs/emphasis and tracklist rows preserving existing styling. Check for unfilled fields. Without a remix, adapt/remove the subtitle row without inventing information.

Verify new release dates, title, upcoming/out-now status, tracklist order and bio. Never automatically carry over Audiologs, SUZA039, November 27 or the previous private link. Personalize with “Hey Name,” or, without a reliable name, “Hey,”.

Send real HTML with embedded images, not a full-email image or HTML attachment. MIME root `multipart/related`: UTF-8 `text/html`, then inline Records PNG with Content-ID `suza-records-logo` and artwork with Content-ID `release-artwork`. HTML references: `cid:suza-records-logo` and `cid:release-artwork`. Optimize artwork for email without visible quality loss; avoid multi-megabyte originals. Sender/Reply-To are Records under the [sending rule](suza-records.md#promo-email).

Before a campaign, send tests only to explicitly approved addresses. After design changes, check actual desktop/mobile rendering; a local mockup is not an inbox test. If a tool blocks an additional test for missing approval, request that specific approval; do not change channels to bypass it. Each recipient gets a separate email; tests do not authorize the entire promo list.

## Always-dark Gmail delivery and draft repairs

Direct user instruction and actual iPhone verification, December 4, 2026: keep the authored dark Suza design in both phone appearance modes. Do not make the email switch to a light variant. The user accepted TEST v6 after earlier revisions failed in Gmail iOS dark mode. This is evidence for that tested revision and device, not a guarantee for every email app or version.

Keep both lowercase tags in the actual MIME HTML `<head>`:

```html
<meta name="color-scheme" content="light only">
<meta name="supported-color-schemes" content="light only">
```

Here, `light only` opts out of Gmail's automatic mobile color inversion; it preserves the authored dark design rather than requesting a white email. Google's [Gmail CSS documentation](https://developers.google.com/workspace/gmail/design/css#dark_theme) documents this behavior for Google Accounts. Other account types and clients still require actual testing.

Send the complete HTML document as a MIME `text/html` part through a supported mail connector/API or SMTP, retaining the original inline logo and any supplied artwork. Do not paste a rendered email into Gmail compose or copy HTML back out of a received message as the production source: Gmail compose removes `<head>` and `<style>` blocks, and replies/forwards also strip them from quoted content. Verify that the saved or sent MIME still contains both opt-out tags, mobile CSS, background gradients and correct Content-ID image references. Readback of source is separate from checking actual inbox rendering.

The failed December 4 revisions used incomplete background protection or screen/difference blend wrappers. A later attempt to remove text opacity also failed on the actual phone. The accepted v6 removed the blend/opacity wrappers and retained the full head, both opt-out tags, existing dark colors and mobile rules. Do not revive those failed variants based on a successful Chrome preview. Inspect the body, CTA label, tracklist, Proton block and footer in actual iPhone Gmail light and dark modes; obtain the user's rendering result before propagating a new repair.

For an authorized repair of an existing personalized campaign:

1. List and read the current drafts before editing; a saved local template or stale open composer is not live draft state. Respect explicit exclusions and never recreate deleted draft categories.
2. Save a private backup of draft IDs, headers and MIME trees. Compare every existing message's text with the accepted template, preserving its greeting. Reconcile any additional personalized text instead of replacing it silently.
3. Apply the phone-verified revision to the existing draft IDs. Preserve To, From, Subject, Cc, Bcc, Reply-To, thread identity, personal greeting, release text, private listening link and existing assets. Inspect MIME attachments before replacing the tree; do not discard additional attachments. Patch only the necessary fields.
4. Read back every updated draft. Confirm the expected HTML with that draft's original personalization, unchanged headers and thread IDs, retained inline assets and DRAFT status. Recount the campaign and verify that excluded categories remain absent. Keep backups, recipient lists, message IDs, private URLs and results in the private release record.
5. Report the prepared count and any failures separately. Acceptance of a test's appearance permits the authorized draft repair, not campaign sending. Leave every campaign message unsent until the user explicitly approves sending.

## Acceptance evidence

TEST v2 sent November 24, 2026, From `Suza Records <records@progresivnasuza.com>`, with verified SENT status:

- Luka, `PRIVATE_CONTACT`: Gmail message ID `PRIVATE_MESSAGE_ID`. Original Records logo, mobile fonts and dark-display protection. The user then said “Excellent, send it to Aleksandar too.”
- Aleksandar, `PRIVATE_CONTACT`: Gmail message ID `PRIVATE_MESSAGE_ID`, same design with his greeting. After sending, the user explicitly requested saving the template.

Local record/log: `output/records-email-preview/suza-brand/`, including `test-sends-2026-11-24.json`. This does not confirm Aleksandar read it or guarantee universal dark rendering.

December 4, 2026: the user confirmed TEST v6 with “Sad je ok” after actual iPhone Gmail screenshots exposed failures in v4 and v5. This establishes acceptance of the always-dark rendering procedure above. Release-specific draft counts, exclusions, readback results and private identifiers remain in the private project record.
