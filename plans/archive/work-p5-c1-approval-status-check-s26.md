# P5-C1 Approval Status Check (s26)

**Task:** Verify the claims in `plans/work-p5-c1-approval-status-s26.md` against live files, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T14:33:39Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Evidence lineage (§2) — exact match

| File | Size/L | SHA-256 | blob | mtime | clean |
|---|---|---|---|---|:---:|
| `c1-goldens-check.txt` | 3,003 B / 51 | `68f5344e85b7760d…c5b739` | `4dea9ae` | 03:27:59Z | yes |
| `c1-goldens-check-s24.txt` | 1,264 B / 22 | `17d6f8244275c4c8…c4ecbe` | `1d18d9d` | 07:45:18Z | yes |
| `c1-goldens-check-final-s24.txt` | **5,093 B / 80** | **`0b8f76d477c18c27…a6aea`** | `2232c07` | 07:52:11Z | yes |

All three tracked and unmodified. Final file records two runs, each `exit code: 0` with output `--check OK: no drift`, and `C1-VERDICT=PASS` (lines 61–63/72–74/78–80 live). ✓

## 2. Review census (§4) — all 9 verdicts and mtimes match

All nine line-3 verdicts and mtimes reproduce exactly: #1 CR 03:54:28, #2 CR 07:15:28, #3 **APPROVED** 07:50:56, #4 CR 07:51:10, #5 **APPROVED** 08:20:52, #6 **APPROVED** 08:22:05, #7 CR 12:53:24, #8 CR 13:02:05, #9 CR 14:03:16 → tally **3 APPROVED / 6 CHANGES_REQUESTED**. ✓

Binding claims reproduce: #3 names the older generations (`:45` lists `c1-goldens-check.txt` + `c1-goldens-check-s24.txt`); #6 `:9` labels the 1,264 B file HISTORICAL and does not name the final file; #5 `:14` references `c1-goldens-check-final-s24.txt` (no size/hash of it). `plans/review-work-p5-c1-inputs-fix-s25.md` does not exist (unreviewed, as claimed). Ledger rows 16/26/27 give the same mtimes; the ledger itself is CHANGES_REQUESTED as the report's caveat (b) says. ✓

## 3. Citations (§0–§3)

- `exit :5` = criterion 1 text exactly as quoted. ✓
- `plan :25`/`:56`: line 25 is the row for criterion 2 in the plan's table, and `c1-goldens-check.txt` sits in the naming summary at **line 54** (the block beginning at line 52), not exactly `:56`. Minor off-by-two on the plan-line citations; the substance (local-only, `c1-goldens-check.txt` named) is right.
- `INDEX` row 1 is at line **11**, not `:12–13` — the report says "row at `INDEX :12`/`:13` region; row text confirmed live", and the row text quoted is verbatim correct at `:11`; §6 item 4's claim that INDEX still names the 3,003 B historical file is true.
- `map :43` → the version-mismatch row is at **line 42** (one off; text verbatim as quoted). ✓ substance.
- `path :77` → verbatim match including "Obtain a binding review naming the 5,093 B final file + hash". ✓
- `map :134–135` → the "Five do not: C1 and C2…" sentence is verbatim at `:134`. ✓

## 4. Bottom-line logic (§0, §6)

The core claim — criterion 1 PASS locally but approval **not bound** to the final 5,093 B file; both criterion-scoped APPROVED reviews name the 1,264 B generation; only a C11 inventory review references the final file — reproduces fully. Latest C1-scoped verdict is CHANGES_REQUESTED at 14:03:16Z; newest approval in the chain is 08:22:05Z. ✓

## 5. Verdict

**Approved.** Every substantive claim reproduces live: evidence identity, all 9 review verdicts/mtimes, the binding-gap mapping (`map :134`, `path :77`), the unreviewed inputs-fix, and the PASS record in the final file. Defects are two one-to-two-line citation offsets (`plan :25/:56` vs 54; `INDEX :12–13` vs 11; `map :43` vs 42) — wording-level, not factual.
