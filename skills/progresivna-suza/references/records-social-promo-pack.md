# Release social promo pack

Reusable format saved at Luka's request on December 10, 2026, from the SUZA040 design and delivery corrections. Use this for Suza Records release campaigns through [Social & Design](../../suza-social-design/SKILL.md), with verified release metadata from [Records](../../suza-records/SKILL.md). This is a social pack and asset browser, separate from the private promo email template.

## Start from the current selection

- Find the release record and its dedicated Promo Content folder. Read the actual current files before planning or revising anything. The user's retained selection takes precedence over old exports and local staging folders.
- Verify artist spelling, EP title, catalogue number, ordered tracks, mix versions, master durations, preorder date, release date, platform list and release smartlink. A direct date correction supersedes an older record for the current work; record the correction privately rather than copying dates into this reusable format.
- Measure full-track durations from the actual masters, rounded to the nearest second as MM:SS. Preview duration is a separate field.
- Do not restore files the user deleted or replace a selected version with a different local export without a request. Make targeted revisions to retained assets. When the user has moved them to Drive, continue with those files.
- Keep private Drive IDs, links, actual filenames, accepted version locations and operational status in the release's existing private project record. SUZA040 is an example, not the default artist, track count, dates or smartlink for a future release.

## Package structure and formats

Use these subdivisions inside the release's existing Promo Content folder when the corresponding materials are selected. Do not create empty folders or regenerate discarded formats.

| Folder | Contents |
| --- | --- |
| `00-Graphics` | Original artwork in supplied feed, square, Story and banner formats. Clean artwork is a production source, excluded from the HTML overview. |
| `01-Reels` | One vertical track preview per selected track, normally 120 seconds in the accepted example. |
| `02-Feed-Previews` | One 60-second 4:5 preview per track, static announcement and a 60-second announcement video. |
| `03-Artist-Carousel` | Artist portrait, readable biography and release announcement, with a shared caption. Additional authentic artist photographs only when useful and retained. |
| `04-Release-Day` | A 60-second OUT NOW video matching the announcement, plus selected static variants. |

Feed exports: 1080 × 1350. Vertical exports: 1080 × 1920 unless an existing approved format specifies otherwise. Preserve supplied original artwork in its native dimensions; contain it when adapting, without cropping or reflowing its centered information.

The one-minute feed length is Luka's chosen format, not a claim about Instagram's current technical limit. Do not automatically add 30- or 45-second teasers. Follow later duration corrections.

For the first mixed feed carousel, use original artwork followed by the track previews in release order. A static announcement can be an optional final slide. The standalone announcement video is a separate asset. The artist carousel uses portrait, biography and announcement; all its pages share one caption. Adapt the count to the actual selection.

## Visual composition

- Build from the supplied clean artwork and retain the original artwork with its centered information as a usable campaign asset. Keep the established release fonts and logo.
- Deliver graphics as PNG/JPG and videos as MP4. Do not create or deliver SVG files for this pack, including intermediate SVG layouts. Use raster platform marks or official source assets converted directly to transparent raster files.
- Keep equal outer margins. The approved 1080-wide feed uses 104 px on each side, leaving an 872 px content width. Align the track numbers, divider endpoints and logo row to these bounds; right-align durations at the right bound, rather than placing each duration at a fixed left coordinate.
- Treat artist and EP title as one compact group. Keep the title line spacing tight, including wrapped headings. In the accepted feed layout, the EP title starts about 66 px below the artist heading, rather than the earlier loose 88 px gap.
- On the announcement, put the tracklist below artist/EP information, followed by a lower, compact release-date/preorder block. Keep the date subordinate to the main title; the approved date was reduced from 63 px to about 45 px. Keep preorder close beneath it.
- Each track row carries its number, title, duration and a smaller ORIGINAL MIX subline when that is the verified version. Separate tracks with thin, low-opacity lines. Keep rows compact but allow room for the mix label; about 67 px between title rows worked with 27 px track titles and 13 px mix labels. These are starting values, not permission to clip longer names.
- On OUT NOW, replace the date/preorder block with OUT NOW. Retain the useful tracklist and durations.
- Platform marks are secondary: current, white only, transparent, small and near the bottom, preferably one compact row. No colored app icons, obsolete Apple Music badges, button frames, backing cards or white rectangles. Around 22 px maximum height worked at 1080 px width; balance marks optically and align the whole row with the content above.
- Do not fill space with THREE ORIGINALS, a generic location sentence, a repeated artist/date footer, or prominent mastering/copyright text. Preserve credits baked into the supplied original artwork. Use useful release details to complete an otherwise empty slide.
- Use a simple artist-name heading for the biography, not FROM / LIMASSOL. Keep the heading lower than the logo and the body readable. Use verified artist information and visible photo credits under the shared rules.

