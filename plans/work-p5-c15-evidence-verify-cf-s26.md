# P5-C15-EVIDENCE-VERIFY-CF-S26 — c15-parity-doc-set-equality.txt (2,342 B / 41 L / `5d62a968`), live (11th read)

**Capture cutoff: 2026-12-17 19:44:27Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pair. Repo `phase5-parity` @ `e1b9066412d4…`. **Second CF-era
facts pass** (previous: CB at 19:18:21Z, 10th read) — byte-identical.

## 1. Requested identity — all three claims VERIFIED

`phase5-results/c15-parity-doc-set-equality.txt`:

| Claim | Live at 19:44:27Z | Verdict |
|---|---|---|
| **2,342 B** | `stat -c %s` = **2,342** (double read) | **VERIFIED** |
| **41 L** | `wc -l` = `awk END{NR}` = `tr -cd '\n' \| wc -c` = **41**, fully terminated (last byte LF) | **VERIFIED** |
| sha `5d62a968` | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` (64-hex) | **VERIFIED** |
| Git | `git ls` is not a command (twice-guarded); `git ls-files` 1 path; `git status --porcelain` empty; `git show` likewise not plumbing; `git show HEAD:<path> \| sha256sum` = same sha | tracked, clean, **HEAD-identical** |
| mtime | **2026-12-16 18:45:20Z** — frozen batch (same second as c9/c10/c11) | frozen |

Exit markers re-read at identical line numbers: `:33` `SET EQUALITY: PASS`, `:34` `Exit code 1: 0`, `:38`
`Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)`, `:40` `Verdict: PASS — filenames listed in
PARITY.md equal the existing tests/test_*parity*.py`.

## 2. INDEX row 15 — fifth documenting capture of the same false row

`INDEX:25` unchanged: `**PRESENT, INCOMPLETE HEADER** | Untracked; verify it includes both-direction comm output
and forbidden-wording grep. Missi…` — "INCOMPLETE HEADER" and "Untracked" remain false against the live file
(complete four-item header, tracked, HEAD-identical), fifth documented capture (18:26Z, 18:46Z, 19:01Z, 19:18Z,
now). The queued row-fix report itself sits under CR (19:16:35) for omitting the fourth plan-S3 header item from
its contract description (`plans/phase5-ci-evidence-plan.md:73–75`), while confirming "the header is complete".

## 3. Review state — one new approval; now net-positive momentum

Broad `.*c15` net: **9 APPROVED / 12 CHANGES_REQUESTED**, 0 BLOCKED (was 8/12 at 19:18Z). New: **19:40:35
APPROVED `review-work-p5-c15-evidence-header-b-s26.md` (1,703 B) — newest C15 verdict**, the C15 counterpart of
the C2/C6 "evidence-header-b" approval chain. The two 19:12–19:16Z CRs remain report-wording-only and explicitly
preserve the green conclusions. Census 19:44:15→cutoff: quiet.

## 4. Verdict

**All three requested facts verify exactly for the eleventh time — 2,342 B, 41 fully-terminated lines,
`5d62a968…f3df` — tracked, porcelain-clean, HEAD-blob-identical, frozen at 2026-12-16 18:45:20Z, PASS-marked
with the inverted-grep rationale intact.** C15's trajectory is positive (newest verdict APPROVED four minutes
old); its single defect remains `INDEX:25`'s demonstrably false "INCOMPLETE HEADER / Untracked" description,
whose fix is queued behind a wording revision of its own fix-report.
