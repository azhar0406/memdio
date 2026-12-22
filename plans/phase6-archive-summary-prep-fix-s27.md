# Phase 6 — Archive Summary Update Prep — FIX (s27)

**Task:** resolve every required change in `plans/review-phase6-archive-summary-prep-s23.md` (29 L,
5,709 B, `**Verdict: CHANGES_REQUESTED**` at `:3`).
**Mode:** PLANNING ONLY. Read-only verification; this file is the only write. No file was moved,
renamed or deleted; no source/docs/evidence edit; no `git mv`, stage, commit or other Git mutation;
no build, test or benchmark. C5 is **not** executed and the summary is **not** written.

**Capture:** 2026-12-18 · root `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` · shared, actively written worktree (4,893 porcelain
entries at the C1 capture minutes earlier).

| Input | Lines / bytes | Role |
|---|---|---|
| `plans/phase6-archive-summary-prep-s23.md` | 40 / 2,285 | current source prep (incomplete revision — §0) |
| `plans/review-phase6-archive-summary-prep-s23.md` | 29 / 5,709 | CHANGES_REQUESTED, six items |
| `plans/archive/CONSOLIDATION-SUMMARY.md` | 42 / 2,453 | existing flat stub, **tracked** (blob `70ac472b…`, `dfdef82`) |
| `plans/phase6-c3-prep-s23.md` | 414 / 22,601 | C3 prep (203-row snapshot, link audits, append rule) |
| `plans/phase6-c5-prep-s23.md` | 750 / 76,002 | revised C5 prep (160 frozen rows, 69 edits, V1–V7, §11–§12) |
| `plans/review-phase6-c5-prep-fix-s24.md` | — | CHANGES_REQUESTED on that C5 text |
| `plans/phase6-execution-plan.md` | 276 / 22,875 | Phase 6 plan (summary-path split) |
| `plans/work-p6-archive-summary-prep-s23-lines-au-s26.md` | 6,366 B | file-identity audit of the 40-line prep |

## 0. Artifact-state finding: the reviewed text is not on disk

The review cites lines the live file does not have: `:24`, `:26`, `:32-44`, `:39`, `:43`, `:54`,
`:55-57`, `:64` (`review-phase6-archive-summary-prep-s23.md:15-25`). The live
`plans/phase6-archive-summary-prep-s23.md` is **40 LF lines / 2,285 B**, SHA-256
`152012a3…c99ee`, Git blob `5ea43715…`, tracked and clean
(`work-p6-archive-summary-prep-s23-lines-au-s26.md:13-37`, APPROVED by
`review-work-p6-archive-summary-prep-s23-lines-au-s26.md:3-9`). `git log --all -- <path>` returns a
single commit (`dfdef82`) and a single blob (40 lines), so the ≥64-line text the review examined is
**not recoverable from Git or the tree**. Ordering corroborates an in-place rewrite after review:
the review file's mtime is 03:53 (`ls -l`) and the prep's mtime is 04:06:00Z
(`work-p6-archive-summary-prep-s23-lines-au-s26.md:37`).

Consequence for this fix: the six required changes are reconstructed from the review's own text plus
the cited live sources; the two surviving sections of the live file (§0 governing path, §1 stub
state) are carried forward where still true; everything else is new. No claim below assumes the
missing text.

Live facts at this capture, used throughout:

- Top-level `plans/*.md`: **5,786** (`find plans -maxdepth 1 -type f -name '*.md' | wc -l`); 901
  tracked (`git ls-files -- plans`, NF==2, `*.md`). The old C3 exclusion command now selects
  **5,777** files (same `find` with the exclusions at `phase6-c3-execution-checklist-s24.md:23-35`).
- `plans/archive/` contains exactly **one** regular file, `CONSOLIDATION-SUMMARY.md` (flat, tracked,
  blob `70ac472b…`); `plans/README.md` and `docs/README.md` are **absent**;
  `plans/reference-manifest.txt` is **absent**; `docs/history/legacy-plans/` is **absent** while the
  four C1 sources are still at `docs/history/` (C1 not executed).
