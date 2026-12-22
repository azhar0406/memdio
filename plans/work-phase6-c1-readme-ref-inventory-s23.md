# PHASE6-C1-README-REF-INVENTORY — session 23 (2026-12-17)

**Task:** read-only audit closing the gaps in `plans/review-phase6-c1-prep-s23.md`
(CHANGES_REQUESTED): README-draft/reference inventory, AGENTS/GEMINI references,
link checks, and gate/preflight safety for Phase 6 C1.
**Mode:** READ-ONLY — no doc edited, no file moved, no git-mutating command
(`git status/ls-files/rev-parse` only, plus `grep`/`find`/`sed -n`/`sha256sum`/
`python3 scripts/check_relative_links.py`). **Owns:** this file only.
`plans/phase6-c1-prep-s23.md` and all source docs untouched.
**Captured:** 2026-12-17, branch `phase5-parity` @ `64fae9be3e4e729893fcbe87dc66d3e42e71062e`.

---

## 0. Review-gap → resolution map

| review item | where answered |
|---|---|
| 1 — missing §3 inventory + §4 README draft; typo; tracked status; C5 rows | §§2–4, §7 below |
| 2 — broken grep audit; link vs mention; current vs historical; owners | §§2–3 |
| 3 — real gate is `missing=0`; capture/compare discipline | §5 |
| 4 — fail-closed preflight/rerun | §6 |
| 5 — broad `git add docs/` unsafe | §8 |

## 1. Verified live facts (review item 1: explicit source/target + tracked status)

| source (pre-move) | target (post-move) | tracked? | git blob (HEAD index) | sha256 | worktree |
|---|---|---|---|---|---|
| `docs/history/IMPLEMENTATION_PLAN.md` | `docs/history/legacy-plans/IMPLEMENTATION_PLAN.md` | yes | `405fb63e1465e06b28398e396d1fccae441f36e7` | `325c190d69c3d7da2b3c378a246b35df24aedd21080e0c2e606a136b5bfac343` | clean |
| `docs/history/MVP_PLAN.md` | `docs/history/legacy-plans/MVP_PLAN.md` | yes | `10028c2bb0abb0328886395e802b813dc508148e` | `0f373caa7a106493fa759b26d51f15abfaaa7f1921962742f869cdf51556025b` | clean |
| `docs/history/memdio-complete-plan.md` | `docs/history/legacy-plans/memdio-complete-plan.md` | yes | `a02113c601adb44ceb3d56af00919046cb32dd61` | `1990a375174b56be862914de52efdc633d76b3405687c238b29e829724dc951a` | clean |
| `docs/history/progress-checklist.md` | `docs/history/legacy-plans/progress-checklist.md` | yes | `a5b792a1103b248f2f371886defecdfc86fc1628` | `83f0301e31b57404ea68a11f890331238cb92abf19be2ce6dc2a6aa1fb59d17c` | clean |
| — | `docs/README.md` (new) | absent on disk and index | — | — | — |

`git status --porcelain docs/` → empty (whole `docs/` clean, no concurrent owner).
`docs/history/legacy-plans/` absent; `docs/releases/phase0/` **present** (frozen
postfix-gate artifacts + `provenance.md`) and must stay byte-for-byte untouched.

**Typo resolution (review item 1).** `plans/phase6-execution-plan.md:59` and `:82`
name `mepio-complete-plan.md` — a file that exists nowhere (only occurrences of
`mepio` in the plans set). The real, tracked file is `memdio-complete-plan.md`
(§1 row 3), which is what `plans/phase6-execution-plan.md:151` (C1 file set) and
`plans/phase6-docs-merge-map.md:93` correctly use. The "11 cross-refs" figure
attached to the typo therefore describes `memdio-complete-plan.md`. Fix owner:
the execution-plan owner (supervisor) — C1's disjoint file set (`docs/README.md`
+ 4 moves, `plans/phase6-execution-plan.md:151`) forbids C1 editing it.

## 2. Reference inventory (the missing prep §3)

