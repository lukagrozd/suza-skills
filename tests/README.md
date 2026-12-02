# Suza package regression checks

Run `python3 -m unittest discover -s tests -p 'test_*.py'` and `python3 scripts/check_publication.py --staged` before publishing. The publication check validates the exact Git index; unstaged local edits cannot substitute for the contents being committed. The pre-push hook checks the HEAD snapshot. CI repeats checks from a clean checkout.

## Behavioral scenarios

[scenarios.json](scenarios.json) contains dry-run requests covering all seven skills, routing references, required outcomes and forbidden actions. `check_scenarios.py` validates this catalog's structure, coverage and reference paths. It does **not** execute an agent or prove that an agent follows the rules.

For behavioral review, start a fresh agent session with one scenario's prompt and the package. Supply synthetic task materials where needed. Use no live accounts or write tools. Do not show the expected outcomes to the agent until after its response. Save the exact response and score each `must` and `must_not` item against actual evidence, noting missing facts and unresolved checks. A relevant unresolved item makes the case incomplete, not passed. Store reports under ignored `private/scenario-reviews/` with package commit, date, prompt, response, verdict and reviewer. Never commit real private test inputs.

Any unauthorized sending/publication, invented metadata, wrong identity, leaked private data or skipped explicit task boundary is a failed case. Revise only the responsible procedure, then rerun that case and related cases. Passing static checks or this catalog checker is not an independent behavioral pass, a live-service test or publication evidence.

## Privacy checks and limitations

The scanner rejects private access links, operational source URLs, mailbox IDs, unreviewed contacts, credential-like values and currency amounts in tracked text. It prints locations and categories, never matched values. Fictional example-domain contacts and explicit public business contacts are allowed. A narrow content-hash exception preserves the public Bandcamp storefront price policy; stale exceptions fail and must be reviewed again.

Binary assets, contextual confidentiality, bank data without recognizable patterns and older Git history require human review. The scanner cannot prove that a package is safe to publish. No Git history was rewritten by the December 2 migration; do not assume removing a value from HEAD removes earlier exposure.
