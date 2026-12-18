# P6-C1 Exec Plan Link Audit (s25) — fix2

**Status:** Read-only audit. **Type:** Verification-fix (fix2) of
`plans/work-p6-c1-exec-plan-link-audit-s25.md` (s25). This revision incorporates BOTH the review
`plans/review-work-p6-c1-exec-plan-link-audit-s25.md` (Verdict: CHANGES_REQUESTED, 5 required changes)
and the independent verification
`plans/work-p6-c1-link-audit-verify-s26.md` (Verdict: CHANGES REQUESTED, 1 major + 4 minor defects,
D1–D5). It supersedes `work-p6-c1-exec-plan-link-audit-fix-s25.md` (fix-s25), which addressed only the
verification defects. No source, plan, decision or evidence file was edited; no git mutation; no
benchmark. **Only this report was written.**

**Objective:** re-audit planned C1 documentation moves and README links against current HEAD.

**Capture anchor (required change 3 / D3):**
- Branch: `phase5-parity` · full HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`)
- UTC capture: 2026-12-17
- Exact read-only commands: `git rev-parse HEAD`; `git ls-files docs/history/`; `git status --porcelain -- docs/`; `ls -la docs/history/legacy-plans/ docs/README.md`;
  `grep -cE '\]\(#' docs/history/memdio-complete-plan.md`; `python3 scripts/check_relative_links.py --root . --strict`
  (independent re-run of the C1 checker).

## 1. Planned Documentation Moves

The four moves are planned in `plans/phase6-c1-execution-plan-draft-s24.md` §1 (L55–68) as leaf
`git mv` operations, no renames:

`docs/history/{IMPLEMENTATION_PLAN,MVP_PLAN,memdio-complete-plan,progress-checklist}.md`
→ `docs/history/legacy-plans/<same name>`.

| Source Path | Source exists / tracked (HEAD) | Target Path | Target exists (HEAD) |
| :--- | :---: | :--- | :---: |
| `docs/history/IMPLEMENTATION_PLAN.md` | **yes** (tracked) | `docs/history/legacy-plans/IMPLEMENTATION_PLAN.md` | **absent** |
| `docs/history/MVP_PLAN.md` | **yes** (tracked) | `docs/history/legacy-plans/MVP_PLAN.md` | **absent** |
| `docs/history/memdio-complete-plan.md` | **yes** (tracked) | `docs/history/legacy-plans/memdio-complete-plan.md` | **absent** |
| `docs/history/progress-checklist.md` | **yes** (tracked) | `docs/history/legacy-plans/progress-checklist.md` | **absent** |

**Required change 1 / D1 fixed.** The s25 table attached a single unlabelled `Status (HEAD)` column to
the *target* path and read **Exist** for all four rows. Live state: `git ls-files docs/history/` lists
exactly the four sources (all tracked), `docs/history/legacy-plans/` is absent
(`ls` → "No such file or directory"), `docs/README.md` is absent, and `git status --porcelain -- docs/`
is empty. The column is now split into explicit source and target state; the sources are present/tracked
and the destinations are absent. This matches the C1 draft's own pre-state (§2: `legacy-plans/` →
**absent**, `docs/README.md` → **absent**); C1 is a preflight gate, so absent destinations are
expected here and do not indicate that the moves have been performed.

## 2. Link Audit

### 2.1 Inbound Relative Links
- **Method (required change 2 / D2 fixed):** a repo-wide Markdown-target scan over all tracked +
  untracked files (snapshot trees excluded), plus `scripts/check_relative_links.py --root . --strict`
  and a parser-level extraction of the four source files. The relevant path-like strings naming the
  four files or `history/legacy-plans/` occur only as **fenced code blocks** (the drafted
  `docs/README.md` and move lists reproduced in the C1 plan and inventory docs) or **inline code spans**
  (backticked examples such as `` `[p](docs/history/MVP_PLAN.md)` `` in
  `phase6-c1-execution-checklist-s24.md:103`, `review-phase6-c1-prep-s23.md:8`,
  `work-p6-c1-checker-path-audit-fix2-s24.md:57`, `work-phase6-c1-readme-ref-inventory-s23.md:52`).
  These forms are blanked by the checker (`check_relative_links.py:44–47`; `strip_code()` at `:114–129`).
- **Scope note:** the scan is a Markdown-link-target scan; it does **not** assert that every prose
  reference in the repo was inspected. It does not cover prose-only mentions (which are not links).
- **Checker result:** **0 of 890** targets name any of the four files or `history/legacy-plans`, and
  0 broken rows fall under `docs/`. No repository JSON names the four files (`git ls-files '*.json'` → 0).
- **Verdict:** Claim verified. No live inbound Markdown links target these files; no existing links
  will be broken by these moves.

### 2.2 Outbound Relative Links
- **Search:** Content of the 4 source files for relative links.
- **Findings (confirmed exactly):** only internal fragment anchors — **10** in `memdio-complete-plan.md`
  (`#1-executive-summary` … `#10-timeline--milestones`), **0** in each of the other three. The audit's
  example `(#1-executive-summary)` is real (`memdio-complete-plan.md:6`). No `href=`, reference
  definitions, `<http…>` autolinks, or bare relative paths in any of the four. Matches the C1 draft §4.3.
