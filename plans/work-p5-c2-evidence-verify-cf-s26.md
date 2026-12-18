# P5-C2-EVIDENCE-VERIFY-CF-S26 — c2-byte-parity-final-s24.txt (7,551 B / 148 L / `b3edf050`), live (3rd pass)

**Capture cutoff: 2026-12-17 19:40:18Z** (file set and strict tally at 19:40:33Z). Read-only: only this file
written; no source/plan/evidence edit, no Git mutation, no benchmark, no re-run of the recorded suite. Repo
`phase5-parity` @ `e1b9066412d4…`. **Third full verification of the final file today** (BV 18:47Z, then the
standing 18:52Z read; all captures byte-identical).

## 1. Requested identity — all three claims VERIFIED

`phase5-results/c2-byte-parity-final-s24.txt`:

| Claim | Live at 19:40:18Z | Verdict |
|---|---|---|
| **7,551 B** | `stat -c %s` = **7,551** (triple read) | **VERIFIED** |
| **148 L** | `wc -l` = `awk END{NR}` = `tr -cd '\n' \| wc -c` = **148**, fully terminated (last byte LF) | **VERIFIED** |
| sha `b3edf050` | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` (64-hex) | **VERIFIED** |
| Git | `git ls-files` is not plumbing — 1 path; `git status --porcelain` empty; `git show` is not plumbing either — `git show HEAD:<path> \| sha256sum` = same sha | tracked, clean, **HEAD-identical** |
| mtime | **2026-12-17 07:52:13Z** — the s24 freeze minute (c1 final :11, c3 final :14), unchanged all day | frozen |

## 2. Verdict record (markers re-read, same line numbers)

`:5` host; `:7` `UTC evidence header captured: 2026-12-17T07:52:13Z`; `:14` snapshot self-verification
`RESULT: PASS`; `:58–59` run window `07:52:11Z–07:52:13Z`; `:60` `exit code: 0`; `:142` `test result: ok.
72 passed; 0 failed …`; `:147` `run 1: exit code 0; output_bytes=3010`; `:148` **`C2-VERDICT=PASS`**.

## 3. The C2 file set (re-census at 19:40:33Z)

Three artifacts, all tracked and clean, total **16,338 B**: the final (7,551 B, above); `c2-byte-parity-s24.txt`
**4,249 B / 102 L / `4d16dd2f…f75b12`** (mtime 06:51:53Z, unchanged); and `c2-byte_parity-ubuntu.txt`
**4,538 B** — note the **underscore** in its name, which is why naive `c2-byte-parity*` globs miss it (this is
the `f9304987…12143dd` artifact — sha and HEAD-identity re-verified at 19:41Z — mtime **03:28:32Z**, frozen).
There is **no** `c2-byte-parity.txt`.
macOS artifacts: still zero (the C2 gap = the missing macOS leg + CI logs, criterion 13).

## 4. Review state — one new approval since BV

Strict P5-C2 net: **9 APPROVED / 11 CHANGES_REQUESTED**, 0 BLOCKED (was 8/11 at 18:47Z). New: **19:33:08
APPROVED `review-work-p5-c2-evidence-header-b-s26.md` (2,550 B) — newest P5-C2 verdict**, following 18:47:26
c2-final-approval AP and 18:30:19 ev-c2-identity AP. The broad `.*c2` net reads 26/37 but is polluted by
**P6**-c2 and phase6 files (e.g. 19:25:52 `review-work-p6-c2-approval-status`, CR) — scope noise, not C2
verdicts. Census 19:40:00→cutoff: quiet.

## 5. Verdict

**All three requested facts verify exactly for the third time — 7,551 B, 148 fully-terminated lines,
`b3edf050…47d757` — tracked, porcelain-clean, HEAD-blob-identical, frozen at 07:52:13Z, with `C2-VERDICT=PASS`
and the 72-passed Rust leg intact, and the whole 16,338 B three-file set stable.** C1's and C2's review fields
keep trending positive (newest verdicts APPROVED at 19:33:08Z for C2); the criterion-2 gaps are unchanged: no
macOS matrix leg, no CI logs (criterion 13), and the naming trap (`c2-byte_parity-ubuntu.txt`) that keeps
catching glob-based auditors.
