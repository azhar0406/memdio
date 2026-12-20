# P6-C2-Q2-EXECUTION-PLAN-DRAFT — FIX (s24)

**Task:** address the four `CHANGES_REQUESTED` items of `plans/review-phase6-c2-q2-execution-plan-draft-s24.md` against `plans/phase6-c2-q2-execution-plan-draft-s24.md`.
**Mode:** READ-ONLY plan. Only this file was written. No source, plan, evidence, review or tracker file was edited; no Git mutation, no network or credential access, no benchmarks. **Nothing is executed.**
**Capture:** 2026-12-17T11:47Z–11:48Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (branch `phase5-parity`). All live measurements are capture-time and the shared worktree is drifting under concurrent writers.

**Disposition:** corrected Option A execution-plan draft. Q2 remains an **open user decision**; Q1 and Q5 are also unresolved and gate the full C2 chunk. The global link gate is **red/blocked**, not a success. The governance conflict around ruling/owner/supersession is unresolved and must be resolved by a named authorized owner before execution.

## 0. Summary of review corrections

| Review item | Correction in this draft |
|---|---|
| 1 — active-instruction / ownership gap | §1: treat the keep-or-move operative instructions and missing owner assignment as an **unresolved governance conflict**, not as authorization; require a named authorized owner, a reviewed ruling record and **required** reviewed supersession of active instructions (not "optional"); distinguish active from historical records; state the whole C2 chunk also awaits Q1 and Q5. |
| 2 — link verification gate | §2: replace `missing=0` assumption with the live checker's actual `OK/WARN/FAIL` output, saved command/root/UTC/complete output/exit; record the global gate as **blocked** (currently `OK=531 WARN=0 FAIL=359`, exit 2); require the governing acceptance condition or an authorized change; verify Q2-specific impact separately. |
| 3 — baseline and inbound claims | §3: label 38 lines/15 files and 20 lines/5 files as **historical 08:20–08:22Z captures from the options note**, not live 10:3xZ values; give fresh scoped `git grep` counts with time/HEAD; replace the single-spelling "0 inbound links" claim with a qualified, edge-tested audit and its explicit scope limits. |
| 4 — status write and verification | §4: remove `status.md` from C2's actions and assign any status append only to its separately authorized owner; correct "existing 5 lines" to five historical matching log lines (file is 1,301 lines at capture); require saving the complete pre-append content and a shared-worktree baseline, and comparing only the authorized append. |

---

## 1. RC1 — unresolved governance/ownership conflict and full-C2 gate

### 1.1 The gap is unresolved governance, not a preserved-path success

- Keeping `memdio-issues.md` at root preserves its path, so C2 makes **no byte edit** to the tracker itself. It does **not** resolve active operative instructions that still present Q2 as open: `plans/phase6-execution-plan.md:51,86` (and its C2 row/`§5` item 2 at `:157,198`) still say keep-at-root **or** move to `docs/history/`, and other active planning documents do the same.
- The separate disposition analysis itself identifies the I/O gap as blocking even under Option A: `plans/phase6-c2-disposition-analysis-fix3-s24.md:275` (decision record + active-text supersession are outside C2) and `:492–498` (B2/B3 supersession of operative Q1/Q2 text is **blocking pending assignment**). It does **not** treat these as optional follow-ups.
- **Unresolved governance conflict:** that disposition analysis is itself **CHANGES_REQUESTED** (`plans/review-phase6-c2-disposition-analysis-fix3-s24.md:3`; required changes at `:7–8`). Therefore **neither** the plans/disposition analysis nor a supervisor acceptance of them is authorization. The conflict between the unapproved disposition analysis and the still-operative keep-or-move text is unresolved until a named authorized owner records a reviewed decision and supersedes the operative instructions.

### 1.2 Required ownership and reviewed disposition/supersession (blocking)

Before any Q2 execution, all of the following must exist and be reviewed:

