# P5-C12-EVIDENCE-FACTS-CE-S26 — c12-rust-verification-loop.txt (6,875 B / 107 L / `743c2444`), live (re-verification)

**Capture cutoff: 2026-12-17 19:34:40Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded loop. Repo `phase5-parity` @ `e1b9066412d4…`. **Second full
facts pass** (first: BV at 18:56:11Z, 8th byte-identical read, reported 18:56:11Z).

## 1. Requested identity — all three claims VERIFIED

`phase5-results/c12-rust-verification-loop.txt`:

| Claim | Live at 19:34:40Z | Verdict |
|---|---|---|
| **6,875 B** | `stat -c %s` = **6,875** | **VERIFIED** |
| **107 L** | `wc -l` = `awk END{NR}` = `tr -cd '\n' \| wc -c` = **107**, fully terminated (last byte LF) | **VERIFIED** |
| sha `743c2444` | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` (64-hex) | **VERIFIED** |
| Git | `git ls-files` is not plumbing — `git ls-files` 1 path; `git status --porcelain` empty; `git show` is not plumbing either: `git show HEAD:<path> \| sha256sum` = same sha | tracked, clean, **HEAD-identical** |
| mtime | **2026-12-17 07:46:33Z** — unchanged since the BV pass, frozen | frozen |

## 2. Internal records re-checked

`# RESULTS (UTC window, exit code)` at `:62` with all seven steps exit 0 (`:63–69`, verified at the BV pass);
**seven `test result: ok` lines at `:75–81`**: 29 + 72 + 5 + 8 + 1 + 0 + 0 = **115 passed, 0 failed** — so
`INDEX:22`'s "test PASS (115 tests)" is arithmetically exact (the BV correction stands: 115 is the SUM of the
seven per-suite tallies, not a single line); Python leg at `:93` `11 passed in 1.38s (exit 0)` — the same suite
recorded by the C3 final and C8 green files.

## 3. INDEX row 12 — one stale clause remains

`INDEX:22` live: `**PRESENT (fmt/test PASS, clippy/machete/deny BLOCKED)** | fmt PASS, test PASS (115 tests);
clippy, machete, deny BLOCKED (tools not …` — the "(115 tests)" half is correct as shown above; the **BLOCKED
clause is the artifact's only false-as-recorded descriptor family**: the recorded run marks those three steps
BLOCKED because the tools were not installed at capture, and that remains true of the artifact, but the row's
top-line verdict inherits a blocked status from missing tooling rather than failing evidence. The row-fix report
itself drew **19:20:11 CHANGES_REQUESTED `review-work-p5-index-c12-row-s26.md`** (report-level, not artifact).

## 4. Review state — two new approvals since the BV pass

Broad `.*c12` net: **18 APPROVED / 27 CHANGES_REQUESTED**, 0 BLOCKED (was 16/26 at 18:56Z; +2 AP / +1 CR since).
Tail: 18:48:37 AP ev-c12-identity · **19:02:25 APPROVED c12-rust-loop-facts** · 19:20:11 CR index-c12-row (fix
report wording) · **19:28:04 APPROVED `review-work-p5-c12-evidence-sha-fix-s26.md` (2,385 B) — newest C12
verdict**. Census 19:33:42→cutoff: one C6 review, nothing C12.

## 5. Verdict

**All three requested facts verify exactly for the second full pass today — 6,875 B, 107 fully-terminated lines,
`743c2444…fe79` — tracked, porcelain-clean, HEAD-blob-identical, frozen at 2026-12-17 07:46:33Z, with the 7-step
RESULTS block, 115-test sum and 11-passed Python leg all intact.** C12's momentum is positive: two of its four
newest verdicts are approvals (19:02:25, 19:28:04Z), and the open item is confined to how `INDEX:22` words the
tool-absence BLOCKED clause — an editorial decision (mark BLOCKED-tooling vs run clippy/machete/deny), not an
evidence defect.
