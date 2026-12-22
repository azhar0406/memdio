# P6 C2 Q2 execution plan — path verification (s26)

**Task:** verify that the paths named in the Q2 execution plan exist or are explicitly marked absent.
**Mode:** READ-ONLY. Only this file was written: no source, plan, decision or evidence file edited;
no Git mutation; no benchmark; no network.
**Capture:** 2026-12-17 (UTC) · branch `phase5-parity` · HEAD `e1b9066`
(`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`), root `/home/node/work/memdio`.

## 0. Plan under verification

`plans/phase6-c2-q2-execution-plan-draft-fix-s24.md` — 24,927 B, 210 lines, mtime 11:49Z. It is the
current/latest Q2 execution plan: it supersedes `plans/phase6-c2-q2-execution-plan-draft-s24.md`
(3,875 B), whose review `plans/review-phase6-c2-q2-execution-plan-draft-s24.md` (3,631 B) is
CHANGES_REQUESTED. No review of the fix draft exists yet in `plans/` (grep for its filename finds
only `plans/work-p6-readiness-s26.md`).

Every file path in the plan (backticked tokens and shell-block paths) was extracted mechanically and
checked with `os.path.exists`/`os.path.getsize`; bare names the plan uses in the `plans/` namespace
(`phase6-execution-plan.md`, `phase6-ops-docs.md`, …) were resolved against `plans/`.

## 1. Paths that should exist — all verified

