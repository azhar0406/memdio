# P5-C14-EVIDENCE-VERIFY-CF-S26 — c14-phase4-schema-fixture.json (9,403 B / 275 LF / 276 splitlines / `8828a0f0`), live (2nd pass)

**Capture cutoff: 2026-12-17 19:46:45Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark. Repo `phase5-parity` @ `e1b9066412d4…`. **Second full pass** (first: CB at 19:21:15Z,
reported 19:22:07Z) — byte-identical.

## 1. Requested identity — all four count claims VERIFIED

`phase5-results/c14-phase4-schema-fixture.json`:

| Claim | Live at 19:46:45Z | Verdict |
|---|---|---|
| **9,403 B** | `stat -c %s` = **9,403** (double read) | **VERIFIED** |
| **275 LF** | `tr -cd '\n' \| wc -c` = **275**; `wc -l` = **275** (×2) | **VERIFIED** |
| **276 splitlines** | `awk END{NR}` = **276**; Python `.splitlines()` = **276** | **VERIFIED** |
| sha `8828a0f0` | `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` (64-hex) | **VERIFIED** |
| Git | `git ls-files` is not plumbing — 1 path; `git status --porcelain`-style guard: `git status --porcelain` empty; `git show`-blob sha = same sha | tracked, clean, **HEAD-identical** |
| mtime | **2026-12-16 18:47:20Z** — evening batch (2 min after c9–c15), unchanged | frozen |

The 275/276 asymmetry re-confirmed: final byte is **`}`** with no trailing newline — 275 LF bytes, 276 logical
lines. The task's own "275 LF / 276 splitlines" phrasing matches the corrected framing that the 18:48:02Z CR
demanded (and whose numbers independently matched mine at the CB pass).

## 2. Content re-check

`json.load` OK; `criterion = 14`, `"overall": "PASS"`, `fixtures` list length **4** (the four Phase-4 schema
fixtures), plus `cli_subcommand_check` (verdict PASS, `has_aggregate_subcommand: False`, 10 options listed —
re-verified at CB). `INDEX:24`'s "Seven checks from exit-criteria item 14" shape is consistent with the JSON's
distribution of checks.

## 3. Review state — static since the CB capture

Broad `.*c14` net: **16 APPROVED / 15 CHANGES_REQUESTED**, 0 BLOCKED — identical to 19:21:15Z. Newest verdicts
unchanged: 18:48:02 CR ev-c14-identity (termination wording, superseded by this framing), 19:19:13 CR
index-c14-row (row-fix report self-contradiction), **19:20:00 APPROVED c14-count-fix** (independently re-verifying
the 4-fixtures→24-paths / 129,532 B counts and the git edge cases). Census 19:46:32→cutoff: quiet.

## 4. Verdict

**All four requested facts verify exactly for the second time — 9,403 B, 275 LF bytes, 276 splitlines,
`8828a0f0…defcb` — tracked, porcelain-clean, byte-identical to HEAD, frozen at 2026-12-16 18:47:20Z, with valid
JSON carrying its own `"overall": "PASS"` self-verdict.** C14's review field is frozen at 16/15 under a newest
APPROVED (19:20:00Z); its only open item is the index-row fix report's self-contradictory verdict line (CR
19:19:13Z), an editorial cleanup, not an evidence defect.
