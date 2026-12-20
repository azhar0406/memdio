# Review — P6 C3 move-check facts (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p6-c3-movecheck-facts-s26.md` (SHA-256
`fd50aefe03415fcdc5a34250d037f9f36dc0a744ac51152046ec03c33fffc919`) read-only against the source
move-set report, all 21 live files, Git index/status, and `plans/archive/` at HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Verified

- All **9 historical leads + 12 LIVE_SET files = 21/21** exist at the declared paths, are regular
  Git-tracked files, and have exactly the declared sizes. Every reported SHA-256 prefix also matches;
  there is no size/hash mismatch or missing path.
- Path-scoped `git status --porcelain -- <all 21 paths>` is empty, and plain `git ls-files` returns all
  21 paths. The nine-lead and 12-file totals independently sum to **156,876 B** and **260,101 B**,
  respectively, agreeing with the parallel move-set verification.
- None of the 21 basenames collides with a Markdown file under `plans/archive/`. The report correctly
  preserves the source plan's distinction between historical leads and move authority.
- Plain `git ls-files --error-unmatch -- plans/phase-plan.md` returns **0**. The report's conclusion
  that the `-q` variant is unsuitable for the tracking check is correct, but its explanation needs the
  correction below.

## Required changes

1. **Correct the `-q` diagnosis** (`:66–68`). On the live Git **2.39.5**, `git ls-files -h` lists
   `--error-unmatch` but no `-q` option; both `git ls-files -q <path>` and the report's
   `git ls-files --error-unmatch -q <path>` return usage-error **129**, while omitting `-q` returns 0.
   The result is therefore explained by an **unsupported option**, not a spurious environment-specific
   tracking failure. State that cause and use `git ls-files --error-unmatch -- <path>` (or the already
   verified plain path-echo form). No inventory result changes.

2. **Scope the whole-worktree status claim** (`:73–75`). Unqualified `git status --porcelain` includes
   the target report itself and hundreds of other untracked files, so it does **not** show only
   ` M status.md`. The command that supports the intended statement is
   `git status --porcelain --untracked-files=no`, which currently shows only the pre-existing tracked
   ` M status.md`. Quote that tracked-only command/result and scope “only new artifact” to this task;
   do not describe it as the complete unfiltered worktree status.

No source, evidence, plan input, or Git state was modified; no test, build, or benchmark was run. This
review file is the only file written.
