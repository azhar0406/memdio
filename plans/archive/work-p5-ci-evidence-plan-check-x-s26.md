# P5-CI-EVIDENCE-PLAN-CHECK-X-S26 — claims in `plans/phase5-ci-evidence-plan.md`

**Capture cutoff: 2026-12-17 16:53:14Z.** Read-only run: only this report file written. No source edits, no git
mutations, no benchmarks. Repo `phase5-parity` @ `e1b90664…`; dirty tracked files: `memdio-issues.md`, `status.md`.

## 1. Target identity and review state

| Property | Value |
|---|---|
| Path | `plans/phase5-ci-evidence-plan.md` |
| Size / lines | 8,070 B / 87 L |
| mtime | 2026-12-16 12:49:57Z; tracked (added `c1ec536`, 2026-12-12 19:33:25Z), worktree **clean** |
| Review | **UNREVIEWED** — no `review-…phase5-ci-evidence-plan…` file exists anywhere in `plans/` |
| Role | Design doc: for each of the 16 Phase 5 exit criteria, name the CI producer, the local-vs-CI split, and the evidence filename |

It is the oldest of the Phase 5 CI-evidence documents and has been **operationally superseded**: criterion 13 is now
handled by `plans/work-p5-c13-ci-evidence-s26.md` (+ its review), the per-run capture procedure by
`plans/phase5-ci-capture-recipe*.md`, and the live coverage ledger by `phase5-results/INDEX.md` (:23 restates exactly
this doc's c13 row).

## 2. §Sources — one claim already false at its own landing commit

* `plans/phase5-exit-criteria.md` (criteria 1–16) → **VERIFIED**: file present (6,116 B) with numbered criteria 1–16;
  every per-criterion description in this doc matches its criterion text (§4 below).
* "`.github/workflows/ci.yml` (the **only** workflow that exists today; **`parity.yml` does not exist yet** — H6 creates
  it)" → **FALSE as committed.** `parity.yml` was added at `df4d6f9` (2026-12-12 **19:33:19Z**) and this doc was
  committed at `c1ec536` (2026-12-12 **19:33:25Z**) — the workflow landed **6 seconds before** the doc that says it does
  not exist. `rust.yml` (added `a015535`, 2026-12-10) also already existed, so "only ci.yml" is doubly wrong. Today all
  three are live: `ci.yml`, `rust.yml`, `parity.yml`.
* The **H6 attribution is correct**: `plans/phase5-harness-chunks.md:46` = "**H6 — CI parity workflow + rust.yml step +
  shipped doc** (source P5-F + P5-I)", with H6 sequenced last (`:63` "then **H6 last** (it quotes final test names)").
  So the doc's model of *who* creates `parity.yml` is right; only the present-tense existence claim is wrong —
  presumably it was true earlier in the session and went stale inside the same commit batch.

## 3. §0 base conventions — the local half was adopted, the CI half was implemented differently

| Convention | Live state | Verdict |
|---|---|---|
| Evidence root `phase5-results/` "(new, mirrors the existing `phase4-results/` per-cell directory convention from decision **v1797077669** → per-cell out dirs)" | `phase5-results/` exists with **45 entries**, **36** matching `c<id>-…`; `phase4-results/` has the per-cell layout (`mac2/`, `mac/`, `composed2/`, `a37/`, each with `results/`); `decisions.md:107` is the `v1797077669` Phase-4 artifact-collision vote, Decision A = per-cell out dirs | **VERIFIED** (and no longer "new") |
| `actions/upload-artifact@v4`, `if: failure()` for logs, `if: always()` for evidence, **`retention-days: 90`** | `parity.yml` implements exactly that shape — `Upload artifacts on failure` `if: failure()` (**:199–203**) and `Upload test results and logs` `if: always()` (**:209–213**), both `upload-artifact@v4` — but with **`retention-days: 7`** (:207, :217), not 90 | Pattern **VERIFIED adopted**; the 90-day figure **NOT adopted** (implemented at 7 days) |
| "nothing in ci.yml sets retention today — this is the first convention" | `ci.yml` has **0** `upload-artifact` and **0** `retention-days` hits (its steps are checkout, setup-python, install, `ruff check .`, `python -m pytest -q`) | **VERIFIED for ci.yml** (already untrue repo-wide, since parity.yml sets retention) |
| Internal note | "parity evidence must **outlive** the default 90-day artifact window" while prescribing `retention-days: 90` → 90 equals, not outlives, the default | **self-inconsistent** as written; the 7-day implementation is stricter still, so parity evidence today expires *sooner* than the plan intended |
| Name pattern `phase5-results/<criterion-id>-<short-name>.{txt,json}` + `phase5-results/ci/<run-id>/<job>.log` | the `<criterion-id>-…` half is in wide use (36 files); **`phase5-results/ci/` does not exist at all** | pattern **half-adopted**; the CI-artifact path was never created |

