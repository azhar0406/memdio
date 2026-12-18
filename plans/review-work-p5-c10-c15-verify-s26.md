# Review — P5 C10/C15 status verification (session 26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c10-c15-verify-s26.md` against the cited s25 status, live criteria, evidence artifacts, and current `PARITY.md`/tests at branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. The C10/C15 grep and set-equality outcomes reproduce; evidence sizes and recorded metadata also match. Several comparison statements and the commands-used list are inaccurate or incomplete.

## Required changes

1. **Correct criterion 15 forbidden-wording exit claim (table row 7).** The recorded evidence and s25 status specify `grep -niE 'approximate[[:space:]]+parity' PARITY.md`, raw exit 1. The report's row 7 says this check and the stricter `approximate|approx` check each exit 1, but its purported live command is only the stricter `grep -niE 'approximate\|approx' PARITY.md`. Run/record both commands separately, or limit the claim to the command actually executed. Both independently return 1 against the live file.

2. **Make the shell set-equality command reproduce the recorded comparison.** The s25 evidence command is `diff <(ls tests/test_*parity*.py | xargs -n1 basename | sort) <(grep -oE 'test_[A-Za-z0-9_]*parity[A-Za-z0-9_]*\.py' PARITY.md | sort -u)`. The report used `sort -u` on the second side and omitted it on the first, which is not the cited command and can conceal duplicate path mentions in `PARITY.md`. Record the exact command and its empty diff/exit 0; separately note the four unique members if desired. The Python evidence command also reproduced PASS, missing `[]`, extra `[]`.

3. **Correct “unchanged since evidence capture” commit attribution.** The report says both `PARITY.md` and `tests/` were last changed by `dfdef82`; live `git log -1 -- PARITY.md tests/` reports `df4d6f9` because `PARITY.md` is most recently changed by that commit. The tests directory's last change is `dfdef82`, and both paths are clean. State the two path-specific commits instead of attributing one commit to both.

4. **Complete the command inventory.** The report's §4 lists only the stricter approximation grep, not the criterion-15 required wording check or the Python set-equality command whose results it verifies. Include all actually used commands (and clarify whether they were rerun in this session or only inspected in saved evidence); the current prose otherwise suggests a complete verification command list.

## Confirmed live results

- C10 criterion citation is `plans/phase5-exit-criteria.md:14`. The raw grep emits exactly two `PARITY.md` DSP-only matches (lines 20, 46); the filtered command emits nothing and exits 0. `phase5-results/c10-no-pymc-grep.txt` is 447 bytes, SHA-256 `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`, clean and last committed by `dfdef82`; its command, grep 3.8, Bash 5.2.15, Debian host, UTC stamp, exit 0 and empty output match the report.
- C15 criterion citation is `plans/phase5-exit-criteria.md:19`. The glob expands to four files; shell diff exit 0, Python check reports both differences empty and PASS, and the two forbidden-wording grep forms each return raw exit 1. `phase5-results/c15-parity-doc-set-equality.txt` is 2,342 bytes, SHA-256 `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`, clean and last committed by `dfdef82`.
- `plans/work-p5-c9-c10-c11-c15-recheck-s25.md` exists and is 5,110 bytes, as reported. Its section contents were not re-audited here, consistent with the report's qualification.
- The cited C10/C15 inputs are clean in the worktree. No source edits, Git mutations, builds, tests, benchmarks, or network calls were made; only this review file was written.
