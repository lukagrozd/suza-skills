# Release Radar and Retro Sunday

Source: direct user instructions and corrections, December 3–4, 2026. The user approved the manually adjusted Release Radar template on December 4 with “ok sad je sve ok”, then explicitly requested that everything be saved in the skill. Use through [Suza Social & Design](../../suza-social-design/SKILL.md). These are separate music formats, not the NEWS carousel or DJ set template.

## Scope and scheduling

Automate content preparation, not publication. The user explicitly excluded automatic posting. Prepare only the requested stage: a shortlist request does not start video production, asset downloads or a recurring job.

Release Radar is a Monday video series. Use the confirmed date of the particular issue rather than forcing a date from the historical Monday cadence. Retro Sunday is a weekly Sunday series featuring one older track and its story. Historical cadence is not evidence that a scheduler has been installed.

## Release Radar selection

- For Radar date D, include release dates from D minus 14 calendar days through D plus 14 calendar days, inclusive. This precise instruction supersedes the earlier approximate 15–20-day wording. Example: December 7, 2026 covers November 23 through December 21, 2026.
- Use the requested shortlist size. The December 7 brief requested 20 tracks; it did not establish a permanent quota or fixed label roster.
- Verify the exact artist, title, mix/remix, label, catalog number and release date on the actual Beatport track/release pages. A new remix can qualify when its older original does not. Preserve exact source spelling and distinguish track and release dates.
- Keep a direct link to the selected version and its release. Record verification date, preorder/announced status and any availability limitation. Recheck future dates and availability before final production; the announcement date is not the release date.
- Separate metadata research from listening. A roster/label-based shortlist is a proposal for listening, not a claim that tracks were auditioned or final selections approved. Preserve selection and listening status in the issue record.
- Beatport is the user's source for release covers and audio previews. During production obtain the highest available original cover and the preview of the exact selected version. Retain provenance and actual dimensions/audio duration; flag missing assets instead of substituting another track or inventing a source URL.
- If a displayed Beatport image is only a thumbnail, inspect the actual track/release page's `og:image` or `twitter:image` metadata for an observed HQ source. The production examples used original 1400 × 1400 covers. Do not guess image-size URLs or present an enlarged 500 px thumbnail as an original HQ asset.

## Approved Release Radar format

- **4:5, 1080 × 1350. One track is one separate video slide for a carousel.** The user explicitly corrected the combined 9:16 Reel assumption. Do not join the slides into one Reel unless a later brief asks for that.
- **At least 45 seconds per track; the accepted example is 45 seconds.** Earlier 15- and 20-second pilots are superseded. Use a continuous matching audio excerpt long enough for the slide, rather than repeating a short clip to reach the duration.
- Produce only the requested stage/count. When the user asks for one example first, prepare one and keep the remaining slides untouched. Reuse the accepted template for a later requested batch instead of redesigning it or asking for the same style approval again.
- Frame 434 was the visual starting point. The December 4 operator-adjusted Monument template supersedes its older Gotham typography and the assistant's Montserrat revisions. Latest operator edits take precedence over old screenshots, posters, reset presets and pilot renderers.

## Approved layout and typography

