# Phase 6 C1 — FINAL STATE after fix2: R1–R7 all resolved; remaining = reviews + user gates

**Task:** verify the seven residual items (R1–R7) of
`plans/phase6-c1-latest-status-fix-s27.md` against
`plans/phase6-c1-execution-plan-draft-fix2-s27.md` and live facts; write the
final state with remaining items. **Mode:** planning/read-only — this file is
the only repo write (plus the read-only checker capture under the approved
scratch root); no source/doc edits, no moves, no stage/commit, no benchmark.
**Capture:** 2026-12-18 ~09:55Z · branch `phase5-parity` · HEAD `e1b9066`.

**Identities verified at write time:**

| Artifact | Size / mtime | SHA-256 |
|---|---|---|
| `plans/phase6-c1-latest-status-fix-s27.md` (R1–R7 source) | 12,317 B / 09:19:55Z | `e1c1c37ce8529cb3bc00bf38b225e292ac69387afd2260a2ddee01f0b46ee9e2` |
| `plans/phase6-c1-execution-plan-draft-fix2-s27.md` | 45,765 B / 09:39:23Z | `0c80d88a14d4f7b03bfc1e2ba665ec6a12c313dc886d5387212e03a4b8950918` |

## 1. R1–R7 — each item verified against fix2 text + live tree

| ID | Fix2 resolution location | Verification result |
|---|---|---|
| **R1** stale baseline row | §5.1 (rows + pinned-hash table), §5.1.1 | **RESOLVED.** §5.1 keeps 7,264 and adds 7,310 and 7,333 rows. All six pinned capture hashes re-hashed live and match: `c1-fix-s27/live.{out,json}` = `46c1e302…`/`9478f6e0…`, `c1-latest-s27/live.{out,json}` = `5eef0096…`/`674b009c…`, `c1-fix2-s27/live.{out,json}` = `6d539786…`/`f2a8a4ba…`. A fresh strict re-run **now** (this task, `/home/node/tmp/opencode/c1-final-s27/`, json `e6877133…`, out `11e9e9da…`) reads **7,370 / 891 / 531 / 0 / 360 / exit 2** with the finding set **identical** (0 added, 0 removed) — exactly the "counters drift, findings frozen" statement of §5.1.1 item 2. |
| **R2** 890→891 / 359→360 | §5.1.2 reconciliation table + bullets | **RESOLVED and live-reconfirmed.** Fresh-JSON split (paths normalized): **102 live + 258 snapshot = 360**, snapshot roots = `source-snapshot-s24/tree` 86 + `source-snapshot-final-s24/tree` 86 + nested 86; the two typo records are exactly `plans/work-p6-merge-map-check-j-s26.md:46` and `plans/phase3-linux-targets.md:320` (same `phase3-wheel极matrix.md` target string; both lines read live). `ok` 531, `warn` 0 unchanged; distinct-targets 22 / unique-resolved 88 stand (finding set identical to the fix2 capture). |
| **R3** unexecutable per-target-`ok` claim | Step 7 item 3 (`:266-295`) | **RESOLVED.** Rewritten as the three-part JSON-equivalent proof: (a) `[ -e ]` loop exits 0; (b) post `ok` = pre + 6, `warn` 0, `fail` unchanged; (c) no `docs/README.md`/six-target record in `broken`/`warnings`. Matches the checker's actual JSON surface (`scripts/check_relative_links.py:257-270` emits aggregates + the two arrays only). |
| **R4** delta-only `docs/` assertion | §5.2 helper (`:538-566`) | **RESOLVED.** Helper asserts absolutely over `after` (`docs/` findings == ∅), adds `after_raw['warn'] == 0` and `after_raw['fail'] == before_raw['fail']`, reads both JSONs via `C1_SCRATCH`, and prints `before - after` repairs "log only, not an acceptance rule". The extracted helper body passes `ast.parse` (compiles). |
| **R5** scratch root | §5.1 command block + §5.2 | **RESOLVED.** Both use `C1_SCRATCH=/home/node/tmp/opencode/c1-exec-<UTC>`; `grep '/tmp/opencode' plans/phase6-c1-execution-plan-draft-fix2-s27.md` returns **no** non-`/home/node` occurrence — no bare `/tmp/opencode` remains. |
| **R6** stale §2 anchor | §2 heading `:113` + re-verification paragraph | **RESOLVED.** Heading reads "verified 2026-12-17T10:25Z; re-verified 2026-12-18T09:34Z at `e1b9066`"; the Branch/HEAD row carries both commits (`97c5c8ca…` then `e1b9066…`). I re-checked the re-verification claims live: root `README.md` 353 L / 13,663 B / sha `0ecf3e35…` with 1 external URL and 0 relative targets; `docs/README.md` absent; `docs/history/legacy-plans/` absent; `plans/README.md` absent; `git status --porcelain -- docs/` empty; `docs/releases/phase0/` clean; `.cao-tasks/` holds only `verification/`; the four §2.1 identities re-hashed — 67 L `325c190d…`/blob `405fb63e…`, 77 L `0f373caa…`/`10028c2b…`, 1,162 L `1990a375…`/`a02113c6…`, 89 L `83f0301e…`/`a5b792a1…` — all match. **No drift.** |
| **R7** unreviewed normative source | §0 provenance bullet + §7 item 1 hard gate + corrected §3 ranges | **RESOLVED as a gate; the gate itself remains OPEN.** `work-phase6-c1-readme-ref-inventory-fix2-s24.md` = 625 L / 34,616 B (exact) and is still cited by **zero** `plans/review-*` files. Its cited ranges are exact: §4 draft fence `:248-267` (```markdown … ```), §6 `:374-515` with executable fence `:386-489` (```bash … ```), §8 `:531-585` with staging script `:541-581`. Predecessor verdict **CHANGES_REQUESTED** confirmed at `review-phase6-c1-readme-ref-inventory-s24.md:3`. Related attributions also verified: `review-phase6-c1-prep-s23.md:9` and `phase6-c1-execution-checklist-s24.md:109,143` carry the "337 files / OK=132 FAIL=86" review-era figures; `work-p6-readiness-s26.md:76` is the single misattribution fix2 corrects; `work-p6-c1-exec-draft-check-h-s26.md:82-88` corroborates; the checklist's stale line 7 ("Review verdict = CHANGES_REQUESTED") and the APPROVED `review-p6-c1-execution-checklist-s24.md:25` gate-figures line both confirmed. |

