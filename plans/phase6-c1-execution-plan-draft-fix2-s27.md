# Phase 6 C1 — execution plan DRAFT — FIX2 (s27, read-only, for later user approval)

**Task:** revise the read-only C1 execution plan so that it resolves the seven residual items
(R1–R7) recorded against the previous revision in `plans/phase6-c1-latest-status-fix-s27.md` §2, on
top of the two s24 review items already answered there (RC1 snapshot accounting, RC2 scanned-file
reconciliation). **Mode:** PLANNING ONLY — nothing was moved, created, staged, committed, or edited
except this file. No source, docs, workflow, evidence, Git, test, or benchmark mutation. This draft
is not an authorization to execute.

**Capture:** 2026-12-18T09:34:54–09:36Z · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (shared worktree; HEAD and Markdown counts drift) ·
Debian GNU/Linux 12, x86_64.

**Revision chain:** `plans/phase6-c1-execution-plan-draft-s24.md` (CHANGES_REQUESTED,
`plans/review-phase6-c1-execution-plan-draft-s24.md:3`) →
`plans/phase6-c1-execution-plan-draft-fix-s27.md` (570 L / 34,609 B / sha256
`1ba951a67876107b188862555ec7a52f7d342e80cea29b8228bf71f42b91640a`; **UNREVIEWED**) → **this
fix2**, which supersedes the previous revision's capture table, JSON-acceptance wording, identity
helper, scratch paths, §2 anchor and approval gates, and carries everything else forward
unchanged. §0.1 maps R1–R7; §9 is the change log. The previous revision's §5.1.1 history (2,192 /
2,331 / 2,344 / 337) and §5.1.2 snapshot-root table are carried forward unchanged and remain
correct.

**Retained checker captures (read-only, outside the repo):** `/home/node/tmp/opencode/c1-fix-s27/`
(7,264 scanned), `/home/node/tmp/opencode/c1-latest-s27/` (7,310) and
`/home/node/tmp/opencode/c1-fix2-s27/` (7,333, this revision), each `live.out` + `live.json`;
hashes in §5.1. All three carry **identical** findings (0 added, 0 removed).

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

- **Provenance of the normative procedure is NOT yet satisfied (R7):** Steps 2–5 execute
  `plans/work-phase6-c1-readme-ref-inventory-fix2-s24.md` §§4–8, and that file is **unreviewed**
  (625 L / 34,616 B; zero `plans/review-*` artifact cites it), while the only review in its chain is
  **CHANGES_REQUESTED** on the s23 predecessor
  (`plans/review-phase6-c1-readme-ref-inventory-s24.md:3`). §7 item 1 is a hard gate: approving
  this plan does not cure it unless the procedure is inlined here and approved as part of this
  plan.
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

### 0.1 Residual items from `plans/phase6-c1-latest-status-fix-s27.md` §2 → resolution map

