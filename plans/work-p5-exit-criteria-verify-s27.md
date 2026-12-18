# work-p5-exit-criteria-verify-s27 — criterion 1–16 citation audit across s27 reports (read-only)

**Sources:** `plans/phase5-exit-criteria.md` (6,116 B, mtime 2026-12-16T12:49:57Z,
sha256 `3f72eb3b780c0008…`, unchanged during this session) and `PARITY.md`
(clauses/rulings only — PARITY.md contains **no** numbered criterion definitions;
the 1–16 set exists solely in the exit-criteria file, and s27 PARITY citations
were already verified through `work-p5-parity-clauses-quote-fix-s27.md`).
**Method:** enumerated every `criterion N` citation in all 175 `*s27*` files
(`plans/*s27*.{md,txt}`, `phase5-results/*s27*`), compared each number, title
and `:line` anchor against the canonical text.

## 1. Canonical map (file ↔ number ↔ line)

Criterion N sits at line 4+N: **1→:5** "Golden vectors are stable." ·
**2→:6** "Rust byte parity passes." · **3→:7** "Python/native byte parity and
authority/ECC guards pass." · **4→:8** "Codec matrix, including exact signal
normalization and MC3M framing, passes." · **5→:9** "Determinism passes." ·
**6→:10** "Loader contract passes." · **7→:11** "Opt-out/fallback leg preserves
parity." · **8→:12** "Native-required gate fails when native extension is
absent." · **9→:13** "Parity acceptance has no numeric tolerance." (with the
2026-12-13 scope note) · **10→:14** "No `_PyMC` framing authority remains." ·
**11→:15** "No conditional ECC wire-format path remains." ·
**12→:16** "Rust verification loop passes." (fmt+clippy+test+machete+deny) ·
**13→:17** "CI parity matrix is green for every claimed target." ·
**14→:18** "Phase 4 schema remains compatible." ·
**15→:19** "Shipped parity documentation matches the test suite." ·
**16→:20** "No divergent shipped path or unapproved exception remains."

## 2. Verified-correct citations (number + title/anchor agree)

- `work-p5-criteria-matrix-final-s27.md` rows 1–16: anchors `:5`…`:20` all
  exact; the label column is shorthand ("Codec matrix", "Rust verification
  loop", …) — faithful truncations, never presented as verbatim quotes.
- Criterion **16** cited at `:20` with the verbatim title in
  `work-p5-c16-decision-package-s27.md:24-25` (quote incl. "Proof: record
  manual code-path"), `work-p5-c16-completion-readiness-s27.md:53`,
  `work-p5-c16-companion-evidence-verify-s27.md:105`,
  `work-p5-c16-companion-citation-check-s27.md:55`, `work-p5-decisions-register-s27.md:42` —
  all correct; `work-p5-exit-live-check-s27.md:30` and
  `work-p5-index-{c13-c16-proposal,final-plan}-s27.md` use the sanctioned
  INDEX-style short form "No divergent shipped path / exception".
- Criterion **13**: `work-p5-c13-user-request-s27.md:15` quotes the verbatim
  title + "16 cells" (2 OS × 4 Py × 2 USE_RUST = 16 ✓); matrix/citation lines
  in `work-p5-index-final-plan-s27.md:145`,
  `work-p5-index-c13-c16-proposal-s27.md:32`,
  `work-p5-user-blockers-verify-s27.md:14` all anchor `:17` ✓;
  `phase6-c7-deferred-plan-fix-s27.md:40` "Criterion 13 BLOCKED/NOT GREEN" ✓.
- Criterion **12**: `review-work-p5-exit-live-check-s27.md:8` lists all five
  required cargo steps — matches canonical `:16` proof;
  `work-p5-exit-live-check-s27.md` "Criterion 12:** Rust verification loop
  passes" title ✓; INDEX L22 row-12 cites verified (`phase5-results/INDEX.md:22`).
- Criterion **9**: `work-p5-decisions-register-s27.md:13`,
  `work-p5-decisions-register-fix-s27.md:24`,
  `review-work-p5-decisions-register-s27.md:33` all anchor the grep-scope note
  at `:13` ✓; `work-p5-evidence-regeneration-runbook-s27.md:234` "verbatim from
  the criteria (`…:13-15`)" correctly spans criteria 9/10/11 ✓.
- Criterion **7**: `work-p5-c16-d5-export-scope-s27.md:142-145` anchors `:11` ✓.
- Criterion **11**: `work-p5-criteria-matrix-final-s27.md:89,116` "stated
  condition (C4–C8 parity)" = the *review's* condition (criteria-4–8 evidence),
  verbatim-corroborated at `work-p5-evidence-map-s26.md:102-106`; not a
  criterion-title claim.
- Criterion **15**: `work-p5-c15-rerun-s27.md:110` and the ecc-tests report
  paraphrase correctly ("shipped docs match test suite").
- INDEX anchors "Criterion 12 (INDEX L22) / 13 (L23) / 16 (L26)" — live
  `phase5-results/INDEX.md` lines match those rows exactly.
- Every `cN` leg label in `work-p5-postfix-parity-run-s27.{md,txt}` (c1–c7,
  c12, c15) maps to the same-numbered criterion proofs. No number/title pair
  is wrong there.

## 3. Misquotes / misattributions found

| # | File:line | What it says | Correct form | Severity |
|---|---|---|---|---|
| **M1** | `work-p5-index-final-plan-s27.md:120` (row 8) | "Criterion **12** requires both (`phase5-exit-criteria.md:12`)" | The pair-retention sentence lives in criterion **8** at line `:12` — the anchor is right but the number conflates line with criterion ("Criterion 8 requires both") | minor, number-only; same fact is cited correctly and number-free at `work-p5-index-audit-s27.md:102` |
| **M2** | `work-p5-c16-companion-precheck-s27.md:3` | "Criterion 16, **as defined in** `plans/work-p5-c16-completion-plan-s24.md` Section 7" | criterion 16 is defined at `plans/phase5-exit-criteria.md:20`; plan §7 (`:211`) is "Verification commands for the completing write session" — commands, not a definition | minor, source misattribution; the commands themselves were run correctly |
| **M3** (nuance) | `work-p5-user-blockers-s27.md:7` | heading "## 1. Criterion 13: **Parity Matrix Validation**" | number correct; label is a coined section title, not the file's title ("CI parity matrix is green for every claimed target", quoted correctly at `work-p5-c13-user-request-s27.md:15`). Acceptable as a heading, but it is the only s27 spot where a **bolded** "Criterion N:" is followed by a non-canonical title | style |

**No other s27 report misquotes a criterion number or title.** In particular,
the widely repeated "`plans/phase5-exit-criteria.md:20` = criterion 16" anchor
is correct everywhere, and no report assigns a wrong number to criteria
1–10/14/15. **Summary: 2 minor misquotes (M1 number, M2 source), 1 style
nuance (M3); all substantive number/title/anchor citations verify.**

## 4. Read-only statement

This file is the only write. No source/report was edited; no git mutation; no
benchmark. Anchors re-checked live at ~10:05Z, HEAD `e1b9066`.