## 4. §1 per-criterion table — descriptions faithful; the `Local-only?` logic is self-consistent

* Criterion texts 1–16 all match `phase5-exit-criteria.md` 1–16, including the exact proof commands:
  `memdio-rs/tests/gen_parity_goldens.py --check` (**present** ✓), `cargo test --locked --test byte_parity`
  (`memdio-rs/tests/byte_parity.rs` **present** ✓), `MEMDIO_PARITY_REQUIRE=1 pytest -q
  tests/test_native_python_byte_parity.py` (**present** ✓), `tests/test_loader_pipeline_parity.py` (**present** ✓),
  the inverted greps for 9/10/11, criterion 12's five-tool loop (`fmt --check`, `clippy --all-targets -D warnings`,
  `test --locked`, `machete`, `deny check`; `deny.toml` **present** ✓), criterion 13's matrix wording, criterion 14's
  `aggregate`/`run_repeats.py` fixture, criterion 15's set-equality (`PARITY.md` present, 21 `tests/` references),
  criterion 16's manual review → **VERIFIED**.
* **16 jobs for criterion 13 is exact arithmetic**: `parity.yml` matrix = `os: [ubuntu-latest, macos-latest]` ×
  `python-version: ["3.11","3.12","3.13","3.14"]` × `rust: ["0","1"]` = **16** cells, `fail-fast: false` — matching
  both the doc and criterion 13's "no target silently dropped".
* §2's local-only list (1–12, 14, 15, 16) and "Only **criterion 13** is genuinely CI-produced" are **internally
  consistent** with the table and with criterion 12's own "**Local-only.**" tag.
* **One wrong factual cell:** row 12 says "rust.yml `rust-test` covers **fmt+test** only". Live `rust.yml` contains
  **0 `fmt` hits and 0 `clippy` hits**; `rust-test` runs `cargo test` (:49), `cargo test --features bench --benches`
  (:56), `cargo test --locked --test byte_parity` (:61) and wheel-build steps. So it is **test-only** — the doc
  credits rust.yml with a `cargo fmt --check` step it never had. (Its conclusion, "no clippy/machete/deny job", is
  **correct** — 0 hits each across all three workflows.)

## 5. §3 naming summary vs the live evidence set: 10 exact, 3 shape-variants, 3 never produced

Measured against `phase5-results/` (45 entries):

* **Exact matches (10)**: `c1-goldens-check.txt`, `c3-native-python-byte-parity.txt`, `c8-red-leg-scratch-venv.txt`,
  `c9-no-tolerance-grep.txt`, `c10-no-pymc-grep.txt`, `c11-no-conditional-ecc-grep.txt`,
  `c12-rust-verification-loop.txt`, `c14-phase4-schema-fixture.json`, `c15-parity-doc-set-equality.txt`,
  `c16-divergence-review.md`.
