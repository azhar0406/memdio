# Review — P5 C14 round JSON filenames and directories (s26)

**Verdict: APPROVED**

## Verified

- All 20 round JSON files exist, byte-identical to their recorded sizes and SHA-256 hashes. Each aggregate's `artifacts[]` entries (5 per fixture × 4 fixtures = 20) resolve to live files that match the recorded `bytes` and `sha256` exactly.
- The four fixture directories are correct and distinct: `phase4-results/mac2/results/{short,long}/` and `phase4-results/a37/results/{short,long}/`. Each contains exactly its 5 round files.
- The `artifacts[].file` values are host-root-relative (e.g. `results/short/postfix-timing-mac-short-r01.json` under `phase4-results/mac2/`), and the basenames match the fixture directory's contents in order — the report's table correctly lists the resolved names per fixture directory.
- The exit-criteria line citation is accurate: `plans/phase5-exit-criteria.md:18` names all four aggregate fixtures and explicitly names the mac2/short round-doc set; the report correctly notes the other 15 follow the same pattern.
- The related-directories note is accurate: `phase4-results/mac/results/{short,long}/` and `phase4-results/mac/archive-pre-rerun-20261212/` hold earlier (non-C14) mac round documents with the same basenames; they are not referenced by the four C14 fixtures. A `find` confirms 35 total `postfix-timing-*` files across 7 directories, 20 in the 4 fixture dirs and 15 in the 3 non-fixture dirs.
- No source, evidence, or Git state was changed; no benchmark or test was run. Only this review file was written.
