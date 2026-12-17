# Phase 6 C2 Q1 — Independent GEMINI.md Reference Audit (Session 23)

Read-only audit. No source edits, no git mutating commands. Scope: every live
reference to `GEMINI.md` in this checkout, re-counted independently against
`plans/work-phase6-c2-live-check-s23.md` and `plans/review-phase6-c2-live-check-s23.md`.

State at audit time: HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e`, branch `phase5-parity`, dirty worktree.
Commands used: `git grep`, `grep -rIn --exclude-dir=.git`, `find`, `ls`, `git log --all`.
Date: 2026-12-17 (UTC).

## 1. File presence and tracking

| Check | Command | Result |
|---|---|---|
| Root file exists? | `ls -la GEMINI.md AGENTS.md` | Neither exists ("No such file or directory") |
| Anywhere in tree? | `find . -name GEMINI.md -not -path "./.git/*"` | Nothing |
| Tracked? | `git ls-files \| grep -i gemini` | Nothing |
| History? | `git log --all --oneline -- GEMINI.md AGENTS.md` | Empty (no commits) |
| Ignored? | `.gitignore` L198-L200 | L198 comment "Per-tool agent instruction stubs (squad-generated, near-identical)", L199 `AGENTS.md`, L200 `GEMINI.md` |

So `GEMINI.md` is absent, untracked and gitignored. Nothing can be `git rm`'d
("pathspec did not match"), and no markdown link targets it anywhere.

## 2. Reference counts (independently re-measured)

| Measure | Value | Command |
|---|---|---|
| Tracked files referencing GEMINI | **15 files / 61 lines** | `git grep -l -I GEMINI \| wc -l`, `git grep -n -I GEMINI \| wc -l` |
| All files on disk (tracked + untracked plans), excluding .git | **32 files / 175 lines** | `grep -rIn GEMINI . --exclude-dir=.git` |
| Markdown links to GEMINI.md/AGENTS.md | **0** | `grep -rnE '\]\([^)]*(GEMINI\|AGENTS)\.md'` |
| Case variants other than `GEMINI.md` | 0 | `grep -rIn -iE gemini\.md \| grep -v GEMINI\.md` |

The figures differ across documents because they measure different things and
were taken at different times: the brief said "16", the 2026-12-16 audit said
58/15, the tracked snapshot now says 61/15, and the whole on-disk tree
(including untracked plan drafts written since) says 175/32. The 2026-12-17
vote-prep note ("158 GEMINI refs") is a whole-tree measurement taken before
today's documents were written. None is wrong for its scope; keep the scope
next to the number in any document.

## 3. Tracked references, file by file (`git grep -c -I GEMINI`)

| File | Lines |
|---|---|
| plans/phase6-stale-claims-20261212.md | 12 |
| plans/phase6-docs-consolidation-plan.md | 12 |
| plans/phase6-execution-plan.md | 7 |
| plans/phase6-consolidation-dryrun.md | 6 |
| plans/review-phase6-consolidation-20261212.md | 5 |
| status.md | 4 |
| plans/phase6-docs-merge-map.md | 3 |
| plans/phase6-chunk-precheck.md | 3 |
| plans/review-phase-plan-r4-staleness-20261212.md | 2 |
| plans/phase6-ops-docs.md | 2 |
| plans/untracked-inventory.md | 1 |
| plans/review-r9-phase-plan-r2.md | 1 |
| plans/review-phase6-chunk-precheck-20261212.md | 1 |
| plans/phase-plan-r3.md | 1 |
| .gitignore | 1 |

No tracked reference exists outside `plans/`, `status.md` and `.gitignore`
(`git grep GEMINI -- ':!plans' ':!.gitignore' ':!status.md'` returns nothing).
Untracked plan drafts add more hits on disk (largest: this audit's predecessor
`plans/work-phase6-c2-live-check-s23.md`, 31 lines; `plans/phase6-c2-rulings-brief.md`,
20; `plans/phase6-c2-vote-prep-s23.md`, 17; `plans/phase6-readiness-s23.md`, 15).

## 4. Verification of the reference claims

- "`GEMINI.md` absent" — CONFIRMED (no file, no tracked path, no history).
- "Gitignored at `.gitignore` L200" — CONFIRMED; L199 `AGENTS.md` is ignored too.
- "16 GEMINI refs" — STALE. Scope-dependent now: 61 lines/15 files tracked,
  175 lines/32 files on disk.
- "status.md L284 lists GEMINI.md in the root set" — CONFIRMED stale (L284 still
  names `GEMINI.md` as a root "source of truth" although it does not exist).
- "No link safety net" — CONFIRMED (0 markdown links to either pointer file).

## 5. Disposition options (for the C2 vote; nothing is executed here)

Option A — Strict single pointer (AGENTS.md only):
- No file operation for `GEMINI.md` (already absent; `git rm` impossible).
- Correct the stale claims: `status.md` L284 (drop `GEMINI.md`), and the
  planning documents that still treat it as present or as a 132 B file
  (`plans/phase6-execution-plan.md` L25/L50/L197, `plans/phase6-docs-consolidation-plan.md`
  L31/L121-L123, `plans/phase6-chunk-precheck.md` L12, `plans/phase6-docs-merge-map.md` L45).
- Requires `AGENTS.md` content to exist and to be tracked despite `.gitignore`
  L199: either edit L199 or `git add -f` (policy decision, outside C2's file set).

Option B — Lenient two pointers (AGENTS.md primary, bannered GEMINI.md secondary,
operator-authorized):
- Requires **re-creating** `GEMINI.md`, whose content is not on disk in this
  checkout and not in reachable refs (recovery from other clones/backups unverified).
- Needs a banner at line 1 redirecting to `AGENTS.md`, and either a `.gitignore`
  edit or `git add -f` to track it.

Option C — Leave as is (zero doc edits now):
- Keep the current state (both absent) and record it as a known stale-claim set;
  acceptable only if the exit criterion is read as "one or two pointers when
  authorized" and the stale `status.md` line is tolerated. Not recommended:
  criterion 2's consolidation success text prefers an explicit pointer.

Recommendation: Option A, because it matches the "exactly one agent pointer"
intent and costs no re-creation of an unrecoverable file; the AGENTS.md tracking
mechanism must be ruled on by the operator (`.gitignore` edit vs `git add -f`).

## 6. Notes

- Recovery caveat: absence from history was verified on this checkout and its
  reachable refs only; other clones, hosts or backups were not checked.
- This audit is read-only: no file besides this document was written.

