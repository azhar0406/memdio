# Phase 6 — C2 reference reconciliation (session 40)

**Purpose:** Close the precondition-5 missing/unreconciled items from `plans/work-p6-c5-preconditions-s40.md`
with independent, reproducible evidence. Docs-only; no source/plan/script edits; no commit/push/tag.

**Commands** below were re-run live (worktree `/home/node/work/memdio`), excluding the pre-existing
`phase5-results/` snapshot subtree as in prior audits. Note on tooling: ordinary `git grep` searches
**tracked** files only (it does **not** cover untracked files — the two untracked s40 records in this
dir are excluded). To also census untracked files the repo-wide `rg` command below was used; the
tracked-only `git grep` census is included separately for comparison.

---

## (1) GEMINI.md — independent enumeration of the "16 GEMINI refs" claim

**Claim location (source of the "16"):**
- `plans/phase6-execution-plan.md` L50 — "Redundant pointer; **16 files reference it** (`grep` below)."
- `plans/phase6-execution-plan.md` L85 — row 6: "If deleted, update **16** `GEMINI` refs
  (`plans/phase6-docs-consolidation-plan.md` L31, L101, L121–L123)."
- `plans/phase6-execution-plan.md` L199 — "update **16** `GEMINI` refs".

**The cited lines are consolidation-plan *planning text*, not live relative links or stale source
claims.** Independent enumeration:

```
$ git grep -c 'GEMINI\.md' -- plans/phase6-docs-consolidation-plan.md
plans/phase6-docs-consolidation-plan.md:12
$ git grep -n 'GEMINI\.md' -- plans/phase6-docs-consolidation-plan.md
31:  | GEMINI.md | 132 B | Squad pointer | MAYBE | ...
101:- Eliminates confusion when multiple agent pointers exist (CLAUDE.md, GEMINI.md, WARP.md)
121:**Option A (Strict):** Keep ONLY AGENTS.md as the single agent pointer. Delete GEMINI.md.
123:**Option B (Lenient):** Keep AGENTS.md as the PRIMARY pointer, but retain GEMINI.md as a legacy pointer...
125:**Recommendation:** Option A — strict single pointer convention. ...
150:- [ ] Decide on GEMINI.md (Option A: delete; Option B: banner as secondary)
248:- [ ] C1.4: Decision from operator on GEMINI.md: delete OR banner with "LEGACY — see AGENTS.md ..."
249:- [ ] C1.5: If GEMINI.md is deleted, verify no references exist (git grep "GEMINI.md")
336:- [ ] C5.1: Verify root has only: README.md, rust-ai-tooling.md, AGENTS.md, [GEMINI.md if retained]...
381:**Risk:** GEMINI.md fate undecided; ...
407:1. Decision on GEMINI.md: Strict delete (Option A) or banner in-place (Option B)? ...
420:- [ ] Root contains exactly one agent pointer (AGENTS.md) OR two (AGENTS.md + bannered GEMINI.md ...)
```

The consolidation-plan actually contains **12 `GEMINI.md` lines** — the "16" figure in execution-plan
L50/L85/L199 is **not independently reproducible** and appears to be an approximate count of
plan-document mentions, none of which are relative Markdown links. **`12` is the consolidation plan's
own line count, not a repository-wide mention count.**

**Exact dated census (correction 1), separated into mention census and live-link census:**

Current-tree mention census (dated; scope excludes the historical `phase5-results/` snapshot subtree and
`.git/`, includes untracked non-ignored Markdown), `2026-12-20T11:19:58Z`:
```
$ rg -a --hidden -n 'GEMINI[.]md' . \
    -g '*.md' -g '!phase5-results/**' -g '!.git/**'
mention_rc=0            mention_lines=705   mention_files=156
tracked_files=154       untracked_files=2
tracked_lines=674       untracked_lines=31
untracked_mention_files:
  plans/work-p6-c5-preconditions-s40.md
  plans/work-p6-c5-c2-reconcile-s40.md
consolidation_plan_mention_lines=12
```
Tracked-only `git grep` over the same scope (covers 0 untracked files, as expected for `git grep`):
```
$ git grep -n 'GEMINI[.]md' -- . ':(exclude)phase5-results/**'
git_grep_rc=0    tracked_lines=675   tracked_files=155
```
(The one-line / one-file difference from the Markdown census is `.gitignore:200`, a non-Markdown hit.)