**Links.** Re-ran the prep's `:17` scan with a correct regex (real alternation,
no `\|` inside `grep -E`): `grep -rnE "\]\([^)]*(IMPLEMENTATION_PLAN|MVP_PLAN|memdio-complete-plan|progress-checklist)" --include='*.md' .`
→ the **only** hit is `plans/review-phase6-c1-prep-s23.md:8`, where the string
`[p](docs/history/MVP_PLAN.md)` is the review's own *example* of what the broken
grep would miss — not a live link. Same for `docs/history` link targets. The
real checker (parser-based) confirms: 0 inbound and 0 outbound Markdown links
for the four files; inside the four files there are **0 images, 0 reference
definitions**, only 10 self-`#` anchors (`docs/history/memdio-complete-plan.md`).
So the prep's *conclusion* ("link-safe") is true, but its evidence was invalid;
cite the corrected command + checker instead.

**Mentions (backticked/plain paths) outside the four files** — 95 lines
(107 name-instances), all documentation, zero operational consumers
(`scripts/`, `.github/`, `pyproject.toml`, root `README.md` → NONE):

| class | evidence (file:line) | action / owner |
|---|---|---|
| Current **active policy** (must be updated post-move) | `plans/phase-plan.md:27` (`docs/history/memdio-complete-plan.md`, `docs/history/progress-checklist.md` disambiguation row), `:32` (same two paths in blockquote) | rewrite by **C4** (its chunk owns stale-claim refresh of live docs, execution-plan `:170`); **not** C1 (disjoint set) |
| Current **append-only log** | `status.md:137` (same two paths, disambiguation record) | keep verbatim; record the move as a **new appended** dated entry (C4/C6 day-log), preserving append-only |
| Phase 6 **governance records** describing the planned moves (pre-move paths by design; 51 lines: IMPLEMENTATION_PLAN ×19, MVP_PLAN ×19, memdio-complete-plan ×19, progress-checklist ×18) | `plans/phase6-execution-plan.md:57–60,80–84,151`; `plans/phase6-docs-merge-map.md:91–94,107–113,243–246`; `plans/phase6-docs-consolidation-plan.md:59–62,162,259–262`; `plans/phase6-ops-docs.md:68`; `plans/phase6-chunk-precheck.md:11,26`; `plans/phase6-consolidation-dryrun.md:30`; `plans/phase6-dryrun-path-audit.md:26–27`; `plans/phase6-readiness-s23.md:29–41`; `plans/phase6-c1-prep-s23.md:19,42,59`; `plans/phase6-c5-prep-s23.md:391–394` | **no rewrite** — after C1 they read as pre-move coordinates of the C1 order; the authoritative current→target record is the C5 manifest (§7) |
| Historical records (preserve) | `plans/phase-plan-r2.md:28,35`, `r3:31,39`, `r4:36,44`, `r5:39,47`; `plans/phase4-claims-audit.md:27–35,84–86,124,147,176`; `plans/phase4-claims-remediation.md:8,52,53,83,135,139`; `plans/phase-plan-evidence-audit.md:92`; `plans/work-*`, `plans/review-*` (11 lines) | never rewrite history (D-006 supersession policy); 0 mentions in `phase5-results/*.md` |
| Self-references inside the 4 files | 3 lines (backticked cross-naming) | move with the files; fine |

## 3. AGENTS / GEMINI footprint

No `AGENTS.md` and no `GEMINI.md` exist at the repo root (only `README.md` of the
three is tracked; live root set is `README.md`, `status.md`, `backlog.md`,
`decisions.md`). `.gitignore:200` still carries `GEMINI.md`; `status.md` has 5
historical GEMINI/AGENTS mentions (log text); `README.md` has 0. Consequence for
C1: the `docs/README.md` draft must **not** link `AGENTS.md`/`GEMINI.md` — their
disposition is the separate Q1 decision owned by C2, and the README chunk must
not pre-empt it. No AGENTS/GEMINI mention inside any of the 4 files.

## 4. `docs/README.md` draft (the missing prep §4)

```markdown
# docs/ layout

- `history/` — retained planning history for the current docs set.
  - `legacy-plans/` — superseded product roadmaps (moved here by Phase 6 C1):
    [IMPLEMENTATION_PLAN.md](history/legacy-plans/IMPLEMENTATION_PLAN.md),
    [MVP_PLAN.md](history/legacy-plans/MVP_PLAN.md),
    [memdio-complete-plan.md](history/legacy-plans/memdio-complete-plan.md),
    [progress-checklist.md](history/legacy-plans/progress-checklist.md).
    These are frozen texts: read-only, never edited in place.
  - (future non-plan history lands directly under `history/`, never inside
    `legacy-plans/` — that subdirectory is exactly the four superseded plans.)
- `releases/phase0/` — **frozen** release evidence (postfix gate artifacts +
  `provenance.md`). Byte-for-byte immutable; never moved or rewritten; changes
  only via a superseding release, never in place.

Legacy plans predate the `docs/` reorg; see `plans/phase-plan.md` for current
scope and `status.md` for the dated log.
```
All four links are relative and resolvable post-move; they are independently
verified after the move (§5 protocol step 4), closing review item 1's "index
draft with links to each of the four targets".

