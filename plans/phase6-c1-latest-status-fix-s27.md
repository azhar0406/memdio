# Phase 6 C1 — latest status and remaining-issue fix (s27, planning only)

**Task:** determine the latest verdict on the C1 execution-plan line and, because the newest
revision is unreviewed, produce the corrected latest status with live facts.
**Mode:** PLANNING ONLY. This file is the only write; no doc/source/evidence edit, no move, no
stage/commit, no test/benchmark. C1 is **not** executed.
**Capture:** 2026-12-18T09:17–09:18Z · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` · shared, actively written worktree.
**Checker re-capture:** `/home/node/tmp/opencode/c1-latest-s27/live.{out,json}`
(sha256 `5eef0096c31e264bc61cf45785a818bbcdddf725a1c8fbea97b9389692a4d971` /
`674b009cfaa6ee4d18b8c09564bcf725c08692f9b67dd462bee0ebcf84146c77`).

## 0. Latest verdict: UNREVIEWED (previous verdict still CHANGES_REQUESTED)

| Artifact | Identity | Verdict |
|---|---|---|
| `plans/phase6-c1-execution-plan-draft-s24.md` | predecessor | **CHANGES_REQUESTED** (`review-phase6-c1-execution-plan-draft-s24.md:3`), two required changes at `:7` (RC1) and `:8` (RC2) |
| `plans/phase6-c1-execution-plan-draft-fix-s27.md` | 570 L · 34,609 B · sha256 `1ba951a67876107b188862555ec7a52f7d342e80cea29b8228bf71f42b91640a` · `??` untracked | **UNREVIEWED** — no review artifact exists |
| `plans/work-phase6-c1-readme-ref-inventory-fix2-s24.md` | normative preflight/README/publication source used by the plan | **UNREVIEWED** (its predecessor is CHANGES_REQUESTED) |

Evidence for "unreviewed": `grep -rl "phase6-c1-execution-plan-draft-fix-s27" plans` returns only
the fix itself, and no `plans/review-*` file names or cites
`work-phase6-c1-readme-ref-inventory-fix2-s24.md`. The last recorded verdict on the C1 plan line
is therefore still the s24 **CHANGES_REQUESTED**; the s27 fix claims to resolve its two RCs and
that claim is verified below, but the fix has not been accepted.

**Consequence:** C1 execution remains **BLOCKED**. It needs (a) an APPROVED review of the
execution-plan chain including this status fix, (b) the provenance gate in §2 R7, and (c) explicit
user authorization (§3 → move steps are the draft's, unchanged).

## 1. The two s24 required changes are genuinely resolved

| RC | Where resolved | Live check |
|---|---|---|
| RC1 snapshot-failure accounting (`review…s24:7`) | fix §5.1.2, `phase6-c1-execution-plan-draft-fix-s27.md:376-394` | Three snapshot roots named and each carries 86 records; layer split is **102 live + 86 + 86 + 86 = 360** in the current JSON (`c1-latest-s27/live.json`), and 101 + 258 = 359 is the approved-verify capture. Verified by grouping every `broken` entry on its root prefix. |
| RC2 scanned-file reconciliation (`review…s24:8`) | fix §5.1.1, `:334-374` | 2,331 is the approved-verify figure, 2,344 has no retained artifact (proxy: only the draft's text), 337 belongs to the prep-era run (`review-phase6-c1-prep-s23.md:9`; `phase6-c1-execution-checklist-s24.md:109,143`; `review-p6-c1-execution-checklist-s24.md:25`), and the approved review itself saw the counter rise to 2,338 (`review-work-p6-c1-current-checker-state-verify-s24.md:6`). All checked. |

Also verified correct in the fix:

- Four source hashes/blobs/line counts (`:100-112`) match live: sha256 `325c190d…`/`0f373caa…`/
  `1990a375…`/`83f0301e…`, blobs `405fb63e…`/`10028c2b…`/`a02113c6…`/`a5b792a1…`, 67/77/1162/89
  lines; `docs/history/` holds exactly those four files, `docs/README.md` and
  `docs/history/legacy-plans/` are absent, `git status --porcelain -- docs/` is empty.
- 22 distinct target strings × 4 layer roots = **88** unique resolved paths; 84 are `.cao-tasks`
  and 4 the typo. Recomputed from the JSON by resolving each target against its source directory:
  88.
- `docs/` contributes **0** findings; 0 findings name any of the four moved names or
  `docs/history` across all 891 targets.
- The warn-not-fail rule for `docs/history/legacy-plans` is real (`scripts/check_relative_links.py:10,32-33,173-178,190-193`).
- JSON carries only `broken` and `warnings`, no per-target OK list (`scripts/check_relative_links.py:257-270`).

## 2. Remaining issues to resolve before C1 can be approved

### R1 — the baseline capture row is already stale (scanned files 7,264 → 7,310)

The fix's newest row reads `7,264 / 891 / 531 / 0 / 360 / 2` at `:332` and repeats "7,264" at
`:354`. A fresh strict run at 2026-12-18T09:17Z gives:

| Capture | Scanned | Targets | OK | WARN | FAIL | Exit |
|---|---:|---:|---:|---:|---:|---:|
| fix re-capture (retained `c1-fix-s27/live.json`) | 7,264 | 891 | 531 | 0 | 360 | 2 |
| **latest status re-capture (this file)** | **7,310** | **891** | **531** | **0** | **360** | **2** |

The `broken` finding sets are **identical** — 0 added, 0 removed `(path, line, target)` records
between the two captures. Only the Markdown file walker grew (+46 files from concurrent plan
writes). Resolution: keep 7,264 as an intermediate capture and pin 7,310 as the latest, explicitly
stating that the evidence-bearing columns (targets/OK/WARN/FAIL/findings) did not move.

### R2 — the 890 → 891 target and 359 → 360 failure deltas are not reconciled

The fix names the extra record (`plans/work-p6-merge-map-check-j-s26.md:46`, `:391`) but never
ties it to the two counts that rose. Reconciliation to state:

- approved verify: 890 targets, 531 OK, 359 FAIL (101 live + 258 snapshot);
- latest: 891 targets, 531 OK, **360 FAIL (102 live + 258 snapshot)** — exactly **+1 target and
  +1 FAIL**;
- the added link is `[phase3-wheel-matrix.md#L17-L21](phase3-wheel极matrix.md#L17)` at
  `plans/work-p6-merge-map-check-j-s26.md:46`, a second live occurrence of the same typo target
  as `plans/phase3-linux-targets.md:320`; the snapshot layers stay at 86 each, the distinct
  target strings stay 22 (21 `.cao-tasks` + the typo), and the unique resolved count stays 88.

### R3 — "all six targets must be `ok` in JSON" is not checkable

Fix `:245-246` requires "all six `kind=link` targets under `docs/README.md` must be `ok` in JSON".
The JSON report has no per-target OK list (`scripts/check_relative_links.py:257-270` only emits
aggregate `ok` plus `broken`/`warnings`), so this instruction cannot be executed as written.
Replacement:

> The six README targets are proven by: the `[ -e ]` loop above exits 0; the post-change JSON has
> `ok` = pre-change `ok` + 6, `warn` = 0, `fail` unchanged; and **none** of the six targets (nor
> any line of `docs/README.md`) appears in `broken` or `warnings`. Absence from both arrays plus
> the +6 `ok` delta is the JSON-equivalent proof; per-target `ok` rows do not exist.

### R4 — the identity helper checks `docs/` only inside the delta

Fix `:475` asserts `not any(x[1].startswith('docs/') for x in delta)`. A pre-existing `docs/`
finding would not be in `delta` and the assertion would pass. It is 0 today, but the acceptance
rule must be absolute. Replacement helper body (scratch path per R5):

```python
import json, os
root = os.path.realpath('.')
SCRATCH = os.environ['C1_SCRATCH']  # /home/node/tmp/opencode/c1-exec-<utc>
def rel(p): return os.path.relpath(p, root) if os.path.isabs(p) else p
def recs(d):
    return {(s, rel(f['path']), f['line'], f['kind'], f['target'])
            for s, arr in (('fail', d['broken']), ('warn', d['warnings']))
            for f in arr}
def is_snap(r): return r.startswith('phase5-results/source-snapshot')
before_raw = json.load(open(SCRATCH + '/c1-before.json'))
after_raw = json.load(open(SCRATCH + '/c1-after.json'))
before, after = recs(before_raw), recs(after_raw)
delta = after - before
assert {x for x in delta if not is_snap(x[1])} == set()      # no new live findings
assert {x for x in after if x[1].startswith('docs/')} == set()  # absolute, not delta-only
assert after_raw['warn'] == 0
print('repaired (present before, absent after):', sorted(before - after)[:20])
```

Note: `after - before` cannot show repairs because a repaired record disappears from the JSON;
report `before - after` separately for the execution log, but only additions govern acceptance.

### R5 — scratch paths in the plan are outside the approved scratch root

Fix `:323` and `:469-470` use `/tmp/opencode/...`, while the environment rule and the fix's own
retained capture (`:19`, `:332`, `:570`) use `/home/node/tmp/opencode`. Resolution: one
`C1_SCRATCH=/home/node/tmp/opencode/c1-exec-<UTC>` for before/after JSON + stdout, and record both
file hashes in the execution log.

### R6 — pre-state table's capture anchor is stale-looking

Fix `:85` titles §2 "capture 2026-12-17T10:25Z" (HEAD `97c5c8c`), while §9 (`:566`) claims the
table and hashes were re-verified live. Re-verified **2026-12-18T09:17Z at HEAD `e1b9066`**: all
four sha256/blob/line values, both absence facts (`docs/README.md`, `docs/history/legacy-plans/`),
the `docs/` clean status, `plans/README.md` absent, root `README.md` with 1 external link and 0
relative targets, and `.cao-tasks/` containing only `verification/`. Resolution: relabel §2
"verified 2026-12-17T10:25Z; re-verified 2026-12-18T09:17Z at `e1b9066`" and keep the values
(there is no drift in any of them).

### R7 — the normative preflight/README/publication source is unreviewed

Fix `:48` and `:118` make `plans/work-phase6-c1-readme-ref-inventory-fix2-s24.md` §§4–8 the
normative procedure. That file claims to resolve the four changes of
`review-phase6-c1-readme-ref-inventory-s24.md` (verdict **CHANGES_REQUESTED**, `:3`), but **no
review of fix2 exists** (zero `review-*` files cite it). So the plan would execute a procedure
that was never accepted, with the last verdict on its predecessor being CHANGES_REQUESTED.
Resolution (gate, not a wording fix): before Step 2, obtain an **APPROVED** review of fix2's
§§4–8 (or inline the full procedure into the execution plan and review that), naming the exact
revision/hash. Until then C1 must not execute, regardless of user authorization for the moves.

## 3. Minimal patch set to the s27 fix (for the next reviewing revision)

1. §5.1 table: add the 7,310 row (R1) and adjust the two "7,264" sentences (`:354`).
2. §5.1.2: add the +1 target/+1 FAIL reconciliation (R2).
3. Step 7 item 3: replace the per-target-`ok` sentence (R3).
4. §5.2: replace the helper (R4) and the `/tmp` paths (R5).
5. §2 header: add the 2026-12-18 re-verification anchor (R6).
6. §7/§0: add R7 as an explicit approval precondition.
7. §1 and §7 keep 360 = 102 + 258; §5.1.3 keeps 22/88; no other number changes.

## 4. What stays unchanged and correct

Disjoint C1 scope and the four `git mv` steps; the nine-path staged/commit set and `R100`
expectations; the `docs/README.md` draft with its six links; the warn-not-fail ordering argument;
rollback procedures; the strict gate remaining blocked (pre-existing failures are not C1's to
fix); no skips, no `missing=0`/exit-0 claims.

## 5. Verification record (read-only, this capture)

```bash
cd /home/node/work/memdio
rc=0; python3 scripts/check_relative_links.py --root . --strict \
  --json /home/node/tmp/opencode/c1-latest-s27/live.json \
  > /home/node/tmp/opencode/c1-latest-s27/live.out 2>&1 || rc=$?
# exit=2 · "Scanned 7310 Markdown files, 891 relative link(s)." · OK=531 WARN=0 FAIL=360
sha256sum docs/history/IMPLEMENTATION_PLAN.md docs/history/MVP_PLAN.md \
  docs/history/memdio-complete-plan.md docs/history/progress-checklist.md
git ls-files -s docs/history/*.md; wc -l docs/history/*.md
git status --porcelain -- docs/      # empty
ls -d docs/README.md docs/history/legacy-plans 2>&1   # both absent
```

JSON analysis (Python, read-only): 102 live + 86 + 86 + 86; 22 distinct targets per layer; 88
unique resolved; 0 `docs/` findings; 0 hits for the four names/`docs/history`; finding set
byte-identical to `c1-fix-s27/live.json` (0 added/removed).

## 6. Disposition

**C1 remains BLOCKED.** The execution-plan line has no APPROVED revision: the s24 draft is
CHANGES_REQUESTED, the s27 fix resolves both RCs but is unreviewed, and this latest-status fix
adds seven residual items (six corrections + one provenance gate). Required order: review/approve
this corrected plan chain → satisfy R7 → pre-execution re-capture → explicit user authorization of
the moves → separate authorization for the nine-path commit. Nothing was executed here.