1. **A named authorized owner** for the ruling record and for each outside-C2 action. No owner name is currently assigned in the governing documents; this draft does not invent one. The assignment must be explicit in the ruling/authorization (`phase6-c2-disposition-analysis-fix3-s24.md:498,504–505` confirms owners are currently unassigned/blocked).
2. **A reviewed ruling/disposition record outside C2**, naming Q2 = Option A (keep at root) or whichever option the user rules, dated and signed by the authorized owner.
3. **Reviewed supersession/amendment of active operative instructions**, by a named governing-plan owner (and merge-map/precheck owners where those files are theirs), **outside C2's edit set**. This is a **required, blocking** action, **not optional**: the governing-plan update must remove/qualify the "keep at root **or** move to `docs/history/`" instruction and its stale "8 refs"/"update refs" budget in `plans/phase6-execution-plan.md` (`:51,86,157,198`), `plans/phase6-docs-consolidation-plan.md`, `plans/phase6-consolidation-dryrun.md`, `plans/phase6-chunk-precheck.md`, `plans/phase6-docs-merge-map.md` and any other active instruction lines a fresh scan finds. It must cite the ruling record and be reviewed before C2 can be called complete/consistent.
4. **Historical records are distinguished and preserved byte-exact.** At the options note's 08:21Z historical capture, 13 of the 38 matching lines were in historical/review records (9 files listed in `plans/phase6-c2-q2-memdio-issues-options-fix3-s24.md:80`), which are never rewritten (`phase6-ops-docs.md:101`). Only **active operative instruction text** needs supersession; historical records remain as records of what was true when written.

### 1.3 Full C2 chunk also awaits Q1 and Q5

`plans/phase6-chunk-precheck.md:30,43` states C2 is gated behind **three user rulings** — Q1 (`GEMINI.md`), Q2 (`memdio-issues.md`) and Q5 (`README.md` perf table, `plans/phase6-execution-plan.md:201`). `phase6-execution-plan.md:195–203` lists all three as blocked on user decisions. At capture, `decisions.md` contained no Q1/Q2/Q5 ruling entries (`grep -c -E 'Q1|Q2|Q5' decisions.md` = 0). Therefore:

- **Q2 alone does not unblock C2**: the full C2 chunk also awaits Q1 and Q5 rulings.
- This draft covers only the Q2 Option A planning branch; Q1 and Q5 dispositions/owners remain separate prerequisites (`phase6-chunk-precheck.md:43`).

---

## 2. RC2 — corrected global link verification gate

### 2.1 Live checker output and capture (current baseline)