- The stub has **11** catalogued rows, **0** Markdown links (`grep -c "](" ` → 0), 42 lines / 2,453 B.

## 1. RC1 — move counts and the completion statement

**Defect** (`review…:15`): the reviewed text called `~203+` a confirmed execution-plan row,
asserted "All `plans/` root artifacts successfully consolidated" (`:43`), and implied an aggregate
completion. Every candidate count is now stale or internal to a different revision.

**Count provenance (live):**

| Figure | Source | What it actually is |
|---:|---|---|
| 203 | `phase6-c3-prep-s23.md:73` | 2026-12-16 snapshot (215 flat − 12 live); the same file says "re-run … do not hard-code 203" (`:404`) |
| ~236 | `phase6-execution-plan.md:90` (row 11) | dynamic candidates regenerated at plan time |
| 375 | `phase6-c3-execution-checklist-s24.md:39` | output of a later regeneration of the exclusion command; the same file still claims "only the 4 renames" at `:87` — internally inconsistent, and it confers no authority |
| 160 | `phase6-c5-prep-s23.md:48` | frozen C3 move set at 2026-12-17 03:35Z, a 43-file subset of the 203 (`:226-241`) |
| 5,777 / 5,786 | this capture | the old command's selection / total top-level Markdown |

**Replacement rules (summary text):**

> The summary states the **executed** move count only: the number of verified rows in the union of
> the per-chunk execution logs (C1, C3, and C2 only if the recorded decision selects a move), checked
> against the approved frozen set. Candidate scans (203, ~236, 375, 5,7xx) are provenance and must not
> appear as executed totals. Completion is recorded as: **the approved move set was executed in full
> and the protected LIVE set was retained unchanged** — not "all `plans/` root artifacts were
> consolidated". Any candidate count quoted for context carries its source, capture time and HEAD.

Evidence that counts must never be taken from a scan: the same command returned 203 (12-16), 375
(its own capture), 262 per the review (`review…:11`) and 5,777 now. A count is not a move log
(`phase6-c5-prep-s23.md:603-604`).

## 2. RC2 — the full per-file audit appendix

**Defect** (`review…:17`): the reviewed appendix (`:32-44`) gave only an aggregate plus a manifest
pointer and a hard-coded 2026-12-17 date, omitting the per-file rows required by C3
(`phase6-c3-prep-s23.md:392`: "append the same rows … do not overwrite it") and C5 V6
(`phase6-c5-prep-s23.md:671-675`).

**Row schema (one row per executed or deliberately not-executed item):**

| Field | Content |
|---|---|
| `#` | stable row id; stub rows keep their number, new rows continue after 11 |
| `chunk` | `C1` \| `C2` \| `C3` \| `C4` \| `C5` |
| `kind` | `move` \| `creation` \| `edit` \| `decision` \| `no-op` |
| `source` → `destination` | exact paths; `—` for creations/edits/decisions |
| `scope` | the frozen scope tag (`phase6-c5-prep-s23.md:583-585`); `—` for edits/decisions |
| `executed_at` | UTC timestamp **from the execution log**, never the plan date |
| `pre_sha256` / `pre_lines` | frozen pre-move values (moves), or the pre-edit blob (edits) |
| `post_sha256` | destination hash at record time; `—` for no-op/blocked |
| `disposition` | `done` \| `not done` \| `blocked` \| `superseded` \| `decision recorded` |
| `authority` | signed artifact revision, decision id, or execution-log line |
| `note` | exception, waiver, collision, or reason for not-executed |

**Content rules:**

