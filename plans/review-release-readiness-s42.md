# Review: release-readiness-s42

## Verdict: APPROVED

All r1 required changes are resolved. The 79-line planning deliverable now
accurately restores the live C7 gates, corrects the measured scope/hygiene
claims, and retains the previously accepted Phase 5/C13 evidence and user-only
release sequence. No further changes are required.

## Revision history

- **r1 — CHANGES_REQUESTED** (review written 2026-12-21T04:22:42Z): RC1 required
  restoration of C7 gates 1/3/4/5 and removal of the false green-gate claim;
  RC2 required correction of the CLI count and nonexistent
  `memdio/integrations/bridge.py`; RC3 required correction of snapshot tracked
  accounting and C14 check-count scope. The r1 review was preserved outside the
  repo at `/home/node/tmp/opencode/review-release-readiness-s42-r1-preserved.md`
  (sha256 `6a02cc26020e0f88fd45ad28b19ace413b0f47f9804bf9c903c038227bb77b23`).
- **r2 — APPROVED** (this review): RC1–RC3 independently verified closed.

r2 review window: 2026-12-21T04:29:33Z–04:30:05Z. HEAD remained
`9f949b34c086ea7d798d7363e3dd5745363dd5d2`. Review was read-only except this
file; no commit, push, tag, deletion, or U-item was executed.

## RC1 — C7 gates and current gate evidence: RESOLVED

`plans/release-readiness-s42.md:38-48` now lists gate 1 UNRESOLVED, gate 1b
Phase 5, gate 3 PARTIAL, gate 4 review UNCONFIRMED, and gate 5 UNMET. This
matches `plans/phase6-c7-deferred-plan-fix5-s40.md:74-81`, including the rule
that all rows are conjunctive. Ownership is accurate: gate 1 and Phase 5/user
authorization decisions are user-only; gate 3 review/doc correction and gate 4
P-input re-verification are agent-can-do; per-action publishing remains U-gated.
The plan does not relabel review work as U-items.

Line 48 now expressly limits the fix5 r2 APPROVED verdict to the **planning
artifact**, with C7 execution still deferred and no gate waived. This matches
`plans/review-phase6-c7-deferred-plan-fix5-s40-r2.md:89-99,129-133`.

The false green-at-HEAD claim is gone. Independent read-only rerun:

```text
START 2026-12-21T04:29:43Z
python3 scripts/check_relative_links.py --root . --strict
END 2026-12-21T04:29:45Z
rc=2
Scanned 7647 Markdown files, 571 relative link(s).
OK=556  WARN=0  FAIL=15
```

Exactly 15 broken-link entries were counted; zero were outside
`plans/work-p5-master-evidence-index-s24.md`, and zero were outside missing
`.cao-tasks/20261205-phase0-resume/*` targets. Thus the deliverable's current
measurement and historical-NEEDS_USER qualification are exact. Its U3 precheck
correctly requires repairing these links before tagging.

## RC2 — Python/Rust scope: RESOLVED

Independent measurements:

```text
wc -l memdio/cli/main.py memdio/cli/__init__.py
-> 302 + 2 = 304
find memdio -name '*.py' ... | wc -l     -> 3811
find memdio_rs -name '*.py' ... | wc -l  -> 1012
test -e memdio/integrations/bridge.py    -> rc 1 (absent)
```

The revised line 66 uses 302 for `cli/main.py`, 304 for the package, and keeps
`memdio/` 3811 distinct from the separate `memdio_rs/` loader shim 1012. It now
correctly identifies the real tracked file as top-level `integrations/bridge.py`
(outside `memdio/`); `ls -l` and `wc -l integrations/bridge.py` confirmed it
exists at 319 lines. The erroneous old path is removed.

Previously accepted counts remain intact: core 2523, API 403, MCP 581, storage
947, Rust src 2463 and tests 4899. The Rust codec/DSP/ECC/MC3M-only scope and
ONNX model-loading conclusion remain accurate.

## RC3 — Snapshot accounting and C14 scope: RESOLVED

Independent commands reproduced every revised value:

```text
git ls-files 'phase5-results/**' | wc -l                 -> 2542
git ls-files <both snapshot roots> | wc -l               -> 2243
find <both snapshot roots> -type f | wc -l               -> 2245
git ls-files <final>/tree/phase5-results/source-snapshot-s24 | wc -l
                                                          -> 696
du -sh source-snapshot-final-s24 source-snapshot-s24      -> 34M / 21M
```

`comm` between on-disk and tracked lists produced exactly the two native
`.cpython-311-x86_64-linux-gnu.so` files, one in each snapshot root, confirming
the stated tracked/on-disk difference. The nested-copy explanation is correct.

C14 JSON parsing returned `overall=PASS`, four fixtures, per-fixture check counts
`[7,7,7,7]`, 28 fixture checks total, and a separate CLI-subcommand `PASS`.
Current `scripts/phase5_verify.sh:307-309` computes and prints the fixture-check
sum; the previously captured current run reported 32 accuracy/re-aggregation
checks for those four fixtures. The revised wording distinguishes these scopes
unambiguously.

## Retained acceptable content and scope

- `wc -l plans/release-readiness-s42.md` -> **79**; metadata **12844 bytes**,
  mtime **2026-12-21T04:28:30.214092695Z**. All six required headings (1, 1b,
  2, 3, 4, 5) remain present.
- All 16 Phase 5 criteria remain listed with evidence; 15 MET plus C13 NOT
  PROVEN/needs-user remains consistent with the exit audit, current verifier,
  and pinned evidence. The explicit Phase 5 exit requirements remain present.
- C13 run 50462900723 evidence and both APPROVED Session-33 reviews remain
  accurately cited. `gh auth status` was rerun read-only -> **rc 127** (`gh`
  absent), so no authenticated live recheck was possible; no token was sought.
- Tracked size 108M, phase5-results 62M, tracked Markdown 7643, clean-tree
  recommendation-only language, and U6 no-secret-value/no-pattern handling are
  retained. No secret value was printed during this review.
- U6→U8→U1→U2→U3→U4→U5 remains a justified reorder with one precheck each;
  no step was executed.
- `git status --short` shows the revised plan, this review, pre-existing
  `status.md`, and previously disclosed unrelated untracked artifacts only.
  No source/evidence file was changed by the developer fix. `git diff --check
  HEAD` -> **rc 0**; `git status --short -- phase5-results/` -> empty.
