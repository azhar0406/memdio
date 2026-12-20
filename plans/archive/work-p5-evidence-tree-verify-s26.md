# WORK — P5 evidence-tree census claims verification (s26)

**Task:** verify the claims in `plans/work-p5-evidence-tree-s25.md` (P5 evidence tree census)
against the live `phase5-results/` files and `INDEX.md`.

**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision or evidence file
was edited; no git mutation; no benchmark, test or build was run.

**Capture:** 2026-12-17T13:10Z UTC · root `/home/node/work/memdio` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (branch `phase5-parity`). The s25 report records no
capture timestamp; the discrepancies below reflect the current live tree at this HEAD.

## Verdict

**Structural and file-existence claims largely hold, but several status claims are stale: the
evidence files for c9, c10, c12 and c15 have been regenerated and now contradict the report's
descriptions (wrong-command / incomplete-header / blocked-tools / untracked).** The report also
has internal count inconsistencies (§6). Nothing here mutates the tree; this is a verification
only.

## 1. Claims that VERIFY (live = report)

- **Criterion scope:** 15 criteria have on-disk `cN-*` files (c1–c12, c14–c16); c13 has none
  because it is CI-only. Together that is the 16 criteria c1–c16 the report describes.
- **Primary named artifacts present:** `c1-goldens-check.txt`, `c2-byte_parity-ubuntu.txt`,
  `c3-native-python-byte-parity.txt`, both `c4-codec-matrix-local-debian-py3.11-USE_RUST{0,1}.txt`,
  `c8-red-leg-scratch-venv.txt`, `c9-no-tolerance-grep.txt`, `c10-no-pymc-grep.txt`,
  `c11-no-conditional-ecc-grep.txt`, `c12-rust-verification-loop.txt`,
  `c14-phase4-schema-fixture.json`, `c15-parity-doc-set-equality.txt`, `c16-divergence-review.md`.
- **PENDING criteria are correctly pending by expected filename:** no
  `c5-determinism-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt`,
  `c6-loader-contract-…` or `c7-optout-leg-…` matrix-named files exist. (Single-run s24 artifacts
  `c5-codec-determinism-s24.txt`, `c6-loader-pipeline-parity-s24.txt`, `c7-optout-leg-s24.txt` do
  exist, but they are not the expected matrix file set; PENDING stands.)
- **c2 macOS file absent** (`c2-byte_parity-macos.txt`), consistent with the "macOS pending /
  orphan" note.
- **c13** `c13-parity-ci-run.json` absent — CI-only, consistent.
- **Orphans/stale:** all six `c12-raw-*.txt` files exist (clippy, extra, fmt, machete-deny, test,
  versions) and `INDEX.md` lines 28–35 (section "Stale / deprecated files (to be removed or
  ignored)") mark them "not to be used". The pre-toolchain variant
  `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` exists; snapshot copies under
  `source-snapshot-final-s24/tree/plans/` (e.g. `phase5-index-task-report.md`) exist.
- **Stale-count claims:** `review-phase5-gate-fix4.md:27` reads `report's summary ("all steps
  green") is stale.` ✓; `c12-raw-test.txt` is **25,155 B** ✓; `c14` has 7 PASS checks ✓;
  `c12` cargo test sums to **115** passed (29+72+5+8+1) ✓; the report's six numbered stale-count
  items and the "PENDING rerun: c5,c6,c7,c9,c16" list match `INDEX.md:55`.
- **c1/c3 headers** contain Host OS, UTC timestamp, tool versions, exact command and exit code ✓.

## 2. Claims that are STALE / FALSE against live files

These descriptions mirror `INDEX.md`, which is itself stale relative to regenerated evidence:

| Report claim | Live evidence | Verdict |
|---|---|---|
| c9 uses `grep -r -v … plans/phase5-exit-criteria.md`, "no inverted `!`", wrong file set; re-run needed (§table, stale-claim 3) | File uses `! grep -rnE 'pytest\.approx\|max_diff *<\|1e-[0-9]' tests/test_*parity*.py …` — **inverted `!` present, correct file set**, full header, exit 0 | **FALSE** — file was re-run/corrected |
| c10 "INCOMPLETE HEADER — missing tool version/host/UTC" | File has `Tool version:`, `Host OS:`, `UTC timestamp:` | **FALSE** |
| c15 "INCOMPLETE HEADER", needs both-direction comm + forbidden-wording grep | File has both `Exact command 1`/`2`, tool version, host OS, UTC timestamp | **FALSE** |
| c9/c10/c15 are "Untracked" | All three are **tracked** (`git ls-files` confirms) | **FALSE** |
| c12 "clippy/machete/deny BLOCKED (tools not installed) — criterion not fully green" | Live file: fmt, clippy, test, machete, deny, maturin, pytest **all exit 0**; clippy "0 warnings, 0 errors"; deny "advisories ok, bans ok, licenses ok, sources ok" (3 non-fatal warnings) | **FALSE/stale** |
| c11 "No notes" and recommendation to add a header to "c11?" | `c11-no-conditional-ecc-grep.txt` already has command, tool version, host OS, UTC, exit 0 | Header claim stale; "no notes" only means no extra prose |

## 3. Internal count inconsistencies (report §Counts)

- **"Total top-level entries: 16"** — `phase5-results/` has **45** top-level entries. The 16 is a
  count of criteria, not filesystem entries; as written the claim is false.
- **"Present: 12 (c1, c3, c4, c8, c12, c14, c16… see table)"** — the parenthetical is wrong: the
  table/`INDEX.md` mark **c16 PENDING**, and the list omits c2, c9, c10, c11 and c15. By INDEX
  status PRESENT = **11** criteria (c1,c2,c3,c4,c8,c9,c10,c11,c12,c14,c15). The "12" figure is
  unsupported.
- **"Pending manual: c16, c13"** — c13 is CI-only, not manual (the table itself says CI-ONLY);
  only c16 is a manual-rerun item. Minor conflation.
- **"Orphans/stale ≥6"** and **"Stale count claims identified: 6"** — correct.

## 4. Scope and files

This verification is file-existence and content-identity only; it did not regenerate evidence,
re-run checks, or access CI. No fix was applied to the s25 report or to `INDEX.md` (read-only task).

| Path | Status |
|---|---|
| `plans/work-p5-evidence-tree-verify-s26.md` | created (this report) |

No scratch file inside the repo was created; no Git state changed (the only tracked modification
observed is the pre-existing `M status.md`).
