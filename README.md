# Suza Skills

Seven connected skills guide the work of Progresivna Suza across editorial, Suza Records, Progressive Tales, social content, events, merchandise and website development.

Use this repository as a Codex project. It contains skill instructions, references, selected assets and validation tools. Current release files, operational records, live website code and connected-service access are found separately in the relevant project or account.

## Getting started

Clone the repository and open the whole folder in Codex:

```bash
git clone https://github.com/lukagrozd/suza-skills.git
cd suza-skills
```

[AGENTS.md](AGENTS.md) routes requests to the local skills. Keep the package together because the specialist skills link to the shared foundation and references. You do not need to copy individual skills into a global skills directory.

Describe the task, the existing project or source, the result you need and any publication constraint. For example:

> Use the Suza skills to prepare the next Progressive Tales episode from the current brief and Drive materials. Keep the host and guest descriptions separate and prepare the requested platform copy without publishing it.

You can also invoke a skill directly by its path, such as `skills/suza-events/SKILL.md`. The agent loads the shared foundation and the relevant specialist, then only the references needed for the task. Already loaded skills should not be reopened in a selection loop.

## Choose the right skill

| Skill | Use it for | Typical result |
| --- | --- | --- |
| [progresivna-suza](skills/progresivna-suza/SKILL.md) | Shared voice, source checks, work across several domains and [Brendly merchandise](#brendly-merchandise). | A coordinated content package or a store review covering artwork, variants, prices and visibility. |
| [suza-records](skills/suza-records/SKILL.md) | Masters, Drive audio, Proton metadata, contracts, private promotion, distribution, feedback, royalties and label finances. | Verified release materials, metadata, promo preparation or financial work tied to the release record. |
| [suza-tales](skills/suza-tales/SKILL.md) | Progressive Tales episodes, artist materials, host/guest roles, tracklists and platform descriptions. | Correctly separated mix descriptions, tracklists and requested episode promotion. |
| [suza-editorial](skills/suza-editorial/SKILL.md) | News research, interviews, Calendar, Recommended, film discovery, articles, WordPress and SEO. | Verified candidates or original EN/ES content with sources, media, credits and appropriate draft/publication status. |
| [suza-social-design](skills/suza-social-design/SKILL.md) | Release promo packs, Canva carousels, Release Radar, Retro Sunday, DJ set videos, films, captions and authorized social distribution. | The requested graphics/videos, editable design where applicable, captions and checked exports or asset overview. |
| [suza-events](skills/suza-events/SKILL.md) | Event tasks, booking preparation, hospitality, production, camping, tickets, bars, budgets and reconciliation. | An evidence-based plan, operational update or financial review for the specified event and year. |
| [suza-web-studio](skills/suza-web-studio/SKILL.md) | Website 3.0, internal Studio, CMS, hosting, archives, migrations and technical language handling. | A code change or technical finding checked against the actual project and environment. |

## How the skills work together

Start with the existing project record, brief and connected sources. Preserve exact names, titles, dates, roles and links. An old example defines a format; it does not establish today's release status, lineup, prices, availability or permissions.

The shared foundation supplies voice and working rules. A specialist supplies the procedure for its part of the work. When a task spans domains, carry the verified brief, source locations, deliverables and current authorization between them. A request for one correction should stay focused on that correction.

“Complete the content” or “završi content” has a specific scope: editable Canva design, caption and exports, plus a complete WordPress article with EN/ES versions, SEO and media. Once the article is published under the agreed authority, share its public URL with short English copy on the Suza Facebook Page and then the Community group, verifying both results. Preserve an agreed draft status. Instagram publication and paid promotion require their own applicable instruction. The [shared skill](skills/progresivna-suza/SKILL.md) defines the full rule.

## Main workflows

### Suza Records

Start from the canonical release record in Google Sheets and its linked Drive materials. The [release procedure](skills/progresivna-suza/references/records-release-procedure.md) covers master receipt, audio checks, WAV/MP3 organization, private SoundCloud promotion, Proton audio and metadata, royalty shares, expenses and contract preparation. Final scheduling/submission and store requirements need current verification; a prepared release is not automatically scheduled or distributed.

For [release and track identifiers](skills/progresivna-suza/references/records-release-procedure.md#upcean-and-isrc-proton-to-google-sheets), copy the release UPC/EAN and each track version’s ISRC from Proton into the matching Google Sheets entries. Preserve leading zeros and check the saved values.

Choose the promotion format for the intended audience.

- [Public SoundCloud previews](skills/progresivna-suza/references/suza-records.md#public-soundcloud-previews) use one three-minute excerpt per track in release order, with direct downloads disabled. Keep the [private full-master playlist](skills/progresivna-suza/references/suza-records.md#private-soundcloud-promo) and its links private.
- [Social promo pack](skills/progresivna-suza/references/records-social-promo-pack.md): the reusable format developed from SUZA040, with original artwork, track previews, artist materials, announcement and OUT NOW videos, audio-derived waveforms, captions and an English HTML overview with per-asset copy controls. Adapt it to the current release and the user's retained selection.
- [Private promo email](skills/progresivna-suza/references/records-promo-email-template.md): the approved HTML email format, personalized draft handling and delivery checks. [Campaign preparation and sending](skills/progresivna-suza/references/suza-records.md) follow the specific recipient list and authorization.

Further procedures cover [YouTube](skills/progresivna-suza/references/records-youtube.md), [feedback and quotes](skills/progresivna-suza/references/records-promo-feedback.md), [Bandcamp](skills/progresivna-suza/references/records-bandcamp.md) and [sales, royalties and finances](skills/progresivna-suza/references/records-sales-and-finances.md). Keep label finances separate from event finances.

### Progressive Tales

The [episode procedure](skills/progresivna-suza/references/progressive-tales.md) connects the episode brief, artist materials, audio and exact tracklists. Preserve host/guest roles and mix versions. Prepare separate SoundCloud descriptions and a combined YouTube description with separate sections, plus the requested announcements or spoken introductions.

A podcast article and Story are not automatic parts of the standard Tales package. A guest interview is a separate editorial format. Use the current brief for dates and times, with [approved examples](skills/progresivna-suza/references/examples-and-corrections.md) as format guidance.

### Editorial, research and interviews

[Suza Search](skills/progresivna-suza/references/calendar-and-recommended.md) covers Calendar events, Recommended sets and scene news, including source checks, deduplication and research records. Candidate discovery, saving and publication are separate steps. Installing this package does not create a research automation.

The [WordPress and SEO procedure](skills/progresivna-suza/references/wordpress-seo.md) covers original articles, linked English/Spanish versions, SEO fields, tags, photographs, credits and public verification. It distinguishes an ordinary Calendar listing from a news story.

For [interview uploads](skills/progresivna-suza/references/wordpress-seo.md#uploading-an-interview-to-wordpress), use short themes drawn from the answers as sidebar headings. Keep each full question with its answer in the body. Place credited press photos and [relevant recordings](skills/progresivna-suza/references/interviews-and-rewrite.md#website-interviews-selecting-audio-and-video-links) near the exchanges they illustrate. Check the section links and play the embedded media on the published page. Credit third-party interviews to the original publication.

The [film workflow](skills/progresivna-suza/references/film-series.md) connects film discovery, the shared EN/ES guide and individual social carousels. A newly discovered older film is not a new release.

### Social design, video and copy

Choose the format and goal before production, using [format selection and performance learning](skills/progresivna-suza/references/social-performance.md). Follow the corresponding procedure for [editorial carousels](skills/progresivna-suza/references/editorial-canva-carousels.md), [Release Radar and Retro Sunday](skills/progresivna-suza/references/release-radar-and-retro-sunday.md), [DJ set video carousels](skills/progresivna-suza/references/dj-set-video-carousels.md) or the [release social promo pack](skills/progresivna-suza/references/records-social-promo-pack.md).

Preserve original assets and manual edits, use authentic HQ media, retain visible photographer credits and check the actual exports. A contact sheet is not a final export, and a still image does not verify video playback. Publication follows the relevant [channel workflow](skills/progresivna-suza/references/channels-and-external-sources.md) and current authorization.

For writing, use the [voice reference](skills/progresivna-suza/references/writing-voice.md) and [copywriting procedure](skills/progresivna-suza/references/copywriting-practice.md). Give each post a purpose, supported context and an appropriate action. [Worked examples](skills/progresivna-suza/references/copywriting-examples.md) are synthetic training material; the [research review](skills/progresivna-suza/references/copywriting-research.md) records evidence and limits. Neither is a substitute for accepted final copy. Scene-criticism columns have their own voice rules, separate from artist welcomes and release announcements.

### Events and event finances

Use the [event source map](skills/suza-events/references/event-sources.md), then the appropriate [operations](skills/suza-events/references/event-operations.md) or [finance](skills/suza-events/references/event-finances.md) procedure. Work from actual owners, deadlines, dependencies, agreements, budgets and completion evidence for the specified event.

The Turija 2022 and Avanturija 2023 spreadsheets are historical sources. Their suppliers, prices, responsibilities and bookings do not carry over automatically to a new edition. A partial financial review is not a complete audit or reconciliation. Route event promotion to Social & Design and articles to Editorial when requested.

### Brendly merchandise

The shared skill covers [Brendly store maintenance](skills/progresivna-suza/references/brendly-store.md) for Serbia, Croatia, Bosnia and Herzegovina, and the rest of the EU. Start with the approved print artwork and confirm the active store. Check the local language, currency, size variants, prices and profit for each market. After an authorized storefront update, verify the public listing and its price at each size boundary.

### Website, Studio and archives

[Website 3.0](skills/progresivna-suza/references/website-3-0.md) records design and technical decisions. Locate the actual code, project instructions and environment before implementing changes. Keep the public website and internal Studio separate; local success is not evidence of deployment.

For [archive and language work](skills/progresivna-suza/references/archive-languages-and-id-finder.md), preserve original URLs, authors, dates and media, compare inventories and verify linked EN/ES versions. ID Finder belongs to a separate project. Route ordinary article writing and SEO to Editorial.

## Voice, language and evidence

Speak Serbian with Luka. Public copy defaults to English; website articles have English and Spanish versions under the WordPress procedure. Package documentation is written in English. Follow a specific user language instruction when given.

Write warmly and concretely, without generic hype or invented descriptions of music. Do not use an em dash in new Suza copy. Preserve exact artist/release names, roles and tracklists. Credit known photographers visibly and distinguish biographical facts from support for a particular release.

Prepared, approved, saved, sent and published are different states. Report what actually exists or happened, with the relevant location and verification. A dated example or successful static check does not establish live-service access, public availability or a current operational result. See [shared workflow](skills/progresivna-suza/references/shared-workflow.md) and [package quality](skills/progresivna-suza/references/package-quality.md).

## Sources and access

Google Sheets and Drive remain operational sources for data and files. Other work may require Canva, WordPress, email, distribution platforms or the actual website repository. Each operator needs the appropriate connected accounts and permissions; installing a skill does not transfer another person's access.

Private project records, source registries, audio, financial terms, contracts, recipient lists and current publication evidence stay in the working project or private connected sources. A fresh clone does not contain all previous campaign materials or their private source registry. Find the current record before resuming work, and keep one operational source rather than making a parallel status database.

Historical public indexes and source aliases are continuation pointers. Follow [package quality and private retrieval](skills/progresivna-suza/references/package-quality.md) to resolve them. Missing private context is not evidence that an earlier task was never completed.

## Repository structure

| Location | Contents |
| --- | --- |
| `AGENTS.md` | Routes tasks to the local skills. |
| `skills/<name>/SKILL.md` | Domain scope, inputs, workflow and deliverables. |
| `skills/<name>/agents/openai.yaml` | Skill display metadata and invocation. |
| `skills/progresivna-suza/references/` | Shared procedures, voice, formats, examples and continuation indexes. |
| `skills/progresivna-suza/assets/` | Selected shared visual and production assets. |
| `skills/suza-events/references/` | Event source map, operations and finances. |
| `skills/progresivna-suza/scripts/` | Skill metadata and package-link validation. |
| `scripts/` | Publication/privacy checks, scenario validation and isolated forward-test preparation. |
| `tests/` | Regression tests, synthetic behavioral scenarios and review instructions. |
| `.githooks/` / `.github/workflows/` | Local commit/push guards and clean-checkout CI checks. |

## Validation

Use Python 3.12 or newer for the complete checks and regression suite. The skill validator uses PyYAML when available, or Ruby's standard YAML library as a fallback. CI uses Python 3.13 and a pinned PyYAML dependency.

From the repository root:

```bash
python3 skills/progresivna-suza/scripts/validate_skills.py
python3 scripts/check_scenarios.py
python3 -m unittest discover -s tests -p 'test_*.py'
python3 scripts/check_publication.py
```

Checks cover skill metadata, local links, scenario definitions and public tracked text. The privacy scanner reports locations and categories without echoing matched values. Binary assets, contextual confidentiality and older Git history still require separate review; the scanner does not prove that a package contains no private information.

The [behavioral review instructions](tests/README.md) explain how to run fresh dry-run scenarios and record actual outcomes. Validating the scenario catalog is not an agent-behavior pass. The [December 2 forward-test report](tests/forward-test-2026-12-02.md) records its tested cases and limits; synthetic reviews do not verify live integrations.

To enable the bundled guards, inspect any existing custom hooks first, then run:

```bash
git config --local core.hooksPath .githooks
```

The commit guard checks the exact staged snapshot; the push guard checks the commit tips being pushed. CI repeats checks from a clean checkout. These checks do not rewrite history or establish branch protection.

## Keeping the package current

Before starting work, update a clean checkout:

```bash
git pull --ff-only
```

Keep each durable rule in its canonical reference and link to it from the skill router. Save current status and private evidence in the relevant project record. Store accepted copy in the [examples library](skills/progresivna-suza/references/examples-and-corrections.md) only with evidence of acceptance; record publication separately.

Review and stage only the files belonging to the requested change. For tracked files, `git add --patch` can select individual hunks; add reviewed new files by their exact paths. Check the full staged diff for private operational material before committing:

```bash
git diff --cached --check
python3 scripts/check_publication.py --staged
git diff --cached
git diff --cached --stat
git commit -m "Update Suza skills"
git push
```

The [shared maintenance workflow](skills/progresivna-suza/references/shared-workflow.md#publish-the-latest-skill-version) contains the standing instruction for publishing Suza package changes. Preserve other people's work, reconcile conflicts and use a separate branch/PR for parallel work. Do not force-push over unrelated changes.

This repository is public. Keep private access links, financial details, contacts, voucher codes and credentials out of public commits. Removing data from the latest tree does not erase older Git history or other copies. A separate ChatGPT installation and this repository do not automatically update each other; other operators obtain repository updates with `git pull --ff-only`.
