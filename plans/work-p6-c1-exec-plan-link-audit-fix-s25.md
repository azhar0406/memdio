# P6-C1 Exec Plan Link Audit (s25) — fixed

**Status:** Read-only audit. **Type:** Verification-fix of `plans/work-p6-c1-exec-plan-link-audit-s25.md`
(s25): 1 major + 4 minor defects corrected per `plans/work-p6-c1-link-audit-verify-s26.md` (s26,
verdict CHANGES REQUESTED). No source, plan, decision or evidence file was edited; no git mutation;
no benchmark. **Only this report was written.**

**Objective:** re-audit planned C1 documentation moves and README links against current HEAD.

**Capture anchor (D3 fixed):**
- Branch: `phase5-parity` · HEAD `e1b9066` (`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`)
- UTC capture: 2026-12-17
- Commands: `ls -la docs/ docs/history/ docs/history/legacy-plans/ docs/releases/phase0/`;
  `git ls-files docs/history/`; `git status --porcelain -- docs/`;
  `python3 scripts/check_relative_links.py --root . --strict` (independent re-run of the C1 checker).

## 1. Planned Documentation Moves

The four moves are planned in `plans/phase6-c1-execution-plan-draft-s24.md` (leaf `git mv`, no renames):

`docs/history/{IMPLEMENTATION_PLAN,MVP_PLAN,memdio-complete-plan,progress-checklist}.md`
→ `docs/history/legacy-plans/<same name>`.

| Source Path | Source exists (HEAD) | Target Path | Target exists (HEAD) |
| :--- | :---: | :--- | :---: |
| `docs/history/IMPLEMENTATION_PLAN.md` | **yes** | `docs/history/legacy-plans/IMPLEMENTATION_PLAN.md` | **absent** (`legacy-plans/` does not exist) |
| `docs/history/MVP_PLAN.md` | **yes** | `docs/history/legacy-plans/MVP_PLAN.md` | **absent** (`legacy-plans/` does not exist) |
| `docs/history/memdio-complete-plan.md` | **yes** | `docs/history/legacy-plans/memdio-complete-plan.md` | **absent** (`legacy-plans/` does not exist) |
| `docs/history/progress-checklist.md` | **yes** | `docs/history/legacy-plans/progress-checklist.md` | **absent** (`legacy-plans/` does not exist) |

**D1 fixed.** The s25 table attached an unlabelled "Status = Exist" column to the **target** paths,
which could read as "moves already done." Live state: the four sources exist and are tracked
(`git ls-files docs/history/` → exactly those four), and `docs/history/legacy-plans/` is absent
(`ls docs/history/legacy-plans/` → "No such file or directory"). The two columns now distinguish source
(present) from target (absent). `docs/README.md` is also absent; `docs/releases/phase0/` (2 tracked
files) is present; `git status --porcelain -- docs/` is empty. This matches the C1 draft's own pre-state
(`legacy-plans/` → **absent**, `docs/README.md` → **absent**); C1 is a preflight gate, so absent
destinations are expected and correct here.

## 2. Link Audit

### 2.1 Inbound Relative Links
- **Search:** Repo-wide extraction over all Markdown files (tracked + untracked, excluding snapshot
  trees) for the 4 filenames and `history/legacy-plans`.
