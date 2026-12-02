# Suza Skills

Shared workflows, rules and approved examples for Progresivna Suza. This package contains seven connected skills for use in a local Codex project.

## Skills

| Skill | Scope |
| --- | --- |
| [progresivna-suza](skills/progresivna-suza/SKILL.md) | Shared voice, brand identity, languages, accuracy, authorization and coordination of complete content packages. |
| [suza-records](skills/suza-records/SKILL.md) | Masters and Drive audio, Proton upload and metadata, royalties, expenses, contract preparation, private promotion, YouTube, Bandcamp, feedback and label finances. |
| [suza-tales](skills/suza-tales/SKILL.md) | Progressive Tales episodes, artist materials, host/guest tracklists and platform descriptions. |
| [suza-editorial](skills/suza-editorial/SKILL.md) | News research, interviews, Calendar, Recommended and English/Spanish articles with WordPress and SEO preparation. |
| [suza-social-design](skills/suza-social-design/SKILL.md) | Canva carousels, DJ set video carousels, Reels, captions, exports and authorized social publishing. |
| [suza-events](skills/suza-events/SKILL.md) | Event planning, booking, hospitality, production, camping, promotion, tickets, bars and final reconciliation. |
| [suza-web-studio](skills/suza-web-studio/SKILL.md) | Website 3.0, the internal Studio, code, CMS, hosting, archives and language integration. |

## Local setup

You need Git to clone this public repository. Tasks involving external services also require the appropriate accounts and permissions.

```bash
git clone https://github.com/lukagrozd/suza-skills.git
cd suza-skills
```

Open the downloaded folder as a project in Codex. [AGENTS.md](AGENTS.md) points to the local skills and their shared rules. This setup does not require copying individual skills into a global skills folder.

Keep the entire package together: specialist skills use relative links to the shared foundation. To request a skill explicitly, provide its path, such as `skills/suza-events/SKILL.md`.

Example requests:

- “Prepare the SoundCloud descriptions for this Tales episode using the attached brief.”
- “Prepare the promo package for this release without sending it.”
- “Upload this release's WAV and MP3 files to Drive, then prepare Proton metadata, royalties and expenses without sending contracts.”
- “Complete the content package for this story; keep WordPress as a draft.”
- “Review the event plan and identify blockers and next steps.”
- “Reconcile the event accounts, separating cash, inventory and receivables.”

## Records release workflow

The [release procedure](skills/progresivna-suza/references/records-release-postupak.md) covers master receipt and checks, Drive filenames and folder structure, Audacity MP3 export at 320 kbps, private SoundCloud promos with original downloads, Proton WAV upload and metadata, artist profiles, royalty shares, mastering expenses and contract preparation. The final release title is required before sending contracts; artwork may follow later. Preparing a release does not authorize sending contracts or promo emails.

Final Proton scheduling/submission, delivery deadlines, store selection and exclusivity terms remain open steps. Check the current project record and service requirements before continuing; the skill does not establish that a release has been scheduled or distributed.

## Sources, access and status

Google Sheets and Drive remain the operational sources for data and files. A skill describes the workflow and format; it does not automatically grant access to spreadsheets, Canva, WordPress, email or other services. Each team member connects their own accounts and uses their assigned permissions.

The repository includes workflow references and assets. Some historical project records, audio files, website source code and publication evidence remain in the working project or Drive. Their absence here does not mean the work was never completed; find the current source before continuing a specific task.

The event references come from the operational and financial spreadsheets for Turija 2022 and Avanturija 2023. They preserve the source structure and the limits of the review. Historical prices, availability, assignments and agreements are not confirmations for a new edition. This package does not constitute an audit of the historical financial results.

Prepared, approved, saved, sent and published are distinct states. The specific request and existing authorization determine which actions to execute. “Complete the content package” follows the definition of “završi content” in the shared skill, including the agreed WordPress status and associated channels.

## Structure and maintenance

| Location | Contents |
| --- | --- |
| `AGENTS.md` | Routes tasks to the appropriate local skill. |
| `skills/<name>/SKILL.md` | Domain inputs, workflow, deliverables and references. |
| `skills/<name>/agents/openai.yaml` | Display name, description and example invocation. |
| `skills/progresivna-suza/references/` | Shared rules, voice, formats, examples and dated context. |
| `skills/progresivna-suza/assets/` | Shared approved visual and other assets. |
| `skills/suza-events/references/` | Event sources, operational workflow and finances. |

Maintain each shared rule in one place, in its relevant reference. Update domain-specific workflows within their own area. Record the date and source of each confirmed decision; a proposal is not an adopted rule. Keep live status in the relevant project record. This repository is public: keep private promo tokens, financial terms, invoice details, recipient lists, voucher codes and credentials in private operational sources or local project records, and omit them from public commits.

## Validation and updates

Validation requires Python 3. The validator uses PyYAML when available, or Ruby with its standard YAML library as a fallback.

From the repository root, run:

```bash
python3 skills/progresivna-suza/scripts/validate_skills.py
```

The check covers all seven skills, their YAML metadata and local links to files and sections. It does not verify service access, the quality of a particular draft or successful publication. Before saving a change, also check its behavior on a relevant task.

Before starting new work, get the latest version when you have no uncommitted local changes:

```bash
git pull --ff-only
```

After editing and successful validation, review, commit and push the changes:

```bash
git diff -- AGENTS.md README.md skills/
git add --patch -- AGENTS.md README.md skills/
git diff --cached --check
git diff --cached
git diff --cached --stat
git commit -m "Update Suza skills"
git push
```

Stage only reviewed changes belonging to the skills package. Inspect the full staged diff for private operational data before committing; a local working copy may contain details that must not enter the public repository. If you have local changes or Git reports a conflict, reconcile those changes first instead of overwriting them with a force push. For parallel team work, use a separate branch and a pull request.

Other team members get the new version with `git pull --ff-only`. Changes to a separately installed ChatGPT copy of a skill do not automatically update this repository, and a local commit does not automatically update that installed copy.
