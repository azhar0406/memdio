# P5-C16-EVIDENCE-VERIFY-BV-S26 — c16 evidence facts (15,496 B / 243 newlines / `f8c77bdc`), live

**Capture cutoff: 2026-12-17 18:58:49Z** (identity re-measured 18:58:11Z — seventh byte-identical read today;
prior passes 04:35, 17:34, 17:55, 18:07, 18:24, 18:37, 18:48 all agreed). Read-only: only this file written; no
source/plan/evidence edit, no Git mutation, no benchmark. Repo `phase5-parity` @ `e1b9066412d4…`.

## 1. Requested facts — verified exactly

`phase5-results/c16-divergence-review.md`:

| Claim | Live at 18:58:11Z | Verdict |
|---|---|---|
| 15,496 B | `stat -c %s` = **15,496** | **VERIFIED** |
| **243 newlines** | `wc -l` = **243** exactly; `awk END{NR}` = 244 → 243 newline characters + one unterminated final line (L244) | **VERIFIED** as stated |
| sha `f8c77bdc` | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` | **VERIFIED**, 64-hex |
| Git | `git status --porcelain` empty (status 0); `git show HEAD:<path> \| sha256sum` = same sha | tracked, clean, **byte-identical to HEAD** |
| mtime | 2026-12-17 04:28:24Z | frozen since the s24 capture (re-confirmed at cutoff) |
| Final byte | `tail -c 1 \| od -An -c` → **`[`** | truncated mid-citation, unchanged |

The known shape holds across all seven reads: 6 `### D…` headings, no D1–D5 register, no overall verdict;
D3/D4-scoped verdict at L238–240; empty D5 heading at L242; unterminated L244 = the `memdia-rs` (typo for
`memdio-rs`) citation `` `memdia-rs/src/lib.rs:641-735` (`#[ `` cut at EOF.

## 2. Review state — steady since 18:42:48Z

37 C16-scoped reviews: **14 APPROVED / 23 CHANGES_REQUESTED**, unchanged since the HIGH capture at 18:49Z. The
newest C16 verdict remains **CHANGES_REQUESTED 18:42:48 `review-work-p5-c16-companion-check-s26.md` (2,707 B)** —
its one required change is a Git-census error in that report (companion draft + its review are tracked at
`e1b9066`, only the `-fix-s24` draft is untracked), not a defect in the evidence. Census 18:56:11→cutoff: only
`review-work-p5-c7-final-approval-s26.md` (a C7 landing).

## 3. Verdict

**All three requested facts verify exactly at 18:58:11Z — 15,496 B, 243 newlines (plus the one unterminated
line, as every quote-task has recorded), `f8c77bdc…c1da` — tracked, porcelain-clean and byte-identical to the
HEAD blob for a seventh pass, final byte still the `[` of the truncated citation.** The file is immovable
evidence; what it lacks is content, not verification: no register, no overall verdict, no `decisions.md` entry,
and the `INDEX:26`-vs-`:50` contradiction still standing. C16 remains the one criterion where machine
re-verification has explicitly hit its ceiling — 37 reviews and no further measurement can substitute for the
human disposition.
