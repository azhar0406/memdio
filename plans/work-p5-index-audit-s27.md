# Phase 5 evidence index — freshness audit (s27)

**Task:** compare every row of `phase5-results/INDEX.md` against the live `phase5-results/`
tree and propose a row-by-row correction. **Mode:** read-only audit. `INDEX.md` was **not**
edited; no source, test, evidence, plan or decision file was modified; no build, benchmark or
git-mutating command was run. This report is the only write.

**Capture:** 2026-12-18 · root `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (dirty worktree; see §6).

**Audited file:** `phase5-results/INDEX.md` — 83 lines, 8,095 B, sha256
`d4801f33c4d9f9b9d68f9483da72fc932c35bf5e12d96908befcf6f40f9555cb`.

## 1. Why the index is stale, in one paragraph

INDEX was written 2026-12-17 before the s24 "final freeze" round. That round produced, in the
same directory, `-final-s24` files for c1/c2/c3, `-s24` files for c5/c6/c7, a refreshed
`c12-rust-verification-loop.txt` (`C12-VERDICT=PASS` with all five tools exit 0), and a
`c8-native-green-run.txt`. INDEX still points at the older plain-name c1/c2/c3 files, calls
c5/c6/c7 `PENDING`, calls c12 `BLOCKED`, calls c9 `NOT ACCEPTANCE-GRADE`, calls c10/c15
`INCOMPLETE HEADER`, and says c16 is `PENDING` although `c16-divergence-review.md` exists
(15,496 B). It also says only `local-evidence.md` and `INDEX.md` are committed; `git ls-files
phase5-results` now lists **60+ paths**, including every c-file and the snapshot trees.

Basis for treating the `-s24`/`-final-s24` files as canonical: `plans/phase5-exit-criteria.md:5-20`
marks criteria 1-12 and 15-16 **Local-only** (single recorded command per criterion), so the
`{py}×{os}` matrix filenames baked into INDEX rows 5/6/7 are not criteria requirements at all
(see §3).

## 2. Live inventory (verified this capture)

`sha256` truncated to 12 hex; full digests were computed with `sha256sum` over the same paths.

| File | Bytes | sha256 (12) | Live reading |
|---|---|---|---|
| `INDEX.md` | 8,095 | `d4801f33c4d9` | this audit's target |
| `c1-goldens-check-final-s24.txt` | 5,093 | `0b8f76d477c1` | two runs, `exit code: 0`, `C1-VERDICT=PASS` (L60-80) |
| `c1-goldens-check-s24.txt` | 1,264 | `17d6f824…` | earlier s24 run, superseded |
| `c1-goldens-check.txt` | 3,003 | `68f5344e…` | 03:23Z run, superseded |
| `c2-byte-parity-final-s24.txt` | 7,551 | `b3edf050087c` | host header, `exit code: 0`, `C2-VERDICT=PASS` (L58-148) |
| `c2-byte-parity-s24.txt` | 4,249 | `4d16dd2f…` | 06:51Z run, superseded |
| `c2-byte_parity-ubuntu.txt` | 4,538 | `f9304987…` | 03:27Z run, superseded |
| `c3-native-python-byte-parity-final-s24.txt` | 5,516 | `7dbc44e7dc1d` | host header, `exit code: 0`, `C3-VERDICT=PASS` (L59-73) |
| `c3-native-python-byte-parity-s24.txt` | 2,919 | `30b24587…` | 11 passed, superseded |
| `c3-native-python-byte-parity.txt` | 4,562 | `e4b223e6…` | 03:36Z run, superseded |
| `c4-…-USE_RUST0.txt` / `USE_RUST1.txt` | 2,818 / 2,817 | `8787971e…` / `8d94c63b…` | as recorded in row 4 |
| `c5-codec-determinism-s24.txt` | 858 | `9e2b13531429` | command, UTC, HEAD, host, `4 passed`, `exit_code=0`, `skip_or_failure_check=PASS` |
| `c6-loader-pipeline-parity-s24.txt` | 1,895 | `f157e6541edec` | `12 passed`, `Exit code: 0`, `0 skipped, 0 failed` |
| `c7-optout-leg-s24.txt` | 1,256 | `7cf065056d82` | 16 passed, `Exit Code: 0` |
| `c8-red-leg-scratch-venv.txt` | 35,134 | `c2c29cfbe7b8` | setup exit 0, tests ERROR, `# exit: 1`, "extension not found" (L107-108) |
| `c8-native-green-run.txt` | 1,212 | `49e12730d1c8` | `81 passed in 38.12s`, `# exit: 0` |
| `c9-no-tolerance-grep.txt` | 720 | `a3e5cb748619` | exact criterion-9 command with inverted `!` and exact file set (L2), header (L4-6), exit 0 |
| `c10-no-pymc-grep.txt` | 447 | `311b2b005cb5` | header (L3-5), exact criterion-10 command (L2), exit 0 |
| `c11-no-conditional-ecc-grep.txt` | 399 | `8c002f6e9789` | header (L4-6), exit 0 |
| `c12-rust-verification-loop.txt` | 6,875 | `743c2444edc7` | `C12-VERDICT=PASS` (L107); fmt/clippy/test/machete/deny all `exit 0` (L62-67) |
| `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` | 23,812 | — | preserved previous canonical (cited L105-106 of the refreshed file) |
| `c14-phase4-schema-fixture.json` | 9,403 | `8828a0f0326a` | every `"verdict": "PASS"`, `"overall": "PASS"` |
| `c15-parity-doc-set-equality.txt` | 2,342 | `5d62a9689d47` | set-equality PASS both directions, forbidden-wording empty, exits 0/1 as expected |
| `c16-divergence-review.md` | 15,496 | `f8c77bdc7f50` | 2026-12-17 review at HEAD `c1ec536` (L3); D1/D3/D5 listed as undocumented deviations |

