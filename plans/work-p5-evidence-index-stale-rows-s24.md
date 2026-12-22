# P5 evidence INDEX stale rows — live check (s24)

**Task:** read `plans/work-p5-index-root-inventory-check-fix-s24.md` if present (else
`plans/work-p5-index-root-inventory-check-s24.md`) and `phase5-results/INDEX.md`; detail each stale
INDEX claim (C5/C6/C7, truncated C16, etc.) with live evidence presence and exact lines.

**Mode:** READ-ONLY. Only this report file was written; no source, evidence, INDEX, plan or
decision edit; no Git mutation; no benchmark; no network or credential action.

**Capture:** 2026-12-17T10:02:50Z · **Branch:** `phase5-parity` · **HEAD:**
`868db9a350eadbe6fe4273daa852280d3b9c4669`.
**Sources read:** `plans/work-p5-index-root-inventory-check-fix-s24.md` is **absent**; read the
existing `plans/work-p5-index-root-inventory-check-s24.md` and its review
`plans/review-work-p5-index-root-inventory-check-s24.md` for context. Target is
`phase5-results/INDEX.md` (83 lines, 8,095 B at capture). Paths below are repo-relative unless
prefixed `plans/`.

**Concurrency caveat:** counts are point-in-time in a shared worktree; re-check after any later
commit. Live root census at capture: `phase5-results/` has **45 top-level entries (37 files, 8
directories)**, all 37 root files tracked, 0 root files ignored; `git ls-files phase5-results`
reports 2,310 tracked paths (includes snapshot trees).

---

## 1. Stale-claim summary table

| INDEX claim lines | Stale claim | Live fact |
|---|---|---|
| L15, L50, L55, L79 | C5 **PENDING** / **entirely missing**; expected 16 matrix files | `phase5-results/c5-codec-determinism-s24.txt` exists, tracked, header + `exit_code=0` |
| L16, L50, L55, L79 | C6 **PENDING** / **entirely missing**; expected 16 matrix files | `phase5-results/c6-loader-pipeline-parity-s24.txt` exists, tracked, header + `Exit code: 0` |
| L17, L50, L55, L79 | C7 **PENDING** / **entirely missing**; expected 8 matrix files | `phase5-results/c7-optout-leg-s24.txt` exists, tracked, header + `Exit Code: 0` |
| L19, L40, L51, L55, L66, L79 | C9 wrong command / no inverted `!` / untracked / no header | `c9-no-tolerance-grep.txt` has `! grep -rnE ...`, command/tool/host/UTC header, `Exit code: 0`; tracked |
| L20, L41, L51, L67, L80 | C10 incomplete header / untracked / missing tool-host-UTC | `c10-no-pymc-grep.txt` has exact command, tool, Host OS, UTC, `Exit code: 0`; tracked |
| L21, L68 | C11 "No header (untracked)" | `c11-no-conditional-ecc-grep.txt` has tool, Host OS, UTC, exit 0; tracked |
| L22, L30-35, L46, L52, L63, L82 | C12 clippy/machete/deny BLOCKED; old raw files to delete | Current canonical `c12-rust-verification-loop.txt` records all five required tool exits **0** and `C12-VERDICT=PASS`; raw logs are historical |
| L25, L42, L51, L70, L80 | C15 incomplete header / untracked | `c15-parity-doc-set-equality.txt` has command, tool, Host OS, UTC, exit codes, verdict PASS; tracked |
| L26, L50, L55, L79 | C16 **PENDING** / **entirely missing** | `c16-divergence-review.md` exists (15,496 B) but is **truncated** at unterminated L244; clean-pass hold remains |
| L23, L50, L54, L81 | C13 CI-ONLY / missing JSON | expected `c13-parity-ci-run.json` and `ci/<run-id>/matrix-jobs.json` absent; CI-only hold is accurate |
| L5 | only `local-evidence.md` and `INDEX.md` tracked; c9/c10/c11/c12/c14/c15 untracked | all 37 root files tracked; 2,310 tracked paths under `phase5-results/` |
| L53 (C8) | C8 listed as **Partial** despite L18 PRESENT | `c8-red-leg-scratch-venv.txt` records red exits 1 + `NativeExtensionRequired`, negative control 0, green 11 passed |
| L12, L39, L53, L83 (C2) | macOS file missing | verified absent; not a "missing header" defect (see §3) |

