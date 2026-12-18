# Phase 6 C1 — execution plan DRAFT — FIX (s27; read-only, for later user approval)

**Task:** draft a read-only C1 execution plan from `plans/phase6-execution-plan.md` C1 lines, the
approved C1 checklist, and the current checker-state documents. **Mode:** PLANNING ONLY — nothing
was moved, created, staged, committed, or edited except this file. No source, docs, workflow,
evidence, Git, test, or benchmark mutation. This draft is not an authorization to execute.

**Capture:** 2026-12-17T10:25–10:26Z · branch `phase5-parity` ·
HEAD `97c5c8ca6181d8ee9cc3cec29737414a9c9d7f57` (shared worktree; HEAD and Markdown counts drift) ·
Debian GNU/Linux 12, x86_64.

**Fix scope (s27):** addresses the two CHANGES_REQUESTED items in
`plans/review-phase6-c1-execution-plan-draft-s24.md` — §5.1 snapshot-failure accounting (RC1) and
the scanned-file count reconciliation (RC2). Everything else from the s24 draft is carried
unchanged except where a capture-bound number had to be re-anchored; §9 is the change log. Fix
capture: 2026-12-18 · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` · branch `phase5-parity` ·
shared worktree (4,893 porcelain entries; unrelated writers active). The fresh re-capture in
§5.1.1 is a read-only checker run whose stdout/JSON are retained under
`/home/node/tmp/opencode/c1-fix-s27/`.

**Sources read (read-only):** `plans/phase6-execution-plan.md` (§1c, §2 rows 1–5, §3, §4 C1
lines 149–153), `plans/phase6-c1-execution-checklist-s24.md`,
`plans/review-p6-c1-execution-checklist-s24.md` (APPROVED),
`plans/phase6-c1-prep-s23.md`, `plans/review-phase6-c1-prep-s23.md`,
`plans/work-phase6-c1-readme-ref-inventory-fix2-s24.md` §§1–10 (corrected preflight, README
draft, gate, publication), `plans/review-phase6-c1-readme-ref-inventory-s24.md`,
`plans/work-p6-c1-current-checker-state-s24.md`,
`plans/work-p6-c1-current-checker-state-verify-s24.md`,
`plans/review-work-p6-c1-current-checker-state-verify-s24.md` (APPROVED),
`plans/work-p6-c1-checker-issue-list-s24.md`, `plans/work-p6-c1-verdict-conflict-s24.md`,
`plans/work-p6-c1-checker-path-audit-fix2-s24.md`,
`plans/review-p6-c1-checker-path-audit-fix2-recheck-s24.md`,
`scripts/check_relative_links.py` (live), `README.md`, `status.md`, `plans/phase-plan.md`, and
the live `docs/` tree.

---

## 0. Status and authority

- **This is a DRAFT awaiting user approval.** The plan does **not** execute, stage, or commit
  anything. Execution requires explicit authorization; publication (staging/commit) requires a
  **separate** explicit authorization.
- **Approved checklist:** `plans/review-p6-c1-execution-checklist-s24.md` records **APPROVED** for
  the checklist. The checklist's own line 7 still says "Review verdict = CHANGES_REQUESTED"; that
  line is stale — the review verdict governs. Per the review's minor observations:
  - execute the **review-required §D controls**, not the checklist's raw §B guarded loop /
    blanket `git add docs/ && git commit`; the corrected procedures now live in
    `work-phase6-c1-readme-ref-inventory-fix2-s24.md` §§4–8;
  - the checklist's `IMPLLEMENTATION_PLAN.md` misspelling (real name
    `IMPLEMENTATION_PLAN.md`) is cosmetic and fixed in this draft's paths.
- **Checker path-audit note status:** the later recheck
  (`review-p6-c1-checker-path-audit-fix2-recheck-s24.md`) is CHANGES_REQUESTED on the audit
  note's own evidence method (O1 broken-only proof; O2 mention-count arithmetic). Those are
  documentation-quality items in that note, not a source/file-safety blocker; this draft does not
  rely on its disputed evidence. It uses a fresh all-status scan (below) and requires a fresh
  all-status scan before execution.
- **Absolute strict gate remains BLOCKED** by pre-existing failures (see §5). C1's interim
  acceptance is **no new findings and no findings under `docs/`**, reported alongside — not
  instead of — the outstanding global failures. Relaxing/redefining the clean gate is outside C1
  and requires separate authorization.

---

## 1. Disjoint C1 scope (exact file set)

From `plans/phase6-execution-plan.md:149–153`:

- **Create:** `docs/README.md` (new).
- **Move via `git mv` (history follows, D-006 move-not-delete):**
  `docs/history/IMPLEMENTATION_PLAN.md`,
  `docs/history/MVP_PLAN.md`,
  `docs/history/memdio-complete-plan.md`,
  `docs/history/progress-checklist.md`
  → `docs/history/legacy-plans/<same name>` (4 leaf moves, no renames).
- **No other file.** C1 must not edit: `docs/releases/phase0/` (frozen byte-for-byte),
  `status.md` (append-only and currently dirty from unrelated work), `plans/phase-plan.md` (C4,
  D5 claim), root `README.md` (C2), `plans/README.md` (C3), scripts, source, workflows, evidence,
  or unrelated staged/untracked files in the shared worktree.
- **Out of C1:** fixing the pre-existing checker failures recorded at the approved-verify
  capture (359 = 101 live + 86 × 3 snapshot layers; 360 = 102 + 86 × 3 at the 2026-12-18
  re-capture), adding checker skips, creating C5's manifest, and any push/tag/release.

---

## 2. Verified pre-state (capture 2026-12-17T10:25Z)

| Fact | Live result |
|---|---|
| Branch / HEAD | `phase5-parity` @ `97c5c8ca6181d8ee9cc3cec29737414a9c9d7f57` |
| `docs/history/` tracked files | exactly the 4 expected leaf files; no `legacy-plans/`; no hidden entries |
| `docs/README.md` | **absent** |
| `docs/history/legacy-plans/` | **absent** |
| `git status --porcelain -- docs/` | empty (clean) |
| `git diff --cached --name-status -M -- docs/` | empty |
| `docs/releases/phase0/` | present, tracked, clean; byte-for-byte protected |
| Root `README.md` | present, tracked, C2-owned; 1 external URL, **0 relative targets** |
| `status.md` | modified by unrelated concurrent work (` M status.md`); C1 must not touch it |
| `plans/README.md` | absent (C3-owned; not C1) |

### 2.1 Source identity (verified live; also in inventory fix2 §1.1/§7)

| Source (now) | Destination (after) | Lines | Worktree SHA-256 | Git blob (`git ls-files -s`) |
|---|---|---:|---|---|
| `docs/history/IMPLEMENTATION_PLAN.md` | `docs/history/legacy-plans/IMPLEMENTATION_PLAN.md` | 67 | `325c190d69c3d7da2b3c378a246b35df24aedd21080e0c2e606a136b5bfac343` | `405fb63e1465e06b28398e396d1fccae441f36e7` |
| `docs/history/MVP_PLAN.md` | `docs/history/legacy-plans/MVP_PLAN.md` | 77 | `0f373caa7a106493fa759b26d51f15abfaaa7f1921962742f869cdf51556025b` | `10028c2bb0abb0328886395e802b813dc508148e` |
| `docs/history/memdio-complete-plan.md` | `docs/history/legacy-plans/memdio-complete-plan.md` | 1162 | `1990a375174b56be862914de52efdc633d76b3405687c238b29e829724dc951a` | `a02113c601adb44ceb3d56af00919046cb32dd61` |
| `docs/history/progress-checklist.md` | `docs/history/legacy-plans/progress-checklist.md` | 89 | `83f0301e31b57404ea68a11f890331238cb92abf19be2ce6dc2a6aa1fb59d17c` | `a5b792a1103b248f2f371886defecdfc86fc1628` |

`mepio-complete-plan.md` in the execution plan is a typo; the real source is
`memdio-complete-plan.md`.

---

## 3. Move steps (ordered; fail-closed; idempotent)

All commands are run from the repository root. **Do not execute until authorized.** The
normative full preflight/move procedure is
`plans/work-phase6-c1-readme-ref-inventory-fix2-s24.md` §6 (lines 386–489, with the exact
README draft at §4 lines 248–267 and the publication procedure at §8 lines 541–585). Steps
below are the execution order; where a step names a check, it must fail closed on mismatch.

### Step 1 — Authorization and immutable capture record

1. Record the exact C1 authorization and timestamp; record `git rev-parse HEAD`, branch, and
   `git status --porcelain` (full; shared worktree includes unrelated changes).
2. Capture **pre-change checker state** before touching docs (safe nonzero capture; see §5):
   `python3 scripts/check_relative_links.py --root . --strict --json <scratch>/c1-before.json`
   with full stdout/stderr and exit code retained. Never pipe the checker to `head`; never rely
   only on `grep -c docs/history`.
3. Re-run the all-status scan for the four names and `docs/history` over every finding
   (OK/WARN/FAIL) and record the result. Capture-time result: **0 hits out of 890 targets**; it
   is time-scoped and must be refreshed.

### Step 2 — Preflight (fail closed, before any move)

Run the validated preflight from inventory fix2 §6 (it validates everything before `mkdir`).
It must confirm all of:

- **All four sources:** each source is a regular file (not symlink), tracked
  (`git ls-files --error-unmatch`), clean under `git status`, index blob equals the `BLOB` table
  in §2.1, and worktree SHA-256 equals the table via
  `printf '%s  %s\n' "${H[$f]}" "$s" | sha256sum -c -`. (No abbreviated hashes; use
  `${H[$f]}`, not `$H`.)
- **Destinations absent / no collision:** each `docs/history/legacy-plans/<f>` absent; if a
  source is present and its destination also exists → **STOP** (collision). Neither source nor
  destination present → **STOP** (LOST).
- **Directory contents exact:** `docs/history/` contains exactly the four source names (no
  hidden/extras/symlinks); once `legacy-plans/` exists it is a real directory containing only
  the moved names (no hidden entries/symlinks); use NUL-delimited `find`, not `ls | wc -l`.
- **`docs/README.md` absent** (including symlink). If present → **STOP and review; never
  overwrite**.
- **`docs/` cleanliness:** no untracked files under `docs/`, no unstaged diff under `docs/`, no
  unexpected staged changes under `docs/` (only `R100` rows matching validated moved files).
- **Frozen protection:** `docs/releases/phase0/` is a real directory and
  `git status --porcelain -- docs/releases/phase0/` is empty.
- **Ownership/tracking:** source paths are C1-owned; no other agent-owned path is touched. Any
  pre-existing `docs/README.md` collision or extra entry stops the run.
- **Rerun/partial-failure rule:** accept a mixed state only when each file is a fully validated
  source or a fully validated moved destination (destination tracked, index/HEAD blob matches,
  SHA-256 matches, staged `R100` provenance or committed HEAD destination), never both/neither;
  rerun the preflight after any partial failure before continuing.

Expected first preflight output: `STATE <name> source` for all four, then `PREFLIGHT OK`.

### Step 3 — Create destination directory (only after preflight exits 0)

```bash
mkdir -p -- docs/history/legacy-plans
```

`mkdir -p` is idempotent; re-check that it is a real directory, not a symlink.

### Step 4 — Execute the four moves (one `git mv` per file)

Use the validated guard (do not use unguarded `mv`):

```bash
for f in IMPLEMENTATION_PLAN.md MVP_PLAN.md memdio-complete-plan.md progress-checklist.md; do
  if [ -f "docs/history/$f" ]; then
    git mv -- "docs/history/$f" "docs/history/legacy-plans/$f"
  else
    echo "skip (already moved): $f"
  fi