**Verdict on the seven items: all seven are genuinely resolved in fix2 — no new
mismatches found.** The only factual movements since fix2 was written are the
expected scanned-file drift (7,333 → 7,370, concurrent `plans/` writes; findings
unchanged), which the time-scoped wording of §5.1 explicitly anticipates.

## 2. Remaining items (the final state)

1. **fix2 is UNREVIEWED.** No `plans/review-*` file cites
   `phase6-c1-execution-plan-draft-fix2-s27.md` (confirmed by grep), and
   `review-phase6-c1-latest-status-fix-s27.md` does not exist either. Next
   review task: review fix2 → its verdict governs whether R1–R7 closure is accepted.
2. **R7 hard gate OPEN (independent of any fix2 verdict):** Steps 2–5 cannot run
   until an APPROVED review of `work-phase6-c1-readme-ref-inventory-fix2-s24.md`
   §§4–8 (naming revision/hash) exists, or the procedure is inlined into the plan
   and approved with it.
3. **User approvals outstanding (§7):** approve execution of C1; separately
   approve staging/commit after execution evidence is reviewed; no push/tag/release.
4. **Strict global gate stays BLOCKED at 360 = 102 live + 86×3 snapshot**
   (pre-existing, not C1's to repair); C1 acceptance remains the delta rule of
   §5.2, reported alongside the outstanding failures. Any relaxation is a
   separate governance decision.
5. **Refresh-before-execution rule stands:** the re-capture at this final-state
   pass read 7,370 scanned files (up from 7,333) with identical findings; the
   execution run must re-capture fresh and re-assert the 891/531/0/360 columns
   at move time.

## 3. Files

| Path | Status |
|---|---|
| `plans/phase6-c1-final-state-s27.md` | created (this report; only repo write) |
| `plans/phase6-c1-execution-plan-draft-fix2-s27.md`, `plans/phase6-c1-latest-status-fix-s27.md` | read only (identities above) |
| `/home/node/tmp/opencode/c1-final-s27/c1-before.{json,out}` | new read-only checker capture (`e6877133…` / `11e9e9da…`) |
| all cited plans/reviews/scripts/evidence | read only |