---

## 2. Detail by criterion

### C5 — determinism

**INDEX claims:** L15 `| 5 | Determinism | c5-determinism-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt (16) | **PENDING** |`;
L50 `Entirely missing (5): c5, c6, c7, c13, c16`; L55 `PENDING rerun after source fixes: c5, c6, c7, c9, c16`;
L79 `Regenerate c5, c6, c7, c9, c16`.

**Live evidence:** `phase5-results/c5-codec-determinism-s24.txt` (19 lines, 858 B, tracked):
- L1 command `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py`
- L3-L5 UTC `2026-12-17T06:50:49Z..06:50:52Z`, HEAD `64fae9b...`; L8-L11 host/python/pytest versions
- L16 `4 passed in 2.42s`; L18 `exit_code=0`; L19 `skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)`.
- The 16 expected matrix filenames are absent; the live file uses a new single-file name.
**Assessment:** presence/PENDING/entirely-missing claims stale; criterion acceptance is a separate
governance determination.

### C6 — loader contract

**INDEX claims:** L16 expected `c6-loader-contract-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` (16), **PENDING**; same summary lines L50/L55/L79.

**Live evidence:** `phase5-results/c6-loader-pipeline-parity-s24.txt` (24 lines, 1,895 B, tracked):
- L4 command `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py`
- L5-L13 working dir, UTC `07:14:38Z..07:14:50Z`, HEAD, manifest sha, Python/Pytest/Host OS
- L20 `12 passed in 11.59s`; L23 `Exit code: 0`; L24 `0 skipped, 0 failed`.
- Expected 16 matrix names absent; live file is a single named evidence file.
**Assessment:** stale PENDING/entirely-missing claims; presence confirmed.

### C7 — opt-out leg

**INDEX claims:** L17 expected `c7-optout-leg-USE_RUST0-py3{11,12,13,14}-{ubuntu,macos}.txt` (8), **PENDING**; same summary lines.

**Live evidence:** `phase5-results/c7-optout-leg-s24.txt` (16 lines, 1,256 B, tracked):
- L1 command `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py`
- L2-L6 versions, host, UTC `Thu Dec 17 06:51:07 UTC 2026`, HEAD, manifest sha
- L14 `16 passed in 14.72s`; L16 `Exit Code: 0`.
**Assessment:** stale PENDING/entirely-missing claims; presence confirmed.

### C9 — no numeric tolerance

**INDEX claims:** L19 `PRESENT, NOT ACCEPTANCE-GRADE` / "does not have inverted `!`"; L40 "Wrong command (no inverted `!`, wrong file set). Needs rerun"; L51; L55; L66 "No header (untracked)"; L79.

**Live evidence:** `phase5-results/c9-no-tolerance-grep.txt` (13 lines, 720 B, tracked):
- L2 `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs`
- L3-L5 tool version (`grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release`), Host OS Debian 12, UTC `2026-12-16T18:45:09Z`
- L7-L9 scope statement; L11 `Exit code: 0 (expected: inverted grep found no matches)`; L13 empty output.
**Assessment:** wrong-command/no-`!`/no-header/untracked claims stale; file is tracked and has the
requested fields. Acceptance verdict is not asserted here.

### C10 — no `_PyMC` authority

**INDEX claims:** L20 `PRESENT, INCOMPLETE HEADER` / "Untracked ... Missing tool version/host/UTC"; L41; L51; L67 "No header (untracked)"; L80 "Update c10 and c15 with proper headers".