The [approved style preset](../assets/release-radar/approved-style-2026-12-04.json) is the portable accepted baseline for exact geometry, type sizes/weights/opacities, reveal timing and motion values. It contains reusable style data, without release artwork, audio or live per-track text. Fill it with verified metadata; it is not a directly importable editor layout. Current private editor settings and the dated approved checkpoint are located through [the continuation record](history-and-status.md#release-radar-and-retro-sunday-december-3-2026).

For the operator's current work, newer manual settings take precedence over the packaged baseline. Do not overwrite them to make the files agree. When recording a newly accepted style, save a private approval checkpoint and refresh the packaged baseline from it in the same skill update, keeping per-release text/media private. A pending manual experiment does not replace the portable approved baseline for unrelated future issues.

- Keep the large, sharp cover inside the rounded glass card. Preserve the operator's actual geometry from the preset/current manual settings, not the old 670 px cover layout.
- Below the cover, the order is **label → artist → track → mix → date**. The date is a separate last row, not combined with the label. Retain the exact mix name, including Original Mix or Extended Mix when applicable. Keep names complete and preserve manual line breaks.
- Keep the operator's spacing and centered grouping. Do not add large gaps to fill the card. For longer credits, measure the actual Monument glyphs, balance lines at artist-name boundaries and adjust only the artist block's size/line height enough to fit its available space. Keep all names and neighboring fields legible, without overlap or truncation, and review the rendered result. This is content fitting, not a second approved numeric style preset.
- Omit the catalog number, Digital badge and “Release Date” prefix from the picture. Preserve complete metadata in the issue record. The approved date treatment uses a full English month name, for example `26 November 2026`.
- Use the actual **Monument Extended Regular 400 and Ultrabold 800** fonts. The artist uses Ultrabold; label, track, mix and date use Regular. Load the original OTF files from the operator's installed fonts or project assets. Do not silently substitute Gotham, Montserrat or a synthetic bold. Center text using actual glyph/ink metrics rather than padded image boxes.
- The lower **ReleaseRadar** wordmark also uses Monument: `Release` in Regular and `Radar` in Ultrabold. Retain the original Suza vector icon. Scale the combined footer with its current box and fit the wordmark within its slot. Do not reuse the old outlined wordmark merely because its icon is correct.
- Maintain the clean, premium glass finish: restrained translucency, soft depth and subtle edge highlights, with sharp artwork and type. Do not blur the foreground to create the glass effect.

## Motion and matching audio

- The background is only a blurred copy of the same release cover. It visibly but gently pans and zooms; the cover, card, text and footer stay still. Check at normal playback size, since technically changing pixels can still look stationary.
- The accepted movement is **1.3× the earlier editor speed**, following the user's request for slightly faster motion. Apply this multiplier only to background time, not to music, video duration or text-reveal timing. Use the preset's amplitudes/phases and keep the movement continuous for the entire slide.
- For elapsed time `t`, multiply background time by the preset's `speed_multiplier`, then evaluate its sine-based pan/zoom using the respective amplitudes, periods and phases. Keep those numeric values in the preset/current implementation, rather than inventing a new motion preset in each renderer.
- Text writes itself in place, in the approved field order. The accepted reveal finishes by 3.5 seconds, then holds its final layout. Do not shift centered lines as characters appear or repeat the introduction during the 45-second slide.
- Every slide uses music from its corresponding release and exact selected mix. Music was deferred during the early design tests and is required for final posts. Choose the excerpt for the current track; the pilot's preview offset or player volume is not a universal editorial rule.
- Verify source length, continuity and output audio. Technical signal/decode checks do not establish listening approval or that the best musical passage was selected.

## Manual adjustment and resuming production

When manual control is requested, use the working local editor from the private continuation record. It allows individual text/geometry changes with real Monument fonts, saves to `layout.json`, and provides an audio/motion preview. The reviewed editor also implements PNG/settings export; it did not directly generate MP4. Do not present it as an MP4 exporter or turn a skill-save request into another render batch.

1. Read the current saved layout and the approved checkpoint before changes. Preserve the operator's actual positions, sizes, text, line breaks, date spelling, card/cover geometry and footer. The reset preset and older assistant-generated posters are not the source of truth.
2. Before a necessary page refresh, save pending edits through the editor. Change only the requested property; do not reset or overwrite working settings during verification.
3. After explicit acceptance, preserve a dated layout checkpoint, recipe/source hashes and the approval wording privately. Keep reusable rules and the style preset here; keep media, fonts, access links, live issue metadata and operational evidence in the private project.
4. For requested video production, transfer the actual accepted/current settings into the renderer, including the Monument footer and 1.3× background speed. Check the resulting MP4, not just the editor preview. A technical pass on an older font/layout revision does not validate the new export.

The saved approval covers the visual template. It does not by itself finalize a music shortlist, establish subjective listening, approve every later export or authorize Instagram publication.

## Retro Sunday format

Prepare a Reel with 90 seconds of the selected older track and a researched accompanying story/caption. Verify the track, version, original release facts and story sources. Check that the available audio actually supports the requested duration.

The user's correction requires checking the original Instagram Reel, including its movement and text placement, before reconstructing the layout. Public reference: [Retro Sunday, Narcotic Thrust, Safe From Harm](https://www.instagram.com/progresivna_suza/reel/DD4GKjGAmRo/), published December 22, 2024.

- Use the large rotating record seen in the original, with the full photographic disc rotating, including grooves and reflections. A turning center label on an otherwise static record does not reproduce it.
- Match the original placement: compact label/year/format information above, artist/title/mix in the lower area, and website at footer left, Suza mark at center and episode hashtag at right. Use current track metadata and episode number, not those of the reference post.
- Preserve the reference's record scale, crop, type alignment and margins. Do not substitute a square sleeve composition or arbitrarily reposition the text. Keep informational text and footer stable while the record rotates.
- Match rotation and transitions to the actual reference. Measurements from a reconstruction are implementation evidence, not a newly approved universal preset.

## Review and continuation

Review the actual rendered video at normal playback, not just a poster. For Radar, check perceptible background motion, sharp cover/type, complete text reveal and the matching music on every release. For Retro, check full-disc rotation, original text placement and the actual 90-second audio/video duration.

Keep dated selections, source assets, pilot measurements, file locations and remaining user corrections in the current private project record. Technical QA does not establish user approval. Resume through [the project continuation pointer](history-and-status.md#release-radar-and-retro-sunday-december-3-2026); do not promote an unapproved pilot to the canonical design.