done
```

A move that fails or leaves a collision/LOST state stops immediately; do not continue with a
partial rename.

### Step 5 — Re-run preflight (post-move)

Re-run the same preflight from Step 2. Expected: all four print `STATE <name> moved`, index has
exactly four `R100` rename rows for the old→new paths, source paths no longer tracked in the
index, destination blob/SHA-256 match the §2.1 table, and `PREFLIGHT OK`.

### Step 6 — Create `docs/README.md` (only when absent; exact draft)

Repeat the absent guard immediately before creation (`-e` or `-L` → stop and review). Create with
`noclobber` / fail-closed write. Exact content (inventory fix2 §4; links verified below):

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

Legacy plans predate the `docs/` reorg; see
[plans/phase-plan.md](../plans/phase-plan.md) for current scope and
[status.md](../status.md) for the dated log.
```

The README must **not** link `AGENTS.md` or `GEMINI.md`. It contains 6 relative Markdown links
(the four moved destinations + `../plans/phase-plan.md` + `../status.md`).

### Step 7 — Post-change verification

1. `ls docs/history/legacy-plans/` is exactly the four files; `docs/history/` has no loose
   `.md`; no hidden/extras.
2. Destination SHA-256 and git blob match §2.1; `git status --short docs/` shows the four
   renames plus `?? docs/README.md` (or the staged form before commit); no other `docs/` path.
