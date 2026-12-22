# Phase 5 Evidence Gap Table (s24 FIX2)

**Date:** 2026-12-17 UTC · **Branch:** `phase5-parity` @ `64fae9be3e4e729893fcbe87dc66d3e42e71062e`
**Mode:** READ-ONLY audit. No source edit, no file move, no Git mutation, no benchmark. Only this
report file was written; all evidence was re-read live.

**Task:** correct `plans/work-p5-gap-table-fix-s24.md` against all six defects in
`plans/review-p5-gap-table-fix-s24.md` (CHANGES_REQUESTED), restoring the accurate detail the fix
dropped. This file supersedes the s24 fix; the original `plans/work-p5-gap-table-s24.md` and the fix
are retained as historical captures.

**Note on review provenance:** no `plans/review-p5-gap-table-s24.md` exists; the cited review is a
self-directed revision (per the review's own header). §2–§7 below are the corrected, live-verified
table.

---

## 0. Review defect → correction map

| review defect | correction here |
|---|---|
| 1 — stale "C10/C11/C15 missing header" | §2 rows 10/11/15, §3.2 (bucket now **empty**), §5 |
| 2 — C8/C12 wrongly named as mismatches; wrong referent "exit-criteria pattern" | §2 rows 5–8/12, §3.4 (only c5/c6/c7), §4 (8/12 naming marks removed) |
| 3 — "13/16 pass" contradicts 14 ✅ rows | §4 "14/16 … 1 CI-only, 1 pending" with caveats |
| 4 — C16 wrongly "entirely missing"; nuance dropped | §3.1 split "Missing (1): c13" + "Pending (1): c16"; §2 row 16 |
| 5 — row-10 mojibake in Fails column | §4 row 10 uses ❌ like every other row |
| 6 — dropped c12 warnings/counts/c9 scope/c14 detail/grounding/header section | §2 rows 4/5/6/7/9/12/14, §5 (restored), §7 (restored) |

---

## 1. Live-verified facts underpinning the corrections

All items below were re-read from `phase5-results/` during this audit:

- **c10** (`c10-no-pymc-grep.txt` L1–7), **c11** (`c11-no-conditional-ecc-grep.txt` L1–7),
  **c15** (`c15-parity-doc-set-equality.txt` L23–25), and **c9** (`c9-no-tolerance-grep.txt` L1–11)
  each carry `Exact command` + `Tool version: grep (GNU grep) 3.8` + `Host OS: Debian GNU/Linux 12
  (bookworm)` + `UTC timestamp: 2026-12-16T18:45:09Z` (c15 `18:45:12Z`) + exit code. Their mtimes
  predate both the original and the fix table — the "missing header" claim was stale even in the
  original.
- **c16** (`c16-divergence-review.md`) exists: **243 lines / 15,496 bytes**, with D1–D5 analysis and
  per-deviation verdicts (D2 APPROVED class N1, D3/D4 severe undocumented deviations, D5
  intentional; D4 later rescinded per the H8 diff). It is a completed manual review with a
  deviation register, pending rerun after source fixes — not a missing file.
- **S3 naming** (`plans/phase5-ci-evidence-plan.md`, criterion rows): `c8-red-leg-scratch-venv.txt`
  and `c12-rust-verification-loop.txt` are **exactly** the expected names. Only c5/c6/c7 use
  `-s24` names that differ from S3's generic `c5-determinism-…`, `c6-loader-contract-…`,
  `c7-optout-leg-…`. The **exit criteria name no evidence files at all**, so the correct referent
  is S3, not "exit-criteria pattern".
- **c12** (`c12-rust-verification-loop.txt` L63–67, L83): five steps fmt/clippy/test/machete/deny
  all `exit 0`, 29+72+5+8+1 = 115 tests, but `deny` reports "3 non-fatal license-not-encountered
  warnings for 0BSD/Unlicense/Zlib allowances" — c12 is exit-0 green with warnings, not fully clean.
- **Counts:** c4 both legs `12 passed / 0 failed / 0 skipped / 0 errored`; c5 `4 passed`, c6
  `12 passed`, c7 `16 passed` (all with `0 skipped, 0 failed`).
- **c9 scope:** excludes `tests/test_rust_dsp_cross_language.py` per the 2026-12-13 supervisor
  decision recorded in `decisions.md` (verbatim in the file at L7–9).
- **c14:** 4 fixtures × 7 checks each, all `PASS` — checks are `accuracy.python.status`,
  `accuracy.rust.status`, `accuracy.wrong_fraction_max == 0.0`, `accuracy.known_divergences == []`,
  `accuracy.python.decode_errors_total == 0`, `accuracy.rust.decode_errors_total == 0`, and "no
  flat `accuracy.decode_errors_total` field"; `cli_subcommand_check` and each fixture verdict PASS.

---

## 2. Corrected Detailed Gap Table

Legend: ✅ present/verified · ⚠️ caveat/pending · ❌ absent/not verified. "Naming" notes refer to
`plans/phase5-ci-evidence-plan.md` **S3**, not to the exit criteria (which name no files).

| # | Criterion (short) | Required Proof | Evidence File | Exists | Passes Verified | Gaps / Notes (corrected) |
|---|---|---|---|---:|---:|---|
| **1** | Golden vectors stable | `python memdio-rs/tests/gen_parity_goldens.py --check` exits 0. | `c1-goldens-check.txt` | ✅ | ✅ | Full evidence header (host OS, UTC, tool versions, command, working dir, exit code). Exit 0, `--check OK: no drift`. |
| **2** | Rust byte parity (Ubuntu) | `(cd memdio-rs && cargo test --locked --test byte_parity)` exits 0. | `c2-byte_parity-ubuntu.txt` | ✅ | ✅ | Full header; exit 0, 72 passed. **Partial:** macOS file missing (PENDING). |
| **3** | Native/Python byte parity + guards | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` exits 0. | `c3-native-python-byte-parity.txt` | ✅ | ✅ | Full header + environment preconditions; exit 0, 11 passed. Native extension built with `maturin develop --locked`. |
| **4** | Codec matrix (norm pin + MC3M) | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` exits 0. | `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt`<br>`c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | ✅ | ✅ | Local-only Debian evidence (supervisor decision s24). Both legs exit 0, **12 passed / 0 skipped / 0 failed**; full header. Supersedes the 16-cell matrix plan. See `plans/work-p5-c4-evidence-s24.md`. |
| **5** | Determinism | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0. | `c5-codec-determinism-s24.txt` | ✅ | ✅ | Full header + snapshot manifest SHA-256; **4 passed / 0 skipped / 0 failed**. **S3 naming gap:** `-s24` name vs S3's `c5-determinism-USE_RUST{0,1}-py3<minor>-<os>.txt` (local-only Debian). |
| **6** | Loader contract | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` exits 0. | `c6-loader-pipeline-parity-s24.txt` | ✅ | ✅ | Full header; **12 passed / 0 skipped / 0 failed**. **S3 naming gap:** `-s24` name vs S3's `c6-loader-contract-USE_RUST{0,1}-py3<minor>-<os>.txt`. |
| **7** | Opt-out leg | `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` exits 0. | `c7-optout-leg-s24.txt` | ✅ | ✅ | Full header; **16 passed / 0 skipped / 0 failed**. **S3 naming gap:** `-s24` name vs S3's `c7-optout-leg-USE_RUST0-py3<minor>-<os>.txt`. |
| **8** | Red leg without wheel | Run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in scratch venv without wheel; require nonzero exit and retain result. | `c8-red-leg-scratch-venv.txt` | ✅ | ✅ | Full header incl. scratch setup; native-import failure AND `exit: 1` confirmed. Paired with c3. **Name matches S3 exactly — no naming gap.** |
| **9** | No numeric tolerance | `! grep -rnE 'pytest\.approx\|max_diff *<\|1e-[0-9]' …` exits 0. | `c9-no-tolerance-grep.txt` | ✅ | ✅ | Full header; exit 0, empty match set. **Scope:** verbatim criterion-9 file set; excludes `tests/test_rust_dsp_cross_language.py` per the 2026-12-13 supervisor decision. |
| **10** | No `_PyMC` framing authority | `! grep -rn '_PyMC' … \| grep -v 'DSP'` exits 0. | `c10-no-pymc-grep.txt` | ✅ | ✅ | **Full header present** (exact command, `grep 3.8`, Debian 12, `2026-12-16T18:45:09Z`, exit 0). No gap. |
| **11** | No conditional ECC path | `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0; parity tests above pass. | `c11-no-conditional-ecc-grep.txt` | ✅ | ✅ | **Full header present** (exact command, `grep 3.8`, Debian 12, `2026-12-16T18:45:09Z`, exit 0). No gap. |
| **12** | Rust verification loop | `(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check)` exits 0. | `c12-rust-verification-loop.txt` | ✅ | ✅ | Full header; all five steps `exit 0`, **29+72+5+8+1 = 115 tests**. **Caveat:** `cargo deny check` carries **3 non-fatal license-not-encountered warnings** (0BSD/Unlicense/Zlib allowances) — exit 0 but not warning-free. Name matches S3 exactly — no naming gap. |
| **13** | CI parity matrix green | `.github/workflows/parity.yml` matrix + `gh run list --workflow=parity.yml --limit 1` success. | `c13-parity-ci-run.json` | ❌ | ❌ | **CI-ONLY.** File missing; requires GitHub REST access and a CI runner. See `plans/work-p5-c13-access-s23.md`. |
| **14** | Phase 4 schema compatible | Verify no `aggregate` CLI subcommand; `run_repeats.aggregate(round_docs)` requires 7 checks PASS. | `c14-phase4-schema-fixture.json` | ✅ | ✅ | Full JSON header (fixture paths, checks, verdicts). **4 fixtures × 7 checks, all PASS:** `accuracy.python.status`, `accuracy.rust.status`, `wrong_fraction_max == 0.0`, `known_divergences == []`, `python/rust.decode_errors_total == 0`, no flat `accuracy.decode_errors_total`. `cli_subcommand_check` PASS. No gap. |
| **15** | Docs/test filename set equality | Set equality `PARITY.md` ↔ `tests/test_*parity*.py`; no "approximate parity" wording. | `c15-parity-doc-set-equality.txt` | ✅ | ✅ | **Full header present** (exact commands, `Python 3.11.2`/`grep 3.8`, Debian 12, `2026-12-16T18:45:12Z`). `SET EQUALITY: PASS` + empty forbidden-wording grep. No gap. |
| **16** | No divergent shipped path / exception | Manual code-path review; every intentional deviation has an approved `decisions.md` entry. | `c16-divergence-review.md` | ✅ | ⚠️ | Full header. **Manual review completed with deviation register** (243 lines; D1–D5 with per-deviation verdicts). **PENDING rerun after source fixes land** (per INDEX.md). |

---

## 3. Summary of Gaps (corrected)

### 3.1 Entirely Missing (1) + Pending Status (1)

- **Missing — C13:** `c13-parity-ci-run.json` — **CI-ONLY**; requires `gh` on a machine that can run
  `parity.yml`.
- **Pending — C16:** `c16-divergence-review.md` **exists** (243 lines, 15,496 B) with D1–D5 analysis
  and per-deviation verdicts (D2 APPROVED N1; D3/D4 severe; D5 intentional; D4 rescinded per H8).
  The review itself is complete; only the **rerun after source fixes land** is pending. It is not a
  missing file.

### 3.2 Present But Incomplete Header (0) — empty

No file is missing a header. c9, c10, c11 and c15 were each re-verified to carry exact command,
tool version, host OS, UTC timestamp and exit code (§1). The original/fix claim for c10/c11/c15 was
stale. If a future file lacks a specific S3 field, re-scope this bucket to that exact field rather
than the blanket claim.

### 3.3 Partial / Caveated (2)

- **C2:** macOS evidence file missing; Ubuntu passes (72 passed).
- **C12:** all five steps exit 0 (115 tests) but `cargo deny check` has 3 non-fatal license
  warnings — exit-0 green with warnings, not fully clean.

### 3.4 Naming Mismatches vs S3 (3)

Only c5/c6/c7 use s24-specific names that differ from S3:
- **C5:** `c5-codec-determinism-s24.txt` vs `c5-determinism-…`
- **C6:** `c6-loader-pipeline-parity-s24.txt` vs `c6-loader-contract-…`
- **C7:** `c7-optout-leg-s24.txt` vs `c7-optout-leg-USE_RUST0-…`

**C8 and C12 are excluded** — their names match S3 exactly. The referent is
`plans/phase5-ci-evidence-plan.md` S3, not the exit criteria (which name no evidence files).

### 3.5 CI-Only (1)

- **C13:** as in §3.1 — the one criterion whose proof is produced by CI.

---

## 4. Exit Criteria Verification Summary (corrected)

| Criterion | Passes | Fails | Partial | CI-Only | Pending |
|---|:---:|:---:|:---:|:---:|:---:|
| 1 | ✅ | ❌ | — | — | — |
| 2 | ✅ | ❌ | ⚠️ macOS missing | — | — |
| 3 | ✅ | ❌ | — | — | — |
| 4 | ✅ | ❌ | — | — | — |
| 5 | ✅ | ❌ | — | — | ⚠️ S3 naming |
| 6 | ✅ | ❌ | — | — | ⚠️ S3 naming |
| 7 | ✅ | ❌ | — | — | ⚠️ S3 naming |
| 8 | ✅ | ❌ | — | — | — |
| 9 | ✅ | ❌ | — | — | — |
| 10 | ✅ | ❌ | — | — | — |
| 11 | ✅ | ❌ | — | — | — |
| 12 | ✅ | ❌ | ⚠️ 3 non-fatal license warnings | — | — |
| 13 | — | — | — | ❌ | ❌ File missing |
| 14 | ✅ | ❌ | — | — | — |
| 15 | ✅ | ❌ | — | — | — |
| 16 | — | — | — | — | ⚠️ Review done; rerun pending |

**Overall (reproducible from this table):** **14/16 criteria have ✅ in the Passes column**
(criteria 1–12, 14, 15), **1 is CI-only (13)**, **1 is pending (16)** — 14 + 1 + 1 = 16. The 14
✅ are qualified by the row-2 macOS partial and the row-12 non-fatal license warnings; they are not
unconditional passes. Rows 10/11/15 no longer show a "missing header" mark (headers exist), and
rows 8/12 no longer show a "naming mismatch" mark (names match S3).

---

## 5. Evidence Header Compliance (restored)

Per `plans/phase5-ci-evidence-plan.md` S3, an evidence file must include: **Host OS**, **UTC
timestamp** (start and end), **Tool versions**, **Exact command** (verbatim), **Working directory**,
and **Exit code**.

### 5.1 Compliant (11)

✅ **c1** — all six fields · ✅ **c2** — all six · ✅ **c3** — all six + environment preconditions ·
✅ **c4** — all six (Host OS stated as Debian, never "ubuntu") · ✅ **c8** — all six + scratch setup ·
✅ **c9** — all six + scope note · ✅ **c10** — all six · ✅ **c11** — all six · ✅ **c12** — all six
+ per-step summary and tool-versions section · ✅ **c14** — JSON with fixture paths, checks,
verdicts (sufficient) · ✅ **c15** — all six.

**c16** — Markdown review with its own header/context (manual-review format); **c13** — absent
(CI-only), header not applicable.

### 5.2 Incompliant (0)

None. The earlier c9/c10/c11/c15 "missing header" classification was incorrect (§1, §3.2).

---

## 6. Action Items (corrected)

1. **(Required)** Run criterion 2 on macOS — or record an authorized exception — to close the
   only partial pass.
2. **(Required)** Capture CI parity matrix evidence for c13 via `gh run list --workflow=parity.yml
   --limit 1` and `gh run view <id> --json jobs,conclusion` on an authorized machine.
   See `plans/work-p5-c13-access-s23.md`.
3. **(Required)** Rerun the c16 divergence review after source fixes land (per INDEX.md); the
   existing D1–D5 register stands until then.
4. **(Naming, optional)** For S3 consistency only: rename `c5-codec-determinism-s24.txt` →
   `c5-codec-determinism-local-debian-s24.txt`, `c6-loader-pipeline-parity-s24.txt` →
   `c6-loader-pipeline-parity-local-debian-s24.txt`, `c7-optout-leg-s24.txt` →
   `c7-optout-leg-local-debian-s24.txt`; **do not rename c8 or c12**.
5. **(Optional)** Address the 3 non-fatal `cargo deny check` license warnings (0BSD/Unlicense/Zlib).
6. **Removed from action items:** "add evidence headers to c10/c11/c15" — their headers already
   exist and are complete; re-scope only if a specific S3 field is later found missing.

---

## 7. Grounding (restored)

- **Exit criteria source:** `plans/phase5-exit-criteria.md` — all 16 criteria, exact commands,
  expected behavior, and no evidence-file naming.
- **Evidence naming source:** `plans/phase5-ci-evidence-plan.md` S3 criterion rows — authoritative
  file names (in particular c8 `c8-red-leg-scratch-venv.txt` and c12
  `c12-rust-verification-loop.txt` are the expected names).
- **Evidence files source:** `phase5-results/` — all criterion 1–16 files re-read live for this
  correction (headers, exit codes, test counts, c12 warnings, c14 checks, c16 D1–D5).
- **INDEX.md source:** `phase5-results/INDEX.md` — status summary, gaps, stale-file notes, and the
  c16 pending-rerun marker.
- **s24 decision source:** `plans/work-p5-c4-evidence-s24.md` — criterion 4 local-only Debian
  evidence decision.
- **Supervisor decisions source:** `decisions.md` — criterion 9 scope exclusion (2026-12-13) and
  criterion 12 toolchain exception (vote v1797491336).
- **Audit performed:** read-only; no source/edit/move/Git-mutating command; no benchmark.

---

## 8. Limitations

- Counts and file presence are capture-time (2026-12-17) and drift as agents write evidence; the
  commands and live files, not the table's numbers, are authoritative. Re-read before any exit
  decision.
- "✅ Passes" means the recorded evidence shows the criterion's command exited as required; it is
  not a claim that the absolute link/clean gate is green (that gate is tracked separately and
  remains open).
- c16's existing D1–D5 register is a completed manual review; "pending" refers only to the required
  rerun after source fixes land, not to missing content.
- This report is a read-only documentation correction; it does not execute criteria, add headers,
  rename files, or change any gate.

---

*Prepared for P5-GAP-TABLE-FIX2 (s24). Read-only: no source edits, no Git mutations.*
