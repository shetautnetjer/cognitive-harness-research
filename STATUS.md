# Status

## AYA-FOUNDATION-01 · 2026-12-22
Aya prepared a review branch from 1cb18f9. Check the four root records and the Actions run for the branch tip. Record checks cover presence only. The maintainer owns acceptance. Review native coverage separately before merging.

## TINY-AYA-10 · 2026-12-22
Aya integrated the research records from 2746bf2 with publication checks from 1a7ea2a. See the [pilot report](findings/TINY-AYA-10.md) for results and limitations. Run python3 -I research/check_publication.py. The next evaluation should hide sensor quality and use unseen fault families.

## Session reconciliation · 2026-12-24 UTC

Prepared eight aggregate research reports and index links for COG-CODEX-01/03/04, MEM-03/04, EVOLVE-ULTRA-02/03, Tiny Aya 13-MV–16, Ptah 15–17 and factory qualification. Earlier published AL/B-SPEC and Tiny Aya 01–13 reports remain intact. This is a report reconciliation, not a rerun or model promotion. Selected source receipt checks, scoped independent review and publication/site acceptance are required before merging. The earlier held separate website package is not included in this batch. Website links to these new findings are a subsequent review against merged source.

## AYA-EVOLVE-01 through 03 · 2026-12-23
Aya prepared three aggregate reports against 887e388. The publication register and site checks passed with `python3 -I research/check_publication.py` and `node site/check_site.mjs`. Coverage remains the baseline. The independent budget rule was exploratory. Freeze it before evaluating newly generated tests on fresh cases.

## Research reconciliation · 2026-12-24 UTC
Aya owns reconciliation for maintainer Khamani against reviewed base 2ce94e0879209b5700e3b2a9fc71a69eba85471e. Reconciled completed PTAH-18–29, AYA-EVOLVE-04, MEM-05–10 and factory checkpoints with ChatGPT conversation evidence and live GitHub revisions. Archived close/manifest SHA-256 checks passed for the 19 named study directories and the factory checkpoint on the source host (no scientific rerun). Local verification: python3 -I research/check_publication.py; node site/check_site.mjs; git diff --check. Five sanitized aggregate reports retain negative results and distinguish verified merged source from private experiments, drafts, releases and deployments. No replay rerun or model promotion. Review exact report claims, privacy and public links before integration; website links follow the merged revision.

## Live publication register parity · 2026-12-24 UTC
After the authorized site promotion, the full live manifest passed; the legacy publication check exposed stale BSL-07 wording from the previous site audit (not a changed numerical result). Aligned the research register to the existing verified site summary, including repeated-price denominator, and added a static parity guard. Negative control reproduced the stale register failure before correction; local and live register checks now pass. No Worker source or deployment change.

## SITE-GET-PTAH-01 · 2026-12-24 UTC

Aya owns the public developer page for maintainer Khamani. Base 98e548ad94f3daf11a6221511dcc087e5f4014d3. Verified the existing alpha.1 release SHA-256, current fixture value 18, stale deferral exit 2 and installed C++20 example output 2 4 6. Added canonical Get Ptah route, global navigation, release-specific documentation and explicit limitations. All 28 research pages preserved. Offline regression checks initially failed on the missing route, now pass. Review exact source, browser behavior and CI before merging; deploy only exact merged Worker and verify actual live route.

## SITE-SEO-SYNC-01 · 2026-12-25 UTC

Refresh the Ptah developer download links to the verified alpha.2 package and LANG alpha.1 source; add the public engineering index, unique search metadata, JSON-LD and CI checks. The inventory pins six public main heads and 45 pre-existing merged report files, not private experimental results or newer packages. Source refresh is deterministic and idempotent, with the findings-only pin preventing website merge loops. Owner Aya for Khamani; source acceptance requires the protected CI gates and live deploy verification separately.