**Live evidence:** `phase5-results/c10-no-pymc-grep.txt` (9 lines, 447 B, tracked):
- L2 `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'`
- L3 `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release ...`
- L4 `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64`
- L5 `UTC timestamp: 2026-12-16T18:45:09Z`; L7 `Exit code: 0`; L9 empty output.
**Assessment:** incomplete-header and untracked claims stale; header fields present.

### C11 — no conditional ECC path

**INDEX claims:** L21 `PRESENT`; L68 `- c11: No header (untracked)`.

**Live evidence:** `phase5-results/c11-no-conditional-ecc-grep.txt` (9 lines, 399 B, tracked):
- L2 `! grep -n 'except ImportError' memdio/core/encoder.py`
- L3-L5 tool, Host OS, UTC `2026-12-16T18:45:09Z`; L7 `Exit code: 0`; L9 empty output.
**Assessment:** L68 no-header/untracked claim stale; file tracked with header.

### C12 — Rust verification loop

**INDEX claims:** L22 `PRESENT (fmt/test PASS, clippy/machete/deny BLOCKED)` and "tools not installed - criterion requires all five exit 0"; L46 and L52 repeat fmt/test PASS and clippy/machete/deny BLOCKED; L63 claims proper header; L30-L35 list root `c12-raw-*.txt` as stale files "to be removed or ignored"; L82 "Delete `c12-raw-*.txt` files".

**Live evidence (current canonical):** `phase5-results/c12-rust-verification-loop.txt` (107 lines, 6,875 B, tracked):
- L1 `# CRITERION-12 RUST VERIFICATION LOOP — REFRESHED 2026-12-17 (session 24, toolchain fix)`
- L7 toolchain pin `channel = "1.85.0"`; L39-L46 versions `rustc 1.85.0`, `cargo 1.85.0`, `rustfmt 1.8.0`, `clippy 0.1.85`, `cargo-machete 0.10.1`, `cargo-deny 0.22.3`, `maturin 1.16.0`
- L63 `fmt ... exit 0`; L64 `clippy ... exit 0`; L65 `test ... exit 0`; L66 `machete ... exit 0`; L67 `deny ... exit 0`; L68 `maturin ... exit 0`; L69 `pytest ... exit 0`
- L99 raw logs cited at `c12-raw-final-s24-fix2/{fmt,clippy,test,machete,deny,maturin-develop,pytest-native-parity}.log` + `results.tsv`, etc.
- L101-L102 preserves previous canonical `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` (23,812 B, 1.100.1 toolchain); L107 `# C12-VERDICT=PASS`.
- Raw confirmation: `c12-raw-final-s24-fix2/results.tsv` L1-L5 = fmt/clippy/test/machete/deny all `0` (L6 maturin 0, L7 pytest 0); `c12-raw-final-s24-toolchain-fix/results.tsv` L1-L5 likewise all `0`.
- Historical immutable evidence: `c12-raw-final-s24/versions.txt` L7-L8 record `rustc 1.100.1` / `cargo 1.100.1`; root `c12-raw-versions.txt` L3/L6 record `1.79.0`; root raw file sizes match INDEX L30-L35 (299/740/3601/442/25155/835 B).

**Assessment:** BLOCKED/tools-not-installed claims are stale for the current canonical evidence; all
five required exits are 0 in the refreshed run. The historical 1.100.1/1.79.0 logs should remain
immutable historical evidence — do not rewrite them to show 1.85.0 and do not delete them as an
immediate action; INDEX labels/notes can be updated only under separate authorization.

### C13 — CI parity matrix green

**INDEX claims:** L23 `CI-ONLY`; L50 includes c13 in entirely missing; L54 CI-ONLY needs `gh`; L81 CI access.

**Live evidence:** `find phase5-results -maxdepth 2 -iname '*c13*'` returns none; `phase5-results/c13-parity-ci-run.json` absent; no `phase5-results/ci/` root directory; root entries confirm no c13 JSON. **Assessment:** these claims remain consistent; C13 hold stays CI-only.

### C15 — docs/test filename set equality

