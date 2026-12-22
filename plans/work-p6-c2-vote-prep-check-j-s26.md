# P6 C2 vote-prep — verification of `phase6-c2-vote-prep-s23.md` (s26, part J)

**Task:** verify claims in `plans/phase6-c2-vote-prep-s23.md` against live files.
**Mode:** READ-ONLY; only this report written; no source/plan/review edit, no Git mutation, no
checker run, no benchmark, no network.
**Cutoff:** 2026-12-17 **15:26:42–15:29:55Z** · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 0. Target and review position

`plans/phase6-c2-vote-prep-s23.md` — **10,856 B, 201 lines, mtime 2026-12-17 03:27:52Z**, tracked,
clean vs HEAD. Companion: `plans/phase6-c2-vote-prep-s23-detail.md` (2,533 B, 03:28:43).
**Self-dated `:4` "Date: 2026-12-16 (session 23)"** but written 2026-12-17 (defect D5 below).
Reviewed **CHANGES_REQUESTED** (`review-phase6-c2-vote-prep-s23.md`, 03:39:13, 5 required
changes); the successor `phase6-c2-vote-prep-fix-s24.md` (32,088 B, 06:49:13) is **APPROVED
(07:51:47)**, and two later count refreshes exist (`work-p6-c2-vote-prep-counts-refresh-s24`
09:59:05, `…-verify-s24` 10:19:55) — i.e. the audited file is the superseded original.

## 1. Claims verified exactly

| Claim | Live evidence |
|---|---|
| `:6/:12` C2 = "Root-docs maintainer (Dev B)", owned set at `phase6-execution-plan.md` §4 **L155–158**, file set at **L157** | `:155` "**Chunk C2 — Root-docs maintainer**", `:156` owner role, `:157` "`GEMINI.md` (edit/delete/banner), `memdio-issues.md` (edit/move), `README.md` (perf-table edit …)" ✓ |
| `:15` `GEMINI.md` **absent**, **gitignored** at `.gitignore` **L200** | file absent; `git ls-files` → untracked; `.gitignore:200` = `GEMINI.md` ✓ exact line |
| `:16` `AGENTS.md` absent at root | absent + untracked (`.gitignore:199`) ✓ |
| `:17/:84/:85` `memdio-issues.md` present, **376 B**, tracked, one entry "## 2026-12-11 (session 4)", content = worker CRC-mismatch + "**Not a blocker; flagged for a future store-integrity check.**" | `stat` 376 B ✓, sha `dacc93c8…4e6b0f`, tracked+clean; `:2` heading ✓; `:3–:4` quoted text verbatim ✓ |
| `:18/:122–131` README perf table at **L18–26, 5 rows**, footnote **L28**, quoted block | `README.md:18` `## Performance`, rows `:22–26` = 67 ms / 15 ms / <1 ms / 150 ms / 127 ms (5 rows ✓), `:28` footnote "¹ These are single-run measurements from development. Provenance (host, n, date) not foun[d]…" ✓ |
| `:19` Phase 4 evidence dirs exist (`mac2/results/`, `mac/results/`, `composed2/results`) | all three present under `phase4-results/` (2 entries each) ✓ |
| `:38/:55` success criterion quoted from consolidation plan **L420**, and its Option-B variant | `:420` = "- [ ] Root contains exactly one agent pointer (`AGENTS.md`) **OR** two (`AGENTS.md` + bannered `GEMINI.md` per operator decision)" ✓ (the doc quotes only the first half at `:38` but does give the full variant at `:55`) |
| `:86` consolidation plan **L444** "author did not read file to decide" | `:444` = "2. **`memdio-issues.md` content**: Did not read `memdio-issues.md` to determine if it's static archival o…" ✓ |
| `:96–102` Q2 ref locations: r3 **L231/L339**, r4 **L247**, r5 **L254**, staleness review **L17/L75**, r11 **L25**, r12 **L65** | `git grep -n memdio-issues` over exactly those files returns **all seven** cited lines (r3:231, r3:339, r4:247, r5:254, staleness:17, staleness:75, r11:25, r12:65) ✓ — the one citation set in the doc that is anchor-perfect |
| `:104` `docs/history/` not frozen; `docs/releases/phase0/*` frozen | both tracked; `git diff HEAD` clean for both ✓ |
| `:188` rulings gate only C2; C1/C3 parallel | `phase6-chunk-precheck.md:30` "C2 is gated behind 3 user rulings (Q1 GEMINI, Q2 memdio-issues, Q5 perf-table). C1 and C3 can start immediately withou[t]…" ✓ |
| `:189` "the plans' '8 root `.md`' snapshot no longer matches: `GEMINI.md`/`AGENTS.md` absent, `PARITY.md` and `phase5-report.md` [new]" | live root = PARITY, README, backlog, decisions, memdio-issues, phase5-report, rust-ai-tooling, status → **exactly this** ✓ (independently reached in the ops-docs check) |
| `:190` nothing re-introduces the D-007 1.3× claim | `decisions.md:51/:60` carry the `semantic speedup >= 1.3x` D-007 text, CLOSED/RATIFIED ✓ |
| `:191` checker "currently exits 2 (FAIL=86, 85 of them `.cao-tasks` links)" | exit **2** re-measured ✓; the `.cao-tasks`-target mechanism still dominates today (**355 of 359** findings) ✓; the FAIL count is stale (→ §3) |
| `:22/:23` the *brief's* numbers it disputes | exec plan `:197` "update **16** `GEMINI` refs" ✓ and `:51`/`:86` "**8** refs"/"8 files reference it" ✓ — the doc's corrections are aimed at real text |