Actual live Markdown target syntax over the same scope (rg exit 1 = no match):
```
$ rg -a --hidden -n -e '\]\([^)]*GEMINI[.]md'  . -g '*.md' -g '!phase5-results/**' -g '!.git/**'   # inline [x](GEMINI.md)
rg_inline_rc=1  # 0 matches
$ rg -a --hidden -n -e '\[[^]]*\]\[[^]]*GEMINI[.]md'  . -g '*.md' -g '!phase5-results/**' -g '!.git/**'  # ref-def
rg_refdef_rc=1  # 0 matches
```
Fresh checker JSON run (reviewer, independent) confirmed **zero broken `GEMINI.md` identities** and
**zero broken `memdio-issues.md` identities** among the 991 relative links (OK=596 WARN=0 FAIL=395,
exit 2 at that capture).

**Classification — actual stale claim vs historical/plan-only:**

- **Live relative Markdown links targeting `GEMINI.md`: 0.** No broken pointer exists anywhere in the
  tree (`git grep -nE '\]\([^)]*GEMINI\.md'` → no output; checker JSON → 0 broken identities).
- **README "GEMINI" hits** (README L177, L194, L204, L213, L219, L260) are the **Gemini model name**
  (e.g. `google/gemini-2.5-flash`), **not** the `GEMINI.md` pointer — not stale claims.
- **The 705-line / 156-file mention census** is overwhelmingly historical/plan-only: planning, review and
  audit documents **discussing `GEMINI.md` as a decision topic** (options A/B, recommendation, vote prep).
  They document the Q1 debate; they are not assertions that a pointer file currently exists and are not
  "refs to update" in the source-closure sense. **~100** is not an independent enumeration — the exact
  figures above are.

**Q1 A (strict single pointer / no-recreate) — does it resolve?**

```
$ ls -l GEMINI.md                                              # No such file or directory
$ git ls-files --error-unmatch GEMINI.md                       # error: did not match any file(s)
$ git check-ignore -v GEMINI.md                                # .gitignore:200:GEMINI.md  GEMINI.md
$ git log --all --oneline -- GEMINI.md | wc -l                 # 0  (no commit ever touched it)
```

`GEMINI.md` is **absent, untracked, gitignored (`.gitignore:200`), 0 commits**. Decision `v1797614925`
`decisions.md` L246/L253 (**A**, unanimous): "strict delete/single pointer (no GEMINI); update/verify
refs". Because (a) no pointer file exists, (b) no relative link targets it, and (c) the ignore rule
already covers it, **Q1 A is satisfied by current absence — no source edit remains**. The "16 GEMINI
refs" were consolidation-plan planning text; Q1 A requires **no rewrite** of planning documents (they
record the decision topic). The only item the preconditions report flagged — that the "16" count was
not independently evidenced — is now **closed: the count is unsupported (actual 12 in consolidation-plan;
0 live links), and no source action is required.**

---

## (2) Q1/Q2/Q5 reconciled references + implementation evidence; Q6/Q7 gated status

**Q1 — `GEMINI.md` (decision A, `decisions.md` L246/L253):** implemented as no-op retirement.
`GEMINI.md` not recreated, absent, untracked, ignored, 0 commits (see (1)). **Reconciled.**

**Q2 — `memdio-issues.md` (decision A, `decisions.md` L256/L264):** kept at root as live tracker.

```
$ ls -l memdio-issues.md                                       # -rw-r--r-- 1537 B (present at root)
$ git status --short memdio-issues.md                          # (clean — unmodified)
```

**Reconciled.** Kept at root ⇒ its references resolve. The "8 refs" cited (consolidation-plan L36,
L151, L250, L409) are planning-text anchors pointing at the correct flat location; no source rewrite
needed. (Root `memdio-issues.md` line count varies 1537 B across sessions — that is normal live-tracker
drift, not a reconciliation gap.)

**Q5 — `README.md` perf table (decision B, `decisions.md` L267/L275):** UNVERIFIED banner inserted.