| ID | Residual item (status note) | Resolved by | Live evidence |
|---|---|---|---|
| **R1** | baseline capture row already stale (7,264 scanned) `:54-68` | §5.1: three retained 2026-12-18 rows (7,264 / 7,310 / **7,333**) pinned by artifact hashes; §5.1.1 item 2 rewritten | finding sets identical across all three (`0 added, 0 removed`); only the Markdown walker grew (+46, +23) |
| **R2** | 890 → 891 target and 359 → 360 FAIL deltas unreconciled `:69-81` | §5.1.2 "Target-count reconciliation" table and bullets | added target = duplicate typo link `plans/work-p6-merge-map-check-j-s26.md:46`; +1 target, +1 live FAIL, `ok`/snapshot unchanged, still 22 targets / 88 resolved |
| **R3** | "all six targets `ok` in JSON" unexecutable `:82-93` | §3 Step 7 item 3 rewritten as a three-part JSON-equivalent proof | `--json` emits only aggregate `ok` plus `broken`/`warnings` (`scripts/check_relative_links.py:257-270`) |
| **R4** | identity helper tests `docs/` only inside the delta `:94-122` | §5.2 helper asserts absolutely over `after`, plus `warn == 0` and `fail` equality | `docs/` contributes 0 findings today; the assertion now also fails on a pre-existing one |
| **R5** | `/tmp/opencode` scratch paths `:123-129` | §5.1 command and §5.2 helper use `C1_SCRATCH=/home/node/tmp/opencode/c1-exec-<UTC>` | the environment's approved external temp root, matching the retained captures |
| **R6** | §2 anchored only to the 2026-12-17T10:25Z capture `:130-139` | §2 heading relabelled and a 2026-12-18T09:34Z re-verification paragraph added | every §2/§2.1 value re-checked at `e1b9066`: none changed |
| **R7** | normative preflight/README/publication source unreviewed `:140-150` | §7 item 1 provenance gate + §0 bullet; citations corrected to §6 lines 374–515, §4 lines 248–267, §8 lines 531–585 | `work-phase6-c1-readme-ref-inventory-fix2-s24.md` has no review artifact; chain verdict CHANGES_REQUESTED (`review-phase6-c1-readme-ref-inventory-s24.md:3`) |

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

## 2. Verified pre-state (verified 2026-12-17T10:25Z; re-verified 2026-12-18T09:34Z at `e1b9066`)

| Fact | Live result |
|---|---|
| Branch / HEAD | `phase5-parity` @ `97c5c8ca6181d8ee9cc3cec29737414a9c9d7f57` at the original capture; `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` at the 2026-12-18 re-verification |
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

**Re-verification (2026-12-18T09:34Z, HEAD `e1b9066`).** Every row above and every §2.1 value was
re-checked live; none changed. Measured: root `README.md` 353 L / 13,663 B / sha256
`0ecf3e357ab8c4f75a147a53e2720b2e6b48027bfbe9312fa32a444978037742` with exactly 1 link target, an
external `https://` URL, **0 relative**; `status.md` still ` M`; `plans/README.md` still absent;
`docs/README.md` and `docs/history/legacy-plans/` still absent; `git status --porcelain -- docs/`
empty; `docs/releases/phase0/` present and clean; the four §2.1 SHA-256s, blobs
(`405fb63e…`, `10028c2b…`, `a02113c6…`, `a5b792a1…`) and line counts (67/77/1162/89) identical; the
four files are exactly the tracked set under `docs/history/`; `.cao-tasks/` holds only
`verification/`.

---

## 3. Move steps (ordered; fail-closed; idempotent)

All commands are run from the repository root. **Do not execute until authorized**, and not before
the §7 item 1 provenance gate is satisfied. The normative full preflight/move procedure is
`plans/work-phase6-c1-readme-ref-inventory-fix2-s24.md` §6 (lines 374–515; the executable body is
the fence at 386–489), with the exact `docs/README.md` draft at §4 lines 248–267 and the
publication procedure at §8 lines 531–585 (staging script 541–581). That document is **unreviewed**
(§0, §7 item 1). Steps below are the execution order; where a step names a check, it must fail
closed on mismatch.

### Step 1 — Authorization and immutable capture record

1. Record the exact C1 authorization and timestamp; record `git rev-parse HEAD`, branch, and
   `git status --porcelain` (full; shared worktree includes unrelated changes).
2. Capture **pre-change checker state** before touching docs (safe nonzero capture; see §5):
   `python3 scripts/check_relative_links.py --root . --strict --json <scratch>/c1-before.json`
   with full stdout/stderr and exit code retained. Never pipe the checker to `head`; never rely
   only on `grep -c docs/history`.