The live checker does **not** print `missing=0`; it prints a `Scanned …` line and `OK=… WARN=… FAIL=…`, followed by `BROKEN:` rows, and exits non-zero on failures. Captured at root `/home/node/work/memdio` on 2026-12-17T11:47:33Z (HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`):

```bash
cd /home/node/work/memdio
python3 scripts/check_relative_links.py
```

- First lines: `Scanned 2451 Markdown files, 890 relative link(s).` / `OK=531  WARN=0  FAIL=359` / `BROKEN:` …
- Complete output: 362 lines, saved outside the repo at `/tmp/opencode/c2q2_linkcheck.out` (106,238 bytes); **actual exit = 2** (re-run confirmed exit 2). This matches the review's live observation (`OK=531 WARN=0 FAIL=359`, exit 2).

### 2.2 Global gate status: BLOCKED

- The governing plan's acceptance condition is in `plans/phase6-execution-plan.md:269–276` (and `:136`): exit 0 with `FAIL=0 WARN=0` under `.venv/bin/python scripts/check_relative_links.py --root . --strict` (the older `missing=0` text at `:128,132,136` does not match the current script output). The current run is **FAIL=359 / exit 2**.
- **Report the existing global gate as BLOCKED.** Do not present this red global check as a success, and do not assume no other link can break. The failure set is repository-wide and pre-existing (includes live plan links and copied snapshot/archive trees); Q2 does not make it pass.
- The global gate can be reported satisfied only if the governing acceptance condition is met (strict run exit 0, `FAIL=0 WARN=0`) **or** a reviewed authorized change to that condition is recorded. A unilateral downgrade/re-scope is not allowed: the review of the disposition analysis (`plans/review-phase6-c2-disposition-analysis-fix3-s24.md:8`) requires any re-scope to be an authorized reviewed change with an independent omitted-finding inventory; keep the current absolute gate **blocked** until then. This resolution belongs to the named owner outside C2 (B5 candidates: plans librarian / merge-map owner / supervisor for gate definition), not C2.

### 2.3 Required gate capture procedure at execution

Every verification report must record all of:

```bash
cd /home/node/work/memdio
TS=$(date -u +%Y%m%dT%H%M%SZ)
mkdir -p "/tmp/opencode/p6-c2-q2-gate-$TS"
{
  echo "utc=$TS"; echo "root=$PWD"; echo "head=$(git rev-parse HEAD)"
  python3 scripts/check_relative_links.py
  echo "checker_exit=$?"
  .venv/bin/python scripts/check_relative_links.py --root . --strict
  echo "strict_exit=$?"
} > "/tmp/opencode/p6-c2-q2-gate-$TS/full.log" 2>&1
```

- Save the **complete stdout+stderr** and **actual exit code** for both the default and `--strict` invocations; quote the command, root, UTC and HEAD.
- Report the global gate status as blocked/passed only against the governing condition above; if still `FAIL>0`, state **BLOCKED** and list the counts/exit.

### 2.4 Q2-specific impact verification (separate from the global gate)

- Option A makes no byte edit/move in `memdio-issues.md` and C2 makes no link/prose edit for Q2 (§5). Therefore Q2 alone cannot change the global checker result; verify separately:
  - `sha256sum memdio-issues.md` remains `dacc93c80d54e85ad667a11f4ffb3b4f727799974f94c025cb21f37b474e6b0f` (376 B), `git status --porcelain -- memdio-issues.md` empty, and `docs/history/memdio-issues.md` absent.
  - Compare the pre- and post-execution global link-check outputs (same command/root) and record the delta. Since no C2 bytes change, any delta must be attributed to separately authorized owners' edits (ruling record / status append / supersession docs), not to Q2.
  - Run the qualified inbox-target audit (§3.3) before and after, plus check links in the files the authorized owners actually edit. Do not conclude "no other link can break": any still-broken global link is reported as BLOCKED, and any new failure introduced by authorized edits must be fixed by its owner.

---

## 3. RC3 — corrected baseline and inbound claims

### 3.1 Correctly labelled historical measurements (not live)

The prior draft's `38 working-tree lines / 15 files` and `20 active instruction lines / 5 planning files` are **historical captures from the options note**, not a live 10:3xZ census:

| Historical fact (label as historical) | Value | Source and capture |
|---|---|---|
| Tracked-path working-tree matches for `memdio-issues` | 38 lines / 15 files (markdown only 38; non-Markdown 0; self 0) | `plans/phase6-c2-q2-memdio-issues-options-fix3-s24.md:36–40`, captured 2026-12-17T08:20:43Z (re-checked 08:22:02Z: 38) |
| Historical index / HEAD tree | 33 lines / 14 files | same note `:41–42`, 08:22:02Z |
| Whole working tree (all files excluding `.git`) | 866 lines / 213 files | same note `:43`, 08:20:43Z |
| "Active operative instruction" class | 20 lines across 5 planning files (`phase6-execution-plan.md` 7, `phase6-docs-consolidation-plan.md` 5, `phase6-consolidation-dryrun.md` 3, `phase6-chunk-precheck.md` 3, `phase6-docs-merge-map.md` 2) | same note `:78`, 08:21Z breakdown |
| Append-only status log class | 5 historical matching lines in `status.md` (not the whole file) | same note `:79` |
| Historical/review records class | 13 lines / 9 files, preserved byte-exact | same note `:80` |

Those numbers remain valid only as **historical captures with their original commands/time/scope**. Do not present them as a live baseline.

### 3.2 Fresh scoped captures (time- and scope-labelled)

At **2026-12-17T11:47:36Z**, root `/home/node/work/memdio`, HEAD `e1b9066…`:

```bash
git grep -n memdio-issues | wc -l        # 1134
git grep -l memdio-issues | wc -l        # 249
git grep -n memdio-issues HEAD | wc -l   # 1134
git grep -l memdio-issues HEAD | wc -l   # 249
git grep --cached -n memdio-issues | wc -l  # 1134
```

- **Scope:** `git grep` searches **tracked paths in the working tree** (not all working-tree files; untracked/ignored files omitted; non-Markdown tracked paths included: 11 lines in 4 non-Markdown files at this capture). HEAD/index counts were equal at this capture, but must be reported separately and are not assumed identical at other times.
- Fresh per-file token counts (same capture) for the five planning files: `phase6-execution-plan.md` 7, `phase6-docs-consolidation-plan.md` 5, `phase6-consolidation-dryrun.md` 3, `phase6-chunk-precheck.md` 3, `phase6-docs-merge-map.md` 2 = **20 lines / 5 files** (still subject to active-vs-historical classification and drift; the historical 08:21Z 20/5 breakdown is not retroactively validated by this).
- Counts drifted from 1,134/249 at review to 1,134/249 here, and are time-scoped; concurrent writers continue appending to `status.md` etc. Any execution plan must re-capture with exact command, scope, root, UTC and HEAD instead of quoting a standing number.

### 3.3 Qualified inbound-link finding (no universal "0 inbound links" claim)

- The prior claim "Inbound Markdown links to it: **0** (grep for `](memdio-issues.md)` finds only quoted grep examples)" is withdrawn as stated. A grep for the single literal spelling `](memdio-issues.md)` only examines that syntax in the files it reads; it **cannot establish zero inbound Markdown links**. The prior prep review and correction explicitly list false negatives: query strings (`?…`), URL-encoded names (`%2D…`), repository-root-relative targets (`/memdio-issues.md`), Markdown images (`![alt](…)`), and wiki path/alias forms — plus reference definitions, angle-bracket destinations, HTML `href`/`src`, escapes/titles and renderer-specific syntax (`plans/review-work-p6-c2-q2-fix3-prep-s24.md:7`; `plans/work-p6-c2-q2-fix3-prep-fix-s24.md:31–50`).
- **Fresh qualified audit performed read-only** at **2026-12-17T11:48:29Z**, scope: **2,387 tracked Markdown files** (`git ls-files '*.md'`, working-tree contents; excludes untracked files, `.git`, non-Markdown files and other renderers), with fenced code blocks and inline code spans stripped before matching, and positive controls on a synthetic sample (7/7 patterns matched):

| Form tested | Pattern examples covered | Active destination matches in scope |
|---|---|---:|
| Inline relative link (incl. `./`, fragments, queries, optional title) | `[x](memdio-issues.md)`, `[x](./memdio-issues.md#sec)` | 0 |
| Markdown image | `![x](memdio-issues.md)` | 0 |
| URL-encoded target | `[x](memdio%2Dissues.md)` | 0 |
| Root-relative target | `[x](/memdio-issues.md)` | 0 |
| Reference definition | `[ref]: memdio-issues.md` | 0 |
| Wiki path/alias target | `[[memdio-issues.md\|label]]` | 0 |
| HTML `href`/`src` | `<a href="memdio-issues.md">` | 0 |

- **Qualified conclusion:** within the declared scope and tested grammar at that capture, no active inbound link destination to root `memdio-issues.md` was identified. Raw previously counted `](memdio-issues.md)` matches (8 at capture) were in quoted/backticked examples in plan documents, not active links. This is **not** a proof of zero inbound links across untracked files, other syntax/renderers, or files changed after capture; if a broader claim is needed, repeat with an extended parser/resolver and positive/negative edge controls per `plans/work-p6-c2-q2-fix3-prep-fix-s24.md:52–72`.

---

## 4. RC4 — status write and verification corrected

### 4.1 Ownership and file-size correction

- `plans/phase6-execution-plan.md:155–158` defines C2's permitted edit set as `GEMINI.md` (edit/delete/banner), `memdio-issues.md` (edit/move), and `README.md` **L18–26 only**. **`status.md` is excluded.** `plans/phase6-execution-plan.md:40` identifies `status.md` as the supervisor session-state ledger; any status append is **outside C2** and may be made only by its **separately authorized owner** (explicitly assigned in the ruling/authorization; **not "C2 / supervisor" jointly and never by C2**).
- "Existing 5 lines" in the prior draft meant five **historical matching log lines** in `status.md` at the options note's 08:21Z capture (`plans/phase6-c2-q2-memdio-issues-options-fix3-s24.md:79`), not the entire file. At capture:
  - 2026-12-17T11:47:36Z: `status.md` = **1,301 lines**; shared-worktree `git diff --numstat -- status.md` = **52 added, 0 deleted** (pre-existing concurrent edits).
  - 2026-12-17T11:48:45Z: 53 added, 0 deleted — it is drifting by the minute.
  - Therefore `git diff -- status.md` at execution includes pre-existing/concurrent changes and must **not** be assumed to contain only one added line.

### 4.2 Required append verification procedure

1. **Before append:** record UTC/root/HEAD; save the complete pre-append content outside the repo (e.g. `/tmp/opencode/p6-c2-q2-status-<UTC>/status.before.md`), with `sha256sum status.md`, `wc -l status.md`, `git status --porcelain`, and the full shared baseline `git diff -- status.md`. This baseline is required; nothing may assume the pre-existing diff is empty or one line.
2. **Only the separately authorized `status.md` owner** appends the authorized line(s) to the **end** of the file; append-only, no rewrite/reformat/delete of existing bytes. If concurrent writers modify `status.md` between baseline and append, re-capture the baseline and attribute deltas; do not overwrite or revert their lines.
3. **After append:** run `diff -u /tmp/opencode/p6-c2-q2-status-<UTC>/status.before.md status.md`. It must show **only** the authorized appended line(s) (one contiguous addition at the end, zero deletions, no edits to prior lines). Verify line count grew by exactly the number of appended lines and the pre-append prefix is byte-identical. Do not rely on `git diff -- status.md` alone because it includes pre-existing/concurrent worktree changes.

---

## 5. Corrected Option A execution plan (read-only draft, not executed)

### 5.1 What Option A does and does not change

- **No byte edit to `memdio-issues.md`** by anyone under this plan; the open 2026-12-11 CRC mismatch/CRC follow-up stays as written and is not closed. (File at capture: 376 B, tracked, clean, SHA-256 `dacc93c80d54e85ad667a11f4ffb3b4f727799974f94c025cb21f37b474e6b0f`; 4 lines, one dated entry.)
- Keeping the path keeps existing prose references to the root path accurate, and means **no link updates are required for path preservation**; it does **not** fix the still-active keep-or-move instruction text — that requires outside-C2 reviewed supersession (§1.2).
- **No move**: `docs/history/memdio-issues.md` must remain absent (verified absent at capture).
- **CRC follow-up remains open**; closing it would be a separate explicitly ruled task, not part of Option A.

### 5.2 Required actions / ownership table

| # | File / action | Edit | Owner | Status / requirement |
|---|---|---|---|---|
| 1 | Ruling/disposition record **outside C2** (e.g. a reviewed decision record or `decisions.md` if the authorized owner chooses) | Dated, reviewed record naming Q2, the chosen option (Option A recommended only), and the named authorized owners. Exact text is the owner's; this draft proposes none as final. | User decision + **named authorized owner** of the record (outside C2) | **BLOCKED — required before execution.** No owner currently assigned. |
| 2 | Active operative instruction supersession: `plans/phase6-execution-plan.md` (`:51,86,157,198` etc.) and other active planning docs (`plans/phase6-docs-consolidation-plan.md`, `plans/phase6-consolidation-dryrun.md`, `plans/phase6-chunk-precheck.md`, `plans/phase6-docs-merge-map.md`, plus any fresh scan finds) | Reviewed amendment/supersession removing or resolving the open "keep-root **or** move to `docs/history/`" instruction and stale "8 refs" budget, citing the ruling record. **Not optional.** | **Named governing-plan owner** (plus merge-map/precheck owners for their files), **outside C2** | **BLOCKED pending assignment — required and blocking even under Option A** (`phase6-c2-disposition-analysis-fix3-s24.md:275,492–498`). Historical/review records are **not** edited. |
| 3 | `status.md` | Append-only note after the ruling, e.g. one line recording Q2 ruling and that no C2 edit/move was made to `memdio-issues.md`. | **Separately authorized `status.md` owner only** (not C2; explicit assignment required) | **Outside C2; blocked pending authorization.** Use the complete-baseline procedure in §4.2. |
| 4 | `memdio-issues.md` | **None** — no byte edit, move or deletion. | — | **None authorized** to C2; CRC item stays open. |
| 5 | Verification (read-only checks §6) | No source bytes edited; capture logs outside repo. | Verification owner (C6 or designated verifier) | Global gate remains **BLOCKED** until §2.2 condition is met; report Q2-specific delta separately. |

The governing-plan update is **not** optional. "No C2 byte edit" does not mean "no governance action needed".

### 5.3 Corrected verification steps (read-only; after authorized actions exist)

1. **Tracker unchanged:** `stat -c '%s' memdio-issues.md` → 376; `sha256sum memdio-issues.md` → `dacc93c80d54e85ad667a11f4ffb3b4f727799974f94c025cb21f37b474e6b0f`; `git status --porcelain -- memdio-issues.md` empty; `test ! -e docs/history/memdio-issues.md`.
2. **Governance record and supersession:** confirm the reviewed ruling record exists, is dated, names Q2 + the chosen option and the authorized owners; confirm the reviewed governing-plan/other-active-doc supersession exists and no active operative instruction still presents Q2 as undecided; confirm historical records are byte-unchanged (hash/diff against baseline; do not rewrite historical docs).
3. **Status append:** per §4.2, compare saved pre-append copy with post-append file; only the authorized appended line(s) at the end; report shared-worktree baseline and any concurrent changes.
4. **Global link gate:** run the capture procedure in §2.3; record command, root, UTC, HEAD, complete output and actual exit. If `FAIL>0`/non-zero, report the **global gate as BLOCKED** (current baseline `OK=531 WARN=0 FAIL=359`, exit 2) unless/until the governing acceptance condition or an authorized reviewed change is satisfied. Never report a red global check as success.
5. **Q2-specific impact:** re-run the qualified inbound audit (§3.3), check no links to `memdio-issues.md` broke/are introduced in files edited by authorized owners, and record the pre/post global-checker delta attributable to those files. Report separately from global gate.
6. **Gates:** confirm Q2 is still recorded as a user decision (not inferred from supervisor acceptance), and that Q1 and Q5 rulings/owners are still pending or recorded; do not start full C2 until those are satisfied.

---

## 6. Gate (preserved and corrected)

- **Q2 is an OPEN user decision.** Option A is *recommended* (`plans/phase6-c2-q2-memdio-issues-options-fix3-s24.md:214,227–233`), not selected; fix2's "Selected"/"Decision" labels remain withdrawn.
- **Unresolved governance conflict:** `plans/phase6-c2-disposition-analysis-fix3-s24.md` identifies decision record + active-text supersession as blocking even under A, but its review is **CHANGES_REQUESTED**; neither planning note is authorization. A **named authorized owner** and a **reviewed** ruling/supersession are required; the governing-plan update is **not optional**.
- **C2 edits to `memdio-issues.md`: none authorized.** No byte edit, move or deletion by C2. `status.md` is outside C2's edit set; append only by its separately authorized owner.
- **Full C2 chunk also awaits Q1 and Q5 rulings** (`plans/phase6-chunk-precheck.md:30,43`; `plans/phase6-execution-plan.md:195–203`). Q2 alone does not start C2.
- **Global link gate is BLOCKED** (`OK=531 WARN=0 FAIL=359`, exit 2 at 11:47:33Z); Q2 cannot make it green. Governing acceptance (`--strict`, exit 0, `FAIL=0 WARN=0`) or an authorized reviewed change is required.
- Supervisor acceptance of a document records a recommendation; it does not authorize a keep, a move, a deletion, a status append, a plan-text supersession or any C2 edit.

## 7. Not done by this draft

No ruling recorded; no status line appended; no active plan superseded; no file moved/edited except this fix draft; no Git mutation; no test, benchmark or network call.

*Read-only; all numbers above are labelled with their capture time/scope; shared worktree drift may change live counts after 2026-12-17T11:48Z.*