Live re-checks run this capture (read-only, no writes):

```
! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py \
  tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs   # exit 0
! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP' # exit 0
! grep -n 'except ImportError' memdio/core/encoder.py                                                 # exit 0
grep -niE 'approximate[[:space:]]+parity' PARITY.md                                                   # exit 1 (no match)
.venv/bin/python -c "...c15 set-equality snippet..."                                                  # missing: [] / extra: [] / PASS
```

## 3. Row-by-row proposed diff (criteria table, INDEX L11-26)

Format: **row / current text** → **proposed text** — justification (live evidence).

### Header metadata (before the table)

- **L5** — current: "`git ls-files phase5-results` shows only `local-evidence.md` and `INDEX.md`
  committed; c9/c10/c11/c12/c14/c15 are untracked."
  → **Proposed:** "`git ls-files phase5-results` lists 60+ tracked paths: `INDEX.md`,
  `local-evidence.md`, every `c*` evidence file (including c9/c10/c11/c12/c14/c15/c16), the
  `c12-raw-final-s24*` log dirs, and both snapshot trees."
  — `git ls-files phase5-results` output (this capture) includes `c9-no-tolerance-grep.txt`,
  `c10-no-pymc-grep.txt`, `c11-no-conditional-ecc-grep.txt`, `c12-rust-verification-loop.txt`,
  `c14-phase4-schema-fixture.json`, `c15-parity-doc-set-equality.txt`,
  `c16-divergence-review.md`, `c8-native-green-run.txt`, `audit_index.py`, `audit_index_fix.py`.
- **L7 (legend)** — add `**SUPERSEDED** = earlier evidence retained for provenance, not the
  canonical proof`, and drop the `{py}`/`{os}` matrix sentence (no criterion is matrix-shaped:
  `plans/phase5-exit-criteria.md:5-20`).

### Criterion rows

