# P6 C1 — checker path audit, FIX (session 24)

**Task:** revise `plans/work-p6-c1-checker-path-audit-s24.md` to satisfy the single required change
of `plans/review-p6-c1-checker-path-audit-s24.md` (**CHANGES_REQUESTED**): correct the categorical
claim at `:143–144` that C1 README work cannot move the checker gate, and keep the conclusion
limited to the current root README and the captured baseline.
**Mode:** READ-ONLY. No source edit, no git-mutating command, no benchmark. This is the only file written.
**Capture:** 2026-12-17, branch `phase5-parity` @ `64fae9b`, working tree with the post-`dfdef82` wip commit.

**Supersedes:** only §5 and the tracking note of §4 of the audited report; all other sections
(live run, claim-by-claim verdict, decomposition 101/86/172, drift table, gaps) stand as written.

---

## 1. Corrected claim (replaces the audited report's §5 last bullet)

**Withdrawn:** "the C1 README work cannot move the checker gate — neither toward a pass nor toward a
new failure."

**Corrected, qualified statement:**

- **Scope of the no-effect claim.** It holds only for the **current root `README.md`** (353 lines,
  13,663 B, tracked, unmodified): it has one external link (`:129` → LongMemEval GitHub) and no
  relative link, image or reference definition, so it contributes **0 OK / 0 FAIL** to the captured
  baseline. Verified again this session against a fresh run: the JSON has **no README finding**
  (`broken` = 359, none with `README` in its path; `total_targets` 890, OK 531, WARN 0, FAIL 359).
- **What C1 actually owns can affect the checker.** Per `plans/phase6-execution-plan.md:149–152`,
  C1 owns a **new** `docs/README.md` and four leaf moves (`IMPLEMENTATION_PLAN.md`, `MVP_PLAN.md`,
  `memdio-complete-plan.md`, `progress-checklist.md`) into `docs/history/legacy-plans/` via `git mv`:
  1. Every relative link C1 writes into `docs/README.md` becomes a checked target: it can add OK
     targets, or new FAIL findings if a link is wrong (e.g. a `../`-relative path from `docs/` that
     does not resolve, or a legacy-plans path that becomes a WARN under `is_warn_dir`).
  2. The four moves relocate targets that other documents still reference. In this tree, the four
     files currently live at `docs/history/` and there are currently **zero live Markdown links**
     to them outside the snapshots (a working-tree grep finds only two non-link name lists in
     `plans/work-phase6-c1-readme-ref-inventory-*-s24.md`). Any inbound relative link that exists
     at execution time would break when the target moves unless it is updated in the same change.
  3. C1's own verification command is `python3 scripts/check_relative_links.py` → `missing=0`
     (`plans/phase6-execution-plan.md:151`), i.e. the plan itself expects C1 to check the effect.
- **Therefore:** the effect must be **verified after execution** (re-run the checker, diff the
  broken-target set for `docs/` and for the four names), not asserted to be nil. Until then the only
  defensible conclusion is the one about the current root README and the captured baseline.

---

## 2. Tracking correction (audited report §4, historical capture)

The audited report's "7 tracked + 1 untracked" live-contributor description is **historical**: the
evidence index and baseline were added in commit `dfdef82` (2026-12-17 08:28:07Z) after the 08:26
capture. Verified now with `git ls-files --error-unmatch`: all eight live contributors are tracked
today (including `plans/work-p5-master-evidence-index-s24.md`, 15 findings). The finding counts
(29/25/15/14/9/4/3/2 = 101) are unchanged; only the tracked/untracked column is stale.

---

## 3. Drift re-verified at capture time

Fresh read-only run (`python3 scripts/check_relative_links.py --root . --json …`): **2,072 Markdown
files, 890 relative links, OK=531 WARN=0 FAIL=359, exit 2**. This differs from the audited report's
2,056 files only because the Markdown file count moved again; the target/OK/FAIL figures are
identical to the review's fresh run and README still has no findings. Record these as drift values,
never as a gate expectation.

---

## 4. What stays unverified

- The post-execution checker output for C1 is unknown by definition: `docs/README.md` and
  `docs/history/legacy-plans/` do not exist yet (verified absent), so no link set can be measured.
- The checker as of today has **no** target-side `.cao-tasks` skip (`is_skipped_target` absent in
  `scripts/check_relative_links.py`; that is C6/Patch A), so `docs/` targets will be checked like
  any other.

*Read-only; no source edit, no git mutation, no benchmark.*