3. Re-run the all-status scan for the four names and `docs/history` over every finding
   (OK/WARN/FAIL) and record the result. Capture-time result: **0 hits out of 891 targets** (890 at
   the approved-verify capture; the extra target is the duplicate typo link, §5.1.2); it is
   time-scoped and must be refreshed.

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
   The JSON report cannot prove this per target: it carries only the aggregate
   `ok`/`warn`/`fail` counters plus the `broken` and `warnings` arrays
   (`scripts/check_relative_links.py:257-270`) — there is **no** per-target `ok` list. The
   JSON-equivalent proof is therefore all three of: (a) the `[ -e ]` loop above exits 0; (b)
   post-change `ok` = pre-change `ok` + 6 with `warn` = 0 and `fail` unchanged; (c) **no** record in
   `broken` or `warnings` names `docs/README.md` or any of the six target lines. Absence from both
   arrays plus the +6 `ok` delta is the acceptance test.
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
   names or `docs/history` — 0 hits in 891 current targets (890 at the approved-verify capture).
   `git mv` preserves content and history; moves do not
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
C1_SCRATCH=/home/node/tmp/opencode/c1-exec-$(date -u +%Y%m%dT%H%M%SZ); mkdir -p -- "$C1_SCRATCH"
rc=0
python3 scripts/check_relative_links.py --root . --strict --json "$C1_SCRATCH/c1-before.json" > "$C1_SCRATCH/c1-before.out" 2>&1 || rc=$?
printf 'checker exit=%s scratch=%s\n' "$rc" "$C1_SCRATCH"
```

Scratch root is the environment's approved external temp directory
(`/home/node/tmp/opencode`), **not** `/tmp/opencode`; reuse the same `C1_SCRATCH` for
`c1-after.json`, and record both files' `sha256sum` in the execution log.

| Capture | Markdown scanned | Relative targets | OK | WARN | FAIL | Exit |
|---|---:|---:|---:|---:|---:|---:|
| Original checker state 2026-12-17T09:40:57Z, HEAD `a10cb34` (`plans/work-p6-c1-current-checker-state-s24.md:14-16`) | 2192 | 890 | 531 | 0 | 359 | 2 |
| Approved verify 2026-12-17T10:20:26Z, HEAD `97c5c8c` (`plans/work-p6-c1-current-checker-state-verify-s24.md:14-15`; APPROVED review `plans/review-work-p6-c1-current-checker-state-verify-s24.md:5`) | 2331 | 890 | 531 | 0 | 359 | 2 |
| This draft 2026-12-17T10:25:53Z, HEAD `97c5c8c` (recall of a run with no retained artifact — §5.1.1) | 2344 | 890 | 531 | 0 | 359 | 2 |
| Fix re-capture 2026-12-18, HEAD `e1b9066` (retained: `/home/node/tmp/opencode/c1-fix-s27/live.{out,json}`) | 7264 | 891 | 531 | 0 | 360 | 2 |
| Status-fix re-capture 2026-12-18T09:17Z, HEAD `e1b9066` (retained: `/home/node/tmp/opencode/c1-latest-s27/live.{out,json}`) | 7310 | 891 | 531 | 0 | 360 | 2 |
| **Fix2 re-capture 2026-12-18T09:34:54Z, HEAD `e1b9066`** (retained: `/home/node/tmp/opencode/c1-fix2-s27/live.{out,json}`) | **7333** | **891** | **531** | **0** | **360** | **2** |

Retained artifact identity (`sha256sum`; the JSON is the diff input):

| Capture | `live.json` | `live.out` | Findings vs previous capture |
|---|---|---|---|
| `/home/node/tmp/opencode/c1-fix-s27/` (7,264) | `9478f6e0b53595df4e724b393ee86e05fc42a1477d7ec35d8e8820206f96eeaf` | `46c1e3021b103c8e4d9c3884a10101e7a5aa52c61df83c305479639f968b4b17` | baseline of the 2026-12-18 series |
| `/home/node/tmp/opencode/c1-latest-s27/` (7,310) | `674b009cfaa6ee4d18b8c09564bcf725c08692f9b67dd462bee0ebcf84146c77` | `5eef0096c31e264bc61cf45785a818bbcdddf725a1c8fbea97b9389692a4d971` | 0 added, 0 removed |
| `/home/node/tmp/opencode/c1-fix2-s27/` (7,333) | `f2a8a4bad80d2608cbe247b911040918062bf49e41a2ef9ebb6f85511d4e89d8` | `6d539786effce15f9fe3d0313f0a3e05b95d01564c780f55e2768baa6644cffc` | 0 added, 0 removed |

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
2. **2,344** — the s24 draft's own 10:25:53Z capture. **No retained artifact carries 2,344** (the draft
   is the only record), so it is recall-only. That draft's implied "+13 between approved verify and
   the s24 draft" is therefore **not evidence-backed** and is withdrawn. The approved review itself
   already saw the counter rise from 2,331 to **2,338** during its independent rerun minutes later
   (`:6`). The three retained 2026-12-18 captures read **7,264 / 7,310 / 7,333** scanned Markdown
   files (table above) with **identical** findings — 0 added, 0 removed. The +46 and +23 steps are
   concurrent writers creating plan files in the shared worktree, not a checker or plan change.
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
   is repeated at `plans/work-p6-readiness-s26.md:76` and is corrected here the same way. This fix2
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

**Target-count reconciliation — 890 → 891 targets and 359 → 360 FAIL (R2).** Both counters rose
together, by exactly one, and the added record is identified:

| Capture | Relative targets | OK | WARN | FAIL | Live FAIL | Snapshot FAIL |
|---|---:|---:|---:|---:|---:|---:|
| Approved verify 2026-12-17T10:20:26Z, HEAD `97c5c8c` | 890 | 531 | 0 | 359 | 101 | 258 |
| 2026-12-18 captures (7,264 / 7,310 / 7,333 scanned), HEAD `e1b9066` | **891** | 531 | 0 | **360** | **102** | 258 |

- The extra target is `[phase3-wheel-matrix.md#L17-L21](phase3-wheel极matrix.md#L17)` at
  `plans/work-p6-merge-map-check-j-s26.md:46` — a **second live occurrence** of the typo target
  already live at `plans/phase3-linux-targets.md:320`. One new failing finding ⇒ **+1 target and
  +1 FAIL**; those two records are 2 of the 102 live failures.
- `ok` stays 531 because the new link fails; `warn` stays 0 because the target is not under
  `docs/history/legacy-plans` (`scripts/check_relative_links.py:173-178`).
- Distinct target strings stay **22** (21 `.cao-tasks` + the typo) and unique resolved paths stay
  **88**, because two live findings share one target string (§5.1.3).
- Snapshot layers stay 86 + 86 + 86 = 258; the +1 is live-only, so RC1's snapshot accounting is
  untouched.
- C1's acceptance formula is unaffected: §5.2 is expressed as current + 6, never as the absolute
  890/359.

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
  `docs/README.md` links are `ok`. Because `--json` has no per-target `ok` list, this is proved by
  absence from `broken`/`warnings` plus the +6 `ok` delta (Step 7 item 3).
- **Snapshot findings:** expected unchanged (same 258 snapshot failures).
- **Totals expectation (formula, so it survives drift):** `total_targets` = current + 6, `ok` =
  current + 6, `warn` 0, `fail` unchanged, exit 2; scanned Markdown +1 (`docs/README.md`) plus
  concurrent drift. At the s24 baseline: 890→896 / 531→537 / 359; at the 2026-12-18 re-capture:
  891→897 / 531→537 / 360 (the duplicate live typo record of §5.1.2 stays failing and is not C1's
  to repair).
- **All four destinations exist** and match §2.1 SHA-256/blob; the 6 README targets resolve.
- **Report** the outstanding failures — 359 (101 live + 258 snapshots) at the approved-verify
  capture, 360 (102 + 258) at the 2026-12-18 re-capture — alongside the C1 result. Any request to
  relax the strict gate is a separate governance decision.

Identity-diff helper (must run on both before/after JSON):

```python
import json, os
root = os.path.realpath('.')
scratch = os.environ['C1_SCRATCH']        # /home/node/tmp/opencode/c1-exec-<UTC>
def rel(p): return os.path.relpath(p, root) if os.path.isabs(p) else p
def recs(d):
    return {(s, rel(f['path']), f['line'], f['kind'], f['target'])
            for s, arr in (('fail', d['broken']), ('warn', d['warnings']))
            for f in arr}
def is_snap(r): return r.startswith('phase5-results/source-snapshot')
before_raw = json.load(open(f'{scratch}/c1-before.json'))
after_raw = json.load(open(f'{scratch}/c1-after.json'))
before, after = recs(before_raw), recs(after_raw)
added, removed = after - before, before - after
assert {x for x in added if not is_snap(x[1])} == set(), sorted(added)
assert {x for x in after if x[1].startswith('docs/')} == set(), sorted(after)   # absolute
assert after_raw['warn'] == 0, after_raw['warn']
assert after_raw['fail'] == before_raw['fail'], (before_raw['fail'], after_raw['fail'])
print('added live', len([x for x in added if not is_snap(x[1])]),
      'added snapshot', len([x for x in added if is_snap(x[1])]))
print('repaired (before only; log only, not an acceptance rule)', sorted(removed)[:20])
```
`after - before` cannot show repairs (a repaired record simply disappears from the JSON), so
`before - after` is printed for the execution log; only additions, the absolute `docs/` test and
the `warn`/`fail` constraints govern acceptance. `C1_SCRATCH` must be the same directory used for
both captures (§5.1).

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

1. **Provenance gate for the normative procedure (R7, hard gate).** Steps 2–5 execute the
   fail-closed preflight/move procedure of
   `plans/work-phase6-c1-readme-ref-inventory-fix2-s24.md` §6 (lines 374–515; the `docs/README.md`
   draft is §4 lines 248–267; publication isolation is §8 lines 531–585). That file is
   **UNREVIEWED**: 625 L / 34,616 B, no `plans/review-*` artifact cites it, and the only verdict in
   its chain is **CHANGES_REQUESTED** on the s23 predecessor
   (`plans/review-phase6-c1-readme-ref-inventory-s24.md:3`). Before Step 2, one of: (a) obtain an
   **APPROVED** review of that file's §§4–8 naming the exact revision/hash; or (b) inline the full
   procedure into this plan so that this plan's approval covers it. This gate is independent of the
   user's authorization of the moves, and no execution may start while it is open.
2. **Approve execution of C1** (moves + `docs/README.md` + verification) — or return changes.
   Until approved, no step in §3 runs.
3. **Separate approval for staging/commit** after execution evidence is reviewed (exact nine
   paths, no unrelated staged work committed). No push/tag/release.
4. **Strict gate disposition:** C1 can satisfy no-new-findings / no-`docs/` findings, but the
   global strict gate stays blocked at the pre-existing failures (359 = 101 live + 258 snapshots
   at the approved-verify capture; 360 = 102 + 258 at the 2026-12-18 captures — the +1 is the
   duplicate typo record of §5.1.2). Any formal gate relaxation or `.cao-tasks` target restoration
   is a separate decision; C1 will not silently broaden scope.
5. **Documentation follow-ups (non-C1):** C4 owns `plans/phase-plan.md` / D5 reconciliation;
   `status.md` append-only old-path mentions remain historical text; the checker path-audit
   note's open O1/O2 items are documentation-only and do not authorize execution or alter this
   plan's fresh-scan requirement.

---

## 8. Files

| Path | Status |
|---|---|
| `plans/phase6-c1-execution-plan-draft-s24.md` | Predecessor draft, CHANGES_REQUESTED (read only) |
| `plans/phase6-c1-execution-plan-draft-fix-s27.md` | Fix1 (RC1/RC2 closure), superseded here (read only) |
| `plans/phase6-c1-latest-status-fix-s27.md` | Residual-item source R1–R7 (read only) |
| `plans/phase6-c1-execution-plan-draft-fix2-s27.md` | This fix2 (new; only write) |
| All workflow/docs/scripts/plans/evidence files cited above | Read only |

Read-only planning draft: no file moved, created, edited/staged, committed, or pushed; no
tests/benchmarks/network. Execution awaits user approval.

---

## 9. Change log (fix2, s27)

| Item | Source (location in `phase6-c1-latest-status-fix-s27.md`) | What changed here |
|---|---|---|
| R1 stale capture row | `:54-68` (R1) | §5.1 keeps 7,264 as an intermediate row, adds the 7,310 and **7,333** rows, pins all three to artifact `sha256` values, and §5.1.1 item 2 now states the three counts and the identical finding sets instead of a single 7,264. |
| R2 target/FAIL reconciliation | `:69-81` (R2) | §5.1.2 gains the "Target-count reconciliation" table and five bullets: 890→891 targets, 359→360 FAIL = +1 target and +1 **live** FAIL from `plans/work-p6-merge-map-check-j-s26.md:46`, `ok`/`warn`/snapshot unchanged, 22 targets / 88 resolved unchanged. |
| R3 JSON acceptance wording | `:82-93` (R3) | Step 7 item 3 no longer demands per-target `ok` rows; it states the three-part proof (loop exit 0, `ok` +6 with `warn` 0 / `fail` unchanged, absence from `broken`/`warnings`). |
| R4 delta-only `docs/` assertion | `:94-122` (R4) | §5.2 helper asserts absolutely over `after`, adds `warn == 0` and `fail` equality, reads captures through `C1_SCRATCH`, and prints repairs separately with an explicit "not an acceptance rule" note. |
| R5 scratch paths | `:123-129` (R5) | §5.1 command block creates and uses `/home/node/tmp/opencode/c1-exec-<UTC>`; §5.2 helper uses the same `C1_SCRATCH`; no `/tmp/opencode` path remains in an executable step. |
| R6 §2 anchor | `:130-139` (R6) | §2 heading now reads "verified 2026-12-17T10:25Z; re-verified 2026-12-18T09:34Z at `e1b9066`", the Branch/HEAD row carries both commits, and a re-verification paragraph records every re-measured value (none changed). |
| R7 unreviewed normative source | `:140-150` (R7) | New §0 provenance bullet and §7 item 1: a hard provenance gate (APPROVED review of inventory fix2 §§4–8, or inline the procedure) that blocks Step 2 regardless of move authorization; the §3 preamble now cites §6 lines 374–515, §4 lines 248–267 and §8 lines 531–585 (corrected ranges). |
| RC1 snapshot accounting (carried) | `review-phase6-c1-execution-plan-draft-s24.md:7` | Unchanged: §5.1.2 names the three snapshot roots (`source-snapshot-s24/tree`, `source-snapshot-final-s24/tree`, nested `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree`), 86 FAIL each. |
| RC2 scanned-file reconciliation (carried) | `review-phase6-c1-execution-plan-draft-s24.md:8` | Unchanged: §5.1.1 keeps 2,192 (original) / 2,331 (approved verify) / 2,344 (withdrawn recall) / 337 (prep-era) separation; only the trailing re-capture sentence was refreshed. |
| Unchanged | — | Scope, source identity, move steps, README draft, snapshot table, 88/22 scope, rollback, and the strict-gate block are carried verbatim; no number in them was re-stated as universal. |

**Fix-mode statement:** planning only; no C1 step was executed; no file moved, created outside this
report, edited, staged, committed or pushed; no build/test/benchmark. The single checker run was
read-only and wrote only under `/home/node/tmp/opencode/c1-fix2-s27/`.
