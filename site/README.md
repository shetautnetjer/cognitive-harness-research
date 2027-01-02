# Research website source

This directory contains the static Cloudflare Worker source for https://shetautnetjer.org, recovered from the existing production Worker and updated with the 2026-12-23 archive links. It is a source snapshot, not a credential store. The fourteen original constellation links remain; three new direct research/archive routes appear in the latest-research section and sitemap. The canonical evidence is the linked research reports. Ptah is now a standalone experimental evidence language and C++ SDK, with a [public Ubuntu 24.04 x86-64 prerelease](https://github.com/shetautnetjer/ptah/releases/tag/v0.1.0-alpha.2); [LANG CPU source prerelease](https://github.com/shetautnetjer/LANG/releases/tag/v0.1.0-alpha.1) is the separate experimental language/replay toolkit.

Run `node site/check_site.mjs` for offline route, content, sitemap and negative-control checks. After an authorized deployment, `node site/check_site.mjs --live` fetches the existing domain without authentication and checks the same manifest. PR CI runs no deployment. Scheduled/manual publication CI checks the actual live site; passing PR checks do not establish a live deployment or search indexing.

Cloudflare production Worker `shetaut-research` uses the existing domain and compatibility date 2026-01-01; do not change bindings, DNS, domain or paid services. Upload the exact reviewed main Worker source as a new version, preserve the previous version as rollback, and record the deployed version and commit. Recheck live routes before claiming completion. Never put private source paths, tokens, logs, personal records, or raw experiment traces in this directory.

## Publication reconciliation · 23 December 2026

Reviewed base: `475ccafa2e925e94d10973e2b012f771c51f6b53`. The visible latest section and pilot archive now link the eight merged reports from PRs #9–12. Existing atlas links, URLs and sitemap stay intact. The Ptah SDK #6 candidate is explicitly an unmerged draft, with exact-head CI evidence; no pending research PR is presented as a merged result. Offline and live checks now require the same eight pinned report links and scoped visible findings. Aya owns this isolated draft; maintainer owns acceptance and any subsequent deployment. No production changes or scientific reproduction performed.

## Standalone Ptah release reconciliation · 23 December 2026

The primary Ptah download card points to the exact published alpha.1 release with checksum and example commands. The older SDK draft remains labeled history. This draft changes no other study, sitemap or license. Release assets were previously verified from an anonymous download; the site change itself is not deployed.

## Session reconciliation · 24 December 2026 UTC

Five approved study pages and eight follow-on reports link exact merged report revisions. Current public Ptah prerelease card, 14 original constellation entries and 18 existing study/archive routes remain; the sitemap now includes 23 study/archive routes plus home. Local and live checks require all direct links, scoped copy and evidence links, and the new negative controls. No raw experiment records are distributed.

## Accuracy and resilience review · 24 December 2026 UTC

Clarify denominators, utility and detector attribution, and evaluated-node vs operation count without changing any experimental result. Pin previously mutable study evidence links to the audited source revision. Guard unavailable 2D canvas initialization so the architecture, atlas previews and static/WebGL crystal path still initialize; exercise the null-context negative control in offline CI. No analytics, CSP or other infrastructure settings are changed.

## Reconciliation · 24 December 2026 UTC

Five additional study routes link pinned aggregate reports at 36b0219ec84219d27c512cf2dc2615493b109c67. The new section also links all three previously merged AYA-EVOLVE reports; 14 original atlas entries, 23 earlier routes, evidence controls and alpha.1 release remain. Local and live tests require the new visible cards, pinned evidence and 29 sitemap entries. No infrastructure, runtime model or analytics changes.

## Get Ptah developer page · 24 December 2026 UTC

Owner approved promoting the dedicated developer page to the public domain without replacing the research library. The canonical route is /engineering/ptah/; the slashless route resolves the same content. The existing 28 study/archive pages, 14 atlas entries, evidence links and motion controls remain. Release documentation is pinned to d621e97b63da8227f6ed6edd4db15de430df6ed0; the later reviewed source snapshot 94c480c3e51a437881c97c24888e61e266dc192b is distinguished from the downloadable binary. The package and checksum were downloaded and checked, current and stale CLI examples exercised, and the installed C++20 example compiled and run. The original license remains unchanged. No new release, private preview access change or infrastructure configuration change.

## Release pointer refresh proposal · 25 December 2026 UTC

Ptah alpha.2 at 49b46c22e40bbf5b3db8c068e8fadf86eaccf746 and LANG alpha.1 at 3410037ef6be7ad7373ca1d149bed70b584d8321 are already public experimental prereleases. Update the paired download links, exact matching checksum/commands/docs and explicit Ubuntu trace ABI limitation. Preserve alpha.1 and earlier findings as history. No publication, merge or deployment is implied by this proposal.

## SITE-SEO-SYNC-01 · 25 December 2026

The canonical /engineering/ page renders six allowlisted public main-branch revisions and links the public top-level Markdown report index at the last actual findings revision. It is a source inventory, not a release or scientific validation. The research repository itself is linked at main and its findings are pinned separately; website-only merges do not trigger an infinite snapshot update. The six repositories are Ptah, LANG, Cognitive SDK, Cognitive Harness, Swan and Spread Wings. Never add a private repo or raw session data to the public inventory.

The refresh command is `python3 -I site/sync_public.py --refresh` from an isolated checkout with a freshly fetched origin/main and authenticated GitHub CLI. It checks current visibility and exact main refs, checks that the findings tree equals the pinned findings revision, and updates the checked JSON and embedded Worker inventory together only when public source data changes. The offline check `python3 -I site/sync_public.py` requires the embedded inventory to match the checked record. Use a normal reviewed PR through edge and protected main; do not directly push main. For deployment, only upload exact reviewed main bytes to the existing Worker, then measure live routes using `node site/check_site.mjs --live` and `node site/check_seo.mjs --live`. A newly merged report gets a source link automatically; new numerical narratives or packages require separate evidence review.

Unique title/description, canonical URL, social metadata, JSON-LD type, sitemap coverage and honest lastmod values are checked in CI. Existing study URLs and public release history are preserved. Sitemap lastmod values reflect significant edits only; they do not promise search ranking or indexing.

## Public editorial expansion · 2 January 2027 UTC

Adds 33 dedicated reading pages for previously indexed public reports, with distinct summaries, limitations and proposed follow-ups. All evidence links pin the already-public report revision; no new private results, releases or production claims. TLA-cpp is a separate link-only MIT experimental prototype at its public main revision, not a seventh automatic source-inventory pin. The standalone Worker embeds the reviewed `editorial-reports.json` content; CI checks parity, visible homepage links, canonical URLs, metadata and sitemap coverage. The public source inventory remains unchanged.

The versioned `editorial-meta.json` record carries the actual UTC content-edit date for these 33 entries. CI verifies the embedded Worker record and checks canonical sitemap dates against the dated source rather than hardcoding a second test date. The source inventory and editorial dates remain distinct; dates beyond the current UTC day are rejected.

The 28 named historical study IDs are recorded as an explicit legacy set in the site check. Every additional manifest entry requires its own editorial record; the guard rejects unlisted studies, missing editorial coverage and overlap with legacy IDs. Earlier individual route and evidence checks still run for every article. The UTC date recorded for the editorial change is January 2, 2027, verified at the time of editing; local checks reject genuinely future dates.