3. Verify the six README targets resolve:

   ```bash
   set -euo pipefail
   for t in \
     history/legacy-plans/IMPLEMENTATION_PLAN.md \
     history/legacy-plans/MVP_PLAN.md \
     history/legacy-plans/memdio-complete-plan.md \
     history/legacy-plans/progress-checklist.md \
     ../plans/phase-plan.md ../status.md; do
     [ -e "docs/$t" ] || { printf 'BROKEN README LINK: docs/%s\n' "$t" >&2; exit 1; }
   done
   echo 'docs/README.md links OK (6 targets)'
   ```
   Plus the CLI checker must resolve them (all six `kind=link` targets under `docs/README.md`
   must be `ok` in JSON; no `warn`/`fail` under `docs/`).
4. Capture **after** checker output/exit/JSON with the same safe command as Step 1, and compute
   the identity diff (§5). Expected C1 delta: **no new live findings, no findings under
   `docs/`**, snapshot findings unchanged; the six new README links are `ok`.
5. Confirm `docs/releases/phase0/` is byte-for-byte unchanged (`sha256sum` before/after or
   `git status --porcelain -- docs/releases/phase0/` empty) and unrelated worktree/index entries
   were not touched.
6. Report results alongside the outstanding global failures; do not claim `missing=0` or strict
   exit 0.

