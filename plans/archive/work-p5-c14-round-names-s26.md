# WORK — P5 C14 round JSON filenames and directories (session 26, read-only)

**Task:** list all C14 round JSON filenames and verify their directories.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no benchmark. Only this report was written.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**Definition:** C14 round documents are the `artifacts[]` entries of the four aggregate fixtures named in `plans/phase5-exit-criteria.md:18`.

## 1. The 20 round JSON files, by fixture directory

| Aggregate fixture | Directory | Round files (5) |
|---|---|---|
| `phase4-results/mac2/results/short/postfix-parity-mac.json` | `phase4-results/mac2/results/short/` | `postfix-timing-mac-short-r01.json` … `-r05.json` |
| `phase4-results/mac2/results/long/postfix-parity-mac.json` | `phase4-results/mac2/results/long/` | `postfix-timing-mac-long-r01.json` … `-r05.json` |
| `phase4-results/a37/results/short/postfix-parity-a37.json` | `phase4-results/a37/results/short/` | `postfix-timing-a37-short-r01.json` … `-r05.json` |
| `phase4-results/a37/results/long/postfix-parity-a37.json` | `phase4-results/a37/results/long/` | `postfix-timing-a37-long-r01.json` … `-r05.json` |

`phase5-exit-criteria.md:18` names only the mac2/short set (`postfix-timing-mac-short-r01..r05.json`); the other 15 follow the same pattern recorded in each fixture's `artifacts[]`.

## 2. Directory verification

For each of the 20 entries: file exists in the fixture's directory, size equals the recorded `bytes`, and sha256 equals the recorded `sha256`.

| Fixture | artifacts | exist | size match | sha256 match |
|---|---:|---:|---:|---:|
| mac2/short | 5 | 5 | 5 | 5 |
| mac2/long | 5 | 5 | 5 | 5 |
| a37/short | 5 | 5 | 5 | 5 |
| a37/long | 5 | 5 | 5 | 5 |
| **Total** | **20** | **20** | **20** | **20** |

All four directories exist and every recorded round document is present and byte-identical.

## 3. Related directories (for completeness)

- `phase4-results/mac/results/{short,long}/` and `phase4-results/mac/archive-pre-rerun-20261212/` hold earlier mac round documents with the same names (`postfix-timing-mac-*-r0N.json`). They are not referenced by the four C14 fixtures; `mac2` is the fixture source.
- The `artifacts[].file` values are fixture-relative (`results/short/…`), so the full path is the fixture directory plus the basename.

## 4. Result

20 round JSON files across 4 directories; all exist, all sizes and hashes match. No defect.

## 5. Commands used (read-only)

```bash
find phase4-results -name 'postfix-timing-*' | sort
python3 - <<'PY'  # load each postfix-parity-*.json, compare artifacts[] file/size/sha256 to disk
PY
sed -n '18p' plans/phase5-exit-criteria.md
```

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p5-c14-round-names-s26.md` | created (this report) |