| # | Current (INDEX line) | Proposed |
|---|---|---|
| 1 | `c1-goldens-check.txt` — PRESENT (L11) | Expected file `` `c1-goldens-check-final-s24.txt` ``; PRESENT. Note: two consecutive `--check` runs, both `exit code: 0`, empty diff, `C1-VERDICT=PASS` (file L60-80); `c1-goldens-check.txt` (3,003 B) and `c1-goldens-check-s24.txt` (1,264 B) are **SUPERSEDED**. |
| 2 | `c2-byte_parity-{ubuntu,macos}.txt` — PRESENT (ubuntu), macOS **PENDING** (L12) | Expected file `` `c2-byte-parity-final-s24.txt` ``; PRESENT. Note: criterion 2 is **Local-only** (`plans/phase5-exit-criteria.md:6`), run on Debian at HEAD `64fae9b`; `exit code: 0`, `C2-VERDICT=PASS` (file L58-148). **Delete the macOS-PENDING requirement and the `{os}` filename pattern**; the plain and `-s24` variants are **SUPERSEDED**. |
| 3 | `c3-native-python-byte-parity.txt` — PRESENT (L13) | Expected file `` `c3-native-python-byte-parity-final-s24.txt` ``; PRESENT. 11 passed, `exit code: 0`, `C3-VERDICT=PASS` (file L59-73); keep "must pair with c8 red leg"; `c3-native-python-byte-parity.txt` and `-s24` are **SUPERSEDED**. |
| 4 | unchanged (L14) | unchanged — both files live with the hashes in §2; the Local-only/Debian reasoning still holds. |
| 5 | `c5-determinism-USE_RUST{0,1}-py3…` (16) — **PENDING** (L15) | Expected file `` `c5-codec-determinism-s24.txt` ``; **PRESENT**. `4 passed`, `exit_code=0`, `skip_or_failure_check=PASS`, header (command/cwd/UTC/HEAD/snapshot-manifest sha/host/python/pytest). Local-only per `phase5-exit-criteria.md:9`; the 16-cell pattern is withdrawn. |
| 6 | `c6-loader-contract-…` (16) — **PENDING** (L16) | Expected file `` `c6-loader-pipeline-parity-s24.txt` ``; **PRESENT**. 12 passed, `Exit code: 0`, `0 skipped, 0 failed`, header present. Local-only per `:10`. |
| 7 | `c7-optout-leg-…` (8) — **PENDING** (L17) | Expected file `` `c7-optout-leg-s24.txt` ``; **PRESENT**. 16 passed, `Exit Code: 0`, header incl. HEAD and snapshot manifest sha. Local-only per `:11`; the "cross-reference to c4/c5 USE_RUST=0 cells" note can stay as prose only. |
| 8 | `c8-red-leg-scratch-venv.txt` — PRESENT (L18) | PRESENT, unchanged. **Add** the paired positive run `` `c8-native-green-run.txt` `` (1,212 B; `81 passed`, `# exit: 0`; tracked) to the expected-file cell, because the criterion says "retain the result alongside the successful native run" (`plans/phase5-exit-criteria.md:12`). |
| 9 | **PRESENT, NOT ACCEPTANCE-GRADE** — "wrong command (no inverted `!`, wrong file set)" (L19) | **PRESENT (acceptance-grade)**. The file carries the criterion-9 command verbatim including the inverted `!` and the exact file set (file L2), the scope note (L10-12), tool/host/UTC header (L4-6) and `Exit code: 0`; live re-run this capture exited 0. Delete the "re-run needed" claim. |
| 10 | **PRESENT, INCOMPLETE HEADER** (L20) | **PRESENT**. Header is present (tool version L3, host L4, UTC L5) and the file is tracked, not untracked; exact criterion-10 command (L2), exit 0; live re-run exited 0. |
| 11 | PRESENT, blank notes (L21) | PRESENT; notes: tracked; header + exact criterion-11 command + exit 0; live re-run exited 0. |
| 12 | **PRESENT (fmt/test PASS, clippy/machete/deny BLOCKED)** (L22) | **PRESENT (all five exit 0)**. Refreshed file: `fmt`, `clippy`, `test`, `machete`, `deny` each `exit 0` (L62-67), plus `maturin` and native-parity pytest exit 0, `C12-VERDICT=PASS` (L107); pinned toolchain 1.85.0 and input hashes in the header. Previous canonical preserved as `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` (23,812 B). |
| 13 | CI-ONLY (L23) | unchanged — no CI artifact exists locally; keep the `gh`/REST note. |
| 14 | PRESENT (L24) | PRESENT; notes: tracked; `"overall": "PASS"` with every per-fixture verdict PASS; JSON structure stands in for a text header. |
| 15 | **PRESENT, INCOMPLETE HEADER** (L25) | **PRESENT**. File has tool version/host/UTC (L4-6), both-direction set-equality output with `SET EQUALITY: PASS`, forbidden-wording grep with the expected empty match, exits 0/1 documented; live re-run of the set-equality snippet passed; tracked. |
| 16 | **PENDING** — "Needs rerun after source fixes land" (L26) | **PRESENT, NOT ACCEPTANCE-GRADE (superseded — rerun required)**. `c16-divergence-review.md` exists (15,496 B, sha256 `f8c77bdc…c1da`) but was captured at HEAD `c1ec536` (file L3) and records D1/D3/D5 as undocumented deviations: D3 (file L110) is now closed by the working-tree `ecc_decode` rewrite and D5 (file tail) was re-classified as harness-only/internal surface (`plans/work-p5-c16-d5-export-scope-s27.md`). Rerun against current HEAD/source is required before criterion 16 can be called met. |

## 4. Section-level proposed diffs

