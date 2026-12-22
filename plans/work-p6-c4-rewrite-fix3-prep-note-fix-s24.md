# P6 C4 rewrite fix3 prep note — FIX (session 24)

**Task:** resolve the single required change of
`plans/review-work-p6-c4-rewrite-fix3-prep-note-s24.md` (CHANGES_REQUESTED) against
`plans/work-p6-c4-rewrite-fix3-prep-note-s24.md`: correct the snapshot classification and the
historical-count characterization (`:69–93`, `:142–143`, `:153–158`, `:162–166`).
**Mode:** READ-ONLY. This file is the only write. No source, plan, review, checklist, checker,
evidence or Git change; no test, build, benchmark or network call. The retained JSON scans under
`/tmp/opencode/` were re-read, not re-generated.
**Capture:** 2026-12-17T10:30–10:36Z · branch `phase5-parity` · HEAD `3c78fc2` (moving).
**Supersedes:** the audited note's V4-3 and V4-4 rows (`:83–84`), its step 4 (`:142–143`), its
verdict driver (c) (`:156–157`) and its §9 snapshot bullet (`:165–166`). The rest of the note —
the RC map, V1/V2/V3/V5/V6 checks and the read-only statement — stands.

---

## 0. RC closure map

| RC | Requirement | Fixed in |
|---|---|---|
| **RC1** | Correct the snapshot classification (three distinct scanned tree layers of 86 each: standalone s24, the final snapshot's own plans, and the s24 tree nested inside the final snapshot; a recursive 172 under the final snapshot *includes* the nested layer and is not evidence of two layers or a contradiction of 3×86) and the historical-count characterization (fix3 dates 2,111 to the 08:56 capture and calls counts time-bound; do not read the later 2,224 as proving fix3 restates the historical value as current; keep the rerun request without invalidating the earlier capture) | §1, §2 |

---

## 1. RC1a — the retained 09:50 JSON has **three** scanned tree layers of 86

### 1.1 Corrected layer table (verified from the retained JSON, not from a fresh run)

Source: `/tmp/opencode/c4link-prep2.json` (mtime 09:50:48Z, 88,215 B); identical structure in
`c4link-prep.json` (09:50:37Z), `c4link-review.json` (09:24:12Z) and `c4link.json` (08:56:08Z).

| Layer | Path prefix (repo-relative) | Failure rows | Distinct source docs | `.cao-tasks` links | CJK-typo links |
|---|---|---:|---:|---:|---:|
| **L1** standalone s24 tree | `phase5-results/source-snapshot-s24/tree/` | **86** | 7 | 85 | 1 |
| **L2** final snapshot's own plans | `phase5-results/source-snapshot-final-s24/tree/` **excluding** L3 | **86** | 7 | 85 | 1 |
| **L3** s24 tree nested inside the final snapshot | `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/` | **86** | 7 | 85 | 1 |
| **Live repo** | `plans/**` at the repo root | **101** | 8 | 100 | 1 |
| **Total** | | **359** | 29 document paths | 355 | 4 |

- The same seven `plans/` files appear in each snapshot layer: `e6-acceptance-checklist.md`,
  `e6-verify-completion.md`, `phase3-abi3-decision.md`, `phase3-linux-targets.md`,
  `phase3-remote-runbook-mac.md`, `phase3-wheel-matrix.md`, `release-cut-workflow.md`.
- The live layer adds one document, `plans/work-p5-master-evidence-index-s24.md`, which carries
  15 of the 100 live `.cao-tasks` links (85 → 100).
- The 21 distinct `.cao-tasks` targets are the same in every layer; the one CJK-typo target
  (`phase3-wheel极matrix.md`, real file `phase3-wheel-matrix.md`) appears in all four layers.

**So fix3's sentence is correct:** "**258** — 86 in each of three scanned snapshot-tree layers"
(`phase6-c4-execution-checklist-rewrite-fix3-s24.md:51`). The 09:50 scan confirms it.

### 1.2 Why 172 is not a contradiction

The audited note computed `source-snapshot-final-s24/tree` = **172** by path prefix and concluded
"two layers … the 3×86 distribution does not [hold]" (`:84`). That is a grouping error, not a
measurement result: a recursive count under `phase5-results/source-snapshot-final-s24/tree/`
**necessarily includes** the nested s24 copy at
`phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/`:

```
172  = L2 (86, the final snapshot's own plans)
     + L3 (86, the s24 tree nested inside it)
 86  = L1 (the standalone s24 tree, a sibling prefix)
258  = L1 + L2 + L3 = 3 × 86
```

Both statements hold simultaneously at the same granularity: **three layers of 86** when L2 is
separated from its nested L3, and **172 + 86** when L2 and L3 are grouped by the final snapshot's
path prefix. Neither number invalidates the other. Keeping L3 distinct matters for the review
because fix3's proposed snapshot-skip policies (`L1b`, `:100–106`, `:123–124`) must decide what
happens to the *nested* layer; a "two layers" reading would silently drop 86 failures from the
policy analysis.

### 1.3 The layer structure is stable across every retained capture

| Retained scan | File mtime | `scanned_files` | targets | OK / WARN / FAIL | L1 / L2 / L3 / live |
|---|---|---:|---:|---|---|
| `/tmp/opencode/c4link.json` | 08:56:08Z | **2,111** | 890 | 531 / 0 / 359 | 86 / 86 / 86 / 101 |
| `/tmp/opencode/c4link-review.json` | 09:24:12Z | 2,166 | 890 | 531 / 0 / 359 | 86 / 86 / 86 / 101 |
| `/tmp/opencode/c4link-prep.json` | 09:50:37Z | 2,224 | 890 | 531 / 0 / 359 | 86 / 86 / 86 / 101 |
| `/tmp/opencode/c4link-prep2.json` | 09:50:48Z | 2,224 | 890 | 531 / 0 / 359 | 86 / 86 / 86 / 101 |

Only `scanned_files` moves (2,111 → 2,166 → 2,224, i.e. more Markdown files present as concurrent
deliverables and snapshots land). `total_targets`, `OK/WARN/FAIL` and the four-way failure split
are byte-identical in all four files. There was never a "two-layer" state to observe "now"; the
audited note's grouping was wrong at every capture.

### 1.4 Replacement text

**For V4-4 (`:84`):**

> | **V4-4** | 258 snapshot-tree failures are "86 per each of three scanned tree layers" | **Match**: 86 L1 (`source-snapshot-s24/tree/**`) + 86 L2 (`source-snapshot-final-s24/tree/**` excluding the nested copy) + 86 L3 (`…/final-s24/tree/phase5-results/source-snapshot-s24/tree/**`) = 258 | The 3×86 breakdown holds; a recursive count under the final-snapshot prefix returns 172 because it *contains* L3 (86 + 86), not because there are two layers. Verify L2 and L3 separately; keep L3 distinct for the snapshot-policy analysis. |

**For §9 (`:166`):** replace "snapshot split 172 + 86" with
"snapshot split **86 + 86 + 86** (L1 standalone s24, L2 final-snapshot own, L3 s24 nested in the
final snapshot; the final-snapshot prefix is 172 recursively because it includes L3)".

