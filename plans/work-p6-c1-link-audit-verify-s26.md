# P6-C1-LINK-AUDIT-VERIFY-S26 — Verification of `plans/work-p6-c1-exec-plan-link-audit-s25.md`

**Task:** verify the claims in `plans/work-p6-c1-exec-plan-link-audit-s25.md` (39 lines, 2,110 B,
mtime 11:38Z) against live files.
**Mode:** READ-ONLY. No source, plan, decision or evidence file edited; no git mutation; no benchmark;
no network. The only writes are this report and a checker JSON/out pair under `/home/node/tmp/s26/`
(outside the repo).
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`, HEAD `e1b9066`
(`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`).

**Verdict: CHANGES REQUESTED** — 1 major, 4 minor defects. All three *link* verdicts are correct and
independently reproduced; the defect is in the audit's own status table (it reports the **target**
paths as existing when `docs/history/legacy-plans/` does not exist) plus two evidence/exclusion
imprecisions.

---

## 0. Commands used (read-only)

```bash
ls -la docs/ docs/history/ docs/history/legacy-plans/ docs/releases/phase0/
ls -la IMPLEMENTATION_PLAN.md MVP_PLAN.md memdio-complete-plan.md progress-checklist.md
git ls-files docs/history/ ; git status --porcelain -- docs/
ls -la plans/phase6-c1-execution-plan-draft-s24.md plans/phase-plan.md
sed -n '55,110p;186,250p;274,335p' plans/phase6-c1-execution-plan-draft-s24.md
python3 scripts/check_relative_links.py --root . --strict --json /home/node/tmp/s26/c1-before.json \
        > /home/node/tmp/s26/c1-before.out 2>&1 ; echo "exit=$?"
python3 -  # (a) link-extract the 4 sources; (b) repo-wide scan for targets naming the 4 names;
           # (c) fence/inline-code classification of every hit; (d) README target extraction;
           # (e) JSON totals/broken rows naming the 4 names or legacy-plans
grep -n 'href\|refdef\|autolink' (python equivalent) over the 4 sources
git ls-files '*.json' | scan for the 4 filenames
```

Independent checker result (live, this pass):

```
scanned_files=2535  total_targets=890  ok=531  warn=0  fail=359  exit=2
broken rows naming the four files or 'history/legacy-plans': 0
broken rows under /docs/: 0
```

This reproduces the C1 draft's documented target totals exactly (890 / 531 / 0 / 359, exit 2); only
`scanned_files` drifted (2331 → 2344 → 2535) as concurrent sessions add Markdown, which the C1 draft
already flags as time-sensitive.

---

## 1. Claims verified CORRECT

### 1.1 §1 — the four planned moves are the C1 draft's moves

`plans/phase6-c1-execution-plan-draft-s24.md` §1 (L55–68) lists exactly four `git mv` leaf moves:

`docs/history/{IMPLEMENTATION_PLAN,MVP_PLAN,memdio-complete-plan,progress-checklist}.md`
→ `docs/history/legacy-plans/<same name>` (no renames).

Live state matches the draft's §2 pre-state: the four sources exist and are tracked
(`git ls-files docs/history/` → exactly those four), `docs/history/legacy-plans/` is absent,
`docs/README.md` is absent, `git status --porcelain -- docs/` is empty, and
`docs/releases/phase0/` (2 tracked files) is present. The s25 audit's "Exist" is therefore **true of
the sources** — see D1 for the column problem.

### 1.2 §2.1 — no live inbound Markdown links (confirmed)

- Repo-wide extraction over 1,137 Markdown files (tracked + untracked, excluding snapshot trees)
  finds **24** link-like targets naming one of the four files or `history/legacy-plans`.
- Every one of the 24 is inside a **fenced code block** (the drafted `docs/README.md` and move lists
  reproduced in the C1 plan and inventory docs) or an **inline code span** (backticked examples such
  as `` `[p](docs/history/MVP_PLAN.md)` `` in `phase6-c1-execution-checklist-s24.md:103`,
  `review-phase6-c1-prep-s23.md:8`, `work-p6-c1-checker-path-audit-fix2-s24.md:57`,
  `work-phase6-c1-readme-ref-inventory-s23.md:52`). The checker blanks both forms
  (`scripts/check_relative_links.py:44–47`, `strip_code()` at `:114–129`).
- The checker's own JSON confirms it: **0** of 890 targets name any of the four files or
  `history/legacy-plans`, and 0 broken rows fall under `docs/`.

So "No live inbound Markdown links target these files" is **correct**; only the parenthetical
exclusion list is wrong (D2).

### 1.3 §2.2 — no outbound relative links (confirmed exactly)

| Source | Inline links | Kind |
|---|---|---|
| `docs/history/IMPLEMENTATION_PLAN.md` | 0 | — |
| `docs/history/MVP_PLAN.md` | 0 | — |
| `docs/history/memdio-complete-plan.md` | 10 | all `#anchor` self-links |
| `docs/history/progress-checklist.md` | 0 | — |