## 2. Defects

1. **D1 — the two headline counts are unreproducible.** `:22` "**158** GEMINI lines across files"
   and `:23/:95/:115` "**75** `memdio-issues` lines across files / 14 files" match **no live scope**:
   `git grep -n GEMINI` = **1,648 lines / 232 files** tracked (1,644 in Markdown; **696 / 90**
   excluding the `phase5-results/` snapshot trees; 889 lines over the whole working tree minus
   `.git`+snapshots). `memdio-issues` = **1,136 / 249** (1,125 / 245 Markdown; **628 / 111**
   excluding snapshots; 616 / 110 in `plans/` only). No command or scope is stated for either
   figure, so they cannot even be re-derived in their own terms — precisely review RC1 ("Replace
   the unsupported 158/75 reference counts").
2. **D2 — Q1's banner citation points at Q5's text.** `:50` "Two versions exist (merge map **L56**
   vs consolidation plan **L247**)"; live merge-map `:56` is the table header `| Old | Exact edit |`
   (the README/perf-table row is **`:58`**, its gate row **`:202`**), and consolidation `:247` is
   "**C1.3:** Document sourcing in `README.md` … mark table as 'UNVERIFIED — needs Phase 4
   benchmark da[ta]'" — a **Q5** item. The real Q1 banner strings are consolidation `:248`
   ("**C1.4:** … banner with 'LEGACY — see AGENTS.md as primary pointer'") and the merge map's
   legacy-pointer note quoted in the review. So `:51–53` compares two *README* banners while
   claiming to fix a Q1 string.
3. **D3 — merge-map anchors land on separators.** `:29` cites "merge map L198" → `:198` is
   `| Path | Gate |` (the GEMINI gate row is **`:200`**); `:76` cites "L199" → `:199` is
   `|---|---|` (memdio-issues row at **`:201`**); `:95` cites "L46" → `:46` is a separator (GEMINI
   row at **`:47`**). Every one is off by 1–2 lines — the file gained rows after this doc was
   written, and the doc gives no quote to re-find by, unlike the ref-location table it praises.
4. **D4 — `:58` "Banner requires re-creating `GEMINI.md` (**outside C2's file set**)" is false.**
   `phase6-execution-plan.md:157` gives C2 `GEMINI.md (edit/delete/banner)` explicitly; the real
   constraint is that the path is git-ignored and untracked, i.e. an *authorization/tracking*
   question, matching review RC2. Related: `:35/:45`'s "restore `GEMINI.md` first, then `git rm`"
   is not derivable from the tree — the file is absent **and** untracked, so `git rm` fails at the
   index level (verified: untracked) and no content source is named.
5. **D5 — self-dating.** `:4` says "Date: 2026-12-16 (session 23)"; the file's mtime is
   **2026-12-17 03:27:52Z** and every sibling in its chain is dated 2026-12-17.
6. **D6 — `:191` restates a superseded gate number** (`FAIL=86`); live re-measurement today:
   `Scanned 3223 Markdown files, 890 relative link(s). OK=531 WARN=0 FAIL=359`, **exit 2** (same in
   `--strict`). Exit-code claim ✓, magnitude 4× stale — and the review already objected that a
   README-only checker run cannot serve as C2's existence gate.
7. Minor: `:36` cites exec plan "L72, L85" for GEMINI refs, but `:72` is the *duplicate-doc*
   ref-count line (`memdio-complete-plan = 11 …`), and `:85` is a `|---|` rule (the item-7 row is
   `:86`).

## 3. Bottom line

**The vote-prep is accurate about the *tree* and wrong about the *numbers*: every filesystem and
content claim verifies (GEMINI/AGENTS absent + gitignored at `.gitignore:200/199`, tracker 376 B
with the quoted CRC text, README table exactly at L18–26 with the L28 footnote, three Phase-4
evidence dirs present, `docs/history` vs frozen `docs/releases/phase0`, the correct root `.md`
membership at `:189`, and the only anchor-perfect citation set in the file at `:96–102`) — but its
two headline reference counts (158, 75) are unreproducible in every scope measured (live: 696/90
GEMINI and 628/111 `memdio-issues` excluding snapshot trees), the Q1 banner comparison quotes two
README/Q5 banners, three merge-map anchors sit on separators, "outside C2's file set" contradicts
`execution-plan:157`, and the exit-2 claim survives while FAIL has grown 86 → 359.** All five of
those defects are the reviewer's own RC1–RC5, and the chain resolved them in the APPROVED
`phase6-c2-vote-prep-fix-s24.md` (07:51:47Z) plus the two count-refresh docs (09:59/10:19Z).

## 4. Read-only compliance

Commands: `date`, `stat`, `wc`, `sed`, `awk`, `grep`, `ls`, `git
rev-parse/ls-files/diff/grep/log`. Only this file written; no edits elsewhere; no Git mutation;
no checker run; no benchmark; no network.
