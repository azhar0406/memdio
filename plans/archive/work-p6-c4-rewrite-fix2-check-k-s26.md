# P6 C4 checklist rewrite fix 2 — verification (s26, part K)

**Task:** verify claims in `plans/phase6-c4-execution-checklist-rewrite-fix2-s24.md` against live
files. **Mode:** READ-ONLY; only this report written; no source/plan/review edit, no Git mutation,
no benchmark, no network. The link checker was re-run read-only (JSON to `/tmp/opencode/`, outside
the repo).
**Cutoff:** 2026-12-17 **15:31:45–15:35:13Z** · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 0. Target and chain position

`plans/phase6-c4-execution-checklist-rewrite-fix2-s24.md` — **22,112 B, 305 lines, mtime
08:58:53Z**, tracked, clean vs HEAD. Self-declared capture `:10–11` = "2026-12-17T08:53–08:57Z,
branch `phase5-parity`, HEAD `c53a224015aa183161aeaf70db6a567ad420819e`" — that commit **exists**
("wip(s24): refill queue after c7/c3/c6/c12/evidence reviews", committed 08:51:30Z) and **is an
ancestor of the current tip** ✓, so the declared capture is internally consistent.
Chain: `…-rewrite-fix-s24` (19,238 B/180 L, 08:23:17) CR (08:52:33) → **this fix 2** →
**CHANGES_REQUESTED** (`review-phase6-c4-execution-checklist-rewrite-fix2-s24.md`, 09:27:31, 16 L,
one required change) → `…-rewrite-fix3-s24` (15,250 B/234 L, 09:42:02), which has **no review
file** → the audited doc is the current reviewable tip, superseded in turn by an **unreviewed**
fix 3.

## 1. The §2.1 link measurement — reproducible to the unit

`:74–79` records `.venv/bin/python scripts/check_relative_links.py --root . --strict --json …`,
`exit 2; Scanned 2111 Markdown files, 890 relative link(s). OK=531 WARN=0 FAIL=359`. Live re-run at
15:20Z (`python3`, default and `--strict`, `--json`): **exit 2, `Scanned 3223 Markdown files, 890
relative link(s). OK=531 WARN=0 FAIL=359`** — every counter identical, file count up 1,112 from
new plan authoring, exactly the drift `:95–98` predicts ("time-specific measurements… never carried
forward"). `.venv/` is absent from the working tree today (only `venv`-style dirs are skipped,
`:29/:31`), so the recorded command needs `python3` to re-run — command-form drift only.

The 359 breakdown (`:83–87`) reproduces **exactly**, from my own JSON re-bucketing (paths made
repository-relative):

| Group (doc) | Doc | Live re-measured |
|---|---:|---:|
| Committed evidence snapshot trees `phase5-results/**/tree/**` | 258 | **258** — `source-snapshot-s24/tree` = 86, `source-snapshot-final-s24/tree` = 172, i.e. its own copy (86) **plus** the doubly nested `…/final-s24/tree/phase5-results/source-snapshot-s24/tree/` (86) = "86 in each of three scanned tree layers" ✓ |
| Links into `../.cao-tasks/20261205-phase0-resume/…` | 100 | **100**, in exactly **21 distinct** targets, top `e6-execution-runbook.md` ×26 and `postfix-SOURCE_HASHES.txt` ×10 ✓ both stated figures exact; `.gitignore:174` = `.cao-tasks/` ✓; the referenced tree is still absent ✓ |
| One real broken link | 1 | **1** — `plans/phase3-linux-targets.md:320` → `phase3-wheel极matrix.md`, stray CJK `极`, real file `phase3-wheel-matrix.md` ✓ (appears once live + 3× inside snapshot copies = the 4th non-`.cao-tasks` finding) |

Concentration (`:89–93`) is **exact**: the 101 live-sourced failures sit in **8 tracked files**
(verified individually with `git ls-files`), per file `e6-verify-completion.md` 29,
`release-cut-workflow.md` 25, `work-p5-master-evidence-index-s24.md` 15, `phase3-wheel-matrix.md`
14, `e6-acceptance-checklist.md` 9, `phase3-linux-targets.md` 4, `phase3-abi3-decision.md` 3,
`phase3-remote-runbook-mac.md` 2 → 101; `README.md` 0, `docs/` 0, `plans/phase-plan.md` 0,
`plans/stale-claims-recheck.md` 0 ✓. Baseline chain `:96`: prep `§6.3` = `OK=132 WARN=0 FAIL=86` ✓
(`phase6-c4-prep-s23.md:366`), review capture `528/0/344`, this capture `531/0/359` ✓ — monotone
growth with authoring, no contradiction.

