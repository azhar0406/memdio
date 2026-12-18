# WORK — P6 link-checker strict live run (session 25)

**Task:** run the repo relative-link checker in strict, read-only mode at current HEAD and record the exact command, exit code, OK/WARN/FAIL counts and the live-vs-snapshot breakdown.
**Mode:** READ-ONLY. No document was edited and no Git-mutating command was run; `git status` was identical before and after the run.
**UTC run:** primary run finished 2026-12-17T11:33:12Z; confirmation run 2026-12-17T11:34:31Z
**Repo / HEAD:** `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066` ("wip(s24): final worker outputs and status before close").
**Working tree at run time:** `M status.md` plus untracked `plans/review-work-p6-c1-exec-plan-link-audit-s24.md` (both pre-existing, untouched by this task).
**Checker:** `scripts/check_relative_links.py`, sha256 `889a3ee37d7caacb31b90aca98cf19bccf9386fa12a9b1e645731a07c9c173e6`, Python 3.11.2.
**Interpretation of `--strict`:** warnings count as failures; exit 2 means "broken links present, or warnings present under --strict" (docstring of the script).

## 1. Exact command

```bash
python3 scripts/check_relative_links.py --root . --strict
```

Run from `/home/node/work/memdio` with stdout+stderr redirected to `/home/node/tmp/opencode/link-strict-live-s25.txt` (scratch). No other flags were used.

## 2. Exit code and header output (verbatim)

```text
Scanned 2389 Markdown files, 890 relative link(s).
OK=531  WARN=0  FAIL=359
BROKEN:
```

**Exit code: 2** (gate not clean).

**Confirmation run** (same command, 2026-12-17T11:34:31Z, output `/home/node/tmp/opencode/link-strict-live-s25b.txt`): `Scanned 2394 Markdown files, 890 relative link(s). OK=531 WARN=0 FAIL=359`, exit 2. The scanned-file count rises with concurrent plan writes; the link totals are byte-for-byte identical, confirming the result is stable.

## 3. Counts

| Metric | Value |
|---|---:|
| Markdown files scanned | 2389 |
| Relative links/images checked | 890 |
| OK | 531 |
| WARN | 0 |
| FAIL | 359 |
| Broken lines in output | 359 |
| Unique missing targets | 88 |
| Exit code | 2 |

`OK + WARN + FAIL = 531 + 0 + 359 = 890` ✓ (matches the checked-link total).
There are **0 WARNs**: no link currently points into `docs/history/legacy-plans/`, the directory that the checker downgrades to WARN.

## 4. Live vs snapshot breakdown

| Location class | FAILs |
|---|---:|
| Live tree (outside `phase5-results/…/tree/`) | **101** |
| `phase5-results/source-snapshot-final-s24/tree/plans` | 86 |
| `phase5-results/source-snapshot-s24/tree/plans` | 86 |
| `…/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/plans` (nested copy) | 86 |
| **Total** | **359** |

101 + 86 + 86 + 86 = 359 ✓. The 258 snapshot FAILs are verbatim copies of the same historical broken links inside the three preserved source trees; they are not independent breakage.

## 5. Live per-file FAIL counts (101 total)

| File | FAILs |
|---|---:|
| `plans/e6-verify-completion.md` | 29 |
| `plans/release-cut-workflow.md` | 25 |
| `plans/work-p5-master-evidence-index-s24.md` | 15 |
| `plans/phase3-wheel-matrix.md` | 14 |
| `plans/e6-acceptance-checklist.md` | 9 |
| `plans/phase3-linux-targets.md` | 4 |
| `plans/phase3-abi3-decision.md` | 3 |
| `plans/phase3-remote-runbook-mac.md` | 2 |
| **Total** | **101** |

## 6. Nature of the missing targets

- 88 unique missing targets; **84 of 88** resolve into a `.cao-tasks/20261205-phase0-resume/` path. That directory is git-ignored / never tracked, so the targets are absent in the live tree and absent identically in each snapshot tree.
- Top single target: `.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` — 26 live references, 17 per snapshot tree.
- No new failure class appeared: every live target is either the historical `.cao-tasks/` set or a sibling `phase5-results/…` evidence path.

## 7. Trend (same checker, same `--strict` flags)

| Run | HEAD | Files scanned | Links | OK | WARN | FAIL | Exit |
|---|---|---:|---:|---:|---:|---:|---:|
| s23 baseline | (pre-s24) | 392 | 218 | 132 | 0 | 86 | 2 |
| s24 recheck | (pre-s24) | 892 | 436 | 264 | 0 | 172 | 2 |
| s24 live2 | `64fae9b`-era | 2016 | 872 | 528 | 0 | 344 | 2 |
| s24 live3 | `2ec4c70` | 2062 | 890 | 531 | 0 | 359 | 2 |
| **s25 live (this run)** | **`e1b9066`** | **2389** | **890** | **531** | **0** | **359** | **2** |

+327 Markdown files versus live3 with **identical** link/OK/WARN/FAIL totals: the files added since s24 contribute no relative links (worker reports and review notes writing prose, not links). The link picture is therefore unchanged at the same 359 FAILs / 88 unique targets.

## 8. Conclusion

- Strict gate remains **blocked**: exit 2, `FAIL=359`, `WARN=0`.
- Live failure surface is **101**; the remaining **258** are duplicate copies inside three preserved snapshot trees.
- Fixing the gate requires resolving the historical `.cao-tasks/20261205-phase0-resume/` references (84 of 88 unique targets), which is a documentation-content decision outside this read-only check.
- No docs or plans were edited by this task; the only file written is this report.

## 9. Files

| Path | Status |
|---|---|
| `plans/work-p6-link-check-live-s25.md` | created (this report) |
| `/home/node/tmp/opencode/link-strict-live-s25b.txt` | scratch confirmation output |
| `/home/node/tmp/opencode/link-strict-live-s25.txt` | scratch full output (362 lines) |