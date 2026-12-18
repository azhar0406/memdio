# P5-C10-EVIDENCE-VERIFY-CD-S26 — c10-no-pymc-grep.txt (447 B / 9 L / `311b…`), live (re-verification)

**Capture cutoff: 2026-12-17 19:28:04Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pipeline. Repo `phase5-parity` @ `e1b9066412d4…`. This is the
**second full live pass** on this artifact today (first: BX pass at 19:09:05Z, reported 19:09:55Z) — byte-identical.

## 1. Requested identity — all three claims VERIFIED

`phase5-results/c10-no-pymc-grep.txt`:

| Claim | Live at 19:28:04Z | Verdict |
|---|---|---|
| **447 B** | `stat -c %s` = **447** | **VERIFIED** |
| **9 L** | `wc -l` = `awk END{NR}` = `tr -cd '\n' \| wc -c` = **9**, fully terminated (last byte LF) | **VERIFIED** |
| sha `311b` | `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` (64-hex) | **VERIFIED** |
| Git | `git ls-files` 1 path; `git status --porcelain` empty; `git show HEAD:<path> \| sha256sum` = same sha | tracked, clean, **HEAD-identical** |
| mtime | **2026-12-16 18:45:20Z** — frozen batch (same second as c9/c11/c15, header says `2026-12-16T18:45:09Z`) | frozen |

## 2. Content re-checked (markers at identical line numbers as the BX pass)

`:1` `Exact command (run from /home/node/work/memdio):` → `:2` the inverted (`!`) `_PyMC` grep over the
criterion-10 file set with the documented DSP carve-out · `:3` tool versions (GNU grep 3.8; bash 5.2.15) ·
`:4` host (Debian 12, Linux 7.0.0-38-generic x86_64) · `:5` `UTC timestamp: 2026-12-16T18:45:09Z` · `:6` blank ·
`:7` **`Exit code: 0 (expected: inverted grep found no matches)`** · `:8` `Output:` · `:9`
`(no output — empty match set)` (UTF-8 em dash). The BX pass additionally corroborated the claim live
(read-only re-run of the exact pipeline → rc=0); that observation stands and the artifact is unchanged since.

## 3. INDEX row 10 — still false at this capture

`INDEX:20` verbatim: `| 10 | No _PyMC authority | c10-no-pymc-grep.txt | **PRESENT, INCOMPLETE HEADER** |
Untracked; has command, empty output, exit 0. Missing tool version/host/UTC header per plan S3. |` — the
header the row says is missing is present at `:3–5`, and the file is tracked and HEAD-identical. Both governing
descriptors false, documented at 19:09Z and now again; member of the stale-INDEX family (`:20`, `:25` false
"Untracked/INCOMPLETE"; `:11`, `:12`, `:13`, `:17` stale pointers; `:22` stale BLOCKED clause; `:26`-vs-`:50`
contradiction, with c6 and c7 also falsifying the "Entirely missing (5)" bullet).

## 4. Review state — unchanged at the top; scope note on the tally

Newest C10 verdict is still **19:02:10 APPROVED `review-work-p5-c10-final-approval-s26.md` (2,375 B)**, after
18:33:09 CR proof-check and 18:40:39 APPROVED ev-c10-identity. Counts depend on scope pattern: strict
`review-(p5|work-p5|work-p5-ev)-c10` → **6 APPROVED / 9 CHANGES_REQUESTED** (15 files); the broader
`.*c10` net used at the BX pass → 8 AP / 12 CR (20 files, adding `index-c10-row`-class rows). No C10 review has
landed since; census 19:26:53→cutoff shows only `c12-evidence-sha-fix` and `exit-citations-fix`.

## 5. Verdict

**All three requested facts verify exactly for the second time today — 447 B, 9 fully-terminated lines,
`311b2b00…e07a4c` — tracked, porcelain-clean, HEAD-blob-identical, mtime-frozen at 2026-12-16 18:45:20Z, with
the complete four-item header and the exit-0/empty-match-set record intact.** C10's disposition is unchanged:
artifact acceptance-grade, newest verdict APPROVED, one true defect remaining being `INDEX:20` itself — whose
"INCOMPLETE HEADER / Untracked" wording the live file demonstrably contradicts.
