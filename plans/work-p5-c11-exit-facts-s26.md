# P5-C11 Exit Marker Facts Verify (s26)

**Task:** Verify the C11 exit-marker facts in `plans/work-p5-c11-header-verify-s26.md` live, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark (the recorded grep was re-run read-only). Only this report written.
**Capture:** 2026-12-17T14:19:15Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`, branch `phase5-parity`).

## 1. The claim under test

`plans/work-p5-c11-header-verify-s26.md` (1,274 B, SHA-256 `b304a4710b329539cef61f5c13fb13e4de2243fff434cb6090bea6d0d6ab4689`) states:

- observed marker: `Exit code: 0 (expected: inverted grep found no matches)`;
- verdict: the marker "is present and records an exit code of `0`, **incorrectly labeled** in the text as 'inverted grep found no matches' (usually grep returns 1 for no match)";
- conclusion: header fields present; exit marker present, records `Exit code: 0`.

## 2. Live facts

Evidence file `phase5-results/c11-no-conditional-ecc-grep.txt`: 9 lines, 399 B, SHA-256 `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`, tracked, clean.

| Fact | Live | Match |
|---|---|:---:|
| L7 marker text | `Exit code: 0 (expected: inverted grep found no matches)` (exact, no trailing spaces) | YES |
| L8 / L9 | `Output:` / `    (no output — empty match set)` | YES |
| Re-run of `! grep -n 'except ImportError' memdio/core/encoder.py` | exit **0**, empty output | YES |
| Positive control `grep -n 'except ImportError' …` | exit **1**, no matches | YES |

## 3. The "incorrectly labeled" remark is itself wrong

The header-verify report's parenthetical ("usually grep returns 1 for no match") confuses plain grep with the *inverted* command. With `!`, the shell inverts the status:

- `! grep` on a non-matching file → grep exits 1 → inverted exit **0** (`inverted_on_nomatch_rc=0`, verified live);
- `! grep` on a matching file → grep exits 0 → inverted exit **1** (`inverted_on_match_rc=1`, verified live).

So `Exit code: 0 (expected: inverted grep found no matches)` is **correctly** labeled: the inverted grep found no matches, hence 0. The marker and its label both reproduce; only the report's skeptical aside is mistaken.

## 4. Verdict

**Approved with one correction:** the exit-marker facts hold (L7 `Exit code: 0`, L8–L9 empty output, live re-run exit 0, positive control exit 1), and the report's claim that the marker is present and records 0 is accurate. Its remark that the label is "incorrect" is wrong: for the negated command, no match correctly yields exit 0 (demonstrated both ways live).