## 2. §1 retained facts — every anchor lands

| Claim | Live |
|---|---|
| `:38` `phase-plan.md:63` marks the D5 deletion `user-only` | `:63` = the D5 row of the user-authorization table, contains `user-only` ✓ |
| `:39` no D5-specific entry in `decisions.md`; D-006 = move-not-delete precedent | `grep -c D5 decisions.md` = **0** ✓; `:44–47` D-006 = "9 superseded root artifacts **moved (not deleted)** to `docs/history/artifacts-2026-12-11/`" ✓ |
| `:40` `status.md:159` records the completed state, not the approval event | `:159` = "\| **D5** \| delete 3 duplicate root files \| ✅ DONE — supervisor-verified: all 3 root files absent …" ✓ |
| `:41–42` addendum text `phase6-c4-prep-s23.md:68–82` carries no D5 decision ID and no `mapping-decision` marker | `:68–82` is the quoted "> **D5 supersession — 2026-12-17 (Phase 6 C4).**" block; `mapping-decision` count **0**; the only decision token in range is `D-006`, cited as *governing policy*, not as a D5 decision ✓ |
| `:61–64` D5 line model | `grep -E '\bD5\b' plans/phase-plan.md` → **55, 63, 75, 86** ✓; plain `D5` also hits `MD5` at **64 and 87** ✓ as stated |
| `:102–105` C6 read-only, downstream, deps, DAG | exec plan `:181` "none — read-only runs of the §3 acceptance checks; may write a verification note **only** if a check fails" ✓, `:183` "Dependencies: C1, C2, C3, C4, C5." ✓, `:191` DAG contains `C4 → C5 → C6` ✓ |
| `:107–111` C3's edit set excludes the checker and the failing plans; s23 link-fix plan is an unassigned proposal | `:163` "`plans/README.md` (new) + leaf moves into `plans/archive/`" ✓; `plans/phase6-link-fix-plan-s23.md` exists, unreviewed, and `plans/archive/` is still **absent** ✓ |
| `:180–182` the fix's conditional wording and its hard gate | fix `:91` "If the validator is modified, rerun its positive…" ✓ and `:126` "**Stale-claim verification:** corrected validator exits 0" ✓ — the inconsistency is real |
| `:158` / `:255` "the fix's §4 gate 5, lines 135–142" / "gate 3, lines 126–130" | fix `:135` "5. **Strict link gate:** … zero broken relative links", `:142` "a separately authorized waiver changes the gate." ✓; `:126–130` = the stale-claim gate ✓ |
| `:247–249` proposed write locations (all needing approval) | `.cao-tasks/20261205-phase6/` absent (the dir now exists but holds only `verification/`, created by the runtime, still gitignored), `scripts/verify_c4_addendum.py` absent, `phase6-results/` absent ✓ — nothing was written |
| `:278` planning-only hold D-003 stands | `decisions.md:26–30` = "workers plan later phases … No source-code changes, no remote access, no benchmarks, no commits. Each plan task writes exactly one new file under `plans/`" ✓, unamended |
| `:274–277` gates still unmet | nothing executed anywhere: `docs/README.md`, `plans/reference-manifest.txt`, `plans/archive/`, `plans/phase6-c4-validator/` all **absent**; `status.md` remains the only dirty tracked file ✓ |

## 3. Policy claims (§2.3, §3.5–§3.6) — accurate, with one soft spot

- `:147–149` "the command in execution plan L170 is not the command the checklist proposes":
  **true** — C4's verification line `:170` ends "`python3 scripts/check_relative_links.py` →
  `missing=0`", a key the shipped script never prints (the same stale-`missing=0` defect found in
  the C1, C2 and link-audit checks); §2.5 instead proposes
  `python3 scripts/check_relative_links.py --root .` with `FAIL=0` and the WARN count recorded.
