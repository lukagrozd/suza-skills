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

Desktop direction: Monument Extended heading and Telegraf body. Retain Arial/Helvetica fallbacks in sent HTML; Gmail may not display custom fonts. Do not promise mockup-identical typography. Critical backgrounds/colors must be inline, with template `bgcolor` and solid `linear-gradient`; preserve `light only` metadata intended to retain authored colors. This mitigates automatic recoloring, not a guarantee for every app.

On mobile up to 620 px: main text 17 px; tracklist/Proton text 16 px; supporting text, remix labels and footer 14 px; CTA 15 px; title 28 px. Do not restore tiny 10–12 px mobile values. Preserve template leading and enlarged tracklist spacing. Introduction, bio and tracklist stay left-aligned; a centered CTA does not mean centering the whole email.

Proton block: **Prefer Proton promos?** Interested recipients reply with their Proton email to join Suza's promo list. Use saved English template copy and replies to `records@progresivnasuza.com`. The invitation does not automatically add anyone to Proton.

## Filling and sending

Fill `{{CATALOG}}`, `{{CATALOG_NUMBER}}`, `{{ARTIST}}`, `{{ARTIST_UPPER}}`, `{{RELEASE_TITLE_HTML}}`, `{{RELEASE_DATE}}`, `{{RELEASE_SUBTITLE}}`, `{{PREHEADER}}`, `{{ARTWORK_ALT}}`, `{{GREETING}}`, `{{INTRO_HTML}}`, `{{ARTIST_BIO_HTML}}`, `{{TRACKLIST_ROWS_HTML}}` and `{{PRIVATE_PROMO_URL}}`. HTML-escape plain text and attribute URLs. `_HTML` fields contain only controlled HTML: title breaks, paragraphs/emphasis and tracklist rows preserving existing styling. Check for unfilled fields. Without a remix, adapt/remove the subtitle row without inventing information.

Verify new release dates, title, upcoming/out-now status, tracklist order and bio. Never automatically carry over Audiologs, SUZA039, November 27 or the previous private link. Personalize with “Hey Name,” or, without a reliable name, “Hey,”.

Send real HTML with embedded images, not a full-email image or HTML attachment. MIME root `multipart/related`: UTF-8 `text/html`, then inline Records PNG with Content-ID `suza-records-logo` and artwork with Content-ID `release-artwork`. HTML references: `cid:suza-records-logo` and `cid:release-artwork`. Optimize artwork for email without visible quality loss; avoid multi-megabyte originals. Sender/Reply-To are Records under the [sending rule](suza-records.md#promo-email).

Before a campaign, send tests only to explicitly approved addresses. After design changes, check actual desktop/mobile rendering; a local mockup is not an inbox test. If a tool blocks an additional test for missing approval, request that specific approval; do not change channels to bypass it. Each recipient gets a separate email; tests do not authorize the entire promo list.

## Acceptance evidence

TEST v2 sent November 24, 2026, From `Suza Records <records@progresivnasuza.com>`, with verified SENT status:

- Luka, `macak89@gmail.com`: Gmail message ID `1a20f595d9c77413`. Original Records logo, mobile fonts and dark-display protection. The user then said “Excellent, send it to Aleksandar too.”
- Aleksandar, `amarkovicaca86@gmail.com`: Gmail message ID `1a20f5a2668beddd`, same design with his greeting. After sending, the user explicitly requested saving the template.

Local record/log: `output/records-email-preview/suza-brand/`, including `test-sends-2026-11-24.json`. This does not confirm Aleksandar read it or guarantee universal dark rendering.