## 5. Gate and checker discipline (review item 3)

- **Governing gate:** the execution plan requires `python3 scripts/check_relative_links.py`
  → `missing=0` for C1 verification (`plans/phase6-execution-plan.md:152`) and as
  Phase 6 sign-off check 1 (`:136`), re-checked at `:182`.
- **Live reality (2026-12-17):** `OK=132 WARN=0 FAIL=86`, **exit 2**; all 86
  findings are pre-existing `plans/` entries (verified: 86/86 under `plans/`,
  0 under `docs/`), e.g. `plans/e6-verify-completion.md:3 link ../.cao-tasks/…`.
  The scanned-file count drifts as the fleet writes docs (prep saw 306, the
  review saw 337, today's run scans 409) — totals are unstable, the **finding
  identity set is stable**. Therefore `missing=0` is *not reachable by C1 alone*;
  C1 must not "fix" it and must not claim the absolute check. The absolute check
  stays open until the plans-tree failures are resolved (C3's archive territory).
- **C1 interim gate (diagnostic, proposed as authorized plan amendment):**
  1. capture full baseline before acting, never `| head -1` (that keeps only a
     data line and masks the Python exit code): `python3 scripts/check_relative_links.py > pre.txt 2>&1; echo "exit=$?"` — save both;
  2. run moves + README;
  3. capture `post.txt` + exit identically;
  4. compare **finding identities** (`file:line target`) pre vs post:
     `diff <(grep '^  /' pre.txt) <(grep '^  /' post.txt)` must show only the
     expected `docs/history/*` → `docs/history/legacy-plans/*` deltas if any —
     expected delta is **none** (no links involve the moved files), and zero
     findings naming `docs/` either way; exit stays 2 with `OK/WARN/FAIL`
     identities unchanged;
  5. independently verify the 4 destination files exist, byte-match the §1
     sha256s, and that every link in the new `docs/README.md` resolves
     (checker run restricted check or per-link `test -e`), per review item 3;
  6. replace prep `:83`'s `grep -c docs/history` (counts printed text, not
     targets) with the identity-diff of step 4; report the result **alongside**
     the 86 outstanding global failures, not instead of them.

## 6. Fail-closed preflight / rerun (review item 4)

Prep `:39–48`/`:56–65` label any absent source "already moved" **without**
checking the destination — a lost file passes silently. Replace with (run from
repo root; `$H` = §1 sha256; abort on first failure, `set -euo pipefail`):

```bash
set -euo pipefail
declare -A H=( [IMPLEMENTATION_PLAN.md]=325c190d…343 [MVP_PLAN.md]=0f373caa…025b
  [memdio-complete-plan.md]=1990a375…951a [progress-checklist.md]=83f0301e…d17c )
for f in IMPLEMENTATION_PLAN.md MVP_PLAN.md memdio-complete-plan.md progress-checklist.md; do
  s=docs/history/$f; d=docs/history/legacy-plans/$f
  if [ -e "$s" ] && [ -e "$d" ]; then echo "COLLISION both-present: $f"; exit 1; fi
  if [ -e "$s" ]; then                                    # first run
    git ls-files --error-unmatch "$s" >/dev/null           # tracked
    [ -z "$(git status --porcelain "$s")" ] || { echo "DIRTY: $f"; exit 1; }
    echo "$H $s" | sed "s|HASH|${H[$f]}|" | sha256sum -c -  # unchanged vs §1 snapshot
    [ ! -e "$d" ] || { echo "DEST EXISTS: $f"; exit 1; }    # no squatter / other owner
    git mv "$s" docs/history/legacy-plans/
  else                                                     # rerun path
    [ -e "$d" ] || { echo "LOST: $f neither present"; exit 1; }
    sha256sum -c <(echo "${H[$f]}  $d")                     # destination IS the file
    git log --oneline -1 -- "$d" >/dev/null 2>&1 || true    # provenance: rename or staged rename
  fi
done
ls docs/history/legacy-plans/ | wc -l    # must print 4 (no 5th squatter file)
[ -e docs/README.md ] && echo "README EXISTS - stop, review, never overwrite"
```
After execution: re-hash each moved file against §1, then capture `git status
--porcelain docs/` (expect exactly 4 `R`/staged-rename entries + the README)
without touching anything outside `docs/`. Any failed `git mv` leaves the loop
status visible; no step is silent. This closes review item 4's collision,
missing/both-present, and provenance-on-rerun requirements.

## 7. Four C5 manifest rows (review item 1: record the actual moves)

Ready-to-copy `current→target` rows (line counts and hashes already match the
preview in `plans/phase6-c5-prep-s23.md:391–394`, cross-verified):

```
docs/history/IMPLEMENTATION_PLAN.md → docs/history/legacy-plans/IMPLEMENTATION_PLAN.md | C1 | legacy-roadmap | 67 | 325c190d69c3d7da2b3c378a246b35df24aedd21080e0c2e606a136b5bfac343
docs/history/MVP_PLAN.md → docs/history/legacy-plans/MVP_PLAN.md | C1 | legacy-roadmap | 77 | 0f373caa7a106493fa759b26d51f15abfaaa7f1921962742f869cdf51556025b
docs/history/memdio-complete-plan.md → docs/history/legacy-plans/memdio-complete-plan.md | C1 | legacy-roadmap | 1162 | 1990a375174b56be862914de52efdc633d76b3405687c238b29e829724dc951a
docs/history/progress-checklist.md → docs/history/legacy-plans/progress-checklist.md | C1 | legacy-roadmap | 89 | 83f0301e31b57404ea68a11f890331238cb92abf19be2ce6dc2a6aa1fb59d17c
```

## 8. Staging/commit safety (review item 5)

Prep `:89–90` (`git add docs/` + bare commit) can sweep unrelated shared-worktree
changes and pre-staged work. Replace with separately-authorized publication:
`git add -- docs/history/legacy-plans/IMPLEMENTATION_PLAN.md docs/history/legacy-plans/MVP_PLAN.md docs/history/legacy-plans/memdio-complete-plan.md docs/history/legacy-plans/progress-checklist.md docs/README.md`
(the renames' deletions are recorded by `git mv` itself), then **review the whole
index** with `git status --porcelain` + `git diff --cached --stat`, and commit
with an explicit pathspec (`git commit -- docs/…`) so nothing outside the five
paths can ride along. `docs/releases/phase0/` is never added (byte-for-byte
frozen); `docs/README.md` creation is guarded (§6) and never overwrites.

## 9. Proposed prep corrections for `plans/phase6-c1-prep-s23.md` (not applied here)

1. `:17–18` replace both broken `\|`-in-`-E` greps with the corrected alternation
   of §2 and keep the checker-run as the primary evidence; "link-safe" →
   "zero link in/out; all references are textual mentions (inventory §3)".
2. Insert §3 (this file §2's inventory) and §4 (this file §4's README draft)
   where prep promises them (prep `:27` references both); list source/target +
   tracked status table (this file §1).
3. Resolve the `mepio-complete-plan.md` typo by naming `memdio-complete-plan.md`
   and noting the defect lives in `plans/phase6-execution-plan.md:59,82` for the
   plan owner (C1 may not edit that file).
4. `:28–29` and `:82–83`: present `missing=0` as the governing (still-open)
   gate, the no-new-failures check as an interim diagnostic; use §5's capture +
   identity-diff protocol; drop `| head -1` and `grep -c docs/history`.
5. `:39–48,56–65`: swap in §6's fail-closed preflight/rerun with hashes.
6. `:89–90`: replace with §8's exact-path staging + reviewed, pathspec-scoped
   commit.
7. Add the §7 manifest rows so C5 consumes C1's verified record.

## 10. Limitations

Shared worktree churns under concurrent agents: file counts and any doc's line
numbers may shift after this capture; re-run §5 step 1 and the §6 hash gate
immediately before execution and treat *this file's* §1 hashes as the C1
provenance baseline. No git-mutating command was run; nothing was moved,
created in `docs/`, or deleted.