- `:126–131` "under L1 after L1a+L1b: `FAIL=0`, `WARN=100`; exit 0 only non-strict; strict and
  non-strict are numerically identical today (`WARN=0`) and diverge the moment the historical
  policy lands" — arithmetically consistent with the shipped exit rule (`:274` of the script) and
  with today's live `WARN=0` ✓.
- `:133–137` L2 (rewrite links) correctly notes it "still fails" on the 258 snapshot-tree links —
  matches the measured 258 ✓ — and rejecting rewriting committed evidence is a stated judgement.
- `:139–145` L3 labelled a gate relaxation needing the acceptance authority (user) — consistent
  with the repo's ruling practice.
- `:112–113` "two of its own scope files are among the frozen/edited set": **the one unsupported
  assertion** in §2 — C4's own scope is `phase-plan.md` (addendum) plus "any kept-live doc whose
  re-grep finds a stale claim" (`execution-plan:169`), and `phase-plan.md` measures **0** failures
  (`:154`, confirmed live), so the two files are never named. Non-load-bearing: the BLOCKED verdict
  rests on the missing authorization and the red gate, both verified.
- `:153` "C4 must not run" and `:126/130/147` "no route recorded, no owner assigned" — nothing in
  `decisions.md` (0 D5 hits) or Git (no C4 commit; only ` M status.md` dirty) contradicts it ✓.

## 4. Cross-check against its own review

The 09:27:31Z review independently re-measured and confirms the same numbers ("retained scan JSON
and an independent strict rerun both report `OK=531 WARN=0 FAIL=359`; the retained capture scanned
2,111 Markdown files … 258 tracked snapshot-copy links (86 per each of three scanned tree layers),
100 `.cao-tasks` links across eight tracked plans, and the typo") and adds the observation that
later scans keep the same totals — exactly what my 15:20Z re-run shows. Its single required change
targets `:117–131, 147–149, 160–172` (all land inside §2.3/§2.5 ✓): do not treat L1's non-strict
`FAIL=0 WARN=100` as satisfying the governing **zero-broken + `--strict`** criterion without a
recorded acceptance-owner decision. That requirement is sound: the fix's §2.5 does say the plan
must record the command form, but it asserts the non-strict form as "execution-plan-faithful" while
the checklist's own gate 5 says strict + zero — and the fix 3 successor that was supposed to
resolve it (09:42:02) is **still unreviewed**, so the finding stands open.

## 5. Bottom line

**This is the most numerically exact document in the C4 chain: the 08:56Z scan reproduces to the
unit (exit 2, `OK=531 WARN=0 FAIL=359`, 258 = 86 × 3 tree layers, 100 links / 21 distinct targets
/ 26×`e6-execution-runbook.md` / 10×`postfix-SOURCE_HASHES.txt`, the single `极` typo at
`phase3-linux-targets.md:320`, the 8-file live concentration 29/25/15/14/9/4/3/2, and 0 failures in
`README.md`, `docs/`, `phase-plan.md`, `stale-claims-recheck.md`), and every textual anchor lands —
`phase-plan.md:63` `user-only`, 0 D5 entries in `decisions.md`, `status.md:159` as a DONE row not
an approval event, the prep addendum `:68–82` with no decision ID and no `mapping-decision`
marker, D5 whole-word lines 55/63/75/86 with MD5 noise at 64/87, and the exec-plan cites at
`:163/:181/:183/:191` verbatim.** Two caveats: the soft assertion at `:112–113` ("two of its own
scope files") names nothing and is not supported by the measured 0-failure status of C4's scope
files; and the doc's own verdict — C4 BLOCKED, gate red, no owner — is still true today (3,223
files scanned, same `FAIL=359`, `WARN=0` still holding, `.venv/` gone so the recorded interpreter
path no longer exists, `20261205-phase0-resume/` still absent, no authorization recorded). Its
open review finding is unresolved: fix 3 exists (09:42:02) but carries no review.

## 6. Read-only compliance

Commands: `date`, `stat`, `wc`, `sed`, `awk`, `grep`, `ls`, `git show/log/ls-files/diff/status`,
plus the checker re-run (`--root .`, `--strict`, `--json /tmp/opencode/lc26.json`) and Python
re-bucketing of that JSON. Only this file written inside the repo; no Git mutation; no benchmark;
no network.
