# Review — P6 ops-docs headings fix (s27)

**Verdict: CHANGES_REQUESTED**

The live source identity still verifies: 32,963 B / 252 LF-terminated lines, SHA-256 `21a122e47453a1048b5605ffafa9965d90207382e35e93fc19e4bd21dd004630`, with 26 headings. The fix contains only 25 heading entries and no fenced code blocks.

## Required changes

1. **Actually remove the non-verbatim inline-code escaping.** `plans/work-p6-ops-docs-headings-fix-s27.md:17` claims fenced blocks, but the file contains none; `:23-25,33,36` still use inline-code spans containing `\`` and, at L23, `\|`. Changing the table to a list does not change inline-code semantics: those backslashes remain displayed content, so the five cells called out by the governing review are still not verbatim. Put each heading in a real fenced text block (or otherwise reproduce the raw source without inline-code escaping), and remove the false fenced-block claim.

2. **Restore the complete and correctly anchored 26-heading inventory.** The source has `### 4.1 Why automation` at **L115** and `### 4.2 Live drift instances verified THIS session (seed cases for the sweep)` at **L119**. The fix's `:32` incorrectly labels 4.1 as L119 and omits 4.2 entirely, leaving 25 entries despite the counts at `:15,50`. Add both source headings at their exact lines and recheck the 1 h1 / 11 h2 / 14 h3 totals.