### Step 8 — Publication (SEPARATE explicit authorization only)

Only if the user/supervisor separately authorizes a commit:

1. Stage exactly the **nine** old/new paths (four old source paths, four new destination paths,
   `docs/README.md`) with the explicit pathspec; review full index (`git status --porcelain`,
   `git diff --cached --stat`, `git diff --cached --name-status -M`), and confirm the
   docs-scoped staged rows are exactly:

   ```text
   A	docs/README.md
   R100	docs/history/IMPLEMENTATION_PLAN.md	docs/history/legacy-plans/IMPLEMENTATION_PLAN.md
   R100	docs/history/MVP_PLAN.md	docs/history/legacy-plans/MVP_PLAN.md
   R100	docs/history/memdio-complete-plan.md	docs/history/legacy-plans/memdio-complete-plan.md
   R100	docs/history/progress-checklist.md	docs/history/legacy-plans/progress-checklist.md
   ```

   Do not commit unrelated staged work (shared worktree); stop if any other staged change exists
   under `docs/` or any of the nine paths has an unexpected status.
2. Commit with an explicit exact-path commit including **all nine paths** (so the four old-path
   deletions enter):
   `git commit -m "docs: consolidate legacy plans (Phase 6 C1)" -- <the nine paths>`.
3. Post-commit: `git show --name-status --format= -M HEAD` has exactly the five rows above; old
   `docs/history/<f>` absent from HEAD; each new destination HEAD blob equals §2.1 `BLOB`;
   `docs/releases/phase0/` clean; unrelated staged work still uncommitted; no push/tag/release.

---

## 4. README / docs link impacts

1. **Root `README.md` (C2-owned; not edited by C1):** present, tracked, contains one external
   `https://` link and **0 relative targets** (checker skips external targets). Its L18–28
   performance claims and two backticked `phase4-results/...` paths are plain text, not checked
   Markdown links; C2 owns any edit there. C1 does not touch it.
2. **New `docs/README.md`:** adds 6 checked relative links — 4 into
   `docs/history/legacy-plans/` and 2 up to `../plans/phase-plan.md` and `../status.md`. All six
   targets exist once the moves complete (the two `../` targets exist now). The checker treats
   missing targets under `docs/history/legacy-plans/` as **WARN**, not FAIL, and `--strict`
   promotes WARN to exit 2; therefore **moves must happen before README creation** so the four
   destination links are `ok`, not warnings. The README must not link `AGENTS.md`/`GEMINI.md`.
3. **The four moved files:** no live inbound Markdown links target their old or new names, and
   they contain no outbound relative links (only 10 `](#anchor)` self-anchors in
   `memdio-complete-plan.md`, which are external/anchor-only and not resolved). Across all
   findings (OK/WARN/FAIL), the capture-time scan found **0** targets naming any of the four
   names or `docs/history` in 890 targets. `git mv` preserves content and history; moves do not
   rewrite any file contents, so no relative link inside them changes.
