# P5-C3-MANIFEST-ENTRIES-AG-S26 — verify `c3-native-python-byte-parity*` entries in the final-s24 manifest

**Task:** verify all `c3-native-python-byte-parity*` entries in
`phase5-results/source-snapshot-final-s24/manifest.json` match live SHA-256 and size.
**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`,
`sha256sum`, Python `hashlib`, JSON manifest parsing, `git ls-files/status/rev-parse`, and in-memory
Python. No source, test, evidence, plan, decision or review file was edited; no Git-mutating command;
no benchmark, build or test run. The recorded pytest command was **not** re-executed.

**Capture:** 2026-12-17T16:36:24Z UTC · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## 1. Result

| Measure | Value |
|---|---:|
| Manifest | `phase5-results/source-snapshot-final-s24/manifest.json` |
| Manifest identity | 1,542 files / 523,936 B / SHA-256 `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` |
| Manifest entries matching `c3-native-python-byte-parity*` | **3** |
| Live files checked (each entry: `path` + `snapshot_path`) | **6** |
| Size matches | **6 / 6** |
| SHA-256 matches | **6 / 6** |
| Missing files / extra entries | none / none |
| Sum of the three entries' `size` fields | **12,043 B** (2,919 + 4,562 + 4,562) |
| **Verdict** | **ALL MATCH — PASS** |

**Every `c3-native-python-byte-parity*` manifest entry matches the live file at both its
repo-relative `path` and its `snapshot_path` (resolved under the final-s24 snapshot root), in size
and SHA-256.** No mismatch, no missing file, no extra entry.

## 2. The three matched entries

| # | `path` | `snapshot_path` | `origin` | `mode` | `size` | `sha256` |
|---:|---|---|---|---|---:|---|
| 1 | `phase5-results/c3-native-python-byte-parity-s24.txt` | `tree/phase5-results/c3-native-python-byte-parity-s24.txt` | untracked | `0o644` | **2,919** | `30b2458797a0b1273d0fa9257989698c20172d88d80b47bf2de4c9b8cdfb5da8` |
| 2 | `phase5-results/c3-native-python-byte-parity.txt` | `tree/phase5-results/c3-native-python-byte-parity.txt` | untracked | `0o644` | **4,562** | `e4b223e60651416a420dccf5a3c2b9057361597433a87dbc54233789bf875711` |
| 3 | `phase5-results/source-snapshot-s24/tree/phase5-results/c3-native-python-byte-parity.txt` | `tree/phase5-results/source-snapshot-s24/tree/phase5-results/c3-native-python-byte-parity.txt` | untracked | `0o644` | **4,562** | `e4b223e60651416a420dccf5a3c2b9057361597433a87dbc54233789bf875711` |

Live verification of each `path` and `snapshot_path` (SHA-256 recomputed with `hashlib`):

| Entry | Location | Live size | Live SHA-256 (prefix) | Verdict |
|---:|---|---:|---|---|
| 1 | `path` | 2,919 | `30b2458797a0…fb5da8` | ✔ size + sha |
| 1 | `snapshot_path` | 2,919 | `30b2458797a0…fb5da8` | ✔ size + sha |
| 2 | `path` | 4,562 | `e4b223e60651…87711` | ✔ size + sha |
| 2 | `snapshot_path` | 4,562 | `e4b223e60651…87711` | ✔ size + sha |
| 3 | `path` | 4,562 | `e4b223e60651…87711` | ✔ size + sha |
| 3 | `snapshot_path` | 4,562 | `e4b223e60651…87711` | ✔ size + sha |

All six files are tracked and clean (`git status --porcelain` empty). Manifest `origin: untracked`
records snapshot-time state; the files were committed later, so live `git ls-files` succeeds.

## 3. Consistency with existing reports

- `work-p5-c3-manifest-entries-u-s26.md` performed the same verification at 15:55Z: 3 entries, 6
  live files, 6/6 size and SHA-256 matches, sum 12,043 B — exact agreement with this run.
- `work-p5-c3-manifest-diff-ab-s26.md` lists the same 3 final-s24 entries (2,919 B /
  `30b24587…5da8`; two 4,562 B / `e4b223e6…5711`) and the same manifest identity — consistent.
- `work-p5-c3-distinct-variants-v-s26.md:31` records the same content hashes; the post-snapshot
  `-final-s24.txt` (5,516 B / `7dbc44e7…ce75`) is in **no** manifest and is correctly out of scope
  for this entry check.
- Manifest SHA-256 `b3944c7e…` matches the value used throughout the s26 reports.

No discrepancy found.

## 4. Conclusion

All **3** `c3-native-python-byte-parity*` entries in the final-s24 manifest — and all **6** live
files at their `path` and `snapshot_path` locations — match the recorded size and SHA-256 exactly
(6/6 size and 6/6 SHA-256 matches, 12,043 B total). No mismatch, missing file or extra entry. This
was a read-only verification — no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c3-manifest-entries-ag-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