For public SoundCloud audio excerpts, use the separate [SoundCloud preview procedure](suza-records.md#public-soundcloud-previews). Its audio-preview duration does not change the video durations in this pack.

## Motion, audio and waveform

- Keep the approved static composition in the video. Reveal text progressively in compact groups. The background stays still or uses only an extremely subtle uniform zoom; no wiggle, warping, mesh deformation or large drifting movement.
- For announcement and OUT NOW, use the same selected one-minute track excerpt and matching reveal treatment unless the user asks otherwise. Track previews use their corresponding track, never a shared unrelated audio bed.
- Derive the waveform from the actual audio excerpt. Prefer a clean scrolling amplitude envelope with a stable central playhead. Avoid a noisy, dotted or torn oscilloscope trace. Make the waveform visible without competing with the text or covering the logos.
- Align source seek, envelope time range, scrolling speed and playhead. When the playhead is centered, include the corresponding lead-in before the excerpt in the waveform source. Audio at the playhead must match what is heard.
- Keep waveform motion continuous through the selected duration. Avoid cache reuse from a different seek or track. Preserve headroom, use a short opening fade and a smooth ending audio fade without cutting the clip early.
- Export MP4 with H.264, yuv420p, 30 fps, stereo AAC and fast-start metadata unless another delivery format is requested. Verify exact duration, dimensions, audible source/seek, full decode and actual playback, including the header, reveals, waveform movement and ending. A still or successful encode alone is not playback verification.

## Copy and HTML overview

- The HTML interface, labels, notes, buttons, search, document language and captions are all English. Continue speaking Serbian with Luka.
- Give every displayed material its own suitable caption and Copy caption button. Provide a separate shared caption for each mixed or artist carousel; clearly distinguish these from captions for posting individual slides alone.
- Include the release's verified smartlink exactly once in every caption, including shared captions. Preserve photo credits. Do not copy the SUZA040 link into another release.
- Match copy to the actual duration, asset and campaign stage. Do not leave two-minute wording on a one-minute preview. OUT NOW is for release day after availability checks; preorder copy must reflect the confirmed date and active listing.
- Build one self-contained HTML file with compact embedded image/video posters, clear sections, current filenames, file links, editable caption fields and per-item copy controls. Include search and a working clipboard fallback for local-file use. Do not require the user to select or clean up internal notes to copy a caption.
- Show only current selected materials. Exclude the clean/source cover from the HTML, while leaving its source file intact. Do not list deleted assets, empty campaign sections or production scratch files. Derive counts from the actual displayed inventory.
- Support videos from relative local paths when the HTML sits beside the folders, and provide an explicit Play from Drive option using each verified file's preview. Preserve access settings. Explain that Drive's HTML file preview does not run the interactive page: download and open the HTML in a browser.
- Rename assets clearly with catalogue, artist, track or EP, purpose, format/duration where relevant and meaningful sequence numbers. Avoid double numbering such as 03-01-Announcement. Preserve order, IDs, links, folder organization and photo-credit evidence. Renaming does not authorize changing media bytes.
- Save the HTML beside the campaign folders and keep revisions on the same Drive file ID. Update a local delivery copy when one is in use. Respect the current task's write authorization; an explicitly approved destination update does not require repeated confirmation for routine revisions.
- Check that every card and copy button targets the correct asset/text, every caption contains its link, no source-only art remains visible, all interface text is English, and file links and video fallbacks work. Visually inspect the HTML in a browser. A Drive upload confirmation does not establish that the interface was checked.

## Reuse and delivery

Apply the design rules and folder pattern to the next release, then adapt to its verified metadata and selected materials. Do not generate every possible format just because it appears in the example. Return the requested native files and HTML, preserve the current campaign selection, and report actual saved locations. This pack does not authorize social publication, messaging or changes to distribution scheduling.
