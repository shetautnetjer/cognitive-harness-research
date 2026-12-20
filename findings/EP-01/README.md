# EP-01 · Do repeated imports preserve provenance?

20 December 2026. Follow-up to [ADI-SWE 001, M3](../ADI-SWE-001/). A second, synthetic fixture tests GREED ingestion directly. No production store, private records, model calls or confidence updates were involved.

## Findings

The same eight events in forward and reverse order each produced six supporting links and two contradicting links. Counting unique artifact, claim and source combinations on stored support links yielded **two forward and three reversed**. Input records contained three such combinations. One also had contrary evidence. The experimental input-side count retains this conflict separately.

An exploratory follow-up covered all 24 orders of four selected events on one artifact. Two named origins made three distinct assertions, including one repeated under a different path. Each order yielded four support links. The stored links exposed only one origin in 16 orders and two in eight. For the matching green observation, only the first origin remained visible through the links in all 24. Even a correct total can hide lost attribution. The input-side comparison preserved both origins and all three assertions in every order. These are permutations of one example, not independent samples or a population error rate.

## Why it happens

In the tested revision the observation index includes the tool run, while the cleanup and lookup group by artifact, kind, detail, offset and encoding. None use the origin field. Repeated imports also append hypotheses and coverage gaps. A later count of distinct sources cannot reconstruct every origin from these links.

## Candidate rule

Retain the event history. Before storage merges observations, record artifact, claim, originating record, relation and observation identity. Distinguish a new assertion from another witness. Group opposing assertions under the same origin for review. This in-memory comparison uses exact strings and known synthetic origins. It cannot authenticate a source, establish independence or resolve copied evidence with different labels. It makes no claim about model confidence. Test unknown origins, aliases and corrections before adopting it.

## Verification

Run python3 -B audit.py for offline checks. The public archive includes synthetic inputs in experiment.py and the complete per-step counters in results.json. The permutations file contains final measurements for each ordering. Each suite was executed twice in a disposable Firecracker guest with byte-identical outputs across repeats. Each order used a new SQLite database, one ingest call per event. Inputs exercise the ingestion interface directly, bypassing the separate dossier builder.

For a live rerun use an isolated directory with the two scripts and an authorized checkout of GREED revision 41b7f555520c361433acb3af1772e024ab74eb08. Place schema/db.py and schema/greed.sql beside the scripts under schema/. Run python3 -B experiment.py and python3 -B permutations.py separately, capturing stdout into new files. The private implementation is excluded. Output may depend on database ordering and runtime versions.

| File | SHA-256 |
|---|---|
| schema/db.py | e93e04fc4e3841233b10c942e9e044528c414b2667ba8d31e518f1b5aa41de9d |
| schema/greed.sql | 265d0a03341e84e3d90512ee02ea52144b8b79e9754160d8e3f4c736fa857e35 |
