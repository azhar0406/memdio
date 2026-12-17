# P6 C4 rewrite fix3 — review prep note (s24)

**Task:** read the required change in
`plans/review-phase6-c4-execution-checklist-rewrite-fix2-s24.md` and the response in
`plans/phase6-c4-execution-checklist-rewrite-fix3-s24.md`, and list the facts a reviewer must
verify read-only before ruling on fix3.
**Mode:** READ-ONLY. This file is the only write. No source, plan, decision, checklist, checker or
evidence file was edited; no commit, push, tag or remote action; no benchmark. The only command run
outside a plain read was the repository's own link checker writing JSON under `/tmp/opencode/`
(no repo path touched).
**Capture:** 2026-12-17T09:44–09:52Z, branch `phase5-parity`, HEAD `2205f8c` at the last check
(shared worktree; fix3 captured at `a10cb34`, HEAD has since moved).
**Objects under review:** review-fix2 (2,954 B, 09:27Z), fix3 (15,250 B, 09:42:02Z), fix2
(305 lines), checklist `…rewrite-fix-s24.md`, `plans/phase6-execution-plan.md`,
`scripts/check_relative_links.py`.

---

## 0. What the reviewer is actually deciding

The review's single required change is narrow: **do not let L1's non-strict `FAIL=0, WARN=100` run
count as passing C4's link gate without an explicit acceptance-owner decision**, keep L3 separately
labeled as a gate relaxation, and correct the closure/status claims so "link-gate semantics remain
unresolved."

Fix3 claims to resolve this in §2–§4 while declaring RC1 **not closed** and C4 **BLOCKED**. The
review therefore turns on factual accuracy of the criterion/authority, the checker semantics, the
time-bound measurement, and whether the fix's supersession is complete. Each item below is a fact to
re-verify, not a conclusion.

---

## 1. Review required change — transcription and coverage

| # | Fact to verify | Where | How to verify |
|---|---|---|---|
| **V1-1** | The required change is quoted/restated faithfully: non-strict L1 must not satisfy the criterion without an explicit acceptance-owner decision; L3 stays separately labeled; closure claim corrected. | review-fix2 §"Required change" 1; fix3 :24–35, :180–185 | Read both; confirm fix3's disposition row contains all four sub-requirements and does not drop the "update the closure claim" clause. |
| **V1-2** | The disposition table's **"Closed in §2–§4"** is about the *review item being addressed*, not about *RC1 being closed*. The same document says "**RC1 is not closed**" (:17, :180). | fix3 :28, :17, :180–185 | Check that a reader cannot read :28 as a closure claim. If the wording is ambiguous, that is a residual defect. |
| **V1-3** | The verdict, §4.1, §4.3 and the gate table all agree that link-gate semantics are unresolved and no acceptance-owner decision exists. | fix3 :15–20, :180–185, :200–218 | Grep for "closed", "resolved", "PASS" and confirm no statement outside §1–§2 says the gate is resolved. |
| **V1-4** | Fix3 does not claim any route, owner, waiver or decision is currently recorded. | fix3 :88–89, :141–142, :171–172, :212 | Confirm against the live tree (§6 below) that no such record exists. |

---

## 2. Governing criterion and authority — the load-bearing facts