- **Findings:** No live inbound Markdown links target these files. The only occurrences in the repo are
  inside **fenced code blocks** (the drafted `docs/README.md` and move lists reproduced in the C1 plan
  and inventory docs) or **inline code spans** (backticked examples such as `` `[p](docs/history/MVP_PLAN.md)` ``
  in `phase6-c1-execution-checklist-s24.md:103`, and in
  `review-phase6-c1-prep-s23.md:8`, `work-p6-c1-checker-path-audit-fix2-s24.md:57`). These forms are
  blanked by `scripts/check_relative_links.py` (`:44–47`, `strip_code()` at `:114–129`). The
  **checker found 0 of 890 targets** naming any of the four files or `history/legacy-plans**, and 0
  broken rows fall under `/docs/**.
- **D2 fixed.** The s25 clause "excluding the C1 execution plan and JSON diagnostic logs" was inaccurate
  (no repository JSON names the four files; the exclusions were actually fenced/inline-code material in
  several plans). It is replaced by the fence/inline-code explanation and the checker's `0 of 890` result above.
- **Verdict:** Claim verified. No existing links will be broken by these moves.

### 2.2 Outbound Relative Links
- **Search:** Checked content of the 4 source files for relative links.
- **Findings:** Only internal anchors were found — 10 in `memdio-complete-plan.md`
  (`#1-executive-summary` … `#10-timeline--milestones`), 0 in the other three. The audit's example
  `(#1-executive-summary)` is real (`memdio-complete-plan.md:6`). No `href=`, reference definitions,
  `<http…>` autolinks, or bare relative paths in any of the four. Matches the C1 draft §4.3.
- **Verdict:** Claim verified. No content changes required inside the moved files.

### 2.3 Root `README.md` Audit
- **Current State:** Live `README.md` at root contains exactly **one** Markdown link —
  `https://github.com/xiaowu0162/LongMemEval` — and **0** relative targets, no images.
- **Verdict:** Verified. No impact from C1 moves.

### 2.4 Proposed `docs/README.md` Linkage
- **Source (D5 fixed):** content from C1 draft Step 6 (`plans/phase6-c1-execution-plan-draft-s24.md`,
  L186–215) / inventory fix2 §4. It contains 6 relative links:
  - 4 links to `docs/history/legacy-plans/{IMPLEMENTATION_PLAN,MVP_PLAN,memdio-complete-plan,progress-checklist}.md`
    → **Valid** (targets will exist **post-move**).
  - 1 link to `../plans/phase-plan.md` → **Valid** (exists at HEAD, 13,200 B).
  - 1 link to `../status.md` → **Valid** (exists at HEAD).
- **D5 fixed — ordering constraint:** the C1 draft requires the **four moves to run before**
  `docs/README.md` is created. Until the moves land, the four `history/legacy-plans/` targets do not
  exist; under `--strict`, WARN is promoted to exit 2 (draft §4.2, §4.5). So these links are "Valid"
  **only in the post-move order** (moves → create `docs/README.md`), which is the intended order.
- **Verdict:** Claim verified, subject to the ordering above.

## 3. Gate context and Conclusion
- **D4 fixed — repo-wide gate state:** independent re-run of `scripts/check_relative_links.py --root .
  --strict` → **OK=531 WARN=0 FAIL=359, exit 2** (890 relative targets; `scanned_files` drifts as
  concurrent sessions add Markdown). C1's acceptance is **delta-based** (C1 draft §5.1: an absolute
  clean gate is BLOCKED and "not C1's to fix"; §5.2 expects the delta), not a green gate. This audit
  asserts that the four moves **introduce no new link breakage** while the checker is already red, not
  that the gate is green.
- **Conclusion:** Given §1–§2.4 (with D1's corrected status columns, D2's corrected exclusion clause,
  D3's capture anchor, D4's delta-based gate context, and D5's post-move ordering), all planned moves
  and links are consistent with the current filesystem state at HEAD `e1b9066`. No new link breakages
  are anticipated; the proposed `docs/README.md` links are correctly targeted once the moves precede
  its creation. C1's own open items (159+ pre-existing failures, delta-based acceptance,
  `plans/README.md` absent) are documented in the C1 draft and outside this audit's scope.

*Read-only verification-fix. Only this file was written inside the repository. `docs/`, `plans/`,
`scripts/`, `tests/`, `memdio-rs/`, `phase5-results/`, `README.md` and `status.md` were not modified;
no git-mutating command was run; no benchmark was executed.*