| INDEX lines | Current | Proposed |
|---|---|---|
| L30-35 (stale/deprecated) | six `c12-raw-*.txt` files "to be removed or ignored" | Keep them as **STALE** (they are now tracked history), and **add** a retention note naming the canonical raw logs: `c12-raw-final-s24-fix2/{fmt,clippy,test,machete,deny,maturin-develop,pytest-native-parity}.log` + `results.tsv`, `versions.txt`, `input-hashes.txt`, `native-provenance.txt` (cited by the refreshed c12 file, L100-104). Do not delete them. |
| L39-42 (present but needs redo) | c2 macOS missing; c9 wrong command; c10/c15 missing headers | **Empty / delete.** c2 is Local-only and has a final run; c9/c10/c15 are acceptance-formed and their commands re-verified this capture. |
| L44-46 (present but not green) | c12 blocked on clippy/machete/deny | **Delete.** All five tools exit 0 in the refreshed c12 file. |
| L48-55 (missing summary) | "Entirely missing (5): c5, c6, c7, c13, c16"; needs-redo c2/c9/c10/c15; not-green c12; PENDING c5/c6/c7/c9/c16 | "Entirely missing (1): c13 (CI-only, `gh` absent). Evidence present but superseded (1): c16 (rerun required). All other criteria have current Local-only evidence." |
| L57-70 (headers) | ✅ c1,c2,c3,c8,c12; ⚠️ missing c9,c10,c11,c15 | ✅ c1..c12, c14, c15 (all headers present, see §2); ⚠️ c13 (no artifact), c16 (old capture). |
| L72-75 (rerun checklist ref) | one checklist reference | keep, plus add `plans/work-p5-c4-evidence-s24.md` (c4 Local-only decision) as already cited in row 4. |
| L77-83 (next steps) | rerun c5/c6/c7/c9/c16; headers for c10/c15; c13 CI; delete raws; c2 macOS | 1) rerun **c16** against current HEAD and the post-fix `memdio_rs/__init__.py`; 2) capture **c13** where `gh`/REST is available; 3) freeze the s24 evidence set (c1/c2/c3 final, c5/c6/c7, c12) as canonical and demote the plain names to SUPERSEDED; 4) keep the `c12-raw-final-s24*` dirs and the snapshot trees as provenance. |

## 5. Files on disk with no INDEX row (proposed additions)

These are live, tracked, and load-bearing but unlisted:

1. **`c8-native-green-run.txt`** — the successful native run that criterion 8 requires alongside
   the red leg (see row 8 above).
2. **`c12-rust-verification-loop-pre-toolchain-fix-s24.txt`** — explicitly named as the preserved
   previous canonical by the refreshed c12 file (L105-106).
3. **`c12-raw-final-s23/`, `-s23-retry2/`, `-s24/`, `-s24-fix/`, `-s24-fix2/`,
   `-s24-toolchain-fix/`** — raw per-step logs/tsv for the c12 chain (dirs tracked in
   `git ls-files`).
4. **`source-snapshot-s24/`, `source-snapshot-final-s24/`** plus
   `source-snapshot-s24-provenance-amendment-01.{json,sha256}` and
   `source-snapshot-s24-verify-v2.py` — the frozen input snapshots that c1/c2/c3/c5/c6/c7 cite
   (e.g. c5 `snapshot_manifest_sha256=dbaf5a1d…`). Proposed: one "Provenance" subsection listing
   the manifest, its sha256 file, and the verifier.
5. **`audit_index.py`, `audit_index_fix.py`** — tracked audit helpers, not evidence; proposed:
   one line under "tools" so they are not mistaken for criterion proofs.
6. **`local-evidence.md`** — tracked and unlisted; proposed: a first table row or footnote
   stating what it covers (it predates the c-files).

## 6. Residual cautions (not index errors)

- The worktree is dirty (`git status --short`: `decisions.md`, `memdio-issues.md`,
  `memdio-rs/README.md`, `memdio_rs/__init__.py`, `plans/phase5-exception-ledger.md`,
  `status.md` modified). Every s24 evidence file records HEAD `64fae9be…`, not the current HEAD
  `e1b9066…`; the index should say "captured at HEAD 64fae9b on 2026-12-17", so a later reader
  does not assume the evidence covers today's tree.
- c16's source references (`memdia_rs`/`memdio_rs` spellings, `lib.rs` line ranges) reflect the
  `c1ec536` tree; its D3/D5 findings are superseded by later work, not by any index edit.
- c4's row is the only row already correct; it is the model the other rows should follow
  (explicit Local-only decision + true host OS + supersession note).

## 7. Reproduction

```
cd /home/node/work/memdio
git ls-files phase5-results | wc -l        # 60+ tracked paths
ls -l phase5-results | awk '{print $5, $9}' # inventory in §2
sha256sum phase5-results/INDEX.md phase5-results/c*-*-s24*.txt phase5-results/c12-rust-verification-loop.txt
grep -n "C1-VERDICT\|C2-VERDICT\|C3-VERDICT\|C12-VERDICT\|SET EQUALITY\|exit code\|Exit code\|passed" phase5-results/c*-final-s24.txt phase5-results/c?-*s24.txt phase5-results/c12-rust-verification-loop.txt
```

No file in `phase5-results/` and no `INDEX.md` line was modified by this audit.