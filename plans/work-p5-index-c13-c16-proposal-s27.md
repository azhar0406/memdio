# P5 INDEX row proposal for C16 and C13 (s27) — read-only

**Mode:** proposal only. `phase5-results/INDEX.md` was **not** edited; no source, evidence or Git change. This file is the only write.
**Inputs:** `phase5-results/INDEX.md` (83 lines, live read), `plans/work-p5-index-audit-s27.md` (166 lines), `plans/work-p5-index-c13-row-s26.md`, and live probes of `phase5-results/`.
**Capture:** 2026-12-18 · root `/home/node/work/memdio` · HEAD `e1b9066`.

Format: for each row, the **current INDEX text** (exact), then the **proposed replacement**, ready to paste into the table at the stated line.

## 1. Criterion 16 (INDEX L26)

**Current (L26):**
```
| 16 | No divergent shipped path / exception | `c16-divergence-review.md` | **PENDING** | Manual review, each deviation with `decisions.md` id. Needs rerun after source fixes land. |
```

**Proposed:**
```
| 16 | No divergent shipped path / exception | `c16-divergence-review.md` | **PRESENT, NOT ACCEPTANCE-GRADE (superseded — rerun required)** | Manual review exists: 15,496 B, sha256 `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`, Git blob `5c94186`, tracked and clean, captured 2026-12-17 at HEAD `c1ec536` (file L3) and ending mid-D5 at `` `#[ ``. It records D1/D3/D5 as undocumented deviations: D3 (file L110) was the Rust-only silent partial-block fallback, now closed by the working-tree `ecc_decode` rewrite; D5 (file tail) was re-classified as harness-only/internal surface (`plans/work-p5-c16-d5-export-scope-s27.md:177`). D1 (file L38) is not re-adjudicated here. Rerun against current HEAD/source is required before criterion 16 can be called met. |
```

Grounds: size/sha/blob re-measured live; HEAD `c1ec536` at file L3; D3 at L110; D5 at the tail; `work-p5-c16-d5-export-scope-s27.md:177` ("harness-only / internal surface. Not a shipped divergence"). The audit's own row-16 text (`work-p5-index-audit-s27.md:110`) says the same; this version adds the exact blob, tracking state and the honest "not acceptance-grade" label.

## 2. Criterion 13 (INDEX L23)

**Current (L23):**
```
| 13 | CI parity matrix green | `c13-parity-ci-run.json` + `ci/<run-id>/matrix-jobs.json` | **CI-ONLY** | Only CI-produced criterion; needs `gh run view <id> --json jobs`. Requires GitHub REST access (no secrets/tokens needed). |
```

**Proposed:**
```
| 13 | CI parity matrix green | `c13-parity-ci-run.json` + `ci/<run-id>/matrix-jobs.json` | **CI-ONLY (PENDING — no artifact, no green run)** | Only CI-produced criterion (`plans/phase5-exit-criteria.md:17`: CI runners; no benchmark host). No C13 record exists on disk (no `phase5-results/c13*`, no `phase5-results/ci/`; checked live). Needs `gh run list --workflow=parity.yml --limit 1` / `gh run view <id> --json jobs` or equivalent GitHub REST access (no secrets/tokens needed). Matrix is correct: `.github/workflows/parity.yml:34-38` = 2 OS × 4 Python × 2 Rust = 16 cells. As of the last repo-local capture, 31 Parity runs, 0 successful, newest queued; C13 is NOT APPROVED (17 reviews: 5 APPROVED documents-only, 12 CHANGES_REQUESTED). Do not mark green until a successful run exists. |
```

Grounds: `plans/work-p5-index-c13-row-s26.md` §2 (no named files, 0/31 green runs, matrix lines, approval counts); live `ls phase5-results/c13*` and `phase5-results/ci` fail. The audit proposes no change for row 13 (`work-p5-index-audit-s27.md:107`, "unchanged"), which is correct on facts but keeps the row thinner than the live knowledge; the proposal above keeps the identical evidence names and status class while adding the PENDING/honest state. If a minimal diff is preferred, keep the current row and add only the note.

## 3. Criterion 12 (INDEX L22) — gate-critical

**Current (L22):**
```
| 12 | Rust verification loop | `c12-rust-verification-loop.txt` | **PRESENT (fmt/test PASS, clippy/machete/deny BLOCKED)** | fmt PASS, test PASS (115 tests); clippy, machete, deny BLOCKED (tools not installed) - criterion requires all five exit 0. Has proper evidence header. |
```

**Proposed:**
```
| 12 | Rust verification loop | `c12-rust-verification-loop.txt` | **PRESENT (all five exit 0)** | Refreshed file: 6,875 B, sha256 `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`; fmt, clippy, test, machete, deny each exit 0, plus maturin and native-parity pytest exit 0; `# C12-VERDICT=PASS` (file L107); pinned toolchain 1.85.0 and input hashes in the header. Previous canonical preserved as `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` (23,812 B, sha256 `d32760b87a10cf85f102f771899393cc908d37388e3a32c76106ea2f820946e0`). |
```

Grounds: `work-p5-index-audit-s27.md:106`; live sha256 and `C12-VERDICT=PASS` at L107; both files tracked.

## 4. Rows that stay as they are

- Row 4 (C4) is unchanged (audit `:98`); it is the model row.
- Rows 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 14, 15 have proposals in the audit (`:95-109`) but are not gate-critical for this task; they should be applied or not as a separate decision. Until then, INDEX stays internally mixed: those rows still list superseded filenames or "PENDING"/"INCOMPLETE HEADER", while the summary sections (L48-55, L57-70, L77-83) are also stale (audit `:119-122`).

## 5. Honest state summary

- **C16:** evidence exists but is a capture from HEAD `c1ec536`; NOT acceptance-grade; rerun needed. Not PASS, not MISSING.
- **C13:** no evidence at all; PENDING/CI-ONLY; no green run has been recorded.
- **C12:** is now genuinely PASS (all five tools exit 0) and the INDEX row claiming BLOCKED is outdated in the other direction.
- Applying §1–§3 alone would leave the summary sections inconsistent with the rows; the audit's §4 section diffs (`:116-122`) should be applied with them.