1. The 11 existing stub rows (`plans/archive/CONSOLIDATION-SUMMARY.md:13-25`) are preserved
   verbatim under a "catalogue carried forward" heading and each receives an actual disposition.
   Contingent rows (6 `GEMINI.md`, 7 `memdio-issues.md`, 8 `README.md` table) are recorded as
   *decision* or *not executed*, never upgraded into completed moves. Row 5 is a **creation**, not a
   move. Rows 9–10 are **edits**. Row 11's "~90 flat `plans/*.md`" is stale and is recorded as
   **superseded** by the executed count — it is not reprinted as fact.
2. **C1:** four move rows plus the `docs/README.md` creation, with its own hash after creation
   (`phase6-c5-prep-s23.md:382`).
3. **C2:** the recorded decision id(s) and, only under option B, the `memdio-issues.md` move row;
   `README.md` is an edit record (`:403-418`). The live contingent row is already stale — frozen
   `4` lines / `dacc93c8…`, live `6` lines / `d6534d59…`, ` M memdio-issues.md` — so it must be
   re-frozen or re-derived at execution.
4. **C3:** one row per executed move from the durable execution log; `plans/README.md` as a
   creation (`:258,591`); the verified rewrite rows as edit records (§4).
5. **C4:** the actual edit list by path and line from C4's record (`phase6-c5-prep-s23.md:432-435`).
6. **C5:** the manifest hash, the gate results and the summary's own append record.
7. **Dates:** every row carries the actual execution timestamp; any `2026-12-17` is stale plan text.
8. **Blocked/exceptions:** recorded with reason, owner and the authority that unblocks them; no
   "done" disposition for a blocked item, and no partial sign-off (`phase6-c5-prep-s23.md:727-729`).
9. The final summary contains **zero** `<…>` placeholders; placeholders exist only in this plan's
   Appendix A.

## 3. RC3 — exact, scoped set verification (no count-only checks)

**Defect** (`review…:19`): the reviewed checks required the C3 archive total to equal all of
`wc -l plans/reference-manifest.txt` (`:24`) although the manifest also carries C1 and contingent C2
rows (`phase6-c5-prep-s23.md:577,585`), subtracted `reference-manifest.txt` from an archive listing
(`:64`) although the file lives at `plans/reference-manifest.txt` (`:573`), and used `ls | wc -l`,
which proves no identities.

**Definitions:**

- **Approved all-chunk set A** = 4 C1 rows (`phase6-c5-prep-s23.md:389-394`) ∪ the 160 frozen C3 rows
  (`:48`; 164 total) ∪ the single C2 row **only** if decision B is recorded (165; `:409-414`).
- **Executed set E** = the normalized union of the durable per-chunk logs — C1 four moves + creation,
  C3 moves + creations, C2 decision/move, C4 edits.
- **Summary set S** = the rows parsed from the governing summary.

**Identity and rejection rules:**

> Compare `(chunk, source, destination)` tuples, **not counts**. Every element of E must equal an
> element of A (or be an authorized creation/edit record), every A row must appear exactly once in
> S, and no row may exist in S that is neither executed nor explicitly dispositioned. Fail closed on:
> omission, extra, duplicate (same source or same destination), destination collision, basename
> mismatch (`destination basename == source basename`, `:581-582`), scope outside the vocabulary
> (`:583-585`), destination outside the chunk's root (C1 → `docs/history/legacy-plans/`, C3 →
> `plans/archive/`, C2-B → `docs/history/`), a source still present after its move, or content that
> differs from the frozen hash beyond the authorized rewrites.

**Replacing the broken checks:**

- Per-chunk reconciliation, never a global count equality: `|S_C1| = 4` moves (+1 creation),
  `|S_C3| =` executed C3 log lines, `|S_C2| ∈ {0,1}` per the recorded decision.
- The archive listing check becomes an exact set check: every `*.md` directly under
  `plans/archive/` must be either a frozen destination or the governing summary; nothing else, no
  subdirectories. `reference-manifest.txt` is at `plans/` and is never part of that listing.
