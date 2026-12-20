# REVIEW — work-p5-c15-criteria-exact-aa-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (these hold)
- **Location :19:** line 19 is criterion 15 (241 B, 237 chars), offset 4,447 -> 4,688, newline-terminated; neighbours are 14 (1,346 B) at :18 and 16 (237 B) at :20. Exact.
- **Verbatim quote:** the quoted line is byte-identical to the live line, curly quotes included (index 192 `“`, 211 `”`).
- **Counts:** 4 backticks, 10 asterisks, 6 periods, 1 semicolon, 1 colon, 0 commas, 28 words, 0 tabs/CR. Exact.
- **§4 decomposition:** every segment reproduces at its quoted character length (61 + 57 + 11 + 92 + 16 = 237). Exact.
- **File identity:** 6,116 B / 29 lines, sha256 `3f72eb3b...`, md5 `50bd72dd...`, blob `b7e79fdb...`, tracked-clean, `c1ec536`. Exact.
- **§7 evidence:** `c15-parity-doc-set-equality.txt` 2,342 B / 41 lines / sha `5d62a968...` / md5 `62e03dbd...`, tracked-clean at `dfdef82`, SET EQUALITY: PASS, both diffs `[]`, forbidden wording empty with exit 1, header at :23-:25; 4 `test_*parity*.py` files; same four at `PARITY.md:149-153` (plus `test_codec_determinism.py` at :150); 0 `approx` hits; `INDEX.md:25` is stale as stated. Exact.
- **§8-§9 spot checks:** `work-p5-c1-criteria-quote-r-s26.md:44`, `work-p5-c15-file-ls-s26.md:13`, `work-p5-exit-citations-fix-s26.md:18`, `work-p5-c15-approval-status-s26.md:31`, `phase5-ci-evidence-plan.md:38`, `phase5-verify-script-map.md:73` and `review-work-p5-c10-c15-verify-s26.md:20` say what is quoted.

## Required changes
1. **§3 "First / last characters": wrong.** It says `1` / `.`. Live the line ends with `*` (`... **Local-only.**` - the last character is the closing asterisk), so it should be `1` / `*`.
2. **§1 and §3 "4 non-ASCII bytes": mislabelled.** There are **6** non-ASCII bytes (two 3-byte curly quotes); the UTF-8 expansion over the character count is +4, which is what makes 237 + 4 = 241. Say "6 non-ASCII bytes (two 3-byte curly quotes, +4 over 237 characters)".

## Why changes
The quote, line number, identity and nearly every count reproduce, but two recorded count facts are wrong - and byte-exact counting is this task's deliverable.
