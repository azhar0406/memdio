# WORK — PHASE6-C4-PREP-FIX (session 23)

**Task:** clear every required change in `plans/review-phase6-c4-prep-s23.md` (both review rounds) by
editing `plans/phase6-c4-prep-s23.md` only; do not edit source docs; write this file.
**Date:** 2026-12-17, ~03:45–04:10Z · **Branch:** `phase5-parity` @ `64fae9b`.
**Mode:** read-only outside the two files named here. No git mutating command was run
(no add/commit/checkout/restore/stash/clean/switch/mv).

## Blocker → resolution

| # | review finding | resolution now in `plans/phase6-c4-prep-s23.md` |
|---|---|---|
| 1 | in-place D5 edit conflicts with the no-rewrite/addendum policy | §1.1 resolves the governing text: `plans/phase6-ops-docs.md` **L101** ("Historical docs are never rewritten. Append dated addenda or supersession banners") and **L126** ("The phase-plan needs a dated supersession addendum, **not a rewrite**"). The review cites "§4.3"; L126 is §4 findings item 6 — recorded, with the operative sentence quoted. §1.3 is one **dated supersession block**, inserted after the Phase 0 table's last row (L57, before the heading at L59); the historical rows are untouched. §1.4 proposes the execution-plan amendment (row 9 wording + §3 check 2) and §1.5 the required approval record. |
| 2 | canonical stale-claim check cannot pass verbatim | §2: the recheck's "corrected sentence" is itself stale (wrong anchor L50 vs L55; false "copies remain" clause). Resolution: the addendum supersedes that clause; the recheck entry is amended by an **independent owner** (plan owner/C5), never by C4 on its own verification source; until then a mapping-decision reference is required. §3 replaces the heading grep with a fail-closed validator (P1–P8, exit 0/1/2). |
| 3 | historical evidence citation not qualified | §5: `d5-deletion-readiness-20261211.md` is **absent from this checkout** and is explicitly marked an *unavailable historical citation*; preserved evidence is `status.md:159` and `plans/stale-claims-recheck.md` §4. `decisions.md` **D-006** (L44–47) is quoted accurately: 9 superseded root artifacts were **moved, not deleted**; it does **not** authorise the D5 deletion (that row is `destructive`/`user-only` in `phase-plan.md` L63). No D5-specific decision id exists — recorded as a gap, not invented. |
| 4a | only the table row handled; `:63`/`:86` still contradict | §1.2/§2.1 inventory **all four** D5-bearing lines (55, 63, 75, 86), typed (assertion / pending action / conditional / work-order); the addendum names every one; no "D5 resolved" claim rests on one grep. Counts corrected: `grep -n 'READY, NOT DELETED'` = 1; `grep -nw 'D5'` = 4; plain `grep -n 'D5'` = 6 because L64/L87 say "**MD5** recapture". |
| 4b | heading grep, not real predicates; no error/absence split | §3 validator: P1 per-file absence (`os.path.lexists`, an `OSError` is exit 2, never "absent"), P2 task-dir absence, P3 history preserved exactly once, P4 exactly one dated addendum containing all required elements, P5 exactly four D5-bearing lines identified **by content** (line numbers shift on insert), P6 recheck amended **or** mapping decision recorded, P7 no unqualified "copies remain", P8 traceability. |
| 4c | row 10 no-op not qualified; all matches needed | §4: **three** occurrences of "11 live" (L75 ×2, L98 ×1) plus the L17 membership line; disposition is a **proposed** BUMP, historical quotes preserved, pre/post move paths and C3-only ownership stated; §4.3 gives an exact executable check (verified below). |
| 4d | C4 scope understated; checks without exits | §6 separates this two-row prep from the wider C4 contract (any kept-live stale doc; never `README.md`/archived; deps C1,C2,C3), assigns or defers all 16 other ACTIVE recheck entries with gate impact, and records the true current exits — including the strict link gate **exit 2, FAIL=86**. |

Cross-references required by the task are present: `plans/review-phase6-c4-prep-s23.md` (both rounds),
`plans/phase6-execution-plan.md`, `plans/phase6-ops-docs.md`, `plans/stale-claims-recheck.md`,
`decisions.md`, `status.md`.

## Verification performed (all read-only)

| check | result |
|---|---|
| live anchors | `plans/phase-plan.md` L55 = the `READY, NOT DELETED` row; last Phase 0 table row L57; `## Blocked…` heading L59; D5 word lines {55,63,75,86} |
| validator, live tree (change not applied) | `RESULT: FAIL` (P4 ×12, P6, P8 ×3), **exit 1** — the pre-change tree cannot pass, so the check is not vacuous |
| validator, simulated applied state (`/tmp/opencode/c4sim`) | **`RESULT: PASS`, exit 0** (26 PASS lines) |
| drift injection: fifth D5 statement added | `FAIL P5 exactly four D5-bearing historical lines got=5`, exit 1 |
| drift injection: duplicate addendum | `FAIL P4 one addendum block count=2`, exit 1 |
| row 10 exact-count check (§4.3) | `[(75, 2), (98, 1)]`, corrected "**8** `.md` files" on L17/L75, "root now 8 `.md` files" on L98, AGENTS/GEMINI membership on L17 — passes |
| strict link gate | `python3 scripts/check_relative_links.py --root . --strict` → **exit 2**, `Scanned 370 Markdown files, 218 relative link(s). OK=132 WARN=0 FAIL=86` — recorded, not claimed green |
| files changed by this task | `plans/phase6-c4-prep-s23.md` (rewritten in place) and this report only |

## Still open (not blockers to this prep)

- Supervisor approvals in §9: addendum mechanism + exact text, widened C4 boundary, independent owner
  for the recheck amendment, row-10 owner cell `C4/C3` → `C3`.
- C4 cannot execute until those approvals are recorded; it also cannot claim the strict link gate
  green (85 vanished `.cao-tasks` targets + the `phase3-wheel极matrix.md` typo, owned by
  `plans/phase6-link-fix-plan-s23.md` and C6).
- No source document (`plans/phase-plan.md`, `plans/stale-claims-recheck.md`,
  `plans/phase6-execution-plan.md`) was edited.
