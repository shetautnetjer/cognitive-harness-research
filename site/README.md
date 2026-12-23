# Research website source

This directory contains the static Cloudflare Worker source for https://shetautnetjer.org, recovered from the existing production Worker and updated with the 2026-12-23 archive links. It is a source snapshot, not a credential store. The fourteen original constellation links remain; three new direct research/archive routes appear in the latest-research section and sitemap. The canonical evidence is the linked research reports. Ptah is the typed-claim verifier in the Cognitive SDK, not a completed general-purpose language parser; LANG-01 is the experimental language/replay repository.

Run `node site/check_site.mjs` for offline route, content, sitemap and negative-control checks. After an authorized deployment, `node site/check_site.mjs --live` fetches the existing domain without authentication and checks the same manifest. PR CI runs no deployment. Scheduled/manual publication CI checks the actual live site; passing PR checks do not establish a live deployment or search indexing.

Cloudflare production Worker `shetaut-research` uses the existing domain and compatibility date 2026-01-01; do not change bindings, DNS, domain or paid services. Upload the exact reviewed main Worker source as a new version, preserve the previous version as rollback, and record the deployed version and commit. Recheck live routes before claiming completion. Never put private source paths, tokens, logs, personal records, or raw experiment traces in this directory.

## Publication reconciliation · 23 December 2026

Reviewed base: `475ccafa2e925e94d10973e2b012f771c51f6b53`. The visible latest section and pilot archive now link the eight merged reports from PRs #9–12. Existing atlas links, URLs and sitemap stay intact. The Ptah SDK #6 candidate is explicitly an unmerged draft, with exact-head CI evidence; no pending research PR is presented as a merged result. Offline and live checks now require the same eight pinned report links and scoped visible findings. Aya owns this isolated draft; maintainer owns acceptance and any subsequent deployment. No production changes or scientific reproduction performed.