4. **Textual mentions of old paths remain but are not links:** `plans/phase-plan.md:27,32` and
   `status.md:137` cite the old `docs/history/...` paths as backticked prose/disambiguation.
   They are **not** checker-parsed Markdown links, so moving the files creates no broken link
   there. They become textually stale/historical; reconciling them is **not C1** (C4 owns
   `phase-plan.md`; `status.md` is append-only and must not be edited here). Other plan records
   also mention the filenames as text; mention counts drift and are not link evidence.
5. **`docs/history/legacy-plans/` warn semantics:** new links elsewhere pointing at not-yet-moved
   legacy-plans paths would produce WARN, not FAIL; do not rely on that as success. C1 acceptance
   requires the six actual targets to resolve (`ok`) and zero `warn`/`fail` under `docs/`.

---

## 5. Checker expectations and acceptance

### 5.1 Current baseline (time-scoped; refresh before execution)

Command (safe nonzero capture; never `| head`):

```bash
rc=0
python3 scripts/check_relative_links.py --root . --strict \
  --json /tmp/opencode/c1-before.json > /tmp/opencode/c1-before.out 2>&1 || rc=$?
printf 'checker exit=%s\n' "$rc"
```

| Capture | Markdown scanned | Relative targets | OK | WARN | FAIL | Exit |
|---|---:|---:|---:|---:|---:|---:|
| Original checker state 2026-12-17T09:40:57Z, HEAD `a10cb34` (`plans/work-p6-c1-current-checker-state-s24.md:14-16`) | 2192 | 890 | 531 | 0 | 359 | 2 |
| Approved verify 2026-12-17T10:20:26Z, HEAD `97c5c8c` (`plans/work-p6-c1-current-checker-state-verify-s24.md:14-15`; APPROVED review `plans/review-work-p6-c1-current-checker-state-verify-s24.md:5`) | 2331 | 890 | 531 | 0 | 359 | 2 |
| This draft 2026-12-17T10:25:53Z, HEAD `97c5c8c` (recall of a run with no retained artifact — §5.1.1) | 2344 | 890 | 531 | 0 | 359 | 2 |
| Fix re-capture 2026-12-18, HEAD `e1b9066` (retained: `/home/node/tmp/opencode/c1-fix-s27/live.{out,json}`) | 7264 | 891 | 531 | 0 | 360 | 2 |

#### 5.1.1 What the scanned-file column means (RC2 reconciliation)

`scanned_files` counts **every Markdown file the checker walks under `--root .`** — not the files that
contain relative links and not the C1 file set. The scanner increments once per file returned by
`iter_markdown(root)` (`scripts/check_relative_links.py:183-184`) and prints it as "Scanned N Markdown
files" (`:231`); the count therefore includes all of `plans/` (thousands of session artifacts) and
every `phase5-results/source-snapshot*/tree` copy. `total_targets` counts only non-external Markdown
link/image/definition findings (`:186-188`). That is why the file count drifts while the target
totals stay put.

Three distinct historical figures must not be conflated:

1. **2,331** — the approved verification report's own run
   (`plans/work-p6-c1-current-checker-state-verify-s24.md:14`: "Scanned 2331 Markdown files, 890
   relative link(s)."). Its APPROVED review records the drift as 2,192 → 2,331 with identical
   890/531/0/359 totals (`plans/review-work-p6-c1-current-checker-state-verify-s24.md:5`).
2. **2,344** — this draft's own 10:25:53Z capture. **No retained artifact carries 2,344** (the draft
   is the only record), so it is recall-only. The draft's implied "+13 between approved verify and
   this draft" is therefore **not evidence-backed** and is withdrawn. The approved review itself
   already saw the counter rise from 2,331 to **2,338** during its independent rerun minutes later
   (`:6`), and it is **7,264** at the 2026-12-18 re-capture (table above). Scanned-file growth is
   concurrent-writer drift, not a checker or plan change.
