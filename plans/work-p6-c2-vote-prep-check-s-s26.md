# P6-C2-VOTE-PREP-CHECK-S-S26 — claims in `plans/phase6-c2-vote-prep-s23.md`

**Capture cutoff: 2026-12-17 16:39:19Z.** Read-only run: only this report file written. No source/plan/review edits,
no git mutations, no benchmarks. Repo `phase5-parity` @ `e1b90664…`; dirty tracked files: `memdio-issues.md`,
`status.md` only. This is a fresh re-verification of the same target I checked at 15:26–15:29Z in
`plans/work-p6-c2-vote-prep-check-j-s26.md`; nothing in the target changed (mtime unchanged), so the differences
below are tree growth, not edits.

## 1. Target identity and review position (superseded twice)

| Property | Value |
|---|---|
| Path | `plans/phase6-c2-vote-prep-s23.md` |
| Size / lines | 10,856 B / 201 L (unchanged) |
| mtime | 2026-12-17 **03:27:52Z**, tracked, clean vs HEAD |
| Companion | `plans/phase6-c2-vote-prep-s23-detail.md` (2,533 B, 03:28:43Z) |
| Review | `plans/review-phase6-c2-vote-prep-s23.md` (5,883 B, 03:39:13Z) → **CHANGES_REQUESTED**, **5** required changes |
| Successor | `plans/phase6-c2-vote-prep-fix-s24.md` (32,088 B / 522 L, mtime 06:49:13Z) → **APPROVED** (`review-…-fix-s24.md`, 07:51:47Z) |

So the assigned target is a **CR'd, superseded draft**: its own successor's §0 is titled "What S23 got wrong and
what replaces it" and :16 states "S23's unsupported reference counts are **withdrawn**: they did not state a command,
a scope, or whether …". Review item 1 names exactly the defect I re-measured below ("Replace the unsupported 158/75
reference counts and rewrite consequences", citing `:21-23, :36, :43, :49, :60`). Items 2–5 also hit Q1 executability,
Q2 active-reference consequences, Q5 Option-A qualification/README window, and the restored verification gate.

## 2. "Critical live facts" (:14–19) — 4 of 5 exact, 1 now split-branched

