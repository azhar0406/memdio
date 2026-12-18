# P5-C1-EVIDENCE-FACTS-SD-S26 — live verification of the C1 goldens evidence records

**Capture:** 2026-12-18T05:01:14Z (UTC, s26) · repo `/home/node/work/memdio` · branch `phase5-parity`
· HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**Mode:** read-only — only this report file written; no source/plan/review/evidence edits, no Git
mutation, no build/test/benchmark, no re-run of the recorded `gen_parity_goldens.py --check`, no
network call.
**Baseline tracked changes** (untouched): ` M decisions.md`, ` M memdio-issues.md`, ` M status.md`.
**Tooling note:** `memdio search` returned "database is locked" at capture time; checks used
read-only shell tools.

## 1. Requested identity — both files VERIFIED live

| File | Bytes | Lines | SHA-256 | Git | Verdict |
|---|---|---|---|---|---|
| `phase5-results/c1-goldens-check.txt` | **3,003** | **51** | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` | tracked, clean, 100644 | **VERIFIED** |
| `phase5-results/c1-goldens-check-final-s24.txt` | **5,093** | **80** | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` | tracked, clean, 100644 | **VERIFIED** |

- **`c1-goldens-check.txt`:** `stat` 3003 B; `wc -l` 51; LF 51; CR **0**; `splitlines()` 51; ends
  LF; mtime **2026-12-17 03:27:59Z**; porcelain empty; index mode 100644 (blob `4dea9ae1…2fb`);
  HEAD blob 3,003 B / identical sha; last touching commit `dfdef82`.
- **`c1-goldens-check-final-s24.txt`:** `stat` 5093 B; `wc -l` 80; LF 80; CR **0**; `splitlines()`
  80; ends LF; mtime **2026-12-17 07:52:11Z**; porcelain empty; index mode 100644 (blob
  `2232c07a…038`); HEAD blob 5,093 B / identical sha; last touching commit `dfdef82`.
- **Snapshot copies (old file):** 4 identical copies, each 3,003 B / sha `68f5344e…5b739`: live
  file + `source-snapshot-final-s24/tree/phase5-results/…` + `source-snapshot-s24/tree/phase5-results/…`
  + nested `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/…`.
  final-s24 manifest L2423–2428 and s24 manifest L2396–2401 list `size: 3003`, `sha256:
  68f5344e…5b739`, `mode: 0o644`, `origin: untracked`.
- **Snapshot copies (final file):** **absent** — `find phase5-results -path
  '*/c1-goldens-check-final-s24.txt'` returns only the working-tree file; neither manifest has an
  entry. The final-s24 snapshot froze at 07:51:12Z, one minute before this record's 07:52:11Z mtime.
  It is tracked at HEAD in the working tree only.
- Sibling (not requested): `c1-goldens-check-s24.txt` 1,264 B / 22 LF lines / sha
  `17d6f8244275c4c85101901940d52e2abc624187a1add01657ccfbe6bec4ecbe`, tracked 100644 clean, mtime
  07:45:18Z, one final-s24 snapshot copy + manifest entry.

## 2. Content markers — VERIFIED

**`c1-goldens-check.txt` (51 lines, 0 CR):** L1 rule; L2 `CRITERION 1 — GOLDEN VECTORS STABLE (no
drift)`; L4 Debian 12 host string; L5 UTC timestamp `2026-12-17T03:23:47Z (start) – 2026-12-17T03:23:59Z
(end)`; L6–L7 repo `/home/node/work/memdio` / branch `phase5-parity` / recorded HEAD
`64fae9be3e4e729893fcbe87dc66d3e42e71062e`; L8–L12 worktree-dirty disclosure (63→72 entries, 13
modified tracked files); L34 rule; L35 `COMMAND OUTPUT`; L37 **`--check OK: no drift`**; L38
**`EXIT=0`**; L40–L45 golden file list (`tests/parity_vectors/codec_vectors.json`,
`tests/parity_vectors/signals.bin`, `memdio-rs/tests/parity_goldens.rs`); L47–L50 notes (supersedes
2026-12-16T18:47Z file, no source edited); L51 final rule, terminal LF.

**`c1-goldens-check-final-s24.txt` (80 lines, 0 CR):** L1 `# CRITERION 1 — PYTHON GOLDENS --CHECK
TWICE (FINAL FREEZE s24)`; L3–L6 branch, recorded HEAD `64fae9be… (64fae9b)`, host `a7yr9xquq7`
(protected, data only), Debian 12; L7 UTC header `2026-12-17T07:52:11Z` (equals live mtime); L8–L14
frozen snapshot `source-snapshot-final-s24`, snapshot_id `p5-final-s24-20261217T075112Z-faa149c6`,
manifest sha `b3944c7e…35808`, identity digest `faa149c6…2e88`, 1542 entries, self-verification PASS.
Tail: L63 `--check OK: no drift`; L65 rule; L66 `RUN 2`; L67 command
`/home/node/work/memdio/.venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check`; L70–L71 UTC
start/end `07:52:11Z`; L72 `exit code: 0`; L74 `--check OK: no drift`; L76 rule; L77 `VERIFY
SUMMARY:`; L78 `  run 1: exit code 0; output_bytes=21`; L79 `  run 2: exit code 0; output_bytes=21`;
L80 **`  C1-VERDICT=PASS`** (terminal line, LF).

## 3. Limits

Verifies the stored artifacts (identity, Git state, snapshot copies/manifests, content markers); does
not re-execute the goldens check or widen the recorded single-host scope (recorded HEAD `64fae9b`;
current checkout `e1b9066`).

## Verdict

**VERIFIED.** Both C1 goldens evidence records are live at the stated identity:
`phase5-results/c1-goldens-check.txt` **3,003 B / 51 LF lines** (sha `68f5344e…5b739`, 4 snapshot
copies) and `phase5-results/c1-goldens-check-final-s24.txt` **5,093 B / 80 LF lines** (sha
`0b8f76d4…a6aea`, no snapshot copy); both 0 CR, fully terminated, equal to HEAD blobs, tracked
100644 and clean; content records `--check OK: no drift`, exit code 0 and `C1-VERDICT=PASS`.