**INDEX claims:** L25 `PRESENT, INCOMPLETE HEADER` / "Untracked ... Missing tool version/host/UTC header"; L42; L51; L70 "No header (untracked)"; L80 "Update c10 and c15 with proper headers".

**Live evidence:** `phase5-results/c15-parity-doc-set-equality.txt` (41 lines, 2,342 B, tracked):
- L1-L2 exact command 1; L21 exact command 2 ("forbidden wording check"); L23 tool version (`Python 3.11.2`, `grep 3.8`, `bash 5.2.15`); L24 Host OS Debian 12; L25 UTC `2026-12-16T18:45:12Z`
- L33 `SET EQUALITY: PASS`; L34 `Exit code 1: 0`; L36-L38 forbidden-wording output empty, `Exit code 2: 1 (grep no-match, expected ...)`; L40-L41 `Verdict: PASS ...`.
**Assessment:** incomplete-header/untracked claims stale; file tracked and header complete.

### C16 — no divergent shipped path / exception (truncated review)

**INDEX claims:** L26 `| 16 | ... | c16-divergence-review.md | **PENDING** | Manual review ... Needs rerun after source fixes land. |`;
L50 lists c16 in `Entirely missing (5)`; L55 lists c16 in `PENDING rerun after source fixes`.

**Live evidence:** `phase5-results/c16-divergence-review.md` exists, tracked, **15,496 bytes**, SHA-256 `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`, **244 lines** (`splitlines()`; 243 newline-terminated lines plus 1 unterminated final line), **no trailing newline**, last byte `[`, last 80 bytes ending
`` `memdia-rs/src/lib.rs:641-735` (`#[ ``.
- L1 title `# CRITERION-16 DIVERGENCE REVIEW — Python fallback vs Rust native`; L3 header records `HEAD c1ec536` (historical capture).
- L238-L240 verdict text on D3/D4; L242 `### D5 — ... **UNDOCUMENTED-DEVIATION ...**`; L243 blank; L244 truncated fragment `memdia-rs/src/lib.rs:641-735` (`#[`.
- No second/complete c16 file exists (`*c16*` glob returns only this file).

**Assessment:** "entirely missing"/PENDING-as-absent claims are stale because a file is present;
however the file is **truncated mid-sentence at L244**, records an older HEAD, and its D3/D5
content is not a clean pass — C16's clean-evidence/acceptance hold remains open. Presence does not
equal acceptance.

### C8 — red leg (INDEX L53 inconsistency)

**INDEX claims:** L18 `PRESENT`; L53 `Partial: ... c8 (verify native-import failure & nonzero exit - verified in rerun)`.

**Live evidence:** `phase5-results/c8-red-leg-scratch-venv.txt` (634 lines, 35,134 B, tracked):
- L1 UTC `2026-12-17T03:44:22Z`; L2 `CRITERION 8 RED-LEG EVIDENCE`; L18 Host OS; L19 HEAD `64fae9b...`
- L618 `red_full_rc=1`; L619 `red_single_rc=1`; L620 `neg_rc=0`; L621 `green_rc=0`
- L622-L626 grep PASS `NativeExtensionRequired`, `compiled memdio_rs_native extension not found`, `ERROR at setup ...`; L629 `11 passed`.
**Assessment:** L53's "Partial ... verify ..." status is stale/inconsistent with L18 and the live
red-leg evidence; red failure and nonzero exits are recorded.

### C2 — Rust byte parity / macOS

**INDEX claims:** L12 `PRESENT (ubuntu)` / `macOS file PENDING`; L39 `c2: macOS file missing (needs macOS run or skip in rerun checklist)`; L53 `Partial: c2 (ubuntu only)`; L83 `macOS run for c2`.

**Live evidence:** `phase5-results/c2-byte_parity-ubuntu.txt` exists (92 lines, 4,538 B; header L1-L6, L31 `Exit code: 0 -> PASS`); no `c2-byte_parity-macos.txt` exists anywhere in `phase5-results/` (top-level `*c2*` yields only ubuntu + `c2-byte-parity-s24.txt` + `c2-byte-parity-final-s24.txt`). The s24/final-s24 files are Linux reruns with complete headers (`c2-byte-parity-final-s24.txt` L1-L14 header/OS/UTC, L58-L60 UTC/exit 0, L148 `C2-VERDICT=PASS`).
**Assessment:** the macOS evidence file is genuinely **absent**; INDEX's "macOS file missing" is
accurate and must not be described as a "missing header" (work source L154-L155 wording was
incorrect). Do not claim a macOS file with a header defect.

---

## 3. Other stale INDEX statements

- **L5 tracking paragraph:** says `git ls-files phase5-results` shows only `local-evidence.md` and
  `INDEX.md` committed and c9/c10/c11/c12/c14/c15 untracked. Live: **all 37 root files tracked**
  (`git ls-files phase5-results` root paths 37/37; 2,310 total tracked paths including snapshot
  trees), 0 untracked root files, 0 ignored root names. Stale/wrong at capture.
- **L28-L35 "Stale / deprecated files (to be removed or ignored)" and L82 delete instruction:**
  the six root `c12-raw-*.txt` files exist at the listed sizes, but the "remove/delete" framing is
  stale and unsafe relative to evidence policy: they are historical raw output and should remain
  immutable/historical (labelled superseded), while the refreshed canonical file is
  `c12-rust-verification-loop.txt` (see C12). No deletion or rewrite was performed or recommended
  as an immediate action.
- **L50 "Entirely missing (5): c5, c6, c7, c13, c16":** only c13 is absent; c5/c6/c7/c16 exist
  (C16 truncated). **L55 "PENDING rerun after source fixes: c5, c6, c7, c9, c16":** all five
  files exist now; whether each meets acceptance is a separate gate.
- **L79-L80 next steps:** "Rerun ... c5, c6, c7, c9, c16" and "Add headers c10/c15" no longer
  describe the current presence/header state; any INDEX update is separately authorized.
- **Row consistency retained:** C1, C3, C4, C13 and C14 rows match live presence/naming at capture
  (C4 has both `c4-codec-matrix-local-debian-py3.11-USE_RUST{0,1}.txt`, 2,818/2,817 B); no stale
  claim found there. Absence of `c13-parity-ci-run.json` and CI-only hold confirmed.

---

## 4. Read-only statement and files

| Path | Use |
|---|---|
| `plans/work-p5-evidence-index-stale-rows-s24.md` | This report (only file written) |
| `plans/work-p5-index-root-inventory-check-s24.md` | Existing work note read (fix file absent) |
| `plans/review-work-p5-index-root-inventory-check-s24.md` | Review context read only |
| `phase5-results/INDEX.md` | Target INDEX (83 lines, 8,095 B) read only |
| `phase5-results/c5-codec-determinism-s24.txt`, `c6-loader-pipeline-parity-s24.txt`, `c7-optout-leg-s24.txt`, `c9-no-tolerance-grep.txt`, `c10-no-pymc-grep.txt`, `c11-no-conditional-ecc-grep.txt`, `c15-parity-doc-set-equality.txt` | Live evidence read only |
| `phase5-results/c12-rust-verification-loop.txt`, `c12-raw-final-s24-fix2/results.tsv`, `c12-raw-final-s24-toolchain-fix/results.tsv`, `c12-raw-final-s24/versions.txt`, `c12-raw-versions.txt` | C12 live/historical evidence read only |
| `phase5-results/c16-divergence-review.md` | Truncated C16 review read only |
| `phase5-results/c8-red-leg-scratch-venv.txt`, `c2-byte_parity-ubuntu.txt`, `c2-byte-parity-final-s24.txt`, `c4-codec-matrix-local-debian-py3.11-USE_RUST0/1.txt` | C8/C2/C4 live evidence read only |

Read-only: no source/evidence/INDEX/plan/config edit, no Git mutation, no benchmark, no network or
credential action. Only this report file was written.