| Claim | Live check at 16:37–16:38Z | Verdict |
|---|---|---|
| `GEMINI.md` ABSENT, gitignored (`.gitignore` L200) | absent from the tree; `.gitignore:200` = `GEMINI.md` (block header :198, `AGENTS.md` :199) | **VERIFIED exact** |
| `AGENTS.md` ABSENT at root | absent (also ignored at `.gitignore:199`) | **VERIFIED** |
| `memdio-issues.md` present, **376 B**, tracked, "dated log (session 4, 2026-12-11 entry)"; "one session entry" | present, tracked, **HEAD blob = 376 B** ✓, but the **worktree copy is 680 B** and now carries **two** entries: `## 2026-12-11 (session 4)` (:2) **and `## 2026-12-17 (session 26)`** (:5) | **capture-scoped-stale / split**: true of HEAD, false of the worktree (my C2 memdio-audit report §on that file found the same new CRC entry, which also contradicts the doc's Option-B "static/historical" premise) |
| `README.md` perf table L18–26 (5 rows), footnote L28 | `README.md:18` `## Performance`; table :20–26 = header + separator + **5 data rows** (Store 67ms¹, Retrieve 15ms¹, Word search <1ms¹, Semantic 150ms¹, MCP cold start 127ms¹); footnote at **:28**, verbatim match to the doc's quoted block | **VERIFIED exact** |
| Phase 4 evidence dirs exist: `phase4-results/mac2/results/`, `mac/results/`, `composed2/results` | all three PRESENT, 2 entries each | **VERIFIED** |

Doc :12's owned-file-set claim is **VERIFIED exact**: `phase6-execution-plan.md:157` = "**File set it may edit
(disjoint):** `GEMINI.md` (edit/delete/banner), `memdio-issues.md` (edit/move), `README.md` (perf-table edit at
**L18–26 only** …". §4 block = `:155–158` as cited (chunk header :155, Dev B :156, file set :157, verification command
:158, dependencies :159 "none"). §5 items also verify exactly: Q1 at **:197**, Q2 at **:198**, Q5 at **:201**; and the
three sibling cites are right too: consolidation plan **:407** (Q1), **:409** (Q2/Q3), **:408** (Q5/Q2), with the
doc's question↔consolidation-number swap reported correctly.

## 3. Reference counts — the load-bearing numbers are inherited, not live, and are now off by an order of magnitude

Doc :22–23 asserts "`GEMINI` references: **158** lines across files (not 16 as brief stated)" and
"`memdio-issues` references: **75** lines across files (not 8 …)". Provenance: both figures are copied verbatim from
`phase6-execution-plan.md:72` ("`GEMINI` (all files) = **158**, `memdio-issues` = **75**"), i.e. the exec-plan's
2026-12-16 capture, while the doc presents them as "live tree, not planning assumptions". Live re-measurement:

| Measure | Doc | Live now |
|---|---|---|
| `GEMINI` (tracked, all files) | 158 lines | **1,793 lines / 270 files** |
| `GEMINI` (tracked, excl. `phase5-results/` snapshot copies) | — | **754 lines / 104 files** |
| `memdio-issues` (tracked) | 75 lines | **1,130 lines / 245 files** |
| `memdio-issues` (tracked, excl. snapshots) | "75 lines across 14 files" | **633 lines / 111 files** |
| `memdio-issues` (on-disk, excl. snapshots) | — | **208 files** |

The "16 refs" / "8 refs" the doc argues against are also live: `phase6-execution-plan.md:85` ("update **16** `GEMINI`
refs"), `:50` ("16 files reference it"), `:86` ("**8** refs"), and `phase6-docs-merge-map.md:47` ("update **16** refs").
The successor's audited figures (its §1.1, 06:47:09Z) were already **62 lines / 15 files** and **36 lines / 15 files**
with the exact `git grep -n -F` commands stated — so the doc's 158/75 are neither the plan's 16/8 nor the reviewer's
61/15 nor today's numbers. Verdict: **FALSE as live counts** (and the "13 files under `plans/`" and "not 16 as brief
stated" framing are unusable without a scope), exactly as the review ruled. Also note the unit mix-up: 16/8 are
*file* counts, 158/75 are *line* counts.

## 4. Anchor audit — 22 of 27 cites exact; 5 drifted by exactly +2 in the merge map

* **Exact**: exec-plan `:25, :39, :50, :51, :72, :85, :86, :87, :157, :158, :197, :198, :201, :213`;
  consolidation plan `:29, :31, :36, :101, :121, :123, :125, :149, :150, :151, :245, :246, :247, :248, :249, :250,
  :336, :381, :407, :408, :409, :420, :444`; merge map `:209`; `phase6-chunk-precheck.md` C2 row **:12** + flag 1
  **:30**; `.gitignore` **:200**; `status.md` **:284**; `readme-link-check-20261212.md` **:7** ("No broken or renamed
  repository references were found"); `decisions.md` **D-007 at :50–51** (E3=B rescope, the `semantic speedup >= 1.3x`
  check deferred → the "must not re-introduce 1.3×" constraint is real).
* **Drifted +2** (all in `phase6-docs-merge-map.md`, whose first table gained 2 lines after the doc was frozen):
  GEMINI row cited at `:45` → real row **:47** (`:45` is the header); `memdio-issues` cited `:46` → **:48** (`:46` is the
  separator); §2c `GEMINI` cited `:198` → **:200**; `memdio-issues` cited `:199` → **:201**; README-perf cited
  `:52–56` → the section head is **:54** and the option row is **:58**. Same drift I recorded for this file in
  `work-p6-c2-gemini-audit-check-r-s26.md`, so it is a stable property of the cite set, not noise.
* **Substance of the drifted rows is right**: mm:47 = "(A) `git rm GEMINI.md`; update **16** refs", mm:48 =
  "(A) keep at root (default) or (B) move to `docs/history/`", mm:200–202 = S2 user-gate rows, mm:58 =
  "**Option B (banner):** wrap the table block in `> **UNVERIFIED** — needs Phase 4 benchmark data confirmed.`".
* One **content** mis-attribution: the doc's Q1 Option B says the GEMINI banner text exists in two versions,
  "merge map L56 vs consolidation plan L247", and quotes `UNVERIFIED — needs Phase 4 benchmark data`. That string is the
  **README perf-table** banner (`cp:247`, `mm:58`), not a GEMINI banner: the consolidation plan's GEMINI banner is at
  **cp:248** (`"LEGACY — see AGENTS.md as primary pointer"`) and the merge map offers only "**append banner**" with no
  string (mm:47). So Q1 has one quoted banner string, belonging to Q5.

## 5. Cross-ruling notes (:188–191)

* ":188 all three rulings gate only C2; C1 and C3 can run in parallel" — **VERIFIED**: precheck `:5` and flag 1 `:30`
  say exactly that.
* ":189 the plans' '8 root `.md`' snapshot no longer matches the tree; `GEMINI.md`/`AGENTS.md` absent,
  `PARITY.md`/`phase5-report.md` present" — the four sub-facts are **VERIFIED** (both pointer files absent;
  `PARITY.md` 14,688 B and `phase5-report.md` 4,012 B present), but the "8 root `.md`" attribution is **unsourced**:
  no plan says 8. `consolidation-plan:41` says "**Total root .md:** 19 files (counted via `ls -1 *.md | wc -l`)" and
  `exec-plan:25` says "Root `.md` (6)" while naming 7 files (it omits `status.md`). Ironically the **live** root count
  is now exactly **8** (`status.md`, `memdio-issues.md`, `decisions.md`, `README.md`, `backlog.md`,
  `rust-ai-tooling.md`, `phase5-report.md`, `PARITY.md`), so "no longer matches" is now self-contradicting: the number
  matches again, for entirely different reasons.
* ":190 no ruling touches `docs/releases/phase0/*` (frozen)" — **VERIFIED consistent**: that directory exists with
  9 entries. The related claim "`docs/history/` is **not frozen** (only `docs/releases/phase0/*` is frozen)" holds:
  `docs/history/` exists with 4 files (`IMPLEMENTATION_PLAN.md`, `MVP_PLAN.md`, `memdio-complete-plan.md`,
  `progress-checklist.md`) and no freeze marker. **New collateral finding**: `docs/history/artifacts-2026-12-11/`, which
  `decisions.md` D-006 and `status.md:416` both record as the 9-item "moved, not deleted" archive, is **gone** from the
  worktree *and* from `git ls-files` (0 tracked hits) — so the precedent that "moved" artifacts survive is no longer
  demonstrable in-tree, which weakens Q2 Option B's move-not-delete argument on live evidence.
* ":191 the link checker currently exits 2 (FAIL=86, 85 of them `.cao-tasks` links)" — **capture-scoped-stale, exit
  code still right**: live strict run at 16:24Z = `Scanned 3490 … 890 …`, `OK=531 WARN=0 FAIL=359`, **exit 2**. The
  85 + 1 (one `.cao-tasks` set + the single `phase3-linux-targets.md:320` mojibake typo) decomposition is exact **per
  tree**, and today there are three tracked snapshot trees plus live: 101 live + 86×3 = 359. So FAIL=86 was right when
  only one tree existed; the doc's conclusion ("cannot be used as C2's exit gate until scoped") is now *more* true, and
  `exec-plan:158` still lists that very command as C2's verification command — the contradiction the review's item 5
  flagged is still live.

## 6. Q1/Q2/Q5 option tables — logic checked

* **Q1 A**: "`git rm GEMINI.md` (file already absent, so would fail; needs restore first)" — **VERIFIED**: the file is
  absent *and* ignored, so `git rm` fails; correct. "Success criterion L420 … not met by deletion alone" — **VERIFIED**:
  `AGENTS.md` is absent, and cp:420 requires "exactly one agent pointer (`AGENTS.md`)".
* **Q1 B**: "must re-create with banner, or banner is moot" — **VERIFIED** (same reason). "0 mass ref updates; 158 refs
  keep resolving if file exists" — arithmetic right, **count wrong** (§3); note also that the references are prose
  mentions, and `gitignore`d `GEMINI.md` cannot make them resolve, so "keep resolving" was never true of ignored+absent
  targets (the successor's §0 calls this out).
* **Q2 A/B**: the eight per-file reference cites (`phase-plan-r3.md:231,339`; `r4:247`; `r5:254`;
  `review-phase-plan-r4-staleness-20261212.md:17,75`; `review-r11-phase-plan-r3.md:25`; `review-r12-phase-plan-r4.md:65`)
  are **8/8 real** — each cited line does mention `memdio-issues`. Their character is historical, so "all are historical
  records (no active use)" is fair; the count "75 lines across 14 files" is not (111 files excl. snapshots). The
  "descriptions of it as untracked are stale (it is tracked)" claim is **VERIFIED** — `review-r12-phase-plan-r4.md:65`
  does say "`memdio-issues.md` is untracked", and it is tracked. `git mv` feasibility is sound (`docs/history/` exists).
* **Q5 A/B**: the table/footnote coordinates, the ≥5-repeat median+IQR requirement (`cp:149`, `cp:245–247`, `mm:58`) and
  the D-007 no-1.3× guard are all **VERIFIED**; the "Evidence dirs exist" claim is **VERIFIED**. Two honest gaps:
  (i) **scope** — the doc itself notes C2 may edit **L18–26 only** (`ep:157`), yet Option A's "update footnote" and
  Option B's banner both necessarily touch **:28** / insert a line above :18, so neither option fits the declared edit
  window without a ruling (the doc flags this for B only, and the review's item 4 flagged it for both); (ii) the live
  footnote **:28 already carries** a partial unverified marker ("single-run measurements … Provenance … not found in the
  repo. For verified timing results … see `phase4-results/mac2/results/`"), so Option B is partly already in force and
  the real question is narrower than "add a banner".

## 7. Verdict

**Superseded draft; its factual floor is solid, its two headline numbers are not.** Every pointer-file/README/evidence
claim re-verifies (GEMINI+AGENTS absent and ignored at `.gitignore:199–200`, README L18–26 with 5 rows and footnote
L28 verbatim, three `phase4-results/*/results/` dirs present, all 22 exec-plan and consolidation-plan cites exact,
all 8 Q2 ref cites real, D-007 constraint real, link-checker exit 2). Defects, all consistent with the 5-item
CHANGES_REQUESTED review and with the APPROVED successor that replaced this file: the **158/75 counts are inherited
from `exec-plan:72` and are wrong both as captured and now (live 1,793/270 and 1,130/245; 754/104 and 633/111 excluding
snapshot copies), with lines-vs-files units mixed**; `memdio-issues.md` is no longer the 376 B one-entry file the doc
describes (680 B, 2 entries in the worktree, HEAD still 376 B); 5 merge-map cites drift **+2** lines; Q1 quotes the
Q5 banner string; the "8 root `.md`" figure matches no plan (plans say 19 and 6) and coincidentally equals today's
tree; and the "moved, not deleted" precedent directory `docs/history/artifacts-2026-12-11/` has since disappeared,
weakening Q2 Option B. C2 remains **BLOCKED on the three user rulings** — nothing of C2 has executed.