3. **337** — **not an approved-verify figure.** `plans/review-phase6-c1-execution-plan-draft-s24.md:8`
   says the approved verification report "records 337 files, not 2,331". The live text does not
   support that: the string `337` does not occur in
   `plans/work-p6-c1-current-checker-state-verify-s24.md`,
   `plans/work-p6-c1-current-checker-state-s24.md`, or
   `plans/review-work-p6-c1-current-checker-state-verify-s24.md`. The figure belongs to the
   **prep-era review run**: `plans/review-phase6-c1-prep-s23.md:9` records "`OK=132 WARN=0 FAIL=86`,
   exit 2 (337 files scanned)", mirrored into `plans/phase6-c1-execution-checklist-s24.md:109,143`.
   That is a different, much earlier run (`FAIL=86`, 218 relative links, per
   `plans/phase6-link-baseline-s23.md:12`), not the s24 approved verification. Two later documents
   corroborate the attribution: the checklist review calls 337 "the review-era run
   (`OK=132 FAIL=86`, 337 files)" (`plans/review-p6-c1-execution-checklist-s24.md:25`), and an
   independent claim check already flagged the misattribution — "RC2 says the approved verification
   report 'records 337 files, not 2,331'. It does not ... The string `337` occurs in none of the
   four related files" (`plans/work-p6-c1-exec-draft-check-h-s26.md:82-88`). The same mistaken claim
   is repeated at `plans/work-p6-readiness-s26.md:76` and is corrected here the same way. This fix
   attributes 337 to its actual source and keeps 2,331 as the approved figure; the review's
   underlying concern — row 2 has no retained artifact — is accepted and answered by the retained
   re-capture below.

#### 5.1.2 Failure decomposition at the approved-verify capture (359, RC1)

The 359 failures are **101 live + 258 snapshot**. The snapshot total is three distinct roots with
**86 FAIL records each** — not "86 per layer totalling 258" without naming them:

| Layer | Root (repo-relative; its failing files are the `plans/` children) | FAIL records |
|---|---|---:|
| live | repository outside `phase5-results/source-snapshot*/` (failing files under `plans/`) | 101 |
| snapshot A | `phase5-results/source-snapshot-s24/tree` | 86 |
| snapshot B | `phase5-results/source-snapshot-final-s24/tree` | 86 |
| snapshot C (nested) | `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree` | 86 |
| **total** | — | **359** |

The earlier wording (`…/tree/plans`, `…/tree/plans`, "nested s24-inside-final") named two layers'
failing-file directories and left the third ambiguous; the table is the unambiguous form. The
**2026-12-18 re-capture** groups as **102 + 86 + 86 + 86 = 360**: the extra live record is
`plans/work-p6-merge-map-check-j-s26.md:46`, a later analysis document that quotes the typo target
inside a Markdown link. The snapshot layers are unchanged at 86 each.

#### 5.1.3 Scope of "88 unique missing targets"

88 is the count of **unique resolved paths**, not unique raw target strings:

- the 359 findings (360 at the 2026-12-18 re-capture) carry only **22 distinct target strings**
  (21 `.cao-tasks` targets + the `phase3-wheel极matrix.md` typo);
- resolving each against its source directory (`normalize` strips `#fragment`/`?query`,
  `scripts/check_relative_links.py:103-107`; resolution is `md.parent / target`, `:167-170`) yields
  **22 targets × 4 layers = 88** unique resolved paths;
- **84** of the 88 (21 per layer root) resolve to a `.cao-tasks/20261205-phase0-resume/...`
  target under that root. `.cao-tasks/` is gitignored (`.gitignore:174`) and
  `.cao-tasks/20261205-phase0-resume/` is absent from the live tree (only `.cao-tasks/verification/`
  exists), so those targets were never tracked;
- **4** are the single typo `phase3-wheel极matrix.md` (intended `phase3-wheel-matrix.md`), whose live
  occurrence is `plans/phase3-linux-targets.md:320`; the other three are its snapshot copies.

Repeated findings across snapshot copies are expected; dedupe by resolved path and state that scope
whenever 88 is used. At the 2026-12-18 re-capture the unique-resolved count is still **88**: the extra
live record (`plans/work-p6-merge-map-check-j-s26.md:46`) reuses the typo target that already occurs
live at `plans/phase3-linux-targets.md:320`, so it adds no new target string and no new resolved
path. The figure is structural, not count-of-the-day.

JSON note: `--json` records carry only `path`, `line`, `target`, `kind`
(`scripts/check_relative_links.py:257-270`) — there is **no** `resolved` field. Any identity diff or
dedupe must resolve targets itself.

#### 5.1.4 Operational notes carried from the s24 draft

- **Refresh immediately before execution.** Every number in §5.1 is a time-bound capture of a shared,
  actively written worktree; do not treat any of them as universal. Re-run the command block above
  and re-capture before any move, and record the new totals in the execution log.
- **Path normalization.** JSON `path` values are absolute (`scripts/check_relative_links.py:265,267`
  store `f.path`, which is `str(md)`); convert to repo-relative before classifying. Exclude **all**
  `phase5-results/source-snapshot*` roots from the live delta, exactly as the §5.2 helper does.