**Reproduction (read-only):**

```bash
.venv/bin/python - <<'PY'
import json, collections
d = json.load(open('/tmp/opencode/c4link-prep2.json'))
def layer(p):
    p = p.replace('/home/node/work/memdio/', '')
    if p.startswith('phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/'): return 'L3'
    if p.startswith('phase5-results/source-snapshot-final-s24/tree/'): return 'L2'
    if p.startswith('phase5-results/source-snapshot-s24/tree/'): return 'L1'
    return 'live'
print(d['scanned_files'], d['total_targets'], d['ok'], d['warn'], d['fail'])
print(collections.Counter(layer(r['path']) for r in d['broken']))
PY
```

---

## 2. RC1b — historical 2,111 is a dated capture, not a currency claim

### 2.1 What fix3 actually says

| fix3 line | Text (short) |
|---|---|
| `:35` | Section heading: "Verified strict link-gate measurement retained **(time-bound)**" |
| `:37` | "**At 2026-12-17T08:56Z** (fix 2 capture; independently re-run by the review) the strict scan reported:" |
| `:42` | "`# exit 2;  Scanned 2111 Markdown files, 890 relative link(s).  OK=531  WARN=0  FAIL=359`" |
| `:46` | "the retained capture scanned 2,111 Markdown files" |
| `:51` | "86 in each of three scanned snapshot-tree layers" |
| `:55–56` | "These facts are **time-bound**: a later scan had more Markdown files while retaining the same target/failure totals" |
| `:152–157` | Gate block: "**At 2026-12-17T08:56Z** … (2,111 Markdown files, 890 relative links) … These counts are time-bound, never fixed expectations" |

fix3 attributes 2,111 to the 08:56 capture **three times** and labels the counts time-bound **twice**;
it does not present 2,111 as the current file count.

### 2.2 What the audited note got wrong

| Location | Audited text | Why it is wrong |
|---|---|---|
| `:83` (V4-3) | "The count is explicitly time-bound; **fix3's gate text should not present 2,111 as current.**" | fix3 already dates 2,111 to 08:56 (`:37`, `:152`) and calls counts time-bound (`:55`, `:157`). The sentence implies a defect that is not there. |
| `:142–143` (step 4) | "Treat 2,111 and '3 × 86' as **stale** if reproduced as current." | "Stale" and "reproduced as current" presuppose restatement. The correct instruction keeps the rerun and the timestamp requirement but does not mark the 08:56 capture stale. |
| `:156–157` (driver c) | "the stale 'three tree layers / 86 each' and **2,111-file figures being restated as current**" | The 3×86 is correct (§1) and 2,111 is dated, not restated. As written, driver (c) is a false verdict driver. |

