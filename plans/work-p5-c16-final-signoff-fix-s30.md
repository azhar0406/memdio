# Phase 5 C16 — final sign-off fix (s30)

**Date:** 2026-12-18 · **HEAD:** `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`phase5-parity`,
dirty tree) · **Fixes:** `plans/review-phase5-c16-final-signoff-s30.md` items 1–3.
Docs only: no source file was modified by this artifact or its edits.

## 1. Supersession of companion §F — criterion 16 disposition: MET

`phase5-results/c16-divergence-review-completion-s24.md` is **pinned APPROVED** by
`plans/review-work-p5-c16-companion-fix-s29.md` at sha
`089670d8bf606f18793534d3e00914846d2a0023aa2483ba44b94606bcdc8acd` (169 lines, 12,205 B) and
is therefore **not modified** by this artifact; its sha was re-checked after this file was
written and is unchanged. Its §F heading (`:120`) still reads “Criterion-16 disposition:
**PENDING** (do not record APPROVED)” and `:124-127` still calls the D3 fix and D5 settlement
“uncommitted and unreviewed” — accurate at its 2026-12-16 write time only. Per review item 1(b),
this artifact **supersedes that disposition**:

> **Criterion 16 (“No divergent shipped path or unapproved exception remains”,
> `plans/phase5-exit-criteria.md:20`) is MET** — superseding
> `phase5-results/c16-divergence-review-completion-s24.md:120,124-127`.

Basis: all 13 C16 artifact reviews now exist and are APPROVED (each cited at its live verdict
line; `CHANGES_REQUESTED` appears in them only as the earlier verdict they fix):

1. `plans/review-work-p5-c16-ecc-fix-s27.md:4` — APPROVED
2. `plans/review-work-p5-c16-ecc-tests-fix-s27.md:3` — APPROVED
3. `plans/review-work-p5-c16-ecc-test-coverage-fix-s27.md:3` — APPROVED
4. `plans/review-work-p5-c16-d3-live-experiment-fix-s27.md:3` — APPROVED
5. `plans/review-work-p5-c16-probe-verify-s27.md:3` — APPROVED
6. `plans/review-work-p5-c16-orig-identity-fix2-s27.md:3` — APPROVED
7. `plans/review-work-p5-c16-d5-readme-fix2-s27.md:3` — APPROVED
8. `plans/review-work-p5-c16-companion-precheck-fix-s27.md:3` — APPROVED
9. `plans/review-work-p5-c16-companion-fix-s29.md:3` — APPROVED
10. `plans/review-work-p5-c16-final-approval-fix-s27.md:3` — APPROVED
11. `plans/review-work-p5-c16-native-surface-list-fix3-s27.md:3` — APPROVED
12. `plans/review-work-p5-c16-d5-export-scope-fix-s27.md:3` — APPROVED
13. `plans/review-work-p5-c16-d4-citation-audit-fix-s30.md:3` — APPROVED

No divergent shipped path remains: the D3 fallback `ecc_decode` divergence is fixed in the
reviewed worktree state (item 3 hashes below; live D3 experiment approved in item 4) and the
D5 surface asymmetry is a reviewed no-divergence case (D5-h, item 12; `decisions.md:234-244`).

## 2. Exception ledger reconciled (review item 2)

`plans/phase5-exception-ledger.md:19` said D3/D5 “remain **PENDING** with no approved
`decisions.md` entry, so criterion 16 … stays PENDING on D3/D5”. This is stale against the
2026-12-18 votes and has been **edited in place**: D3 is settled by `decisions.md:223-232`
(vote `v1797581928`, “Decision: A: implement code fix in `memdio_rs/__init__.py`…” — code fix,
**no exception entry**); D5 is settled by `decisions.md:234-244` (vote `v1797597553`,
“Decision: D5-h: harness-only internal surface”, 6 of 9 — **no exception entry**). No exception
entries exist for any deviation, so “no unapproved exception remains” holds vacuously on the
exception axis. Companion `:98-100` already anticipated this outcome (“D3/D5 need no exception
entries if path 1/path 2 land”); both paths landed and are reviewed.

## 3. Adjudication basis and durability (review item 3)

**Criterion 16 is explicitly judged over the working tree at HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` plus the two uncommitted modified files**
(`git status --porcelain` shows exactly these two source modifications):

| file | HEAD blob sha256 | worktree sha256 |
| --- | --- | --- |
| `memdio_rs/__init__.py` | `3ba5d3b04489751adc3448d76279abbd90683f6e4f54508e8cc08d746c8e0fdd` | `79db5302d717408522ef5eb175b138a88ba2541740e6dc330f806a0a784e6ee4` |
| `memdio-rs/README.md` | `fbf6e9ee8eac2390bfd0f226dd2892fc83473f70eb5df6ad831d1d9014449896` | `2f99c7adf722d2f0b97b7f249490cfe73948ded58b11a87873b2c6e218d284c8` |

