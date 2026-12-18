# P5-C6-TESTCOUNT-VERIFY-S26 — revised per review

**Task:** verify the claims in `plans/work-p5-c6-testcount-s26.md` against live files. This revision
applies the required change in `plans/review-work-p5-c6-testcount-verify-s26.md`
(CHANGES_REQUESTED): the original verification passed the source report without noticing that its
file-length claim (465 lines) is wrong; it must state that the **test-function count is verified**
but the **file-length claim is stale/incorrect**, and distinguish the last test's starting line (465)
from the total file length (**485**).
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no
test run, build or benchmark.
**Capture:** 2026-12-17T14:50:26Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Verdict: the source report's test count is correct; its line-count claim is not.**
`tests/test_loader_pipeline_parity.py` has **12** top-level `def test_` functions (all 12 names and
starting line numbers match the source report, all have docstrings), but it has **485 physical
lines**, not 465. `465` is the starting line of the twelfth test,
`test_subprocess_does_not_inherit_parent_opt_in` — the source report itself quotes that correctly at
`plans/work-p5-c6-testcount-s26.md:65`, then re-uses the same number as "Total Lines"/"file size" at
`:113` and `:134`.

---

## 1. Test-function count — verified

- **Live check:** `grep -n '^def test_' tests/test_loader_pipeline_parity.py | wc -l` → **12**;
  an independent AST parse (`ast.parse`, top-level `FunctionDef` with a `test_` prefix) also returns
  **12**.
- **Result:** **PASS** — matches the source report's "Total Count: 12 test functions"
  (`plans/work-p5-c6-testcount-s26.md:112`).

## 2. Test inventory — verified (names and line numbers)

Live line numbers from `grep -n '^def test_'`; the source report's ordering matches the live file
order:

| # | Test | Live start line | Docstring |
|---:|---|---:|---|
| 1 | `test_backend_identity_is_contractual` | 256 | yes |
| 2 | `test_using_rust_consistent_with_backend` | 266 | yes |
| 3 | `test_fallback_reason_matches_mode` | 278 | yes |
| 4 | `test_non_opt_in_values_always_fallback` | 293 | yes |
| 5 | `test_opt_in_values_use_native_when_available` | 308 | yes |
| 6 | `test_native_present_opt_in_selects_rust_and_frames_match` | 323 | yes |
| 7 | `test_opt_in_aliases_share_backend_outcome` | 384 | yes |
| 8 | `test_non_opt_in_aliases_share_backend_outcome` | 398 | yes |
| 9 | `test_framed_bytes_match_golden_for_every_case_and_payload` | 414 | yes |
| 10 | `test_frame_is_a_real_mem3_header` | 427 | yes |
| 11 | `test_parent_environment_is_not_polluted` | 448 | yes |
| 12 | `test_subprocess_does_not_inherit_parent_opt_in` | **465** | yes |

All 12 functions carry docstrings (AST `get_docstring` non-empty for each), matching the source
report's "properly defined with docstrings" claim (`:132`).

## 3. File length — NOT verified: the claim is stale/incorrect

| Measurement | Live value |
|---|---|
| `wc -l` | **485** |
| `len(src.splitlines())` (Python) | **485** |
| Bytes | 18,049 |
| SHA-256 | `ce94813c9e198e461e5d949332842fc1018d13546d96f9cf09e65886148d76d0` |
| Git | tracked, clean (`git status --porcelain -- <file>` = 0 lines) |
| End of last test (AST `end_lineno`) | **485** (the file ends inside the twelfth test's `finally` block at `:481–485`) |

The source report makes two line-count statements, both wrong:

- `plans/work-p5-c6-testcount-s26.md:113` — "**Total Lines:** 465 lines (file size)".
- `plans/work-p5-c6-testcount-s26.md:134` — "✅ File size: 465 lines".

Live, 465 is the **starting line of the last test**, which the same source report states correctly at
`:65` ("**test_subprocess_does_not_inherit_parent_opt_in** (line 465)"). The correct file length is
**485 lines** — 20 lines more than claimed. The 465 figure therefore appears to be a line-number
value mistakenly carried into a file-size field; it is not a measurement of file length.

**Result:** **FAIL (component)** — the source report's test-function count is accurate, but its
file-length claim is incorrect and must be corrected from 465 to 485 in both places.

## 4. Category verification — conceptual only (unchanged)

- **Claim:** the tests fall into 4 categories (Backend Contract, Fallback Mode, Native Selection,
  Frame/Golden) — `plans/work-p5-c6-testcount-s26.md:126`.
- **Observation:** these labels do not appear as strings in the source; they are a conceptual
  grouping of the 12 test goals. The grouping is plausible but is not a literal property of the file.
- **Result:** **PASS (conceptual only)**, unchanged from the original verification; no literal
  category markers exist to cross-check.

## 5. Conclusion

- **Test count:** **12 of 12 verified** — `tests/test_loader_pipeline_parity.py` contains exactly 12
  top-level `def test_` functions; names, order, line numbers and docstrings all match the source
  report.
- **File length:** **mismatch** — live **485** physical lines (18,049 B, sha `ce94813c…76d0`), not
  the **465** claimed at `plans/work-p5-c6-testcount-s26.md:113` and `:134`; 465 is the last test's
  starting line (`:465`, correctly quoted in the source report at `:65`).
- **Categories:** conceptual grouping only, as the original verification said.

So the source report is **correct on the test inventory and count** and **incorrect on file size**;
the earlier verification should not have concluded the claims were accurate without this
correction.

## 6. Read-only statement

Only this report was written. No source, plan, decision or evidence file was edited; no Git-mutating
command; no network call; no `pytest`, `cargo`, test, build or benchmark. Facts came from `wc -l -c`,
`sha256sum`, `git ls-files`, `git status`, `grep -n`, `nl` and an in-memory `ast` parse of the file
with `.venv/bin/python`.

---

*Verified read-only at HEAD `e1b9066` on 2026-12-17T14:50:26Z.*