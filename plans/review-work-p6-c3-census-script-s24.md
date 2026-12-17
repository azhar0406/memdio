# Review — P6 C3 census script extract, s24

**Verdict: CHANGES_REQUESTED.** The script executes read-only and its source is accessible, but the extracted script is unsafe to reuse as an authoritative census without correcting its labels, pairing and failure handling.

## Required changes

1. **Disclaim and correct the old-filter move inference** (`plans/work-p6-c3-census-script-s24.md:16–24,68–72,94–109`). `all_md - LIVE_SET` is the historical 12-name filter only, not an approved archive-candidate or safe-move set; it includes protected control documents such as `phase6-c3-prep-fix-s24.md`. Rename its output old-filter/census-only and explicitly retain the approved prep's no-approved-move-set, per-file review, protected-control replacement/reference-plan and strict post-move link gates. Do not imply that the cited fix2's safe-move conclusion is approved.
2. **Make census definitions and pairing accurate** (`:45–54,64–92`). `git ls-files plans/` is recursive, so label its total accordingly or enumerate top-level tracked files; use regular Markdown files, not all `*.md` paths, and distinguish tracked, untracked and ignored rather than classifying everything not tracked as untracked. Replace substring pairing/orphan logic with exact `review-<stem>.md` ↔ `work-<stem>.md` pairing or explicitly label the heuristic and provide exact counts separately. At review exact pairing yields 132 pairs versus the heuristic's 148; e.g. review `c13-capture-acceptance-fix-s24` is falsely paired by substring with `work-p5-c13-capture-acceptance-fix-s24`. Provide both all-Markdown and old-filter archive collisions and precise denominator definitions.
3. **Make failures and reproducibility explicit** (`:14–22,45–58,74–78`). Use checked Git commands and repository-root verification; a failed Git invocation currently silently labels every candidate untracked, and a missing archive silently reports zero collisions. Fail closed or explicitly report errors. Correct the claim of byte-verbatim reproduction: the code block changes the entry point and removes trailing whitespace, giving SHA-256 `a67229bd337531c5695628d3a760bfb27421da95caa45321451feffcdd20309d`, not the source hash `64ea1d2c...`. State both identities, precise commands/inputs and that concurrent reads are not atomic.

## Verified

The source file is 3,423 B and has the reported full SHA-256. Extracted code runs with exit 0 and the captured output header matches the stated 09:52:54Z figures; its results drift with the tree. No source/evidence edits, Git mutation or benchmark were performed.
