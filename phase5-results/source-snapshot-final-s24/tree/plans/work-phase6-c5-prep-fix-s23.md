# WORK — PHASE6-C5-PREP-FIX (session 23)

**Task:** address every blocker in `plans/review-phase6-c5-prep-s23.md` by editing
`plans/phase6-c5-prep-s23.md` only; explicit per-file manifest, actual C1–C4 coverage + contingent
C2, complete rewrite inventory incl. the 10 sibling links, fail-closed checks, absolute strict gate,
summary path/ownership reconciliation. **No moves executed.**
**Date:** 2026-12-17 ~03:35–03:45Z · **Branch:** `phase5-parity` @ `64fae9b`.

## Blocker → resolution

| # | review blocker | what the revised `plans/phase6-c5-prep-s23.md` now contains |
|---|---|---|
| 1 | manifest must be explicit, no wildcards, protect active plans, untracked, collisions | §2 table: **160 rows**, one per file, `source → destination | scope | tracked | dirty | lines | sha256`; generation no longer uses the exclusion `find`. §2.1 reconciles with C3's 203-row snapshot: **43 removed, 0 added**, broken down by protection class (27 `phase5-*`, 1 `phase9-*`, 3 Phase 6 control docs, 12 session-23 work/review files). §2.2 untracked (9 files), §2.3 collision rule (stop; no renames), §2.5 change control (new review required). §3 lists the **94 protected live files** with reason class and whether C3's snapshot had them. |
| 2 | record must come from actual completed work, all chunks, contingent C2 | §4 C1 (4 moves + `docs/README.md`, actual state "not executed", frozen hashes), §5 C2 contingent (GEMINI / memdio-issues / README; only option B yields a row, decision-gated), §6 C4 (no moves; live markers still present), §2 C3. §9 requires C3's per-file execution log `/tmp/opencode/c3-executed-moves.tsv` and a three-way comparison; actual dates only. |
| 3 | inventory every rewrite incl. 10 sibling links | §7: **69 rows** — 57 R1 `../`→`../../`, **10 R2 sibling** (`phase-plan.md` / `phase-plan-r5.md` from `phase3-linux-targets.md:9,372`, `phase3-wheel-matrix.md:3×2,21,61`, `release-cut-workflow.md:3,14,19,57`), 1 R3 inbound (`phase6-docs-consolidation-plan.md:300`), 1 R4 typo (`phase3-linux-targets.md:320`). §7.3: C1 and C2 need **0** link rewrites (verified: no relative links in the four C1 sources, no Markdown links to them or to `memdio-issues.md`). §7.5 non-link text audit. |
| 4 | replace count/regex with fail-closed set/content checks | §10 V1–V7: exact grammar parser + two-way set equality + duplicate/wildcard rejection (V1); five-source move inventory incl. staged, unstaged, committed renames and untracked filesystem moves (V2); sha256 equality or **exact inverse-rewrite reconstruction** with difflib line proof (V3); rewrite identity + resolvability and zero-remaining counts (V4); pre/post broken-link **identity** comparison (V5); summary content (V6); tree hygiene (V7). `git status | grep R | wc -l` and the `.*` regex are gone. |
| 5 | absolute gate + summary path/ownership | §11: `check_relative_links.py --root . --strict` must be **exit 0, FAIL=0, WARN=0**; no delta language; gate blocked until the C6 `.cao-tasks` skip policy + C3 typo/repoints land. §12: governing summary = `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` (execution-plan path and C5's declared file set); the existing flat `plans/archive/CONSOLIDATION-SUMMARY.md` (2 453 B, 11 catalogued rows) is preserved byte-for-byte and carried forward; ownership C5-only. |

Cross-references added: `plans/phase6-c3-prep-s23.md` (§2.1–§4) and
`plans/review-phase6-c3-prep-s23.md` (items 1,3,4,6,7 adopted), plus
`plans/review-phase6-execution-plan-s23.md`, `plans/phase6-link-fix-plan-s23.md`,
`plans/phase6-link-checker-audit-s23.md`.

## Verification performed (read-only)

```
plans/*.md at freeze:                 254 files (git ls-files + status)
protected live:                        94  (phase-plan.md, phase-plan-r5.md, phase6-* control,
                                            all phase5-*, phase9-*, session-23 work/review, audit inputs)
frozen C3 move set:                   160  (203 c3-snapshot minus 43 protected; 0 additions)
untracked inside the move set:          9
dirty (M) inside the move set:          0
frozen table re-parsed vs live tree:  160 rows, 0 sha256/line/name mismatches
rewrite rows:                          69  (57 R1 + 10 R2 + 1 R3 + 1 R4), fresh-set equality: true
reachable destinations already exist:   0
doc size:                             751 lines
```

No file was moved; no `git add/commit/checkout/restore/stash/clean/switch/mv` was run. The only
edited file is `plans/phase6-c5-prep-s23.md` (rewritten in place); this report is the second file.

## Open conditions recorded in the plan (not blockers to this fix)

- C5 cannot sign off until C1–C4 actuals exist, C2 decisions are recorded, and the strict link gate
  can reach exit 0 (depends on the C6 skip policy and the typo/repoints).
- Any content change to a frozen row before execution invalidates its hash → re-approval (§2.5);
  this is deliberate and fail-closed.
- If the supervisor prefers the flat summary path, the execution plan's C5 file set must be changed
  before C5 writes it (§12).
