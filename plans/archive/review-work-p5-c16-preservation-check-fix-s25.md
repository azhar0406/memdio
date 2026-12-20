# Review — P5 C16 preservation check FIX (s25)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c16-preservation-check-fix-s25.md` (SHA-256 `b3734314eea27638d97cf521477faba72a36d24cac8e557d9b1bd404efeae112`) read-only against
`plans/review-work-p5-c16-preservation-check-s25.md` and the live artifacts at HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Verified

- RC1 is resolved. The per-artifact table at FIX `:148-164` accurately distinguishes the three full
  gate statements, the verification prep's requirement, and the two generic gate mentions.
- The original remains 15,496 B, SHA-256
  `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`, with 243 newline
  characters plus unterminated content line 244 and last byte `[`. It is clean and matches its HEAD
  blob. The companion absence and C16 PENDING/BLOCKED disposition remain intact.
- I extracted and ran the §1 Bash script read-only. It exited 0 and printed `ALL CHECKS PASSED`.
  Thus every check actually encoded in that script currently passes, including all tabled hashes,
  sizes, line counts, and tracking states.

## Required change

1. **Finish RC2: make the reproduction coverage claim true, or narrow it explicitly**
   (`work-p5-c16-preservation-check-fix-s25.md:5-6,21-24,28-33,92-100,124,154-164,187-202,208-213`).
   The script does not assert several statements that the report says are asserted or covered:
   - The s24 draft's pre/post pin timestamps and hashes at `:38-44`, scope note `:477-485`, and
     restatement `:491-494` are called “All asserted” at FIX `:187-191`, but §1 never reads them.
     Likewise P7 at FIX `:124` says the original matches completion-plan and draft pre/post pins,
     without checking those pin texts.
   - The full three-part gate is not reproduced per artifact. §1 checks the explicit-task line for
     the s24 and fix drafts but never their separate pre-write/post-write lines (draft `:53-54`,
     fix `:74-75`). For the preflight, `grep -q 'Pre-write hash check\|Post-write hash check'`
     accepts either one rather than requiring both. The verify-prep check asserts only the
     explicit-task phrase, not the required pre/post phrases.
   - The stated absence of a fix-draft review (FIX `:197-202`) has no corresponding scoped absence
     assertion. The native file's ignored/untracked claim (FIX `:181`) is also not checked despite
     `git check-ignore` being listed among the methods.

   Add separate fail-fast assertions for each relied-upon pre-write and post-write element, the pin
   and structural lines explicitly described as asserted, the review-absence search, and the native
   tracking/ignore claim; alternatively, mark those items as manual documentary checks and narrow
   §0/§1/§5/§6 so they no longer claim complete fail-fast coverage. Do not treat the script's current
   zero exit as proof of assertions it never evaluates.

No source, evidence, plan, decision, or Git state was modified; no test, probe, build, or benchmark
was run. This review file is the only file written.
