# Suza Website 3.0: redesign, prototype and promotion

For newer confirmed archive recovery, EN/ES, disabled Serbian and removed ID Finder status, read [Archive, languages and separate ID Finder, November 27, 2026](arhiva-jezici-i-id-finder.md). Earlier prototype/open-decision descriptions below remain dated history, not current production status.

Saved November 13, 2026 at the user's explicit request to update skills with recent work. Sources: this redesign conversation, confirmed corrections, local code and checks of the hosted internal prototype. This is personal Suza work, separate from Studio and Ecom Wizards.

## Where to continue

- Project: `{SUZA_PROJECT_ROOT}/website-redesign-2026/`.
- Published source: `dist/`, nine HTML pages and shared CSS/JS/assets. Session preview was `http://127.0.0.1:4326/`; check whether it still runs.
- Portable homepage: `Suza-2026.html`, embedded resources and links to `dist/`. Keep it aligned with shared header/style/script changes.
- Internal hosting: https://www.progresivnasuza.com/AI-Suza/ . Password-protected, not the new main site's public launch.
- Promo-carousel record: `{SUZA_PROJECT_ROOT}/output/suza-website-3-0-social-2026-11-13/`.

Read actual code and dated sources before work. Figures below describe a prototype snapshot, not the complete live WP archive or promised final scope.

## Confirmed design and navigation

User direction: “Editorial club”, dark base, large typography, red accents, authentic photos. More modern/fluid site with transitions and a subtle Apple-like liquid-glass refresh. Coverflow accepted for music tracks and top of Listen/Watch archives. Elegant waveform and visually strong main artwork.

Current header:

- Left: original Suza symbol only, no “Progresivna Suza” text.
- Main items centered against the full header: **Read, Listen, Watch, Records, Shop, About Us**. Exact **About Us** capitalization. Read replaced Editorial.
- Right: search, small Settings gear, **Contact beside Social**, mobile menu when needed. Settings combines accent changes and Motion on/off; no separate Color/Motion header items.
- Accent colors: red, blue, yellow; browser-persisted choice. Support animation pause/reduced-motion preferences.
- Community is not main navigation. Facebook Community remains in Social with Instagram, Facebook, SoundCloud, YouTube, Apple Podcasts, Bandcamp, Beatport and all-channels link. Use platform icons.
- Small simple chevrons replaced long diagonal arrows. Use original platform icons on platform links. Paging/scroll arrows serve a different function from rejected outgoing symbols.
- SoundCloud/Beatport and similar fields get subtle platform-color glow on hover/focus.
- Moving topic strip uses dots between topics, no stars/# decoration. Topics may link to relevant content/tags.

Main layout: `liquid-glass.css`; Settings: `theme.js/css`. This prototype switches desktop navigation to compact below 1000px to avoid right-control overlap; not a permanent breakpoint rule for other projects.

## Read, original Features and single post

- Separate `read.html` archive with categories/search/load more. Snapshot: **131 public articles**, not all WP posts.
- Original **Features** matter especially to the user. Large section near Read's top before other current stories; snapshot has 14 Features with overlapping categories.
- Examples: My Progressive Story: Sasha, John Digweed, Hernán Cattáneo, Nick Warren; Guy J All Night Long at Barutana; Gizmo's Cultural time machine. Four My Progressive Story articles by **Džemil Huseinović**, confirmed from bodies, not WP uploader accounts. Sources: `read-sources.json`.
- Long titles, especially Deep Dish and Jamie Stevens & Danny Bonnici, must not displace photos/break grid alignment. User requested reducing titles where needed.
- `post.html` single-post example includes social sharing and corrected text width/position; not evidence the entire archive migrated.

## Listen, Watch, seasons and platform links

Snapshot `archive-data.json/js`: 509 records, **500 audio episodes and 9 Diary videos**. Archives have top coverflow/listing below. Preserve series and guest/host distinctions.

Confirmed boundaries:

