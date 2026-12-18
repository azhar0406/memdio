# P5-C4-EVIDENCE-FACTS-RA-S26 — live verification of C4 RUST0 and RUST1 codec-matrix evidence

**Capture:** 2026-12-18T03:38:35Z (UTC, s26) · repo `/home/node/work/memdio` · branch `phase5-parity`
· HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**Mode:** read-only — only this report file written; no source/plan/review/evidence edits, no Git
mutation, no build/test/benchmark, no re-run of the recorded pytest commands, no network call.
**Baseline tracked changes** (untouched): ` M memdio-issues.md`, ` M status.md`.
**Tooling note:** `memdio search` returned "database is locked" at capture time; the live checks below
were performed directly with read-only shell tools.

## 1. Requested identity — both files VERIFIED live

| File | Bytes | Lines | SHA-256 | Git | Verdict |
|---|---|---|---|---|---|
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | **2,818** | **34** | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | tracked, clean, mode 100644 | **VERIFIED** |
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | **2,817** | **34** | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` | tracked, clean, mode 100644 | **VERIFIED** |

Per-file detail:

- **RUST0:** `stat` size 2818; `wc -l` 34; LF count 34; CR count **0**; `splitlines()` 34; ends with LF;
  mtime **2026-12-17 04:35:42Z**; `git status --porcelain` empty; `git cat-file -s HEAD:<path>` 2818;
  `git show HEAD:<path>` sha equals live sha; `git diff --stat HEAD` empty.
- **RUST1:** `stat` size 2817; `wc -l` 34; LF count 34; CR count **0**; `splitlines()` 34; ends with LF;
  mtime **2026-12-17 04:35:51Z**; `git status --porcelain` empty; `git cat-file -s HEAD:<path>` 2817;
  `git show HEAD:<path>` sha equals live sha; `git diff --stat HEAD` empty.

Snapshot and manifest consistency (both files):

- Snapshot copies
  `phase5-results/source-snapshot-final-s24/tree/phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST{0,1}.txt`
  exist, have the same sizes (2,818 / 2,817) and identical sha256 digests as the live files.
- `source-snapshot-final-s24/manifest.json` (sha256 `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`)
  lists RUST0 at L2807–2812 (`size: 2818`, `sha256: 8787971e…b748b`, `mode: 0o644`, `origin: untracked`)
  and RUST1 at L2815–2820 (`size: 2817`, `sha256: 8d94c63b…5f246`, `mode: 0o644`, `origin: untracked`).
- `phase5-results/INDEX.md` L14 lists criterion 4 as both files, PRESENT (local Debian py3.11).

## 2. Content — both records complete and green (34 lines each, 0 CR)

Both files share this structure: L1–L14 provenance header, L15 `--- BEGIN FULL OUTPUT ---`,
L16–L21 captured pytest output (deprecation warning + `............ [100%]` + timing summary),
L22 `--- END FULL OUTPUT ---`, L23 `Exit code: 0`, L25–L34 PASS attestation and the 12 required
test names.

Difference between the two files is exactly four lines (line lengths otherwise equal; the 1-byte size
difference comes from L21 timing text `14.66s` [5 chars] vs `9.34s` [4 chars]):

| Line | RUST0 | RUST1 |
|---|---|---|
| L1 | `…LOCAL evidence (USE_RUST=0)` | `…LOCAL evidence (USE_RUST=1)` |
| L2 | `…USE_RUST0.txt` | `…USE_RUST1.txt` |
| L8 command | `MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` | same with `MEMDIO_USE_RUST=1` |
| L21 | **`12 passed in 14.66s`** | **`12 passed in 9.34s`** |

Shared markers verified verbatim:

- L1 title `# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=0/1)`.
- L5 `Recorded (UTC): 2026-12-17T04:35:06Z`; L6 working directory `/home/node/work/memdio`.
- L11–L13 host Debian GNU/Linux 12 (bookworm), uname `a7yr9xquq7` kernel string (explicitly notes
  "never ubuntu" for this evidence); L14 `MEMDIO_PARITY_REQUIRE=1` mandatory gate.
- L20 `............                                                             [100%]`.
- L23 **`Exit code: 0`**; L25 `# Result: PASS. 12 passed / 0 failed / 0 skipped / 0 errored`.
- L27–L32 required-test set (12 names): `test_p_c01_c0_empty`, `test_p_c02_c1_single_byte`,
  `test_p_c03_c2_block_aligned`, `test_p_c04_c3_random`, `test_p_c05_c4_clean`,
  `test_p_c06_c4_corruption`, `test_p_c06_c4_malformed_rejected`, `test_p_c07_c5_unicode`,
  `test_p_c08_c6_1mib`, `test_mc3m_framing_byte_identical`, `test_mem3_signal_normalization_pinned`,
  `test_no_numeric_tolerance_predicates`.
- L33–L34 skip-policy verdict: with 0 skips the skip rule does not trigger; evidence stands as PASS.

## 3. Disambiguation note

A repository-wide size scan finds other 2,817/2,818-byte files: snapshot copies of these two,
untracked root scratch files `tmp_c4_0.txt`, `tmp_c4_1.txt`, `tmp_c4_rust0.txt`, `tmp_c4_rust1.txt`,
and unrelated `.venv` files. The assigned targets are the two tracked `phase5-results/` files; the
scratch files are untracked and were not modified or used as evidence.

## 4. Limits

This confirms the stored artifacts (identity, Git state, snapshot copies, verbatim content and PASS
attestations). It does not re-execute either `pytest` command and does not extend the recorded scope
(single host `a7yr9xquq7`, Debian 12, Python 3.11.2, pytest 9.2.0, session s24 run window
2026-12-17T04:35Z).

## Verdict

**VERIFIED.** Both C4 evidence files are live at the stated sizes and line counts — RUST0 **2,818 B /
34 LF lines** (sha `8787971e…b748b`) and RUST1 **2,817 B / 34 LF lines** (sha `8d94c63b…5f246`), both
0 CR and fully terminated, identical to their HEAD blobs and snapshot copies, tracked mode 100644 and
clean, mtime 2026-12-17 04:35Z; both record `Exit code: 0`, 12 passed / 0 failed / 0 skipped and the
12 required tests.