| # | Fact to verify | Evidence | Note for the reviewer |
|---|---|---|---|
| **V2-1** | The "controlling checklist" really says: **zero broken relative links**, command `python3 scripts/check_relative_links.py --root . --strict`, strict additionally rejects warnings, recording RED is not passing, waiver must be separately authorized. | `plans/phase6-c4-execution-checklist-rewrite-fix-s24.md:135–142` | Read the lines verbatim (gate 5). Fix3's quote at :62–67 must not paraphrase away "zero broken" or the waiver clause. |
| **V2-2** | That checklist file is itself **not an approved document**: its own review is `CHANGES_REQUESTED` (`plans/review-phase6-c4-execution-checklist-rewrite-fix-s24.md`, 08:52Z), including an unresolved link-remediation-ownership defect. | review of the checklist, 2,069 B | Verify whether a CHANGES_REQUESTED checklist can be "controlling" for acceptance, or whether the execution plan's criterion is the authority. Fix3 asserts "controlling" without stating the checklist's review status — a likely review question. |
| **V2-3** | `plans/phase6-execution-plan.md:136` also states "Zero broken relative links" but with the **non-strict** command `python3 scripts/check_relative_links.py → missing=0`; `:170` is C4's non-strict verification command. | execution plan :136, :170 | Fix3 cites only :170. Verify whether :136 (the plan's own acceptance line) changes the "strict is controlling" argument, and that :170 is the C4 line, not C3/C5. |
| **V2-4** | No document defines the role "**acceptance owner**" for the C4 link criterion. Fix2 §2.3 L3 previously named the authority ("user for the acceptance rule, supervisor only for recording a plan-owner amendment"); fix3 replaces that with an undefined role. | fix2 §2.3 L3; fix3 :113–116, :131; `decisions.md` (D-001…D-008) | Verify `decisions.md` and the plans for any recorded C4/link criterion owner or decision. If none exists, fix3's required approval path is not actionable as written and the role must be named. |
| **V2-5** | The plan-owner amendment alone cannot lower the criterion; L3 is a gate relaxation requiring the acceptance authority, not a supervisor/plan-owner decision. | fix3 :108–120, :126–137 | Confirm the distinction is preserved in §3's replacement gate text and in §4.2, not only in §2. |
| **V2-6** | The planning-only hold is real and still applies: `decisions.md` D-003 forbids source changes, remote access, benchmarks and commits while Phase E is held; no C4 execution is authorized. | `decisions.md:26–35`; fix3 :204 | Verify D-003 text; confirm fix3 does not itself authorize an edit. |

---

## 3. Checker semantics — verify, do not trust the summary

| # | Fact to verify | Evidence | What must hold |
|---|---|---|---|
| **V3-1** | Exit contract: `0` clean; `2` when broken links exist **or** (`--strict` and any warnings); `3` usage error. | `scripts/check_relative_links.py:14–15`, `:270–273` | Read the `main()` return: `if result.broken or (args.strict and result.warnings): return 2`. |
| **V3-2** | Therefore a policy producing `FAIL=0, WARN=100` exits 0 non-strict and **2** under `--strict`. Fix3's central claim (:70–71, :102, :163) depends on this. | checker `:270–273` | Confirm no other branch downgrades warnings. |
| **V3-3** | `WARN` is currently produced **only** for a missing target whose resolved path falls under `("docs","history","legacy-plans")`; `.cao-tasks` links are `fail`, not `warn`. | checker `:32–33`, `:173–178`, `:188–193` | Verify that fix2's L1b "classify `../.cao-tasks/**` as WARN (same policy class as `docs/history/legacy-plans/`)" requires a **code change**, and that snapshot-skip likewise requires code. |
| **V3-4** | Under the hypothetical L1b policy, `WARN=100` is asserted but **not currently measurable** — no modified checker exists on disk. | fix3 :100–106 | Check fix3 labels this a projected, not observed, result; a projection must not be written as a measurement. |
| **V3-5** | The "strict-compliant L1" alternative (fix3 :106–112) names **no concrete mechanism** (e.g. treat `.cao-tasks` as skipped/external vs resolve the links vs reduce warnings another way). | fix3 :106–112 | Verify the option is executable as written; if not, it is an unresolved design gap, not a route. |

---

## 4. Time-bound measurement — recompute, expect drift

At capture fix3 states: `OK=531 WARN=0 FAIL=359`, exit 2, 2,111 Markdown files, 890 relative links,
breakdown 258/100/1. Read-only rerun at **09:50Z** gave:

```
.venv/bin/python scripts/check_relative_links.py --root . --strict --json /tmp/opencode/c4link-prep2.json
scanned_files=2224  total_targets=890  ok=531  warn=0  fail=359  exit=2
```