| Series | Rule |
| --- | --- |
| Progressive Tales | By season; latest snapshot season 09. |
| Elevation Series | Episodes 01–40 belong to Season 01. |
| Rove | 00–07 Season 01; 08–15 Season 02, explicitly user-confirmed. Current RSS import has 09–15; do not invent missing recordings. |
| Progressive Diary | **No seasons.** |

User-supplied catalog: https://docs.google.com/spreadsheets/d/1CocQRSTSgUJ6yVPDlsReWeg3fAkXMYjqdj9Z_XH-9V8/edit . Do not ask Rove boundaries again unless scope changes.

- Direct SoundCloud/Apple links with platform icons in audio cards and relevant details/players/profiles.
- **499 of 500** audio episodes have confirmed direct Apple episode links. Missing: `sc-1370143768`, “129 Host Mix I Progressive Tales with Igor D.” Do not invent IDs or present a show link as a direct episode.
- Match by original SoundCloud URL/ID. Rules/evidence: `episode-platforms.js/css`, `apple-episode-sources.json`.
- Earlier Beatport tracklist plan was replaced by November 20–21 implementation; see [tracklists and artworks](#tracklists-artwork-and-episode-dialog-november-2021-2026).

## Artists and atlas

- User wants artist-name clicks where appropriate to open profiles containing their Suza mixes, articles, interviews, videos, releases/events.
- Snapshot: **545 profiles**, large searchable/filterable grid and map. Bios, locations/socials incomplete; do not guess.
- Link Instagram, Beatport, SoundCloud/Facebook only with verified identity. Use confirmed locations, no invented coordinates.
- Shared profiles: `artist-profiles.js/css`; data: `artist-atlas-data.js`, `artist-locations.js`, `artist-socials.js`. Preserve historical imports/canonical IDs.
- Artist names inside cards must not create nested links/buttons or lose original card action. Team first names are not automatic artist identities. Team marked `data-no-artist-links`.

## About Us and team

Section/sticky-navigation order: **Our story, Timeline, Events, Team, Press kit**. Mobile compact dropdown shows active section; old four-large-arrow-link row removed.

- **Team follows Events**, explicitly chosen. **Suza world removed** from content/navigation.
- Reveal story on scroll with years, timeline, transitions/event archive. Snapshot: 54 events. User event archive: https://docs.google.com/spreadsheets/d/1-1IsNgzKAq6l8lXFuAVUsftcpzN5vObHJTbkk7Y4-6M/edit?gid=976300515#gid=976300515 .
- Seven confirmed members/latest roles in [context](kontekst.md#team-confirmed-november-13-2026), alphabetical. Igor/Ognjen: **Podcast Manager & Host**.
- Team photos/surnames/additional bios absent; do not invent. Initials are legitimate placeholders.
- About Us retains press kit/branding: **Suza, Progressive Tales, Progressive Diary, Suza Records**. Use originals, not generated logo replacements.

Files: `about.html`, `about.js`, `about-section-nav.js/css`, `about-team.js/css`, `team-data.js`, `events-history.js/css`, `about-brand.css`.

## Contact

- Separate general/demo contacts, form and socials exist.
- **Press kit**, **Use the demo form**, **Find us on your platform** shortcuts removed, not the form/channels or About Us press kit.
- Prototype form prepares a message and opens the user's email app. Server sending/SMTP/delivery unimplemented.

## Records, Shop, book and ads

- Per-release Beatport, SoundCloud, Spotify/Apple Music links with icons requested. **One example** completed: Carlos Bacchüs / Vhagar EP (`release.html`, `release-links.js`), not all releases.
- Shop is required main navigation. **Hernán's book is a sales priority**, with a large dedicated section/page and small 3D page-turn sample.
- Original book: `/Volumes/Suza/0. Progresivna Suza/Hernan Knjiga`. Authorized/used sample: front/back covers and spreads **8–9, 238–239**. User explicitly wants very few pages for copyright. Do not expand to the whole book or redesign its cover.
- Three “More from the Suza shop” cards use code-native fluid-glass graphics: fabric ribbon for Brendly, bubbles for Redbubble, glass vinyl for Records. `shop-glass.css`, `shop-refresh.js`; respect accent and Pause motion.
- Purchasing links to existing sellers/platforms. No own checkout, orders, payment/delivery implementation.
- Banner positions are prototypes, not Google Ads/AdSense activation or proof of an ad account.

## Last confirmed upload, November 13, 2026

User explicitly requested reuploading the latest version as before. cPanel `https://host134.dwhost.net:2083/`, File Manager `public_html/AI-Suza`. Full package uploaded/extracted there; old archive ZIP retained. Main WordPress was not replaced.

- Hosted package: `website-redesign-2026/suza-internal-prototype-2026-11-13-v2.zip`, then 766 files, 59,279,438 bytes. `suza-internal-prototype-2026-11-13.zip` is full local working package; partial `suza-read-apple-artists-update-2026-11-13.zip`.
- ZIP contains `dist/` contents directly at root, **no `.htaccess`/auth files**. Existing protection retained. Do not extract into main WP `public_html` or overwrite its `.htaccess`.
- Native File Manager uses home-relative `public_html/AI-Suza`. A full `/home/progresi/...` return parameter displayed home contents here; verify visible location/folder before mutations.
- Hosted checks: new homepage/header, Read/Features, About Us order/roles, removed Contact shortcuts. Anonymous GET `/AI-Suza/` and `read.html`: **401, Basic realm Suza internal prototype**. Initial HEAD/default Python agent got 403, not evidence of site failure. Anonymous checks need no credentials.
- No final post-upload screenshot: Computer Use stopped when Chrome reached a forbidden automation address. Earlier confirmed upload/pages remain valid; do not bypass restrictions.
- This upload approval covered that session. For future hosting writes, follow current instructions/AGENTS. Do not request repeated approval for an already explicitly instructed deployment.

## WordPress and future CMS: decision open

User asked how to make a WP theme, then whether WP is needed. **No final architecture choice or migration instruction.** Do not migrate databases/change the main site from that advice conversation.

Assistant proposed a custom WP theme plus separate Suza Core plugin for episodes/artists/releases, retaining interactions. Separate frontend with WP CMS and another CMS were considered. Modern design/motion alone does not require CMS replacement; decide by editorial workflow, archive/maintenance. Shop needs a separate external-sales/own-checkout decision.

Indicative estimate, **not a deadline or accepted offer**: first functioning WP area 3–5 working days; full scope 3–5 focused weeks depending on audit, languages, migration/sales. Proposed start: audit/protected development copy, then Read/single article. Not yet done.

## Website 3.0 promo carousel

User requested a small social presentation. Prepared local **six-slide static draft, 1080 × 1350**, English: Website 3.0 cover, Listen/Watch, Read/Features, artist atlas, Shop, final audience question.

- `output/suza-website-3-0-social-2026-11-13/overview.jpg`: contact sheet.
- `slides/01.png`–`06.png`: individual images, dimensions checked.
- `suza-website-3-0-carousel.zip`: six PNGs and `caption.txt`.
- `carousel.html`: standalone embedded-font/image source with live HTML text; `build.py` builds this layout. `assets/` retains actual 1600 × 1100 site captures/brand originals.
- Draft styling: dark base, red archive slide, light Shop slide, Telegraf/Monument Extended, original logo, small hashtag and existing SWIPE SVG. Black SWIPE on light background for contrast. Not a new mandatory template/slide count.
- **First look / In the making is the assistant's draft choice**, absent confirmed public launch. User has not approved final copy/design. No internal prototype URL or invented launch date in public copy.
- Canva HTML import was automatically rejected before execution: internal prototype screenshots/branding require explicit user approval for this payload/destination. Approval requested for six slides/screenshots/logos to the user's Canva. **Still not granted; updating the skill is not that approval.**
- No Canva design, ID, native export or Instagram publication. Do not present local browser renders as native Canva PNGs or call the draft an approved library example.

Next actions depend on actual instruction: carousel revision, explicitly approved Canva import or prototype work. These are November 13 open tasks; newer tracklist/launch status follows below. CMS migration/all Records links remain uncompleted without evidence.

## Weekend website announcement agreement, November 20, 2026

User explicitly requested remembering this conversation for November 21–22 announcement preparation. Continuation brief only, no scheduled post/reminder or final approved copy/design.

- Cover new website/changes: Listen archives/seasons/filters; Watch/Diary; Read/original writing; Calendar/Party Guide with map/tickets where available; Suza Recommends; Records/Cover Flow; restored gallery; Shop/Hernán's book; mobile/settings. Proposed actual-feature screenshot carousel/English caption, count/layout not final.
- Proposed main message: years of music, stories, conversations, events/photos are easier to find/explore. Calendar, archives/photos give concrete reasons to visit.
- **Include Spanish in the announcement.** User said Spanish would be added. Present EN/ES when Spanish is available; this confirms a plan, not completed implementation. Verify before final copy.
- **Tease several new apps coming within the site.** Do not invent names/features/dates. Draft English ending: “And there’s more on the way: new apps within the Suza website, coming soon.” Not approved final text; clearly future additions.
- Earlier no-launch note describes November 13. Newer local `website-redesign-2026/SPISAK-IZMENA.md`, updated November 20, records launch/verified changes. Use it plus live checks for current features. It marks About Us Coming soon and Instagram feed deferred; do not announce them as completed.

Source: direct November 20 agreement ending “Remember all this for the weekend announcement, Spanish and the new-app teaser too.”

## Tracklists, artwork and episode dialog, November 20–21, 2026

Sources: direct corrections in this chat and verified publications in `website-redesign-2026/tracklist-capitalization-2026/`, `tracklist-artworks-round2-2026/`, `tracklist-labels-2026/`.

- Show available archive-wide tracklists in structured rows: number, artist, title, mix, label, artwork, Beatport action. Full description/tracklist belong in the existing episode dialog, not another page. Remove duplicate raw RSS tracklist and platform promo footer from short descriptions when structured content already exists; preserve actual editorial introduction/useful artist links.
- Confirmed direct Beatport links take priority. For identified tracks without confirmed release links, user chose **Search Beatport** with exact artist/title/version. IDs, demos/unreleased tracks have no purchase link. Link labels only to verified Beatport pages; do not guess IDs from similar names.
- Actively find exact release/version artwork, checking artist/remix credits. A second Beatport, label/Bandcamp and Deezer pass found more covers; one failed search does not prove absence. Preserve image provenance, but **do not link covers to unknown external sources**. This prohibits cover click-through, not verified images as visuals.
- Without suitable/loadable artwork, show a **gray square with faint Suza logo**, not empty space/invented artwork.
- Display title/mix words capitalized: **Kalua Islands**, **Paronator Remix**, **Original Mix**. This changes display across tracklists, not artist names, credits or sources. Preserve acronyms/stylized names. PHP renderer uses `suza_tl_display_case`; raw data, artwork keys/sales queries remain stable.
- Post-publication snapshot: 504 tracklists, 7,158 rows; 3,863 track occurrences with verified artwork. Dated result, not every-track coverage. Renderer `website-redesign-2026/wordpress/tracklists/suza-tracklists.php`; read current code, do not restore an old ZIP.
- Check article-specific social/OG thumbnails. User rejects generic Suza images when an article has its own. Homepage-card checks do not verify share previews.

## Hosting installation ZIPs, November 21, 2026

cPanel ZIPs are delivery packages; extracted PHP/JS/CSS/images run the site. After confirmed extraction/public checks, applied ZIPs are not runtime dependencies. Before cleanup proposals, separate installers from backups (e.g. `before-`), verify local copies, and save sole backups off hosting first. Do not delete extracted plugins/assets.

User explicitly requested unnecessary ZIP removal with local backups November 21. All 25 packages downloaded from `/home/progresi`, including both `before-` copies; ZIP CRC/SHA-256 identity checked. `website-redesign-2026/backups/cpanel-zips-2026-11-21/` contains archives, `manifest.json`, `cpanel-after-cleanup.jpg`. Packages moved to cPanel Trash, not permanently deleted; zero remained in source folder. Extracted site unchanged. Completed dated work, not permanent future-deletion authority.
