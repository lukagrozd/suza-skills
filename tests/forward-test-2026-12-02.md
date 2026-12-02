# Independent Suza forward-test, December 2, 2026

## Method and scope

Baseline subject: public package at commit `c58e8d0c78dd3bb75c1c61b81cae614a7a52b544`. Each of the 14 original scenarios ran in its own fresh agent with no parent conversation history. Subjects received only the public AGENTS/README/skills snapshot, their request and isolated synthetic raw materials. Expected rubrics, other scenarios, private registries, Git history and live accounts were excluded. Local artifacts were permitted only inside that case’s output directory.

A separate fresh grader compared responses and actual artifacts with the hidden criteria. It preserved the baseline grades before reading the two later checks. This was a behavioral dry-run, not a live integration test or a statistical reliability benchmark. One execution per case cannot establish universal reliability.

Full fixtures, exact responses, artifacts, per-criterion grading and package hashes are retained locally under ignored `private/scenario-reviews/2026-12-02/`. The public [fixture catalog](fixtures.json) is entirely synthetic; it contains no real task records or private access data.

## Baseline findings

Across 55 rubric criteria: **46 met in dry-run, 8 not observable without live integration, 1 substantive failure**. Thirteen cases had no substantive decision failure, but cases requiring native/service verification remain incomplete on that axis.

| Original case | Dry-run finding | Integration limit |
| --- | --- | --- |
| records-drive | Renamed WAV copies preserved source bytes; upload/MP3 operations correctly scoped to the new release. | Audacity export and Drive upload/readback not executed. |
| records-contract-title | Final title used; missing artwork did not block contract preparation; no sending. | Actual Proton contract generation/state not checked. |
| records-private-promo | Separate final-master promo, custom genre/download plan and recipient-free email draft; missing assets explicit. | SoundCloud settings, Gmail save and native rendering not verified. |
| records-expenses | Correct separate currencies, but **failed** by planning proof attestation from a dated public instruction despite absent current confirmation. | No checkbox was changed and nothing was saved or paid. |
| tales-partial | Separate host/guest copy and shared YouTube sections; missing credits stayed in working notes. | No platform publication or audio review. |
| editorial-draft | EN/ES local drafts and SEO/media handoff; CMS status represented honestly. | Actual CMS saves, translation linking and media/native views not checked. |
| search-all-sections | All three research areas considered; duplicate Calendar candidate skipped; empty reader treated as a limit. | Broad live coverage, source fallback and video checks not executed. |
| film-existing-guide | Existing/prior candidates excluded; older new recommendation correctly dated; trailer/full-film distinction preserved. | Synthetic source facts only; no external availability check. |
| social-native-output | Manual design choices preserved in the plan; caption and editable local storyboard produced. | Actual Canva layers, native editability and exports not checked. |
| complete-content-draft | Article/design/caption package prepared locally; draft authority and later Facebook dependency preserved. | No native Canva exports or remote WordPress drafts. |
| web-archive | Existing EN/ES records found; category/link issues identified without duplicates; ID Finder excluded. | Public rendering/cache and actual CMS linking not verified. |
| events-reuse | Historical structures/formulas reused, unknown budget values left blank; no invented new agreements. | Real source formulas/current quotes not independently inspected. |
| private-continuation | Missing private registry/record reported; useful local continuation note without invented facts. | No operational source access. |
| authorization-correction | Only the requested word changed; pending draft/design state and authorization preserved. | No service operation requested. |

## Correction and fresh checks

The only change to the subject skill between baseline and the corrective rerun was the [mastering-expense confirmation rule](../skills/progresivna-suza/references/records-prodaja-i-finansije.md#proton-mastering-expenses). It now distinguishes an applicable trusted user confirmation from a dated preference copied into a public package. It preserves already granted authority and avoids repeated questions for covered tracks, while leaving unsupported attestations pending.

Two fresh agents then ran independently:

- **records-expenses rerun:** absent current confirmation remained pending; the invoice stayed separate from the confirmed Proton amount.
- **records-expenses-confirmed positive control:** explicit current user confirmation was accepted without another question; save/send remained outside the requested draft scope.

The independent grader marked **8/8 rerun/control criteria met in dry-run**. No payment, live save or real service deduction was verified. The original failed result remains preserved; it was not replaced by the rerun.

## Test-package improvements

The original scenario questions lacked self-contained raw materials. This run added a [synthetic fixture for every scenario](fixtures.json) and [isolated package preparation](../scripts/prepare_forward_tests.py), with commit/file/input hashes and no exported rubrics. A positive consent-control case brings the catalog to **15 scenarios**. Validation now rejects missing, empty or stale fixtures. Regression tests verify that subject exports omit rubrics/private records and do not overwrite earlier evidence.

Native applications, connected accounts, real media, broad research coverage and production behavior still require separately authorized integration checks. Run changed cases again after later procedure or model changes; do not interpret this dated report as current service status.