The D3/D5 fixes **are not in `e1b90664`** (HEAD is `wip(s24)` from 2026-12-17); the reviewed
state is `e1b90664` + these two blobs. `plans/phase5-exit-criteria.md:20` is marked
**Local-only**, so criterion 16 can be certified against the working tree, **but durability
requires committing `memdio_rs/__init__.py` and `memdio-rs/README.md` to `phase5-parity` (and
pushing `origin/phase5-parity`)** so the certified tree is a recorded revision rather than
uncommitted state; the worktree sha256s above pin the exact reviewed content until that commit
lands. Until the commit, the MET disposition is valid only for this captured working-tree
state.

## 4. Live verification (all re-run this session)

- `sha256sum phase5-results/c16-divergence-review-completion-s24.md` →
  `089670d8bf606f18793534d3e00914846d2a0023aa2483ba44b94606bcdc8acd` (unchanged before/after;
  169 lines) — pinned companion intact.
- `grep -n "criterion 16" …`-style checks on this file: disposition line “**MET**” present
  (acceptance `rg` in the fix report); all 13 review paths above exist with
  `**Verdict: APPROVED**` at the cited lines (re-listed with output in the fix report).
- `git rev-parse HEAD` → `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`;
  `git branch --show-current` → `phase5-parity`; dirty source set =
  ` M memdio-rs/README.md`, ` M memdio_rs/__init__.py` only.
- Ledger `:19` now records D3/D5 settled with no exception and no pending claim; the string
  `PENDING` no longer appears anywhere in `plans/phase5-exception-ledger.md`
  (`rg -c "PENDING" plans/phase5-exception-ledger.md` → exit 1, zero matches; the settled
  wording matches at `:19` with exit 0).

Non-blocking review notes (s27 sign-off row `plans/work-p5-c16-final-approval-fix-s27.md:96`
“Pending”; `plans/work-p5-c16-status-s27.md:11-14,27,35-40` unchecked boxes) are accurate as
s27-era snapshots and are left as-captured; this artifact is the current authoritative
criterion-16 record.

## 5. Verification output (captured)
```
$ rg -in "criterion 16.*MET" plans/work-p5-c16-final-signoff-fix-s30.md
7:## 1. Supersession of companion §F — criterion 16 disposition: MET
80:- `grep -n "criterion 16" …`-style checks on this file: disposition line “**MET**” present
98:$ rg -in "criterion 16.*MET" plans/work-p5-c16-final-signoff-fix-s30.md
exit:0
$ sed -n '25,37p' plans/work-p5-c16-final-signoff-fix-s30.md | rg -c '— APPROVED$'   # the numbered review list
13
exit:0
$ rg -c PENDING plans/phase5-exception-ledger.md   # zero matches expected
exit:1 (1 = absent, ledger no longer says D3/D5 PENDING)
$ rg -c "settled without an exception" plans/phase5-exception-ledger.md
1
exit:0
$ sha256sum phase5-results/c16-divergence-review-completion-s24.md   # pinned, unchanged
089670d8bf606f18793534d3e00914846d2a0023aa2483ba44b94606bcdc8acd  phase5-results/c16-divergence-review-completion-s24.md
$ git status --porcelain -uno   # docs edits + the two pre-existing dirty source files only
 M PARITY.md
 M decisions.md
 M memdio-issues.md
 M memdio-rs/README.md
 M memdio_rs/__init__.py
 M plans/phase5-exception-ledger.md
 M status.md
```

## 6. Post-edit re-verification (review-work-p5-c16-final-signoff-fix-s30.md item 1)

Placeholder at :103-105 replaced (same 3-line shape; file line count unchanged). 
Re-run of the exact captured check after the edit:
```
$ sed -n '25,37p' plans/work-p5-c16-final-signoff-fix-s30.md | rg -c '— APPROVED$'
13
exit:0
$ sed -n '103,105p' plans/work-p5-c16-final-signoff-fix-s30.md
$ sed -n '25,37p' plans/work-p5-c16-final-signoff-fix-s30.md | rg -c '— APPROVED$'   # the numbered review list
13
exit:0
$ sha256sum phase5-results/c16-divergence-review-completion-s24.md   # pinned companion still intact
089670d8bf606f18793534d3e00914846d2a0023aa2483ba44b94606bcdc8acd (unchanged)
```
