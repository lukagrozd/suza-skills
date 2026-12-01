# Archive, languages and separate ID Finder

Confirmed November 27, 2026 in this chat. The user requested restored interviews, galleries and old news/events, Spanish versions, removal of Serbian, then “Remove those 86 ID Finder posts entirely from Suza's website and save them separately for another project”, followed by an explicit skill update. Counts are dated results; check live status for new work.

## Continuation rules

- ID Finder belongs to another project. Do not restore its posts to Suza during future archive recovery or include them in Suza EN/ES coverage. This reference defines Suza's boundary, not the other project's editorial workflow.
- Distinguish deleted posts, existing uncategorized posts, unlinked translations and stale cache. Much “missing” content existed in WordPress but was absent from public sections. Check ID, URL, status, categories and WPML links before creating duplicates.
- Matching card counts do not prove translations. Spanish Read previously included English fallback content. Check linked published ES posts, actual title/body and public URL. Compare source-ID/canonical-URL sets with explicit exclusions for the other project.
- All WP posts are not Read article counts. Galleries/Diary have separate views; a post may belong to Read and gallery. Do not sum overlapping sections or promise all-content-type parity from article checks.
- Preserve original dates, authors, EN addresses, interviewee answers, tracklists, photographs and credits. Do not invent missing photos. After category/language changes, clear relevant cache and check ordinary anonymous public URLs, not only signed-in or query-parameter views.
- Serbian is disabled as an active language, not necessarily deleted from the database. Before deleting media, check shared files and EN/ES references; a language label does not prove a photograph is unused.

## Confirmed status after separation

| Scope | EN | ES |
|---|---:|---:|
| Published Suza posts | 178 | 178 |
| Public Read catalog articles | 141 | 141 |
| Photo albums | 29 | 29 |

- All 56 listed interviews exist and are translated. First 16 restored and editorially/SEO revised; another nine restored through correct categories. Do not claim the second operation rewrote complete texts.
- Added 38 real ES translations: one Burning Man stream, nine Progressive Diary pages, 28 albums. The previously translated 29th album also received linked Galería category. No published ES post remained uncategorized or in Sin categorizar.
- Gallery displays 1,247 photographs. Two Buba & Hobin Rude images, media IDs 14104/14102, were already missing in the old archive; do not call them restored.
- Active WPML languages: English/Spanish. “Srpski prevod na latinici” (Serbian Latin translation) plugin deactivated. Public `/sr/` returns 404. Historical SR records retained: 3,209 of 3,288 media records share files with EN/ES media. No bulk permanent SR deletion occurred.

### Meaning of “everything from the HTML”

Saved `website-redesign-2026/dist/read-data.js` contains 133 articles. All 133 source IDs exist in current EN/ES Read. Broader old `audit-2026-11-20/seo-restructure/live-posts-before.json` export has 262 records but 260 distinct public addresses; two duplicates share active interview URLs:

- Miloš Miladinović: old duplicate 5331, active EN 5329, ES 22188.
- Navar: old duplicate 8714, active EN 8668, ES 22150.

Of 260 old distinct URLs, 174 are Suza content with EN/ES versions. The other 86 are intentionally removed ID Finder posts, not new migration errors. Four Suza posts added after export produce current 178. This is not a separate audit of all products, pages, podcast records or other WP types.

## Display and verification of new translations

- Existing Suza Photo Archive plugin updated to 1.0.4. Source: `website-redesign-2026/wordpress/suza-gallery/`, including `language-repair.php`. Read current code before updating; do not restore an old ZIP.
- Spanish adapter uses `_suza_es_source` and `_suza_es_draft` (`article`, `album`, `video`) with actual WPML links. Language labels alone previously did not enable new layouts/cards. Normal future WPML album/Diary saves now register type; Read uses the earlier adapter in the WordPress reference.
- Old public Spanish `/es/galeria/.../` and `/es/ver/.../` routes remain canonical. Normal WPML links for new album/video translations redirect there. Follow actual redirects/canonical; do not guess Spanish addresses or treat correct redirects as missing translations.
- Diary loads an iframe only after “Ver episodio”. Check `data-video`, original YouTube ID and player opening; no initial iframe does not mean missing video. A page translation does not imply Spanish video subtitles.
- “Suza Translation Repair” was built for the verified batch of 38 translations with private backup and unchanged-EN verification. It is not a general bulk archive republication tool or a required step for every new article.

## ID Finder: separation completed

All 86 posts moved to WordPress Trash; Trash was not emptied. All 86 old public URLs checked: 404/410. Absent from public REST catalog and `post-sitemap.xml`. WP Rocket cache cleared. Before separation: 264 EN / 178 ES because of these 86 EN posts; afterward 178 / 178.

Separate archive contains 86 original posts, 79 original photos, WordPress WXR with posts/attachments, JSON, metadata, tracklists, dates, authors, tags, SHA-256 manifest and local HTML overview. Server photos were not deleted because they may be shared. Video/audio remain original external links; files were not downloaded. No other project was created or received this archive.

## Evidence and continuation

Paths are relative to `{SUZA_PROJECT_ROOT}/`:

- `output/site-archive-restored-2026-11-27/VRACENO.md` and `backup-comparison.json`: category restoration/content and identity preservation.
- `output/spanish-completion-2026-11-27/ZAVRSENO.md`, `FINAL-VERIFICATION.json`, `38-live-pages-verified.json`: Spanish additions/public checks.
- `output/html-completeness-2026-11-27/PROVERA.md` and `COMPARISON.json`: HTML/duplicate/count comparison before ID Finder removal.
- `output/ID-Finder-Archive-86-posts-2026-11-27.zip`: final separate archive, ZIP checked.
- `output/id-finder-separated-2026-11-27/`: extracted archive; `REMOVAL-VERIFIED.json` and `public-86-url-checks.json` confirm removal and supersede earlier audits' status.