| # | Fact to verify | Finding at 09:50Z | Review implication |
|---|---|---|---|
| **V4-1** | `OK/WARN/FAIL` totals and exit code | **Match**: 531/0/359, exit 2 | Stable |
| **V4-2** | `total_targets` = 890 | **Match** | Stable |
| **V4-3** | `scanned_files` = 2,111 | **Drift**: 2,224 now | The count is explicitly time-bound; fix3's gate text should not present 2,111 as current. Reviewer must re-run and require the timestamp. |
| **V4-4** | 258 snapshot-tree failures are "86 per each of three scanned tree layers" | **Wrong now**: two layers — `source-snapshot-final-s24/tree` **172** + `source-snapshot-s24/tree` **86** = 258 | The 258 total holds; the 3×86 distribution does not. Fix3 (:51–53, :96–99, :152–155) inherits the stale "three tree layers" claim from fix2/review. Recompute per layer. |
| **V4-5** | 100 `.cao-tasks` failures across **eight** tracked plans, 21 distinct targets | **Match**: 8 files, 21 distinct targets, 100 links (e6-acceptance-checklist 9, e6-verify-completion 29, phase3-abi3-decision 3, phase3-linux-targets 3, phase3-remote-runbook-mac 2, phase3-wheel-matrix 14, release-cut-workflow 25, work-p5-master-evidence-index 15) | Verify the eight-file claim and that all are tracked. |
| **V4-6** | 1 real typo at `plans/phase3-linux-targets.md:320` (`phase3-wheel极matrix.md` → `phase3-wheel-matrix.md`) | **Match**; target is the only non-snapshot, non-`.cao-tasks` failure | Verify the real file name on disk. |
| **V4-7** | `.cao-tasks/20261205-phase0-resume/` is gitignored and absent | **Confirmed absent** (`ls` → no such file) | Verify only if the review disputes the classification. |
| **V4-8** | `README.md`, `docs/`, `plans/phase-plan.md`, `plans/stale-claims-recheck.md` are clean | **Confirmed 0 failures** in each | Re-check; the claim is used to argue the block is policy, not C4's own files. |
| **V4-9** | 258+100+1 = 359 partition is exhaustive and non-overlapping | **Confirmed** by classifying the JSON | Require the reviewer to reproduce the partition, not just the totals. |

**Rule for the review:** any count is a capture measurement; a mismatch in `scanned_files` or layer
distribution is expected drift and must not be scored as a factual error **unless** fix3 presents it
as current/stable.

---

## 5. Supersession and preservation — what fix3 must not silently drop

| # | Fact to verify | Where | Failure mode |
|---|---|---|---|
| **V5-1** | Fix3's supersession sentence is "supersedes fix 2 where they differ" (:6) and §3 "replaces fix 2 §2.5" (:145). | fix3 :6, :145 | Confirm whether this is enough to withdraw fix2 §2.3's surviving sentence "**C4's gate must be the execution-plan-faithful non-strict command**" (fix2 :129–131). Fix3 corrects L1a/L1b/L1c "remain as in fix2 §2.3. However…", but never quotes/withdraws that sentence. A reviewer should require an explicit line-level withdrawal or a note that fix3 governs where they differ. |
| **V5-2** | §3's replacement gate 5 replaces **fix2 §2.5**, not the checklist's own gate 5 (fix3 cannot edit the checklist). | fix3 :145–172 | Verify the replacement is labeled as a proposal for amendment, and does not read as an already-amended checklist. |
| **V5-3** | RC2 is retained **by reference** and unchanged: V1 owner/deliverables/frozen hash, 13-case matrix, V2 five supplemental checks, write-location authorization, gate 3 text. | fix3 :186–193; fix2 §3.1–§3.6 (:178–262) | Confirm those fix2 sections exist and fix3 adds no conflicting validator claim. |
| **V5-4** | Verified facts from fix2 §1 are retained: ordering, C3 owns row 10, E3 not C5 by default, D5 authorization gap, D-006 precedent only, `status.md:159` not approval, P1–P8 limitations, ACTIVE dispositions. | fix3 :186–193 | Spot-check that fix3 does not reintroduce "D5 authorized" or "row 10 assigned". |
| **V5-5** | C6 read-only/downstream and C3 edit-set exclusions are cited correctly. | fix3 :83–86; execution plan `:163`, `:181`, `:183`, `:191` | Verify each line number and wording. `:163` = C3 file set; `:181` = C6 "none — read-only"; `:191` = DAG `C4→C5→C6`. |
| **V5-6** | No gate is silently upgraded or waived: blocked table lists D5 authorization, E3/C3 row-10 ownership, P-input review, validator, link gate, C4 execution; all remain blocked/unassigned. | fix3 :195–210 | Compare against fix2's gate table; any gate that changed status without evidence is a defect. |

---

## 6. Live-record checks — confirm the "nothing is recorded" premise

