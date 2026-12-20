# Review — P6 README link count (s25)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p6-readme-link-count-s25.md` against the live tree at HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`phase5-parity`). The root `README.md` exists and is tracked; `docs/README.md` is absent and untracked. The repository link checker parses exactly one Markdown target in the root README: line 129, `https://github.com/xiaowu0162/LongMemEval`, which is external. Thus the audit's observed total of one Markdown link is right, but its relative-link count and summary are wrong: there are **zero relative links** across the existing target files. The line-129 link is under `## LongMemEval Benchmark`, not `## Security`.

## Required changes

1. **Correct the central link-count result and reconcile the report's contradictions.** The table currently reports one “Relative markdown link”; §Counts says the root README has one occurrence; and the summary says total relative links is one. Those statements confuse all Markdown links with relative links. Report one Markdown link total in the root README, identify it as external, and report **zero relative links**. The report's own URL and its statement that it is external contradict the claimed relative count.

2. **Do not assign a link count to an absent `docs/README.md`.** Mark the count as “not applicable — file absent” rather than zero links found. It is reasonable to state that the file is absent and therefore contains no current links, but distinguish that from scanning an existing empty file. The proposed future links should be supported by a citation to the C1 execution-plan draft (Step 7 / §4.2), and described as planned, not present.

3. **Fix the section classification.** The single root link is at README line 129 under `## LongMemEval Benchmark`; the summary's “Security → LongMemEval benchmark” is inaccurate. Replace it with the actual section or simply say “LongMemEval Benchmark section.”

4. **Make the “at HEAD” and search claims reproducible.** Record the HEAD and capture time, and give the exact commands/parser used for file presence, tracking status, and link parsing. The current method only gives an informal regex sketch, not the exact pattern/command, and the table's “Present at HEAD?” lacks a HEAD identifier. The live checker parser is sufficient and reports one external target, zero relative targets.

## Verification record

- `git rev-parse HEAD` → `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`; branch `phase5-parity`.
- `git ls-files --error-unmatch README.md` succeeds; the equivalent for `docs/README.md` fails. `test -e docs/README.md` also fails, and a repository search found no `docs/README.md`.
- Using `scripts/check_relative_links.py`'s parser on the live root README yields one target at line 129: `https://github.com/xiaowu0162/LongMemEval`; it is external, so the count of relative targets is zero. Direct search also finds no other inline Markdown link in the file.
- README line 129 is in the `LongMemEval Benchmark` section (heading at line 127); the `Security` section is earlier at line 110.
- `plans/phase6-c1-execution-plan-draft-s24.md` §4.2 and Step 7 describe six future links for the planned `docs/README.md`, with four legacy destinations dependent on the planned moves. This is planned content, not a current-file count.
- No source, plan, or evidence files were changed; no Git mutations or benchmarks were performed. Only this review file was written.