* **Shape-variants (3)**: `c2-byte_parity-{ubuntu,macos}.txt` → only `c2-byte_parity-ubuntu.txt` exists (macOS cell
  missing — the doc's own dual-host intent unmet);
  `c4-codec-matrix-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` → `c4-codec-matrix-local-debian-py3.11-USE_RUST{0,1}.txt`
  (1 host × 1 Python instead of the 16-cell grid);
  `c7-optout-leg-USE_RUST0-py3{…}-{ubuntu,macos}.txt` → single `c7-optout-leg-s24.txt`.
* **Never produced (3)**: `c13-parity-ci-run.json`, and the per-cell `c5-determinism-…` / `c6-loader-contract-…` grids
  (live analogues are `c5-codec-determinism-s24.txt`, `c6-loader-pipeline-parity-s24.txt` — renamed and single-cell).
  `phase5-results/INDEX.md:50` agrees: "**Entirely missing (5): c5, c6, c7, c13, c16**" and `:54` "**CI-ONLY:** c13".
* The dominant drift is **axis scheme**: the doc names files by matrix cell (`USE_RUST{0,1}-py3{11..14}-{ubuntu,macos}`),
  while every real file is named by **session** (`-s24`, `-final-s24`, `-s23`) — 20+ such files, e.g. the
  `c12-raw-{fmt,test,clippy,machete-deny,versions,extra,…}` family. So the per-cell naming that was the plan's whole
  point is not in force, and the doc's §3 claim to be the "single source" for names no longer describes reality.

## 6. §4 "gaps in today's CI" — 2 of 4 still true, 1 obsolete, 1 unfulfilled-but-live

1. "ci.yml runs the whole suite **without `MEMDIO_PARITY_REQUIRE`**, so its green runs are *not* parity evidence" →
   **VERIFIED**: 0 hits in `ci.yml`; its only test step is `python -m pytest -q`. (`parity.yml` sets it 5×.)
2. "rust.yml has **no clippy/machete/deny** step" → **VERIFIED** (0 hits each).
3. "**No artifact retention convention exists in either workflow yet**; parity.yml must establish it (90 days,
   `phase5-results/ci/<run-id>/`)" → **OBSOLETE**: parity.yml already sets `retention-days: 7` on both upload steps, so
   the convention exists but with a *different* value, and the `phase5-results/ci/` naming it demanded was **not** used
   (the dir does not exist; artifacts land in GitHub's store only).
4. "criterion 13's proof needs the **job list** (`gh run view --json jobs`), not just the run conclusion — the JSON dump
   in `c13-parity-ci-run.json` is the evidence, not a green checkmark" → **VERIFIED as sound and still unfulfilled**: no
   `c13-*` file exists, and the live API (16:44:13Z) shows `parity.yml` on `phase5-parity` at `total_count` **30**,
   **0 successful**, 24 queued, **6 completed failures** (`e7c2381f`, `2ec4c702`, `387ac31f`, `d468cfc5`, `dfdef82e`,
   `8a16bade`) — there is still no run from which to dump a 16-job list, so criterion 13 stays
   **BLOCKED / NOT GREEN** (as `plans/work-p5-c13-status-fix-s24.md` `:18` already concludes).

## 7. Verdict

**Structurally sound, factually dated.** All 16 criterion descriptions, the 16-cell matrix arithmetic, the
local-only/CI-only split, the `v1797077669` per-cell provenance and the "ci.yml has no retention / no clippy-machete-deny
/ no `MEMDIO_PARITY_REQUIRE`" gap list re-verify exactly. Defects: (1) its opening premise — "`ci.yml` … the only
workflow that exists today; `parity.yml` does not exist yet" — was **already false at the commit that landed it**
(`parity.yml` `df4d6f9`, 6 s earlier; `rust.yml` a month earlier); (2) row 12 credits `rust.yml` with a **fmt** step it
does not have; (3) the prescribed `retention-days: 90` was implemented as **7**, and the "outlives the 90-day default"
justification is self-inconsistent even at 90; (4) the §3 naming scheme is only 10/16 adopted, `phase5-results/ci/` was
never created, and the live set names files by session rather than matrix cell — which is precisely why
`INDEX.md` now reports 5 criteria missing. It remains **UNREVIEWED** and should be read only as the historical design
behind today's evidence layout; the operative documents are `phase5-results/INDEX.md`, the c13 reports and
`phase5-ci-capture-recipe-fix2-s24.md`.