- **What C1 may not touch.** The 258 snapshot failures and the live `.cao-tasks`/typo failures are
  pre-existing and outside C1's scope; C1 neither repairs them nor hides them with skips.
- **Current docs status (re-verified 2026-12-18 against the retained JSON).** `docs/` contributes
  **0** findings, root `README.md` contributes **0** findings, `docs/README.md` and
  `docs/history/legacy-plans/` are both absent, `docs/history/` holds exactly the four tracked leaf
  files, and `git status --porcelain -- docs/` is empty.

- **Absolute clean gate (`FAIL=0`, `WARN=0`, exit 0) is BLOCKED** by these pre-existing failures
  and is not C1's to fix. C1 must not add broad skips or claim exit 0/`missing=0`.

### 5.2 C1 expected delta (diagnostic, not sign-off)

Comparing before/after JSON findings including **status, path, line, kind, target** (paths
normalized; live vs snapshot separated):

- **New live-root findings (warn/fail), excluding all `phase5-results/source-snapshot*`:**
  expected **∅**.
- **New findings under `docs/` (any status):** expected **∅** for `warn`/`fail`; the 6 new
  `docs/README.md` links are `ok`.
- **Snapshot findings:** expected unchanged (same 258 snapshot failures).
- **Totals expectation (formula, so it survives drift):** `total_targets` = current + 6, `ok` =
  current + 6, `warn` 0, `fail` unchanged, exit 2; scanned Markdown +1 (`docs/README.md`) plus
  concurrent drift. At the s24 baseline: 890→896 / 531→537 / 359; at the 2026-12-18 re-capture:
  891→897 / 531→537 / 360.
- **All four destinations exist** and match §2.1 SHA-256/blob; the 6 README targets resolve.
- **Report** the outstanding failures — 359 (101 live + 258 snapshots) at the approved-verify
  capture, 360 (102 + 258) at the 2026-12-18 re-capture — alongside the C1 result. Any request to
  relax the strict gate is a separate governance decision.

Identity-diff helper (must run on both before/after JSON):

```python
import json, os
root = os.path.realpath('.')
def rel(p): return os.path.relpath(p, root) if os.path.isabs(p) else p
def ids(d):
    return {(s, rel(f['path']), f['line'], f['kind'], f['target'])
            for s, arr in (('fail', d['broken']), ('warn', d['warnings']))
            for f in arr}
def is_snap(r): return r.startswith('phase5-results/source-snapshot')
before = ids(json.load(open('/tmp/opencode/c1-before.json')))
after = ids(json.load(open('/tmp/opencode/c1-after.json')))
delta = after - before
live_delta = {x for x in delta if not is_snap(x[1])}
snap_delta = {x for x in delta if is_snap(x[1])}
assert live_delta == set(), live_delta
assert not any(x[1].startswith('docs/') for x in delta), delta
```

---

## 6. Rollback

Record the pre-change HEAD, `git status --porcelain`, and the four source hashes (§2.1) before
starting. Rollback must touch only C1 paths and never unrelated shared-worktree work.

### 6.1 Abort before any change

Nothing to undo; leave tree/index unchanged.

### 6.2 Rollback while uncommitted (moves and/or README present)

1. If `docs/README.md` exists and is the file created by this run (verify content/absent-before;
   never delete a pre-existing/collision README), remove it:
   - if staged, `git restore --staged --source=HEAD -- docs/README.md` first (or `git rm --cached`
     after approval), then `rm -- docs/README.md`;
   - if untracked, `rm -- docs/README.md`.
2. Reverse each move that happened: for each moved `f` where
   `docs/history/legacy-plans/$f` exists and `docs/history/$f` does not,
   `git mv -- "docs/history/legacy-plans/$f" "docs/history/$f"` (this reverses the staged
   rename/index entry too).
3. Remove the now-empty `docs/history/legacy-plans` directory with `rmdir` (fails safely if
   non-empty; do not `rm -rf`).
4. If any staged residue remains for C1 paths, restore index for the old paths only with
   `git restore --staged --source=HEAD -- docs/history` (never `git reset --hard`; never
   `git clean`).
5. Verify: all four files back at `docs/history/` with §2.1 SHA-256 and blobs; `docs/README.md`
   and `docs/history/legacy-plans/` absent; `git status --porcelain -- docs/` matches the
   pre-change record; `docs/releases/phase0/` clean/unchanged; unrelated status entries
   untouched.