- **Verdict:** Claim verified. No content changes required inside the moved files.

### 2.3 Root `README.md` Audit
- **Current State:** Live root `README.md` contains exactly **one** Markdown link —
  `https://github.com/xiaowu0162/LongMemEval` — and **0** relative targets, no images.
- **Verdict:** Verified. No impact from C1 moves.

### 2.4 Proposed `docs/README.md` Linkage
- **Source (required change 5 fixed):** content from C1 draft Step 6 (`plans/phase6-c1-execution-plan-draft-s24.md`,
  L186–215) / inventory fix2 §4. It contains precisely **6** relative links:
  - 4 links to `docs/history/legacy-plans/{IMPLEMENTATION_PLAN,MVP_PLAN,memdio-complete-plan,progress-checklist}.md`
    → **Valid only after the moves** (targets are absent now; they exist only post-move).
  - 1 link to `../plans/phase-plan.md` → **Valid** (exists at HEAD).
  - 1 link to `../status.md` → **Valid** (exists at HEAD).
- **Ordering constraint (required change 5 fixed):** the C1 draft requires the **four moves to run
  before** `docs/README.md` is created. Until the moves land, the four `history/legacy-plans/` targets
  do not exist; under `--strict`, WARN is promoted to exit 2 (draft §4.2, §4.5). So these links are
  "Valid" **only in the post-move order** (moves → create `docs/README.md`), which is the intended order.
- **Verdict:** Claim verified, subject to the ordering above.

## 3. Checker baseline and delta interpretation (required change 4 / D4 fixed)
- **Repo-wide gate state (independent re-run):** `python3 scripts/check_relative_links.py --root .
  --strict` → **OK=531 WARN=0 FAIL=359, exit 2** (890 relative targets; `scanned_files` drifts as
  concurrent sessions add Markdown — e.g. 2331 → 2535 → 2594 across captures).
- **Delta interpretation:** C1's acceptance is **delta-based** (C1 draft §5.1: an absolute clean gate
  is BLOCKED and "not C1's to fix"; §5.2 expects the change delta), not a green gate. This audit asserts
  that the four moves and the proposed `docs/README.md` **introduce no new link breakage** while the
  checker is already red (359 pre-existing failures). It does **not** claim a green global gate.

## 4. Conclusion
Given §1–§2.4 (with required change 1's corrected source/target columns, change 2's accurate scan
method/scope and `0 of 890` result, change 3's capture anchor and commands, change 4's delta-based
baseline, and change 5's post-move ordering caveat), all planned moves and links are consistent with
the current filesystem state at HEAD `e1b9066`. No new link breakages are anticipated; the proposed
`docs/README.md` links are correctly targeted once the moves precede its creation. C1's own open items
(159+ pre-existing failures, delta-based acceptance, `plans/README.md` absent) are documented in the
C1 draft and outside this audit's scope.

## 5. Review / verification cross-reference (provenance)
| Requirement | Where fixed |
|---|---|
| Required change 1 / D1 — correct §1 status table (source vs target state) | §1 (split columns; targets **absent**) |
| Required change 2 / D2 — accurate §2.1 exclusion method + scope + checker result | §2.1 (fenced/inline-code method, snapshot-excluded scope, `0 of 890`) |
| Required change 3 / D3 — capture anchor + commands | header (full HEAD, UTC, exact commands) |
| Required change 4 / D4 — global checker baseline + delta interpretation | §3 (531 ok / 0 warn / 359 fail / exit 2; delta-based) |
| Required change 5 / D5 — cite + qualify §2.4 links and ordering | §2.4 (C1 draft Step 6 / inventory fix2 §4; moves precede `docs/README.md`) |
| Verification §1.1–§1.6 (link verdicts reproduced) | §1, §2.1–§2.4 |

*Read-only verification-fix. Only this file was written inside the repository. `docs/`, `plans/`,
`scripts/`, `tests/`, `memdio-rs/`, `phase5-results/`, `README.md` and `status.md` were not modified;
no git-mutating command was run; no benchmark was executed.*
