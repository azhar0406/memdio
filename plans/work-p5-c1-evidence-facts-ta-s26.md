# P5-C1-EVIDENCE-FACTS-TA-S26 — live verification of the C1 goldens-check evidence (both files)

**Capture:** 2026-12-18T06:15:07Z (UTC, s26) · repo `/home/node/work/memdio` · branch `phase5-parity`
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

- **`c1-goldens-check.txt`:** `stat` 3003 B; `wc -l` 51; LF 51; CR **0**; `splitlines()` 51; ends LF;
  mtime **2026-12-17 03:27:59Z** (`405045017` ns); porcelain empty; index mode 100644 (blob
  `4dea9ae1…42f2fb`); HEAD blob 3,003 B / identical sha; last touching commit `dfdef82`.
  Live file + **3** snapshot copies (`source-snapshot-final-s24/tree/…`, nested
  `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/…`, and
  `source-snapshot-s24/tree/…`; 4 files in total) are all 3,003 B / sha `68f5344e…c5b739`.
  Manifests: final-s24 L2423–2428 and s24 L2396–2401 list `size: 3003`, `sha256: 68f5344e…c5b739`,
  `mode: 0o644`, `origin: untracked`.
- **`c1-goldens-check-final-s24.txt`:** `stat` 5093 B; `wc -l` 80; LF 80; CR **0**; `splitlines()` 80;
  ends LF; mtime **2026-12-17 07:52:11Z** (`609377684` ns); porcelain empty; index mode 100644 (blob
  `2232c07a…b038`); HEAD blob 5,093 B / identical sha; last touching commit `dfdef82`.
  **No snapshot copy** exists (find returns only the live file), and neither snapshot manifest has an
  entry for it.
- Sibling not requested: `phase5-results/c1-goldens-check-s24.txt` is 1,264 B / 22 LF / sha
  `17d6f824…ecbe`, tracked 100644, mtime 2026-12-17 07:45:18Z (final-s24 manifest L2415–2420).

## 2. Content — VERIFIED markers

**`c1-goldens-check.txt` (51 lines):** L2 `CRITERION 1 — GOLDEN VECTORS STABLE (no drift)`; L4 host
Debian GNU/Linux 12 (bookworm); L5 UTC timestamp `2026-12-17T03:23:47Z` (start) – `03:23:59Z` (end);
L6–L7 repo/branch and HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e`; L8–L26 explicit dirty-worktree
note with 13 modified tracked files; L27 `Python 3.11.2 — /home/node/work/memdio/.venv/bin/python`;
L28–L30 tool versions (`uv 0.13.5`, python 3.11.2; crate side pinned 1.79.0); L31 exact command
`uv run python memdio-rs/tests/gen_parity_goldens.py --check`; L32 working dir; L33 `Exit code : 0 →
PASS`; L37 `--check OK: no drift`; L38 `EXIT=0`; L40–L45 golden files compared
(`tests/parity_vectors/codec_vectors.json`, `signals.bin`, `memdio-rs/tests/parity_goldens.rs`);
L47–L50 notes (previous 2026-12-16T18:47Z file superseded; no source edited).

**`c1-goldens-check-final-s24.txt` (80 lines):** L1 `# CRITERION 1 — PYTHON GOLDENS --CHECK TWICE
(FINAL FREEZE s24)`; L2–L6 repo/branch/HEAD `64fae9be…`/host `a7yr9xquq7` (data only)/Debian 12; L7
`# UTC evidence header captured: 2026-12-17T07:52:11Z`; L8–L14 frozen snapshot id
`p5-final-s24-20261217T075112Z-faa149c6`, manifest sha256 `b3944c7e…35808`, entries 1542, snapshot
self-verification PASS; L15–L41 native `.so` provenance (sha256 `d70bd1e9…fd6a5`, size 9188200,
BuildID `142fc95a…`, maturin 1.16.0, rustc/cargo 1.85.0, pyo3 0.29.3, pin 1.85.0,
`source_matches_build_inputs: True`, 8 build-input hashes); L42–L49 versions (Python 3.11.2, pytest
9.2.0); L50–L52 two `--check` commands; **RUN 1** L55–L64 (`UTC 07:52:10Z`–`07:52:11Z`, exit code 0,
`--check OK: no drift`); **RUN 2** L66–L75 (exit code 0, `--check OK: no drift`); **VERIFY SUMMARY**
L77–L80 (`run 1: exit code 0; output_bytes=21`, `run 2: exit code 0; output_bytes=21`,
**`C1-VERDICT=PASS`**).

## 3. Limits

Verifies the stored artifacts (identity, Git state, snapshot copies/manifests, markers); does not
re-execute the recorded command or widen the recorded single-host scope (recorded HEAD `64fae9be`;
current checkout `e1b9066`).

## Verdict

**VERIFIED.** Both C1 evidence files are live at the stated sizes and line counts:
`phase5-results/c1-goldens-check.txt` **3,003 B / 51 LF lines** (sha `68f5344e…c5b739`, equal to HEAD
blob and 3 snapshot copies, manifests match) and `phase5-results/c1-goldens-check-final-s24.txt`
**5,093 B / 80 LF lines** (sha `0b8f76d4…ee0a6aea`, equal to HEAD blob, no snapshot copy/manifest
entry); both 0 CR, fully terminated, tracked 100644 and clean, mtime 2026-12-17 03:27:59Z / 07:52:11Z;
content records `--check OK: no drift`, `EXIT=0`, both runs exit 0 and `C1-VERDICT=PASS`.