- Each check is executable and exits non-zero on any deviation; negative tests (malformed,
  duplicate, missing, extra, unauthorized rows) must fail (`review-phase6-c5-prep-fix-s24.md:7-11`).

**Durable-log prerequisite:** C5 V2 consumes `/tmp/opencode/c3-executed-moves.tsv`
(`phase6-c5-prep-s23.md:602,647`) — a scratch path. Before the summary is written, each chunk's log
must be retained durably (repo-relative artifact or a hash-pinned copy) with its own hash in the
summary's provenance block; otherwise the audit trail cannot be re-verified after the tree moves on.

**Line-count convention (live drift):** 11 of the 160 frozen rows have no trailing newline, so
`wc -l` is one less than the frozen `lines` value while the SHA-256 matches exactly (e.g.
`plans/e6-staging-integrity.md`: frozen 131, `wc -l` 130, same hash; likewise rows 23, 24, 25, 38,
41, 49, 81, 82, 95, 151). The manifest, frozen table and summary must use one stated convention
(number of lines = `data.split(b"\n")` count minus one trailing terminator) or the frozen table must
be re-frozen under the chosen one; mixing them makes V1 unsatisfiable for those 11 rows.

## 4. RC4 — complete, authorized rewrite inventory

**Defect** (`review…:21`): the reviewed text labelled the parent-link rewrite, typo repair and
manifest generation "Confirmed" (`:55-57`) although C3 leaves them subject to supervisor
confirmation (`phase6-c3-prep-s23.md:400-403`), and its checklist (`:26`) omitted the ten moved-file
links to the LIVE siblings.

**Live inventory — 69 rows** (`phase6-c5-prep-s23.md:439`, parsed: 57 `R1`, 10 `R2`, 1 `R3`, 1 `R4`):

- `R1`: 57 `../` parent-link rewrites across 9 moved files (`phase6-c3-prep-s23.md:332`).
- `R2`: 10 links in moved files to LIVE `phase-plan.md` / `phase-plan-r5.md`
  (`phase6-c5-prep-s23.md:546-551`; rows 64–67 at `:520-523` and siblings).
- `R3`: 1 inbound link `plans/phase6-docs-consolidation-plan.md:300` (`:524`, `:526-531`);
  **ownership open** (C3 or C4).
- `R4`: 1 typo `phase3-wheel极matrix.md` → `phase3-wheel-matrix.md` at
  `plans/phase3-linux-targets.md:320` (`:525`, `:533-537`).

**Status column required:** every row is `proposed — awaiting supervisor authorization` until the
execution-plan/supervisor record authorizes it; only then does it become `authorized`, and only after
execution `verified executed`. The summary never says "Confirmed" for an unexecuted row.

**Verification per row (occurrence-aware):** old target absent at the cited line, new target present
and resolving under checker semantics (file-relative, `#fragment`/`?query` stripped); exact
old/new line content recorded, because §7 contains duplicated identical identities (three
`phase3-abi3-decision.md:19` Cargo.lock rows) that a set comparison collapses
(`review-phase6-c5-prep-fix-s24.md:19`). The executed set must equal the authorized subset by
identity, not count, with unexecuted/blocked rows listed as such.

**Text-only references:** plain and backticked paths are not resolved by the checker
(`phase6-c5-prep-s23.md:553-557`); they are audited and recorded **as text**, never as a successful
link check.
## 5. RC5 — absolute gate and identity comparison (both, not either)

**Defect** (`review…:23`): the reviewed appendix accepted `FAIL delta = 0` (`:39`), a criterion the
C3 and C5 reviews already rejected; a stable aggregate can hide a new break offset by a repair.

**Replacement rule:**

