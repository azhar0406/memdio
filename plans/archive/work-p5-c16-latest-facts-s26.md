# P5-C16-LATEST-FACTS-S26 — C16 latest state claims (live verify)

**Task:** Verify, live and read-only, the criterion-16 latest-state claims in the current C16 reports
(`plans/work-p5-c16-latest-state-s26.md` and related s26/s25 records) against the live tree.
**Mode:** READ-ONLY. Only this report file was written. No source, test, evidence, review, plan,
decision, ledger, snapshot or Git state was edited; no Git-mutating command; no build/test/probe/
benchmark/network call. Reads used `nl`, `sed`, `cat`, `grep`, `find`, `stat`, `wc`, `sha256sum`,
`git ls-files/--error-unmatch/status/rev-parse/show`, `cmp` (in-memory).
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Verdict

**Every checked latest-state claim reproduces live.** C16 remains **PENDING / BLOCKED — not PASS, not
FAIL** — a hard Phase 5 exit blocker. The single evidence record (`c16-divergence-review.md`, 15,496 B,
`sha256=f8c77bdc…c1da`, byte-identical to HEAD) is truncated mid-§D5 with no final register or overall
verdict; no companion exists in `phase5-results/`; no user decision is recorded (`decisions.md` has 0
matches for C16/E7/E8); the exception ledger holds only E1–E5 (with E2 open) and no C16/ECC deviation
row; and the D3-ECC divergence is documented (L110) and OPEN. Closing C16 requires a technical
resolution of each open deviation, an authorized/reviewed companion, and user rulings — none an agent
can supply.

## 1. C16 is PENDING (`phase5-results/INDEX.md`)

| Claim | Live result | Match |
|---|---|:---:|
| Row 16: C16 **PENDING** ("Manual review… Needs rerun after source fixes land") | `:26` `| 16 | No divergent shipped path / exception | c16-divergence-review.md | **PENDING` | ✓ |
| C16 in "entirely missing" group | `:50` "Entirely missing (5): c5, c6, c7, c13, **c16**" | ✓ |
| C16 in "PENDING rerun after source fixes" group | `:55` "PENDING rerun …: c5, c6, c7, c9, **c16**" | ✓ |

## 2. Exactly one C16 evidence record

`ls phase5-results/c16-*` → **one** entry: `phase5-results/c16-divergence-review.md`. No other
`phase5-results/c16-*` record exists. (Many `plans/*c16*.md` plan/review files exist, but those are
not evidence-of-record.) ✓

## 3. Primary evidence identity (live-measured)

`phase5-results/c16-divergence-review.md`:

| Field | Claim | Live | Match |
|---|---|---|:---:|
| Size | 15,496 B | 15,496 B | ✓ |
| `wc -l` | 243 (1 unterminated line → 244 content lines) | 243 | ✓ |
| SHA-256 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` | `f8c77bdc…c1da` | ✓ |
| Git blob | (record) | `5c941869a5bed11544ccabb68090d2b9f5bef388` | — |
| Tracked & unmodified | yes | `git ls-files` returns it; empty `git status --porcelain` | ✓ |
| Byte-identical to HEAD blob | yes | `cmp` vs `git show HEAD:` → **IDENTICAL** | ✓ |
| Truncation | ends mid-§D5, last bytes `` `#[ `` (last byte `[`, no trailing newline) | confirmed via `tail -c | od -c` | ✓ |

## 4. Truncation position — no register, no verdict

- D5 heading at **L242**; the file ends on that heading/fragment (blank L243, then the `` `#[ `` line) —
  **no D5 analysis, no final D1–D5 register, no overall verdict.** Header records creation at older HEAD
  `c1ec536` (not current `e1b9066`).
- Deviation headings present (review only partly done): D1 L38, **D3-ECC L110**, D4 L178, D5 L242. D2 is
  the only approved deviation.

## 5. No companion in `phase5-results/`

`ls phase5-results/*companion* phase5-results/*completion*` → **0**. Companion drafts exist only under
`plans/`. No authorized, reviewed companion of record. ✓

## 6. No user decision / exception recorded

- `grep -wC16|E7|E8 decisions.md` → **0 matches** (word-bounded). No tied vote. No option selected,
  ranked, or pre-authorized. ✓

## 7. Exception ledger — E1–E5 only, no C16/ECC deviation row

`plans/phase5-exception-ledger.md` rows: **E1–E5 only** (E1 closed, **E2 open**, E3 governance, E4
closed, E5 deferred).

- The only line matching `C16|ECC` is line 11 (the **E3** row): "ECC" there refers to "no
  `except ImportError` ECC skip," and "§16" is the exit-criteria section — **not** a new C16 exception
  or ECC-deviation row.
- Line 19: "**No exception entries have been recorded for any open deviation.**" → no unapproved
  exception exists; E2 remains open, so exit criterion §16 ("no unapproved exception remains") fails.

## 8. D3-ECC divergence (exit blocker) documented & OPEN

- Primary evidence L110: **D3** — `ReedSolomonECC::decode` (Rust) has a silent-fallback "trailing
  partial block" path that Python's `memdia_rs` `ecc_decode` does not have — **UNDOCUMENTED-DEVIATION
  (severe)**.
- D4's historical "silent substitution" claim (L178) is now **unverified against current code**: L239
  notes "D4 rescinded (pre-H8) — the H8 diff applied; the current code has no `reedsolo`…" — so the D4
  allegation does not hold on the current HEAD; D3-ECC remains the operative divergence.
- D1 (L38, Rust encodes no ECC/zlib) and D5 (L242, PyO3 exports absent) are also unresolved.

## 9. Phase 6 relation

C16 blocks Phase 5 exit; Phase 5 completion is an indirect prerequisite to Phase 6
(`plans/phase-plan-r5.md:259`; `plans/phase6-execution-plan.md:173–191`). No C16→C5 chunk edge.

## 10. Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No new tracked-file change; the only new artifact is this report.
No source, test, evidence, review, plan, decision, ledger or snapshot state was modified; no
Git-mutating command was run; no build/test/probe/benchmark/network call was made.

## 11. Conclusion

C16 is confirmed **PENDING / BLOCKED** on live evidence: the single evidence record
(`c16-divergence-review.md`, 15,496 B, `sha256=f8c77bdc…c1da`, byte-identical to HEAD) is truncated
mid-§D5 with no final register or overall verdict; no companion exists in `phase5-results/`; no user
decision is recorded (`decisions.md` has 0 matches for C16/E7/E8); the exception ledger holds only
E1–E5 (with E2 open) and no C16/ECC deviation row; and the D3-ECC divergence is documented (L110) and
OPEN. Closing C16 needs a technical resolution for each open deviation, an authorized and reviewed
companion, and user rulings where the choice is reserved — none of which an agent can supply.