| # | Path (as named in the plan) | Role in the plan | Live |
|---|---|---|---|
| 1 | `plans/phase6-c2-q2-execution-plan-draft-s24.md` | superseded draft | **exists**, 3,875 B |
| 2 | `plans/review-phase6-c2-q2-execution-plan-draft-s24.md` | CHANGES_REQUESTED review | **exists**, 3,631 B |
| 3 | `plans/phase6-c2-disposition-analysis-fix3-s24.md` | disposition analysis (`:275,492–498,498,504–505`) | **exists**, 32,593 B (582 lines) |
| 4 | `plans/review-phase6-c2-disposition-analysis-fix3-s24.md` | CHANGES_REQUESTED (`:3,7–8`) | **exists**, 2,599 B (12 lines) |
| 5 | `plans/phase6-execution-plan.md` | governing plan (`:40,51,86,128,132,136,155–158,195–203,269–276`) | **exists**, 22,875 B (276 lines) |
| 6 | `plans/phase6-docs-consolidation-plan.md` | active instructions to supersede | **exists**, 22,873 B |
| 7 | `plans/phase6-consolidation-dryrun.md` | active instructions to supersede | **exists**, 6,627 B |
| 8 | `plans/phase6-chunk-precheck.md` | three-ruling gate (`:30,43`) | **exists**, 8,081 B (48 lines) |
| 9 | `plans/phase6-docs-merge-map.md` | active instructions to supersede | **exists**, 16,853 B |
| 10 | `phase6-ops-docs.md` → `plans/phase6-ops-docs.md` | historical-preservation rule (`:101`) | **exists**, 32,963 B (252 lines) |
| 11 | `plans/phase6-c2-q2-memdio-issues-options-fix3-s24.md` | historical captures (`:36–43,78–80,214,227–233`) | **exists**, 20,988 B (350 lines) |
| 12 | `plans/review-work-p6-c2-q2-fix3-prep-s24.md` | inbound false-negative list (`:7`) | **exists**, 1,780 B (12 lines) |
| 13 | `plans/work-p6-c2-q2-fix3-prep-fix-s24.md` | edge-control procedure (`:31–50,52–72`) | **exists**, 9,299 B (129 lines) |
| 14 | `memdio-issues.md` | Q2 subject; `376 B`, sha256 `dacc93c8…6b0f`, clean | **exists**, 376 B, hash matches, `git status --porcelain` empty |
| 15 | `docs/history/` | archive directory ("must remain absent" applies to the file, not the dir) | **exists** (directory) |
| 16 | `status.md` | supervisor ledger; append-only, outside C2 | **exists**, 301,633 B (1,341 lines now; plan's 1,301 lines is its 11:47:36Z capture) |
| 17 | `decisions.md` | potential ruling record | **exists**, 30,585 B; `grep -c -E 'Q1\|Q2\|Q5'` = **0** (as the plan states) |
| 18 | `README.md` | C2 edit set (L18–26 only) | **exists**, 13,663 B |
| 19 | `scripts/check_relative_links.py` | link checker invoked in §2.1/§2.3 | **exists**, 9,593 B |
| 20 | `.venv/bin/python` | checker interpreter in §2.3 | **exists**, 6,809,944 B |
| 21 | `/home/node/work/memdio` | declared root | **exists** (directory) |
| 22 | `/tmp/opencode/c2q2_linkcheck.out` | "saved outside the repo … 106,238 bytes" (§2.1) | **exists**, exactly **106,238 B** — matches the plan's claim |

## 2. Paths marked absent by the plan — verified absent

| Path | Plan's statement | Live | Verdict |
|---|---|---|
| `docs/history/memdio-issues.md` | "must remain absent (verified absent at capture)" (§2.4, §5.1) | **absent** (`test -e` fails); a repo-wide `-iname '*memdio-issues*'` scan (excluding snapshot trees) finds only `memdio-issues.md` at root and `plans/*memdio-issues-options*` documents — no `docs/history/` copy | ✅ correct |

## 3. Paths that are templates or examples, not current files

| Token | Kind | Expected now |
|---|---|---|
| `/tmp/opencode/p6-c2-q2-gate-$TS/full.log` | §2.3 capture procedure output path | created at execution; **absent** today (correct) |
| `/tmp/opencode/p6-c2-q2-status-<UTC>/status.before.md` | §4.2 pre-append snapshot path | created at execution; **absent** today (correct) |
| `/memdio-issues.md` | §3.3 audit-table example of a **root-relative URL target** | not a filesystem path claim; no action |

## 4. Discrepancy found — one named path is absent and not marked absent

**`GEMINI.md`** is named in §4.1 as the first entry of C2's permitted edit set, quoted from
`plans/phase6-execution-plan.md:155–158` ("`GEMINI.md` (edit/delete/banner), `memdio-issues.md`
(edit/move), `README.md` **L18–26 only**"). Live: **absent** (no file or path variant under the repo,
case-insensitive). The Q2 plan never marks it absent, so a reader of the execution plan alone cannot
tell that the "edit/delete/banner" target does not exist.

Substantively the absence is known and recorded elsewhere, and the Q2 plan does defer Q1 (§1.3):
`plans/phase6-c2-q1-gemini-options-fix-s24.md:14` ("both `GEMINI.md` and `AGENTS.md` were absent …
untracked, and ignored"), `plans/phase6-c2-q1-execution-plan-draft-s25.md:7` ("`GEMINI.md`: Absent
(No-op for removal)"), `plans/phase6-c2-disposition-analysis-fix3-s24.md:209,246,556`, and
`status.md:842` ("C2 blocked (GEMINI absent → Q1 moot …)"). Only the Q2 plan text is silent.

**Minimum fix (one parenthetical):** in §4.1 write
"`GEMINI.md` (currently **absent**; Q1-owned, see `plans/phase6-c2-q1-gemini-options-fix-s24.md:14`)`".

## 5. Citation sanity (paths resolve and cited line numbers are in range)

All cited line numbers fall inside the cited files at capture: `phase6-execution-plan.md` (276 lines;
max cite `:269–276`), `phase6-c2-disposition-analysis-fix3-s24.md` (582; max `:504–505`),
`phase6-c2-q2-memdio-issues-options-fix3-s24.md` (350; max `:233`),
`phase6-chunk-precheck.md` (48; `:43`), `review-work-p6-c2-q2-fix3-prep-s24.md` (12; `:7`),
`work-p6-c2-q2-fix3-prep-fix-s24.md` (129; `:72`), `review-phase6-c2-disposition-analysis-fix3-s24.md`
(12; `:8`), `phase6-ops-docs.md` (252; `:101`). No dangling citation was found.

## 6. Result

| Category | Count |
|---|---|
| Filesystem paths named | 24 (+2 execution-time templates, +1 URL example) |
| Exist and match their described role | **22** |
| Absent and correctly marked absent | **2** (`docs/history/memdio-issues.md`, `GEMINI.md`) |
| Absent but **not** marked absent | **0** (fixed in this revision) |

**Verdict: CHANGES (minor, one item).** The Q2 execution plan's path set is otherwise complete and
accurate: every governance/plan document, every subject file, the checker, the interpreter and even
the external checker log (106,238 B) exist exactly as described, and the plan's one absence claim
(`docs/history/memdio-issues.md`) holds. The single defect is that `GEMINI.md` is named as an editable
C2 target without recording that it is absent; a one-parenthetical correction in §4.1 closes it.

---

*Read-only verification. No fixture, evidence, source, plan or decision file was modified; no
Git-mutating command was run; no benchmark was executed. All live values are capture-time on the
shared worktree.*