> Final sign-off requires **both**:
> 1. **Absolute gate:** `python3 scripts/check_relative_links.py --root . --strict` prints
>    `FAIL=0 WARN=0` and exits 0 (`phase6-c5-prep-s23.md:684-690`); and
> 2. **Identity check:** the post-move JSON contains **no new broken `(path, line, target)` triple**
>    relative to the pre-move baseline, with every repair listed (`:666-669`; the old `FAIL delta = 0`
>    is deleted).
>
> Aggregate equality, a smaller count, or a fresh red run is never acceptance. Until remediation makes
> the absolute gate pass, the summary's sign-off stays **blocked**; a waiver must be a named,
> scoped, expiring decision recorded by the acceptance owner, never inferred.

**Live gate status (context, not sign-off):** at the C1 task's 2026-12-18 re-capture the strict run
returned `Scanned 7,264 Markdown files, 891 relative link(s). / OK=531 WARN=0 FAIL=360`, exit 2
(102 live + 86 × 3 snapshot records; retained under `/home/node/tmp/opencode/c1-fix-s27/`). The
summary task must re-run and pin its own baseline; hiding failures with skips is forbidden
(`phase6-c3-prep-s23.md:403` keeps the absolute target separate from delta).

## 6. RC6 — governing summary path and ownership

**Defect** (`review…:25`): the flat/stub path and the `phase0/` path are both asserted, and C5's
current source designates `phase0/` unilaterally while preserving the flat draft byte-for-byte
(`phase6-c5-prep-s23.md:709-717`).

**Live evidence (all re-read at this capture):**

| Source | Line | Path named |
|---|---|---|
| `phase6-execution-plan.md` | `:91` (row 12) | `plans/reference-manifest.txt` + update **`plans/archive/CONSOLIDATION-SUMMARY.md`** |
| `phase6-execution-plan.md` | `:92` (row 13) | **`plans/archive/phase0/CONSOLIDATION-SUMMARY.md`** |
| `phase6-execution-plan.md` | `:140` (check 5) | **`plans/archive/phase0/CONSOLIDATION-SUMMARY.md`** |
| `phase6-execution-plan.md` | `:175-176` (C5 file set + verification) | **`plans/archive/CONSOLIDATION-SUMMARY.md`** |
| `phase6-c3-prep-s23.md` | `:392` | append to the **flat** stub, do not overwrite |
| `phase6-c5-prep-s23.md` | `:704-717` (§12) | chooses **`phase0/`**, preserves the flat draft byte-for-byte |
| `decisions.md` | — | **no** recorded summary-path decision (`grep -n "CONSOLIDATION-SUMMARY\|archive/phase0" decisions.md` → no matches) |

Two corrections to the older text: the flat stub is **tracked** now (blob `70ac472b…`, committed
`dfdef82`), so every "untracked" description is stale (`phase6-c5-prep-s23.md:705`; the live prep's
§1 tail); and §12's claim that `phase0/` is "the only path in the approved execution plan" is false
because the C5 writable set and its verification command name the flat path
(`review-phase6-c5-prep-fix-s24.md:23-26`).

**Prerequisite (unchanged and mandatory):** a supervisor/acceptance-owner decision must name exactly
one governing path and be recorded (decision id + date). Then, in a separate reviewed change, every
conflicting line must be corrected **before** C5 writes:

- **If flat governs:** remove the `phase0/` references from `phase6-execution-plan.md:92,140`;
  C5's writable set `:175-176` already matches; the stub becomes the governing file and is **appended
  in place** (its 11 rows carried forward), so V6's "pointer to the preserved flat draft"
  (`phase6-c5-prep-s23.md:674`) is inapplicable and must be replaced by "11 rows carried forward".
- **If `phase0/` governs:** change the C5 writable set `:175-176` and row 12 `:91` first; create
  `plans/archive/phase0/`; write the governing file; **preserve the flat stub byte-for-byte** (no
  append, no edit, no delete) and carry its 11 rows verbatim (`:711-714`).

**No silent double-write**, no edit of a preserved draft, and no summary written into a path that any
governing line contradicts. Ownership is unchanged: **C5 alone writes** the governing summary; C3
never touches it; no other chunk writes either path (`phase6-c3-prep-s23.md:24`). The appendix and the
visibility check use the same resolved path.