| # | Fact to verify | How (read-only) |
|---|---|---|
| **V6-1** | No acceptance-owner decision for the link gate exists in `decisions.md` (D-001…D-008 are Phase 4/5/E6 matters; none names C4 link acceptance). | `grep -n -i 'link\|C4\|criterion' decisions.md`; read D-003 and the pending list. |
| **V6-2** | No link-route amendment exists in `plans/phase6-execution-plan.md`: `:136` and `:170` still carry the non-strict command; no snapshot-skip/`.cao-tasks` policy is recorded. | `grep -n check_relative_links plans/phase6-execution-plan.md`; the file is unmodified since commit (git status empty). |
| **V6-3** | No checker change exists: `WARN_DIR_SEGMENTS` is still `("docs","history","legacy-plans")`, no snapshot-skip, no `.cao-tasks` handling. | read checker `:32–33`, `:173–178`; `git status --short scripts/check_relative_links.py` empty. |
| **V6-4** | Citeable decision IDs already used elsewhere (D-006 move-not-delete, D-007 E6, D-003 hold) are not link-gate authorizations. | read `decisions.md:26–53`. |
| **V6-5** | Fix3 is the only new file and the governing inputs are unchanged. | `git status --short` on fix3, fix2, review, checklist, execution plan, checker, `decisions.md`, `phase3-linux-targets.md` — all clean at capture. |

---

## 7. Document integrity and read-only claims

| # | Fact to verify | Finding |
|---|---|---|
| **V7-1** | Fix3 exists, is non-empty, timestamped, and states its mode/HEAD. | 15,250 B, mtime `2026-12-17T09:42:02Z`; header says 09:40–09:42Z at HEAD `a10cb349…`. |
| **V7-2** | The capture HEAD claim is plausible (the worktree is shared and has moved since). | HEAD `0bd1886` → `2205f8c` during this prep; do not score HEAD drift against fix3, but do require it to be labeled a snapshot. |
| **V7-3** | No source/evidence/plan edit was made by fix3. | `git status --short` empty for the five inputs; `phase5-results` clean. |
| **V7-4** | No benchmark/test claim: fix3 reports none and runs none. | Read §5 and the closing line; confirm no fabricated command output. |

---

## 8. Ordered review checklist for fix3

1. Confirm the review's required change is fully covered (§1) and that "Closed in §2–§4" cannot be
   misread as RC1 closure (V1-2).
2. Verify the governing criterion text at checklist `:135–142` **and** the checklist's own
   CHANGES_REQUESTED status (V2-1, V2-2). Decide whether "controlling" is justified; if not, require
   the authority to be named.
3. Resolve the "acceptance owner" question: is the role defined anywhere, and is the fix2 "user for
   the acceptance rule" mapping deliberately dropped or accidentally lost? (V2-4)
4. Re-run the strict checker read-only; confirm 531/0/359 exit 2 and record `scanned_files` and the
   per-layer snapshot split (V4-1…V4-4). Treat 2,111 and "3 × 86" as stale if reproduced as current.
5. Recompute the 258/100/1 partition and the eight-plan `.cao-tasks` attribution (V4-5…V4-9).
6. Verify checker exit semantics and that L1's `WARN=100` result is projected, not observed
   (V3-1…V3-5).
7. Check supersession: fix2 §2.3's surviving non-strict sentence, the checklist gate-5 scope, and
   RC2/§1 retention (V5-1…V5-6).
8. Confirm no route/owner/decision is recorded (V6-1…V6-5) and that all six gates remain blocked
   (V5-6).
9. Confirm read-only and document integrity (V7).

**Likely verdict drivers:** (a) whether "controlling checklist" is defensible while that checklist is
CHANGES_REQUESTED and while execution-plan `:136` states the same zero-broken criterion with a
non-strict command; (b) whether an undefined "acceptance owner" makes the approval path
unactionable; (c) the stale "three tree layers / 86 each" and 2,111-file figures being restated as
current. If (a)–(c) are unresolved, the required change is only partially satisfied even though the
central prohibition (no non-strict pass without a decision) is correctly stated.

---

## 9. Live facts at capture (recheck, do not carry forward)

- HEAD `2205f8c` at 09:52Z; branch `phase5-parity`; shared worktree, HEAD moved during the prep.
- Strict scan at 09:50Z: `scanned_files=2224`, `total_targets=890`, `OK=531 WARN=0 FAIL=359`,
  exit 2; snapshot split 172 + 86; 100 `.cao-tasks` over 8 plans / 21 targets; 1 typo.
- `.cao-tasks/20261205-phase0-resume/` absent; `decisions.md` has no C4 link-gate decision;
  checker unchanged; `phase5-results` clean.
- No acceptance-owner record, route selection, or owner assignment exists on disk at 09:52Z.

**Read-only confirmation:** only this prep note was written; the link checker wrote JSON only under
`/tmp/opencode/`; no repository file, evidence path or Git state was modified.