```
$ grep -n 'UNVERIFIED' README.md                               # 20:> **UNVERIFIED — needs Phase 4 benchmark data confirmed.**
$ sed -n '18,26p' README.md                                     # Performance header + banner + table intact
```

**Reconciled.** Banner at L20; table numbers/footnote unchanged; no `1.3x` claim (README L18–26 only
edited). The underlying numbers stay unverified **by decision** (no Phase 4 benchmark) — inherent to
Q5 B, not a gap.

**Q6 — `plans/` restructure depth (decision A, `decisions.md` L278/L286): lean index README + leaf-move
archive. Gated/partially implemented.**

```
$ ls -d plans/archive && ls -l plans/README.md                 # plans/archive (dir) + plans/README.md (index) present
$ git ls-files plans/archive/ | grep -v 'phase0/' | wc -l      # 3030 tracked leaf moves (filenames preserved)
$ ls plans/phase6-c3-execution-log*                             # No such file or directory
```

Lean variant implemented: `plans/README.md` (index) exists (`plans/README.md:5-19`: 3,029 eligible files
moved to `plans/archive/`, 3,030 archive files, filenames preserved); the full `active/` +
`archive/phase0/{categories}` restructure (Q6 B) was **not** done — consistent with A. Q6 affects C3
(execution-plan row 11, *Affects C3*). **Reconciled (MET):** the selected lean archive is on disk. The
C3 execution log required by `plans/phase6-c5-prep-s23.md` **L722** ("C3's execution log exists and
matches §10 V2") is **absent** — but this is a **C5 sequencing / V2 dependency, not a C2 reference gap**;
it does not affect item 5. `ls plans/phase6-c3-execution-log*` → No such file or directory.

**Q7 — `phase6-ops-docs.md` fate (decision A, `decisions.md` L289/L297):** keep as separate deferred
plan (C7). **Gated (deferred).**

```
$ ls -l plans/phase6-ops-docs.md                               # 32963 B, present (untouched, deferred)
```

Recorded and implemented as deferred: `phase6-ops-docs.md` remains a separate plan owned by C7, which
is gated on Phase 1 release + D-001 (`plans/phase6-execution-plan.md:187-193`) and is intentionally
excluded from the C5 executable window (`plans/phase6-execution-plan.md:224`; *Affects C7*). **MET as
deferred** — no action pending in C5's path.

---

## (3) Precondition 5 status

**Superseded conclusion:** the earlier draft of this record rendered item 5 as "PARTIALLY MET / NOT fully
met" (listing the validator suite, the C3 execution log and the strict gate as item-5 gaps). That is
**superseded** here; see Correction 2 in the review. The governing predicate for audit §6 item 5
(`plans/work-phase6-c5-contingency-audit-fix2-s24.md:214`) is simply: *"Recorded C2 user decisions and
reconciled references for every contingent action."* Validators belong to item 1 (lines 205-206); the
checker baseline/remediation route and absolute gate belong to item 4 (lines 211-213); the C3 execution
log is a C5 sequencing/V2 dependency (`plans/phase6-c5-prep-s23.md:722`), and prep §5 limits C2's
contingent dispositions to **Q1/Q2/Q5** (`plans/phase6-c5-prep-s23.md:397-406`) — Q6 affects C3 and Q7
affects C7 (`plans/phase6-execution-plan.md:204-205`). None of those are C2 reference-reconciliation gaps.

**Item 5 is FULLY MET** — every contingent action is recorded and its reference/implementation is
reconciled on disk:

| Decision | Binding record | On-disk / reconciled state | Item-5 result |
|---|---|---|---|
| **Q1 A** GEMINI.md | `decisions.md:246-254` (v1797614925, 4×A) | Absent, untracked, ignored (`.gitignore:200`); **0** live Markdown targets and **0** checker broken identities; no source edit needed | **MET** |
| **Q2 A** memdio-issues.md | `decisions.md:256-265` (v1797614938, 5×A) | At root, 1537 B, unmodified; `plans/README.md:40` links `../memdio-issues.md`; 0 broken identities (prep §5 C2-b: 0 relative links to it) | **MET** |
| **Q5 B** README perf table | `decisions.md:267-276` (v1797614940, 5×B) | `README.md:20` UNVERIFIED banner; table/footnote at L22-30 unchanged; no `1.3x` claim (`rg '1.3x' README.md` rc=1) | **MET** |
| **Q6 A** plans/ depth | `decisions.md:278-287` (v1797614946, 5×A) | Lean index `plans/README.md:5-19` + 3,030 leaf moves, no `archive/phase0/`; `test -d plans/archive/phase0` rc=1 | **MET** (C3 log is a separate sequencing dependency) |
| **Q7 A** ops-docs fate | `decisions.md:289-298` (v1797614947, 5×A) | `plans/phase6-ops-docs.md` present, 32963 B, unmodified; C7 deferred (`execution-plan:187-193`) and excluded from window (`execution-plan:224`) | **MET as deferred** |

**Overall C5 status:** C5 remains **BLOCKED**, but by **preconditions 1 and 4** (and the governing-plan
conflicts in §b of the s40 audit), **not** by precondition 5. The concrete remaining actions, each owned
outside this C2-reference-reconcile stream, are:

1. **Precondition 1 — corrected, executable validators + fixture output** (`plans/phase6-c5-prep-s23.md`
   §10; audit §4.2). **Unmet.** (Validator code/test missing; unrelated to C2 refs.)
2. **Precondition 4 — fresh checker baseline + passing absolute strict gate.** **Unmet.** The gate is
   still **RED**: `python3 scripts/check_relative_links.py --root . --strict` → exit 2. Counts are
   time-sensitive and have drifted across sessions (the `OK=595 WARN=0 FAIL=392` figure in the s40 audit
   is **historical**; the independent review captured `OK=596 WARN=0 FAIL=395` at
   `2026-12-20T11:19:58Z`; this run returned `OK=599 WARN=0 FAIL=404`, exit 2). No count is described as
   "baseline unchanged". Until the absolute gate reaches `exit 0, FAIL=0, WARN=0`, C5 sign-off is blocked.
3. **Q6 sequencing — C3 execution log** (`plans/phase6-c5-prep-s23.md:722`). Absent; a C5/V2
   dependency, not a C2 reference gap.

**Verdict (current, unambiguous):** Every C2 contingent action is recorded and its references are
reconciled — **precondition 5 is fully met**. Overall C5 stays **BLOCKED** by preconditions 1 and 4
(plus the §b governing-plan conflicts), which are correctly labelled here and are not C2 reference gaps.

---

## Verification (re-run, session 40)

- `git ls-files | grep -i 'gemini'` → no `GEMINI.md` (untracked/absent).
- `git grep -nE '\]\([^)]*GEMINI\.md' -- ':!*phase5-results*'` → 0 relative links.
- `git grep -c 'GEMINI\.md' -- plans/phase6-docs-consolidation-plan.md` → 12.
- `ls -l GEMINI.md` → absent; `git check-ignore -v GEMINI.md` → `.gitignore:200`; `git log --all -oneline -- GEMINI.md` → 0 commits.
- `ls -l memdio-issues.md` → 1537 B at root; `git status --short memdio-issues.md` → clean.
- `grep -n 'UNVERIFIED' README.md` → L20.
- `ls -d plans/archive && ls -l plans/README.md` → present; `git ls-files plans/archive/ | grep -v phase0/ | wc -l` → 3030.
- `ls plans/phase6-c3-execution-log*` → absent.
- `ls -l plans/phase6-ops-docs.md` → present (deferred).
- `python3 scripts/check_relative_links.py --root .` → `OK=599 WARN=0 FAIL=404`, exit 2 (RED). The
  `OK=595 WARN=0 FAIL=392` figure from the s40 audit is **historical**; the independent review captured
  `OK=596 WARN=0 FAIL=395` at `2026-12-20T11:19:58Z` and this run returned `OK=599 WARN=0 FAIL=404`;
  counts drift session-to-session (concurrent fixtures) and are not "baseline unchanged". The absolute
  strict gate has **not** turned green. The report (the only new file) added no new diagnostics.

Only `plans/work-p6-c5-c2-reconcile-s40.md` was added. No source/plan/script edits. No commit/push/tag.