## 7. Sequencing, ownership, retained holds

1. C5 runs only after C1–C4 are done/waived, the C2 decisions are recorded, and §8's prerequisites are
   satisfied (`phase6-execution-plan.md:177`; `phase6-c5-prep-s23.md:721-729`).
2. C5 writes only `plans/reference-manifest.txt` and the governing summary; no other file
   (`phase6-execution-plan.md:175`).
3. The summary **appends**; it never rewrites or deletes the preserved catalogue or any archived leaf.
4. Retained holds: D-003 (plan/review only; no source changes, remote access, benchmarks or commits —
   `decisions.md:26-30`), D-006 move-not-delete, D-010/D-011 local-only until authorized, the C7 /
   `docs/release/` ownership boundary, and "no content edit inside a move".
5. "Not executed" is not "passed"; no inferred global guarantees; the summary reports only what the
   logs and checks actually show.

## 8. Prerequisites / blockers (fail-closed; each must be satisfied and recorded before C5 writes)

| # | Prerequisite | Source | Verification |
|---|---|---|---|
| P1 | One governing summary path/ownership decision recorded | §6; `review-phase6-c5-prep-fix-s24.md:23-26` | decision id + corrected plan lines |
| P2 | Executable all-chunk manifest validator (V1) and actual-log reconciliation (V2) | `review-phase6-c5-prep-fix-s24.md:7-15` | validator runs and fails closed on negatives |
| P3 | Durable per-chunk execution logs (not `/tmp` only) with hashes | `phase6-c5-prep-s23.md:602,647` | log artifacts retained and hashed |
| P4 | Rewrite authorization for R1/R2/R3/R4 rows (owner and scope) | `phase6-c3-prep-s23.md:400-403`; `phase6-c5-prep-s23.md:439-537` | authorized row set signed |
| P5 | Absolute gate reaches exit 0 / `FAIL=0 WARN=0`, or a named scoped waiver exists | §5; `phase6-c5-prep-s23.md:684-690` | pinned checker output + identity diff |
| P6 | C2 decisions recorded (`GEMINI.md`, `memdio-issues.md`, `README.md` table) | `phase6-c5-prep-s23.md:398-418` | decision ids in the summary |
| P7 | Re-freeze/re-approval after drift (11 line-count conventions; C2 row hash changed) | §3; `phase6-c5-prep-s23.md:597-598` | frozen-table hash matches live |
| P8 | Stub disposition fixed by P1 (append in place vs preserve byte-for-byte) | §6 | bytes/hash of the stub recorded |
| P9 | Corrected C5 writable-path/verification lines for the chosen path | §6 | plan lines changed under review |
| P10 | C5 prep review resolved (it remains CHANGES_REQUESTED) | `review-phase6-c5-prep-fix-s24.md:3` | new APPROVED review of the exact revision |

If any prerequisite is unsatisfied, C5 reports blocked with no partial sign-off and writes nothing.

## 9. Change log (review item → where it is resolved here)

| Review item | Review line | Resolution |
|---|---|---|
| RC1 stale move total / "all artifacts" outcome | `:15` | §1 count provenance + executed-only rule + approved-move-set completion wording |
| RC2 aggregate-only appendix | `:17` | §2 row schema, 11 stub dispositions, C1–C5 coverage, actual dates, exceptions, zero placeholders |
| RC3 count-only manifest/tree checks | `:19` | §3 tuple identity, per-chunk roots, archive exact-set check, durable logs, line-count convention |
| RC4 incomplete rewrite inventory / "Confirmed" | `:21` | §4 69-row inventory (57/10/1/1), authorization states, occurrence-aware verification, text audit |
| RC5 absolute gate + identity | `:23` | §5 both checks enforced; delta-as-acceptance deleted; live gate context |
| RC6 governing path | `:25` | §6 live line table, tracked-stub correction, recorded-decision prerequisite, both resolution branches |
| Source-artifact gap | — | §0: reviewed text absent; live 40-line revision identified and cited |

