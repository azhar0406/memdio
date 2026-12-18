# P5-C14-EVIDENCE-VERIFY-CB-S26 — c14-phase4-schema-fixture.json (9,403 B / 275 LF / 276 splitlines / `8828a0f0`), live

**Capture cutoff: 2026-12-17 19:21:39Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark. Repo `phase5-parity` @ `e1b9066412d4…`.

## 1. Requested identity — all four count claims VERIFIED

`phase5-results/c14-phase4-schema-fixture.json`:

| Claim | Live at 19:21:15Z | Verdict |
|---|---|---|
| **9,403 B** | `stat -c %s` = **9,403** | **VERIFIED** |
| **275 LF** | `tr -cd '\n' \| wc -c` = **275**; `wc -l` = **275** | **VERIFIED** |
| **276 splitlines** | `awk END{NR}` = **276**; Python `.splitlines()` = **276** | **VERIFIED** |
| sha `8828a0f0` | `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` | **VERIFIED**, 64-hex |
| Git | tracked (1 path), `git status --porcelain`-empty, `git show HEAD:<path> \| sha256sum` = same sha | tracked, clean, HEAD-identical |
| mtime | **2026-12-16 18:47:20Z** — yesterday, same evening batch family as c9–c15 (2 min after them) | frozen |

The **275/276 asymmetry is real and explained**: the final byte is **`}`** with no trailing LF (last content
`"overall": "PASS"` then `}`), so there are 275 newline characters but 276 logical lines. This exact nuance is
what **18:48:02 CHANGES_REQUESTED `review-work-p5-ev-c14-identity-s26.md`** hammered: it demanded removing the
"LF-terminated" wording from its source report ("final byte `}`, no following `\n`; 275 LF bytes; `splitlines()`
returns 276") — the reviewer's independent numbers **reproduce my live measurements line for line**. The task's
own phrasing ("275 LF/276 splitlines") shows the corrected framing.

## 2. Content: valid JSON, self-verdict PASS

Parses cleanly (`json.load` OK); 5 top-level keys — `criterion: 14`, `plan: plans/phase5-exit-criteria.md`,
`cli_subcommand_check` (with `has_aggregate_subcommand`, `invocation`, `options_listed`, `verdict`), `fixtures`,
and **`"overall": "PASS"`** as the closing key. `INDEX:24` row 14 requires "Seven checks from exit-criteria item
14" inside a proper JSON fixture — structure matches that shape (checks distributed under
`cli_subcommand_check`/`fixtures`).

## 3. Review state: 31 files, latest verdicts straddle the capture

**16 APPROVED / 15 CHANGES_REQUESTED**, 0 BLOCKED. Around the capture: 17:38:23 AP dirs · **18:48:02 CR**
ev-c14-identity (the termination-wording fix above) · **19:19:13 CR** `index-c14-row` (its report's header
verdict self-contradicts — top line says the row matches, body then revises; needs a row-level verdict revision)
· **19:20:00 APPROVED `review-work-p5-c14-count-fix-s26.md` — newest C14 verdict**: independently re-verified
the spec counts (4 named fixtures → 4 aggregates + 20 round docs = 24 paths; 24/24 on disk, 24/24 tracked,
129,532 B total; and two documented invalid-command behaviors, `--error-unmatch -q` → 129, pathspec union → 461).
Census 19:20:58→cutoff: quiet.

## 4. Verdict

**All four requested facts verify exactly at 19:21:15Z — 9,403 B, 275 LF bytes, 276 splitlines, `8828a0f0…defcb`
— tracked, porcelain-clean, byte-identical to HEAD, mtime-frozen since 2026-12-16 18:47:20Z — and the fixture's
own `"overall": "PASS"` records its self-verdict.** The 275-vs-276 line-count subtlety is now a settled fact
(matched independently by the 18:48:02Z reviewer); C14's open items are two report-level fixes (the terminated
wording already superseded, and the index-row report's contradictory verdict line), with the newest verdict on
C14 an APPROVED count-check at 19:20:00Z.
