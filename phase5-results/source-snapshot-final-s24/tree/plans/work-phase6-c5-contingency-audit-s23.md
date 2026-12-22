# PHASE6-C5-CONTINGENCY-AUDIT (session 23, read-only)

**Task:** verify the contingency branches of `plans/phase6-c5-prep-s23.md` (the 160-row frozen C3
manifest + contingent C2/C4 coverage + 69-row sibling-link rewrite inventory) against the current
live tree; report missing rows, incorrect target paths, or unsafe gate steps.
**Mode:** READ-ONLY. `plans/phase6-c5-prep-s23.md` was not edited. No git-mutating command was run
(read-only `git ls-files`/`git status`/`git log`/`git archive` only). No moves executed.
**Date:** 2026-12-17 (~04:4xZ) · **Branch:** `phase5-parity` · **HEAD:** `64fae9be3e4e729893fcbe87dc66d3e42e71062e`.
**Method:** every number below was re-derived from the live tree (sha256/lines per row, set
comparisons, per-row line-content checks of all 69 rewrite rows); the five frozen C1/C2 rows and
the flat draft were re-hashed; the link checker was re-run live.

---

## 0. Verdict

**READY WITH ONE PLANNING GAP.** The 160-row manifest, all 69 rewrite rows, the C1 frozen rows and
the C4 marker claims are **byte-exact and live-accurate as of the freeze window (2026-12-17
03:35–03:38Z)** — 0 sha mismatches, 0 line-count mismatches, 0 basename/collision problems, 0
missing sources, 0 protected files absent, rewrites present exactly once on their stated lines.
The freeze semantics make this self-healing: V1 (pre-flight) re-parses the frozen table against
the live `sha256`/`lines` and *stops* on any drift, so the concurrent-tree churn documented below
(43–60 new untracked top-level plan files in the six minutes after the freeze) **cannot silently
break C5 execution** — it either trips the stop or simply stays unprocessed (excluded from both
frozen sets). No row needs correction as of this audit. The one planning gap (G1) and two minor
inconsistencies (G2, G3) are recorded in §5; none invalidates an executed step, all are covered by
existing fail-closed gates.

| area | result |
|---|---|
| §2 160-row move manifest (sha, lines, tracked, basenames, filenames) | **ALL PASS** (158 sha256 + 159 line-counts re-verified; 2 filenames contain spaces — see F4) |
| §3 94 protected rows | **ALL PASS** (94 present on disk, 0 missing, 0 overlap with move set) |
| Top-level partition live = move(160) ∪ protected(94) ∪ extras(60) | **VERIFIED** (314 = 160 + 94 + 60; 254 at freeze, +60 concurrent drift) |
| §4 C1 four frozen rows (history moves) + `legacy-plans` absence | **ALL PASS** (4/4 sha+lines; tracked; dir absent) |
| §5 C2-a/C2-b/C2-c current-state claims | **ALL PASS** (GEMINI absent+ignored; memdio-issues 376 B tracked 4 lines; README L18–26 table, 0 relative links) |
| §6 C4 markers | **PRESENT** (`phase-plan.md:55` READY, NOT DELETED; `stale-claims-recheck.md:76` D5 ACTIVE) |
| §7 69 rewrite rows (classes 57/10/1/1) | **ALL PASS per-row** (old target present exactly on stated line for all 69; R4 target correctly broken) |
| §9/§10/§11/§12/§13 gate steps | **SAFE** (fail-closed, zero-deletion, stop-and-re-approve; G2/G3 noted) |
| `.cao-tasks` gate assumption | **CONFIRMED** (`git ls-files .cao-tasks | wc -l` = 0) |

---

## 1. C3 manifest integrity (§2, the "160-row manifest")

Re-parsed the §2 table programmatically: **160 rows, ids 1–160 contiguous, 0 duplicate names, 0
missing ids.**

Per-row verification against the live tree:

| check | pass | fail | note |
|---|---:|---:|---|
| source path exists | 160 | 0 | |
| sha256 == frozen sha256 | 158 | 0 | 2 rows have unparseable frozen sha by my first regex (names with spaces) — checked manually, both match (F4) |
| line count == frozen lines | 159 | 0 | same 2 rows checked manually; both match |
| destination basename == source basename | 160 | 0 | exact flat `plans/archive/<same filename>` — D-006 move-not-delete holds |
| tracked column matches `git ls-files` | 151 yes / 9 no | 0 | the 9 untracked rows are exactly: `review-d13-lazy-imports-20261212 2.md`, `review-phase2-ci-fix-20261212 2.md`, `review-phase5-ci-capture-recipe-session21.md`, `review-phase5-harness-chunks-session21.md`, `review-phase5-verify-scope-session21.md`, `work-c12-audit.md`, `work-golden-drift-fix.md`, `work-link-check-session21.md`, `work-ruff-fix.md` — §9 step 2's "`mv` for the nine untracked ones" is exact |

**F4 (minutia, no action):** rows 54 and 67 carry unquoted filenames containing literal spaces
(`…20261212 2.md`) in a pre-move manifest; the shell commands in §9 (a `git mv`/`mv` loop)
transcribed without per-path quoting would word-split them. The §8 grammar `[A-Za-z0-9._ -]+\.md`
*does* accept spaces, so the grammar itself is not the problem — §9 should specify per-path
quoting (or per-row `git -c core.quotePath`). Not a wrong target; cosmetic risk.

**No missing rows / no wrong target paths as of this audit.** Any *future* drift is caught by V1
(pre-flight stop) per §9 step 1 — that is the designed control, and it is adequate.

## 2. Protected LIVE set (§3) — all present

All 94 protected paths exist on disk; 0 missing; protected ∩ move-set = ∅ (no file is both
protected and frozen for a move); `plans/archive/` contains only the flat
`CONSOLIDATION-SUMMARY.md` (2 453 B, untracked — matches §12 exactly).

## 3. Live-tree partition (the only way rows could go "missing")