### 2.3 Corrected rule for the review

1. **2,111 is a correct measurement of the 08:56Z tree**, made when 2,111 Markdown files existed
   (retained in `/tmp/opencode/c4link.json`, mtime 08:56:08Z). It is not falsified by later growth.
2. **2,224 is a correct measurement of the 09:50Z tree.** The 113-file delta is new Markdown files
   (concurrent session deliverables and snapshot material); the failure totals did not move.
3. **Drift in `scanned_files` is expected and is not a fix3 defect** as long as fix3 carries the
   capture timestamp — which it does. A reviewer may still require a fresh rerun for *current*
   totals, but must record it as a new dated capture alongside 08:56Z, not as a correction of it.
4. **The 3×86 split is not subject to that drift** at these four captures (§1.3); a future rerun
   that changes it would be new information, not a retroactive error in fix3.

### 2.4 Replacement text

**For V4-3 (`:83`):**

> | **V4-3** | `scanned_files` = 2,111 | **Dated capture**: fix3 attributes 2,111 to 2026-12-17T08:56Z (`:37`, `:42`, `:46`, `:152`) and calls counts time-bound (`:55–56`, `:157`); later scans show 2,166 (09:24Z) and 2,224 (09:50Z) | No defect in fix3: the figure is explicitly historical. Require the reviewer's own rerun to record its UTC and `scanned_files`; do not score 2,111 as a current-count claim and do not invalidate the 08:56Z capture. |

**For step 4 (`:142–143`):**

> 4. Re-run the strict checker read-only; confirm 531/0/359 exit 2 and record the rerun's UTC,
>    `scanned_files` and per-layer snapshot split (V4-1…V4-4). fix3's 2,111 is a correct 08:56Z
>    measurement and "3 × 86" is correct at every retained capture; compare, do not "stale" them.

**For driver (c) (`:156–157`):** replace "the stale 'three tree layers / 86 each' and 2,111-file
figures being restated as current" with "whether the reviewer's own rerun reproduces the dated
2,111 → 2,224 `scanned_files` drift and the 3×86 layer split (both are consistent with fix3's
time-bound framing)".

---

## 3. Line-level corrections to the audited note

| Location | Current text | Corrected text |
|---|---|---|
| `:83` | "fix3's gate text should not present 2,111 as current" | the V4-3 replacement in §2.4 (fix3 dates it to 08:56 and says time-bound) |
| `:84` | "**Wrong now**: two layers — `source-snapshot-final-s24/tree` **172** + `source-snapshot-s24/tree` **86**" | the V4-4 replacement in §1.4 (three layers of 86; 172 = L2 + L3 recursively) |
| `:142–143` | "Treat 2,111 and '3 × 86' as stale if reproduced as current." | the step-4 replacement in §2.4 |
| `:156–157` | "the stale 'three tree layers / 86 each' and 2,111-file figures being restated as current" | the driver-(c) replacement in §2.4 |
| `:166` | "snapshot split 172 + 86" | "snapshot split 86 + 86 + 86 (L1 / L2 / L3; the final-snapshot prefix is 172 recursively)" |

No other row changes: V4-1 (531/0/359, exit 2), V4-2 (890), V4-5 (100 `.cao-tasks` over 8 live
plans / 21 targets), V4-6 (one typo), V4-7 (`.cao-tasks` absent) and V4-9 (partition exhaustive)
all reproduce.

---

## 4. What does not change

- The controlling-review RC stands: a WARN-tolerant non-strict route needs an **acceptance-owner
  authorization**, and L3 stays distinct in the policy analysis (fix3's `L1b` projection is not a
  measurement; V3-4/V3-5 are unaffected).
- `531 / 0 / 359`, exit 2 and `total_targets = 890` reproduce in every retained capture (review
  `:11` agrees).
- The 258/100/1 partition reproduces **as a source-located split** — 258 failures whose source path
  is inside a snapshot tree, 100 live `.cao-tasks` links and 1 live typo. Classifying all 359 by
  target kind instead gives 355 `.cao-tasks` + 4 CJK-typo links; the row must keep the source
  qualifier, which fix3's "under `phase5-results/**/tree/**`" wording does.
- This fix gives **no verdict** on fix3 and authorizes nothing.

---

## 5. Read-only statement and limits

- Only reads were performed (`json.load` of the four retained scans, `sed`, `grep`, `awk`, `ls`,
  `wc`). No link-checker run, no Git mutation, no test, build, benchmark or network call; the JSON
  files were inspected only. No file other than this one was written.
- `scanned_files` is a property of the tree at each scan's mtime; the shared worktree keeps moving,
  so a reviewer's own run will differ again and must carry its own UTC.
- Layer prefixes were matched exactly as strings; the L2 figure is explicitly "final-snapshot prefix
  **excluding** the nested s24 copy".

*Read-only; only this file was written.*