### 6.3 Rollback after an authorized publication commit

- Record the exact C1 commit hash from Step 8. Roll back with a **revert commit scoped to that
  commit**, not a history rewrite:
  `git revert --no-edit <C1_COMMIT>` (or `git revert -n <C1_COMMIT>` then review and commit
  only C1 paths if the shared worktree has other staged work).
- Verify after revert: old `docs/history/<f>` exist with §2.1 hashes/blobs; new
  `docs/history/legacy-plans/` and `docs/README.md` absent; `docs/releases/phase0/` unchanged;
  no unrelated files altered. Do not force-push, reset, or tag.

### 6.4 Post-rollback check

Re-run the safe checker capture and confirm identity baseline equals the pre-change capture
(modulo concurrent writes); report rollback outcome with the same evidence discipline.

---

## 7. Approval gates / open decisions for the user

1. **Approve execution of C1** (moves + `docs/README.md` + verification) — or return changes.
   Until approved, no step in §3 runs.
2. **Separate approval for staging/commit** after execution evidence is reviewed (exact nine
   paths, no unrelated staged work committed). No push/tag/release.
3. **Strict gate disposition:** C1 can satisfy no-new-findings / no-`docs/` findings, but the
   global strict gate stays blocked at the pre-existing failures (359 = 101 live + 258 snapshots
   at the approved-verify capture; 360 = 102 + 258 at the 2026-12-18 re-capture).
   Any formal gate relaxation or `.cao-tasks` target restoration is a separate decision; C1 will
   not silently broaden scope.
4. **Documentation follow-ups (non-C1):** C4 owns `plans/phase-plan.md` / D5 reconciliation;
   `status.md` append-only old-path mentions remain historical text; the checker path-audit
   note's open O1/O2 items are documentation-only and do not authorize execution or alter this
   plan's fresh-scan requirement.

---

## 8. Files

| Path | Status |
|---|---|
| `plans/phase6-c1-execution-plan-draft-s24.md` | Predecessor draft (read only) |
| `plans/phase6-c1-execution-plan-draft-fix-s27.md` | This fix (new; only write) |
| All workflow/docs/scripts/plans/evidence files cited above | Read only |

Read-only planning draft: no file moved, created, edited/staged, committed, or pushed; no
tests/benchmarks/network. Execution awaits user approval.

---

## 9. Change log (s27 fix)

| Review item | Location in `review-phase6-c1-execution-plan-draft-s24.md` | What changed here |
|---|---|---|
| RC1 snapshot-failure accounting | `:7` | §5.1.2 names all three snapshot roots exactly (`source-snapshot-s24/tree`, `source-snapshot-final-s24/tree`, nested `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree`), 86 FAIL each, 101 live + 258 = 359; §5.1.3 defines the 88 figure as unique **resolved** paths (22 target strings × 4 layers; 84 `.cao-tasks` + the 4 copies of `phase3-wheel极matrix.md`). |
| RC2 scanned-file reconciliation | `:8` | §5.1.1 separates 2,192 (original), 2,331 (approved verify), 2,344 (draft recall only — withdrawn as "+13" evidence) and 337 (prep-era `review-phase6-c1-prep-s23.md:9`, **not** in the approved report); adds the retained 2026-12-18 re-capture (7,264 files / 891 targets / 531-0-360 / exit 2). |
| RC2 premise correction | `:8` | The review states the approved report "records 337 files, not 2,331". Live verification shows 337 is absent from the three approved-verify files and present in the prep-era review and the s24 checklist (`:109,143`); this fix keeps 2,331 as the approved figure and records the correction rather than propagating it. |
| Capture-bound numbers elsewhere | draft `:70`, `:344-346`, `:348`, `:427` | Re-anchored to "approved-verify capture vs 2026-12-18 re-capture" so no number is presented as universal. |
| Unchanged | — | Scope, pre-state table, source identity, move steps, README draft, acceptance model, rollback, approval gates and the strict-gate block are carried unchanged; the §2 table and the four hashes/blobs were re-verified live at the fix capture. |

**Fix-mode statement:** planning only; no C1 step was executed; no file moved, created outside this
report, edited, staged, committed or pushed; no build/test/benchmark. The single checker run was
read-only and wrote only under `/home/node/tmp/opencode/c1-fix-s27/`.