## 10. Disposition

**C5 and the archive summary remain BLOCKED.** No governing path is approved, no execution log
exists, no manifest exists, no rewrite is authorized, and the absolute gate is red. This fix changes
only the plan text's accuracy and executability; it does not execute C5, move or delete files, edit
sources/docs, or write the summary.

## Appendix A — proposed summary skeleton (plan-only; placeholders must not survive into the final file)

```markdown
# Phase 6 Consolidation Summary

## Provenance
- Governing path: <GOVERNING-SUMMARY-PATH>
- Capture: <UTC> · HEAD <sha> · branch <branch> · worktree status <n> entries
- Manifest: plans/reference-manifest.txt · sha256 <hash>
- Execution logs: C1 <path> sha256 <hash>; C3 <path> sha256 <hash>; C2 <decision id>; C4 <path>
- Gate: strict FAIL=<n> WARN=<n> exit=<n> at <UTC>; identity: 0 new broken (path,line,target)
- Approver: <name> · <decision id> · <UTC date>

## Catalogue carried forward (stub rows 1–11)
| # | Planned item | Disposition | Evidence |

## Executed moves
| # | Chunk | Source → destination | Scope | Executed at | pre_sha256 | pre_lines | post_sha256 | Disposition | Authority | Note |

## Creations
| # | Path | Chunk | Created at | sha256 | Authority |

## Edits (authorized rewrites + C4)
| # | File:line | Old | New | Owner | Verified at | Authority |

## Decisions (C2)
| # | Subject | Decision id | Date | Effect |

## Exceptions / blocked / not executed
| # | Item | State | Reason | Unblocked by |

## Verification record
- Strict gate: <output>
- Identity diff: <n> new broken; repairs listed
- Set reconciliation: C1 <4>/4, C3 <n>/<n>, C2 <0|1>
```

## Appendix B — evidence index (all read-only, this capture)

- `plans/phase6-execution-plan.md:90` (~236), `:91` (row 12 flat), `:92` (row 13 phase0), `:140`
  (check 5 phase0), `:175-176` (C5 writable set + verification flat), `:177` (C5 dependency).
- `plans/phase6-c3-prep-s23.md:24` (ownership), `:36-49` (old exclusion command), `:73` (203),
  `:332` (57 rewrites), `:340` (1 inbound), `:392` (append, don't overwrite), `:394` (handoff file),
  `:400-403` (open confirmations), `:404` (do not hard-code 203).
- `plans/phase6-c5-prep-s23.md:48` (160), `:226-241` (203→160), `:271` (94 LIVE), `:375-435` (C1–C4
  coverage), `:439` (§7, 69), `:520-537` (rows 64–69, R3/R4), `:546-557` (10 sibling links, text
  audit), `:573-591` (manifest grammar, creations), `:595-612` (§9), `:616-680` (V1–V7),
  `:684-690` (§11 gate), `:702-717` (§12 path), `:721-729` (sequencing).
- `plans/review-phase6-c5-prep-fix-s24.md:3,7-15,19,23-26` (validator, V2, occurrences, path).
- `plans/phase6-c3-execution-checklist-s24.md:23-35` (exclusion command), `:39` (375), `:87`
  ("4 renames", stale), `:72-74` (example `git mv`).
- `plans/archive/CONSOLIDATION-SUMMARY.md:13-25` (11 rows), `:29` (Flag 4 rename).
- Live: 5,786 top-level `plans/*.md` (5,777 selected by the old command), 901 tracked, archive = 1
  file, `plans/README.md`/`docs/README.md`/`plans/reference-manifest.txt` absent, stub tracked at
  `dfdef82` with blob `70ac472b…`.

*Read-only verification; the only write is this file.*