The ten anchors are `#1-executive-summary`, `#2-tech-stack`, `#3-system-architecture`,
`#4-technical-specifications`, `#5-implementation-phases`, `#6-production-features`,
`#7-testing--quality-assurance`, `#8-deployment--operations`, `#9-performance--scalability`,
`#10-timeline--milestones`. The audit's example `(#1-executive-summary)` is real
(`memdio-complete-plan.md:6`). No `href=`, no reference definitions, no `<http…>` autolinks, no bare
relative paths in any of the four. This matches the C1 draft §4.3 ("only 10 `](#anchor)` … in
`memdio-complete-plan.md`").

### 1.4 §2.3 — root `README.md` has zero relative targets (confirmed)

Live `README.md` contains exactly **one** Markdown link —
`https://github.com/xiaowu0162/LongMemEval` — and **0** relative targets, no images. Matches the C1
draft §2/§4.1 ("1 external URL, 0 relative targets"; the `phase4-results/...` mentions are backticked
text, not links).

### 1.5 §2.4 — the planned `docs/README.md` has exactly 6 relative links (confirmed)

C1 draft Step 6 (L186–215) gives the exact file, and it contains precisely:
4 links to `history/legacy-plans/{IMPLEMENTATION_PLAN,MVP_PLAN,memdio-complete-plan,progress-checklist}.md`,
plus `../plans/phase-plan.md` and `../status.md`. The two `../` targets exist now
(`plans/phase-plan.md`, 13,200 B; `status.md` present). The four `history/legacy-plans/` targets do
not exist yet and will only exist after the moves — the audit states this ("targets will exist
post-move"), so "Valid" is correct as a post-move statement.

### 1.6 §3 — conclusion

Given §1–§2.4 hold, "All planned movements and links are consistent with the current filesystem state
at HEAD. No link breakages are anticipated" is **sound**, with the caveats in D1/D4.

---

## 2. Defects

### MAJOR

**D1 — The status table reports the *target* paths as existing; they do not exist.**
The table's only status column, "Status (HEAD)", sits under **Target Path** and reads "Exist" for all
four rows:

| Source Path | Target Path | Status (HEAD) |
|---|---|---|
| `docs/history/IMPLEMENTATION_PLAN.md` | `docs/history/legacy-plans/IMPLEMENTATION_PLAN.md` | **Exist** |

Live: `ls docs/history/legacy-plans/` → `No such file or directory`. The C1 draft's own pre-state
table says the same (`docs/history/legacy-plans/` → "**absent**"; `docs/README.md` → "**absent**").
Only the sources exist. Because the column is unlabelled and attached to the target, the table can be
read as "the moves are already done", which is exactly the fail-closed condition C1's preflight is
built to catch. Fix: replace with two explicit columns ("Source exists (HEAD)" = yes; "Target exists
(HEAD)" = **no — `legacy-plans/` absent**) or label the current column "Source present".

### MINOR

**D2 — §2.1's exclusion clause is inaccurate.**
"(excluding the C1 execution plan and JSON diagnostic logs)" — the actual excluded material is:
(a) fenced drafts not only in the C1 plan but also in
`work-phase6-c1-readme-ref-inventory-s23.md:89–92`, `…-fix-s24.md:310–313`,
`…-fix2-s24.md:253–256`; and (b) inline-code examples in at least four other plans (listed in §1.2).
Moreover **no repository JSON names the four files** (`git ls-files '*.json'` scan → 0), so "JSON
diagnostic logs" refers only to out-of-repo `/tmp` checker output. Rewrite as: "the only occurrences
are inside fenced code blocks / inline code spans, which `scripts/check_relative_links.py` blanks; the
checker found 0 of 890 targets naming them."

**D3 — No capture anchor: the audit has no HEAD, timestamp or command.**
The objective promises "against current HEAD", but the document records neither a hash nor an instant
nor the method commands. Live HEAD at verification is `e1b9066`; the C1 draft's capture is
`97c5c8c` @ 2026-12-17T10:25Z, and the checker's `scanned_files` moves every few minutes
(2331 → 2344 → 2535). Fix: add `HEAD`, `UTC`, and the exact command(s), as the C1 draft does.

**D4 — The repo-wide gate context is missing, so "no breakages" can be misread as "gate green".**
The independent run reproduces **531 ok / 0 warn / 359 fail / exit 2**. The C1 acceptance model is
delta-based (C1 draft §5.1 "Absolute clean gate … is BLOCKED … not C1's to fix"; §5.2 expected delta).
The audit should state that no link breakage is *introduced* while the checker is already red, so a
reader does not take §3 as a green gate. One sentence; no verdict change needed.

**D5 — §2.4 cites nothing, and omits the ordering constraint the C1 draft makes explicit.**
The 6-link content comes from C1 draft Step 6 (L186–215) / inventory fix2 §4, which the audit should
name. The draft also requires the **moves to run before** `docs/README.md` is created: until then the
four destination links are `WARN`, and `--strict` promotes WARN to exit 2 (draft §4.2, §4.5). The
audit's "Valid" is only true in the post-move order; say so.

---

## 3. Effect on C1 readiness

Nothing in the live tree contradicts the audit's conclusions: no inbound link is broken by the four
moves, the four sources have no outbound links that need rewriting, root `README.md` contributes
nothing, and the planned `docs/README.md` points at six resolvable targets once the moves are done.
C1's own open items (159+ pre-existing failures, delta-based acceptance, `plans/README.md` absent) are
documented in the C1 draft and are outside this audit's scope. The defects above are accuracy and
provenance issues in the write-up, not a change in C1 readiness.

## 4. Minimum fix set

1. Split/label the status column so targets are reported as **absent** (`legacy-plans/` does not exist).
2. Replace the §2.1 exclusion clause with the fence/inline-code explanation and cite the checker's
   `0 of 890` result.
3. Add capture anchor (HEAD `e1b9066` or current, UTC, exact command) to the header.
4. Add one line recording the current gate state (531 ok / 0 warn / 359 fail / exit 2) and that C1 is
   judged on delta, not on a green gate.
5. In §2.4, cite C1 draft Step 6 and state that the moves must precede `docs/README.md` creation
   (otherwise the four links are WARN and `--strict` exits 2).

---

*Read-only verification. Only this file was written inside the repository (plus checker output under
`/home/node/tmp/s26/`). `docs/`, `plans/`, `scripts/`, `tests/`, `memdio-rs/`, `phase5-results/`,
`README.md` and `status.md` were not modified; no git-mutating command was run; no benchmark was
executed.*