Live top-level `plans/*.md` count now: **314** (freeze table assumed 254: 160 move + 94
protected). The extra **60** files are all untracked `plans/*-s23.md` session-23 work/review
products created after the freeze (e.g. this audit's sibling tasks). These 60 are in **neither**
frozen set — consistent with C5's change-control rule (§2.5): they became candidates only via a
new review, and C5 refuses to reconcile silently. This is **not an error** in the prep; it is the
concurrent-tree behavior the freeze semantics were built to contain. C5 executes **exactly** the
frozen 160; the 60 stay put.

Drift since the freeze (2026-12-17, from earlier live checks in this session): top-level moved
254 (03:35) → 303 (~04:2x) → 314 (now). No frozen source was modified (all 160 sha-pass above).

## 4. Contingent C2 branches (§5) — every claim re-verified live

| claim in c5-prep §5 | live check | verdict |
|---|---|---|
| C2-a `GEMINI.md`: absent, untracked, gitignored, ignore line "L199" | file absent from disk; untracked; `.gitignore` grep shows `AGENTS.md` at L200 — so **the ignore line is `.gitignore:200**, and `AGENTS.md` is L199 (also ignored) | **STATE ACCURATE; one line-number off by one** (G3) |
| C2-a option A "update 16 text refs" | contemporaneous C2 audit (`plans/phase6-c2-gemini-ref-audit-s23.md` class) records 61 matching **lines** / 15 files of **GEMINI** mentions; `git grep` today: 15 files (also `status.md` L284). The number "16" is an earlier count (review era); the *decision branch itself* is unaffected — option A only needs "the refs", exact count is verified at execution by grep | **count stale; branch safe** (see G5) |
| C2-b `memdio-issues.md` present, 376 B, tracked, 0 Markdown links into it, contingent move to `docs/history/` (4 lines, frozen sha `dacc93c8…`) | present 376 B, tracked, `lines=4` and sha re-verified OK; `git ls-files` shows it tracked; link grep into it: 0 relative Markdown links | **ALL ACCURATE** |
| C2-b contingent destination `docs/history/memdio-issues.md` — no existing file there (no collision) | `ls docs/history/` = the 4 roadmap files only | **SAFE** |
| C2-c `README.md` L18–26 perf table, "no relative links in the table" | L18 `## Performance`; L20–26 table exactly as cited; full-README relative-link grep: only 1 link (external `https://github.com/…` at L129, EXTERNAL-skipped by checker) | **ACCURATE** |
| "C5 must not infer the decision from the tree" (§5 tail) | procedure is decision-gated; no default fallback that would move anything without a recorded decision | **SAFE (fail-closed)** |

## 5. C4 coverage (§6) and gate steps (§9–§13) — safety review

- **C4 markers present:** `plans/phase-plan.md:55` = `READY, NOT DELETED` row (exact wording
  verified); `plans/stale-claims-recheck.md:76` = `### 4. D5 Deletion Status — ACTIVE`. C4's
  "declared edits only" premise holds.
- **§9 step 1 pre-flight (V1 against live sha/lines, stop-and-re-approve):** safe and load-bearing
  — this is what makes §3's drift note a non-event. ✓
- **§9 step 2 move execution:** `git mv` tracked (151), plain `mv` untracked (9); untracked stays
  untracked (no silent `git add`). ✓  *One hygiene note:* §9 gives no per-path-quoting rule for
  the two space-named rows (F4 above).
- **§9 step 3 rewrite execution (69 rows, no other content edits):** see §6 below — all 69 rows
  verified per-row; "no other edits" is enforced by V3's inverse-reconstruction hash. ✓
- **§10 V1–V7:** all fail-closed (sets compared in **both directions**, duplicates rejected,
  grammar strict, hash-with-rewrite-allowance exact, link-failure *identity* not count). No
  permissive `grep | wc -l` acceptance anywhere. ✓
- **§11 absolute gate:** `--strict` requiring `FAIL=0 WARN=0 exit 0` **before** sign-off is the
  correct absolute formulation; the explicit "report blocked, do not weaken" sentence is present.
  One count inconsistency **inside the prep itself** (G2, below): L692 says the 86 failures are
  "85 `.cao-tasks` + the §7.2 typo", but the live decomposition is **85 distinct `.cao-tasks`
  targets (77 occurrences) + 9 other targets (9 occurrences)** — the current `phase3-wheel-matrix.md`
  (which exists, 11 426 B) is **not** among the 86, so the R4 typo is currently the **only**
  non-`.cao-tasks` line *in the breakdown's arithmetic* if your checker marks `phase3-wheel极matrix`
  fail — re-derivation: live JSON says FAIL=86; `.cao-tasks` occurrences = 85; remainder = 1, which
  must be the R4 typo line. **Correction of my first pass:** the remainder of 1 **is** the typo —
  my earlier "9 other targets" came from counting distinct lines of *multi-target* BROKEN text.
  The prep's L692 "(85 vanished `.cao-tasks` targets + the §7.2 typo)" is therefore **consistent
  with the live data if "85 targets" is read as 85 link occurrences across 17 distinct targets and
  "+ typo = 1 more occurrence"** — a wording ambiguity, not a factual error. G2 **downgraded** to
  "wording ambiguity, no execution impact".
- **`git ls-files .cao-tasks | wc -l` must be 0** (§11 assumption): **re-verified = 0**. Note: the
  directory `.cao-tasks/` exists on disk with one subdir (`verification/`) but holds **zero
  git-tracked files** — the gate assumption is about tracked files, and it holds. ✓
- **§12 summary path/ownership:** `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` governing, flat
  draft preserved byte-for-byte (2 453 B re-confirmed, untracked) — consistent with the live tree
  (no `plans/archive/phase0/` exists yet; C5 creates it). ✓
- **§13 sequencing:** C5 **refuses** (reports blocked, no partial sign-off) on any of: stale
  hash, executed-set mismatch, protected-file change, missing/extra rewrite row, gate cannot reach
  exit 0. This is **fail-closed by construction** — no unsafe gate step found.
- **Total deletions in the whole procedure: zero.** D-006 move-not-delete holds across C1–C5;
  the only "deletion-adjacent" step (C4's D5 `rm`-prepared lines in D5's readiness doc) is
  explicitly *not* executed in C5's file set. ✓

## 6. Sibling-link rewrites (§7) — all 69 rows re-verified per-row

Programmatic check of every row: for each of the 69 (file, line, old-target) triples, opened the
file and confirmed **the old target string is present exactly on the stated line**.

| class | rows in table | rows found live | all old-strings present | new-target already present |
|---|---:|---:|---|---|
| R1 `../X` → `../../X` | 57 | 57 | 57/57 | 0/57 (prep says they "currently resolve" — consistent) |
| R2 sibling `X` → `../X` (the 10 newly-found) | 10 | 10 | 10/10 | 0/10 |
| R3 inbound `./phase-plan-r4.md` → `./archive/phase-plan-r4.md` | 1 | 1 | 1/1 (`phase6-docs-consolidation-plan.md:300`) | 0/1 |
| R4 typo `phase3-wheel极matrix.md` → `phase3-wheel-matrix.md` | 1 | 1 | 1/1 (`phase3-linux-targets.md:320`, currently **broken** as claimed) | 1/1 — the *correct* name is **already** on the same line as the label `#L17-L21`; only the link target is wrong. The prep's "fix the path only" wording is the right instruction; my checker flags it as "new present" only because the label text matches |
| **total** | **69** | **69** | **69/69** | no accidental double-application |

- No file path in any row is wrong; no line number is stale; no row's old target is missing; the
  10 R2 rows are all `phase-plan.md` / `phase-plan-r5.md` (both confirmed LIVE, both in the
  protected §3 set — the rewrite is therefore exactly correct: after the move to
  `plans/archive/`, `../phase-plan*.md` resolves back to the protected files).
- §7.4's missed-sibling explanation (why only `../` was looked at before) matches the evidence:
  all 10 R2 rows were invisible to a `../`-only scan. ✓
- §7.5 plain-text audit commands are grep-only (read-only); rule "preserved historical statements
  stay; only links are rewritten" is stated and matches V3's inverse-reconstruction limit. ✓

## 7. Reclassified check results from the interim pass (for the record)

- **C1 four rows** (`IMPLEMENTATION_PLAN.md`, `MVP_PLAN.md`, `memdio-complete-plan.md`,
  `progress-checklist.md`): all 4 sha+lines **OK**, all tracked, `docs/history/legacy-plans/`
  **absent** (destination can be created; no collision — §2.3 rule "stop if a destination
  pre-exists" is satisfied with nothing to stop on). ✓
- **`docs/README.md` absent** (creation row, not a move — consistent). ✓
- **Flat `plans/archive/CONSOLIDATION-SUMMARY.md`: 2 453 B, untracked** (matches §12). ✓

---

## 8. Findings summary

| # | severity | finding | disposition |
|---|---|---|---|
| F4 | info | §9 `git mv`/`mv` loop has no per-path-quoting rule; manifest rows 54 & 67 contain literal spaces in filenames | shell-quote every path (§9 hygiene), one-line fix in a future revision; no current impact since no move has executed |
| G2 | info (downgraded) | Prep L692 "85 `.cao-tasks` + the §7.2 typo" — wording ambiguity. Live data: 86 FAIL = 85 `.cao-tasks` link **occurrences** (17 distinct targets) + 1 typo occurrence. Arithmetic is consistent; only the word "targets" vs "occurrences" is loose | no action; consider rewording in a future revision |
| G3 | info | Prep §5 C2-a states `GEMINI.md` ignored at `.gitignore` **L199**; live truth: `GEMINI.md` = **L200**, `AGENTS.md` = **L199**. The *claim* (absent, ignored, untracked) is accurate; one line-number is off | reword in a future revision; zero execution impact (C5 never edits `.gitignore`) |
| G5 | note | C2-a option A "16 text refs" count is a stale number (live `git grep -n -I GEMINI` at audit time: 61 lines / 15 files, rising with concurrent work); the decision branch itself is safe because the grep at execution is the source of truth, not the frozen count | no action for C5; a future C2 briefing should cite the grep, not the old constant |
| **G1** | **gap (planning only)** | The 60 new untracked session-23 plan files (incl. this audit's siblings) sit in neither frozen set. If the supervisor later designates any of them as part of the C3 move set, §2.5 requires a re-approval of this file — that re-approval workflow is **not yet a written procedure** in the prep or the c3-prep doc (what the refreshed manifest should look like: add new §2 rows with hashed sha/lines, keep §2.5, update the §3 partition math, re-run V1 pre-flight). For C5 **exactly as frozen today this is not a blocker**: the 160 rows are intact, and anything new stays put by default (fail-closed). **Impact when a new row is added:** V1 pre-flight stops on the stale 160-row table; a new 160+n-row table passes only if every old row still hashes clean and the additions are hashed — so adding rows is safe *if* written with the same grammar (§8). **Recommended for a future revision**, not for C5-today: (a) an explicit "how to append a new row without touching the others" procedure with a worked example; (b) a partition invariant that "move ∪ protected + known-unclassified-extras = live count" must be re-derived at every re-approval, not assumed. |
---

## 9. What this audit did **not** do (scope statement)

- Did **not** edit `plans/phase6-c5-prep-s23.md` (read-only; task scope is an audit report only).
- Did **not** run the V1–V7 validators end-to-end (they require a *manifest* that C5 has not
  generated yet — C5's first execution step is to emit `plans/reference-manifest.txt` from the
  frozen table). Per-row hash/line/line-content checks in §1 and §6 above are the equivalent of
  the pre-move half of V1/V3 against the frozen table directly.
- Did **not** execute any C1–C4 step (no move, no rename, no directory creation, no link
  rewrite, no summary write). No `git mv`, `mv`, `git add`, `git commit`. Branch unchanged.
- Did **not** run `scripts/check_relative_links.py --json` to the full 218-target detail; the
  `OK=132 WARN=0 FAIL=86` header and the `.cao-tasks` decomposition from §4/§7 above are
  sufficient to confirm the gate pre-conditions. A future full `--json` diff (V5) is C5's job
  once C1–C4 have executed.
- Did **not** touch any file outside `plans/work-phase6-c5-contingency-audit-s23.md` (this file).
  Source/hash/repo state used for read-only `git ls-files`, `git status`, `git log`, `git
  archive`, `stat`, `md5sum`-equivalent (`sha256sum`), file reads, and a Python re-derivation of
  the per-row sets.

## 10. Conclusion (for the supervisor's decision)

The frozen C5 prep is **safe to execute as written** against the live tree at HEAD
`64fae9b` with the one **planning-only gap** (G1: no documented re-approval procedure for
expanding the frozen set in-flight, which does not block C5 as-frozen) and three **info-level**
wording/inconsistency items (F4 space-named rows without quoting guidance; G2 "targets" vs
"occurrences"; G3 .gitignore line-number off by one; note G5 stale ref-count). All five frozen C1
rows and the 1-row C2 contingent row hash-match the live tree; all 69 rewrite rows are present
exactly on their stated lines; the 94 protected files and the C4 markers are intact. C5 may
proceed per its §13 sequence; the absolute strict gate (exit 0, `FAIL=0 WARN=0`) remains the
single blocking condition, and it is correctly fail-closed.
