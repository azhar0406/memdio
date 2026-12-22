# Review — Phase 6 C3 README draft (s34)

**Verdict: CHANGES_REQUESTED.** Reviewed developer `99e32aa6`'s `plans/README.md` (66 lines) and
`plans/work-p6-c3-readme-draft-s34.md` (28 lines) against the preserved original task at
`/home/node/tmp/opencode/work-p6-c3-readme-draft-s34-spec-backup.md` and the recorded C3 rulings.
Only this review file was added; no deliverable was edited and no move is authorized.

## Verified passes

- The README is non-empty, concise, in English, and has the requested status, classification,
  discovery, link-gate, ownership/next-step, and out-of-scope sections. The manifest is identified as
  a draft pending user sign-off, and the flat filename-preserving archive policy is stated.
- Independent use of `scripts/check_relative_links.py`'s parser/resolver found **15 links originating
  from `plans/README.md`, all OK; 0 FAIL/WARN**. Exact root-doc checks also found zero broken records
  originating from or targeting the seven listed root live docs.
- `git status --porcelain -- plans | rg -v '^\?\?'` is empty; `git diff --stat -- plans` and
  `git diff --cached --stat` are empty. `plans/archive/` still contains only
  `CONSOLIDATION-SUMMARY.md`. No tracked plan edit/move/delete or staged change was found.
- The report truthfully notes that `scripts/c3_link_gate.py` is absent and does not invent a strict or
  archive-warn run.

## Required changes (README and its report only)

### 1. Correct DEFER semantics and the signature/execution order

`plans/README.md:18` says DEFER rows have “no move until user signs” and are “held ... until the user
signs.” This implies the archive-manifest signature releases them, contradicting `:9` (only
non-deferred files move) and `:59` (`release-cut-workflow.md` does not move even after signature).
State that DEFER rows remain held for their separate active-phase/C7/user-gate resolution; signing this
manifest alone never authorizes their move.

`plans/README.md:60` currently orders the workflow as **user signs -> C3 re-runs census/link gate ->
executes**. That invalidates exact-artifact approval: a refreshed census or changed row is no longer
the signed artifact. Replace it with **refresh full census/reference data -> run gates and independent
review -> user signs the exact final detached hash/revision -> execute only if the artifact and tree
still match**. Any later change requires refresh and renewed approval. Keep the README's local
no-move draft status; this correction does not authorize execution.

### 2. Stop claiming the live-doc link gate passes; correct the baseline description

`plans/README.md:52` and report `:12` claim all 392 FAILs are in `plans/` scratch/verification docs
classified ARCHIVE CANDIDATE or DEFER. An independent parser run instead classified the sources against
the manifest as:

| Source class | FAIL records | Unique sources |
|---|---:|---:|
| KEEP LIVE | **33** | 3 |
| ARCHIVE CANDIDATE | 6 | 3 |
| DEFER/USER-GATED | 63 | 3 |
| Not in manifest census | **290** | 53 |

The KEEP LIVE sources are `plans/work-p5-master-evidence-index-s24.md` (15),
`plans/phase3-linux-targets.md` (4), and `plans/phase3-wheel-matrix.md` (14). The 290 uncensused records
come from `.pytest-tmp` (32) and `phase5-results` source snapshots (258), so “all FAILs in plans/” is
also false. The review rerun observed 7,604 Markdown files, 986 links, OK=594, WARN=0, FAIL=392;
scanned-file totals can drift as parallel reports land.

Zero failures from the root docs and from this new README are real, but they do **not** establish the
user's `FAIL=0 on live docs` gate. Correct both files to distinguish (a) the README-local 0-FAIL check,
which passes, from (b) the overall live/archive gate, which is not established and currently has KEEP
LIVE failures under the draft manifest. Do not reclassify files in this README task; coordinate with
the classifier/link-gate owners and leave the overall gate explicitly pending/blocked until resolved.

Also fix `plans/README.md:53`: the specified future commands are
`python3 scripts/c3_link_gate.py --mode strict` and
`python3 scripts/c3_link_gate.py --mode archive-warn --manifest plans/c3-archive-manifest.json`, not
the abbreviated `c3_link_gate.py --mode ...`. Alternatively state only that the script is pending.

### 3. Remove or accurately time-scope stale manifest metadata and report details

The README/report hard-code “revision 1,” 6,003 rows (2765/3229/9), and a 7,595-file baseline, with
README `:52` saying the manifest carries the same numbers. At this review, manifest SHA-256
`01b9be6a70dbae3e3982630cf0331f9940dec10135aba2f970cf1d5bc63e3967` has 6,009 rows
(2769/3231/9), link-check scanned=7,602/OK=594/FAIL=392, and `signature.revision=2` (while its
top-level `revision` remains 1). Its `planned_readme.status` still says README absent. Parallel drift
is expected, but a lean index should not present obsolete mutable values as current manifest facts.
Prefer links plus draft/pending/refresh-required text without volatile counts/revisions; otherwise bind
each historical snapshot to an exact hash/timestamp and refresh after the parallel outputs settle.

Finally, report `:23` describes six `phase6-c7-deferred-plan-fix*.md` rows. The nine DEFER rows actually
comprise three e6/release rows, **five** `phase6-c7-deferred-plan-fix*` rows, and the separate base
`phase6-c7-deferred-plan-s24.md`. Correct that enumeration.

## Gate after fixes

Re-run the README-local parser check and no-move checks after editing. Approval of this documentation
draft will not approve the classifier/manifest, the overall C3 link gate, user signature, or any move.
