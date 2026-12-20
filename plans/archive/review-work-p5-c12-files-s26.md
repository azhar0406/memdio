# REVIEW — work-p5-c12-files-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Verified correct

- **Canonical record row:** `phase5-results/c12-rust-verification-loop.txt` is 6,875 B, 107 lines, SHA-256 `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`, tracked, and `git status --porcelain phase5-results/` is clean. Exact.
- **Supporting artifacts:** all seven exist with the stated sizes (pre-toolchain-fix 23,812; raw clippy 299, extra 740, fmt 3,601, machete-deny 442, test 25,155, versions 835), matching `INDEX.md`'s numbers.
- **`INDEX.md` line 5 staleness:** line 5 does say c12 is untracked while `git ls-files` shows it tracked; the report's note is correct.
- **Line 107 is `C12-VERDICT=PASS`:** confirmed.

## Required change

1. **The canonical record's status description is wrong.** The report says the file "records `C12-VERDICT=PASS` … fmt PASS, test PASS (115 tests); clippy/machete/deny BLOCKED (tools not installed on the capture host)." That is `INDEX.md:22`'s stale wording, not the file's content. The actual file (L62–83) records **all five checks exit 0**:
   - `fmt` exit 0 (clean); `clippy` exit 0 (0 warnings, 0 errors); `test` exit 0 (29+72+5+8+1 passed = 115); `machete` exit 0 ("didn't find any unused dependencies"); `deny` exit 0 ("advisories ok, bans ok, licenses ok, sources ok"); plus maturin and pytest exit 0.
   - Its VERSIONS block lists `cargo-machete 0.10.1` and `cargo-deny 0.22.3` as installed (L44–45) — they were not blocked.
   - The word "BLOCKED" does not appear anywhere in the file.

   Correct this paragraph to state that the canonical record shows all five checks exit 0 (fmt, clippy, test 115, machete, deny) with `C12-VERDICT=PASS`, and note explicitly that `INDEX.md:22` is stale on this point (as the report already does for `INDEX.md:5`). The file/size/hash/counted-tracking claims are unaffected.

## Note (not a defect)

- The canonical record was captured at HEAD `64fae9b` with a dirty worktree (its own L2–3), so "clean at HEAD e1b9066" describes the evidence file's git state, not a rerun of the loop at the current HEAD. Wording it as "tracked and unmodified" would avoid implying fresh verification.
