# P5-C9-EVIDENCE-FACTS-BX-S26 — c9-no-tolerance-grep.txt (720 B / 13 L / `a3e5cb74`), live

**Capture cutoff: 2026-12-17 19:11:33Z.** Read-only: only this file written; no source/plan/evidence edit, no
Git mutation, no benchmark. Repo `phase5-parity` @ `e1b9066412d4…`.

## 1. Requested identity — verified exactly

`phase5-results/c9-no-tolerance-grep.txt`:

| Claim | Live at 19:11:03Z | Verdict |
|---|---|---|
| 720 B | `stat -c %s` = **720** | **VERIFIED** |
| 13 L | `wc -l` = `awk END{NR}` = **13**, fully newline-terminated | **VERIFIED** |
| sha `a3e5cb74` | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` (64-hex) | **VERIFIED** |
| Git | `git ls-files` 1 path; `git status --porcelain`-empty; `git show HEAD:<path> \| sha256sum` = same sha | tracked, clean, HEAD-identical |
| mtime | **2026-12-16 18:45:20Z** — the same frozen batch as c10/c11/c15 (all four stamped the same second, with a recorded header time of `2026-12-16T18:45:09Z` inside each) | frozen since yesterday |

## 2. Content, verbatim by line (`cat -A`, 13/13)

`:1` `Exact command (run from /home/node/work/memdio):` → `:2` `! grep -rnE
'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py
tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` — inverted grep (`!`), criterion-9 pattern,
criterion-9 file set; `:3` tool versions (GNU grep 3.8; bash 5.2.15) · `:4` host (Debian 12, Linux
7.0.0-38-generic x86_64) · `:5` `UTC timestamp: 2026-12-16T18:45:09Z` · blank `:6` · `:7–9` an explicit **scope
note**: "verbatim criterion-9 file set per plans/phase5-exit-criteria.md and the supervisor decision in
decisions.md (2026-12-13). `tests/test_rust_dsp_cross_language.py` is out of scope and was not scanned" · blank
`:10` · `:11` **`Exit code: 0 (expected: inverted grep found no matches)`** · `:12` `Output:` · `:13`
`(no output — empty match set)` (UTF-8 em dash). **Live corroboration: a read-only re-run of the exact pipeline
at 19:11Z returns rc=0** — the no-numeric-tolerance claim still holds across the same file set.

## 3. INDEX row 9 (`INDEX.md:19`) — the stalest row in the sweep, and now formally flagged

Live text: `| 9 | No numeric tolerance | c9-no-tolerance-grep.txt | **PRESENT, NOT ACCEPTANCE-GRADE** |
Untracked; its command (`grep -r -v ... plans/phase5-exit-criteria.md`) is not the criterion-9 grep: no
inverted `!`, wrong file set. Re-run needed. |` — **every descriptor is stale against the live artifact**: the
file IS the criterion-9 grep with inverted `!` and the correct file set (and an explicit scope note); it IS
tracked, with header and exit record. The row describes a *superseded* capture. The 19:10:34Z APPROVED
`review-work-p5-index-c9-row-s26.md` independently verified exactly this (row wording quoted ✓, artifact 720 B
/ 13 L / `a3e5cb74…` ✓, "the report correctly identifies the INDEX note's tracking and command/scope claims as
stale") — so a C9-row rewrite is now an approved, pending action, not just my assertion.

## 4. Review state

17 C9-scoped reviews: **11 APPROVED / 6 CHANGES_REQUESTED**, 0 BLOCKED — the best ratio in the sweep. Tail:
17:40:21 AP claims · 17:55:35 CR claims-check · 18:00:34 CR evidence-sha-check · 18:42:12 AP ev-c9-identity ·
18:59:51 **CR** `review-work-p5-c9-final-approval-s26.md` (3,260 B — hit its source report's `:30`
hash-search/required-change claims, not the artifact) · **19:10:34 APPROVED `index-c9-row` review — newest C9
verdict, one minute before capture**. Census 19:09:55→cutoff: `index-c9-row` and `index-c7-row` landed; the
c9 final-approval report fix remains the one open editorial item.

## 5. Verdict

**All three requested facts verify exactly at 19:11:03Z — 720 B, 13 terminated lines, `a3e5cb74…09e1d` —
tracked, clean, HEAD-identical, the correct inverted criterion-9 grep with a complete header, scope note and
exit record, corroborated live (rc=0 re-run).** C9's artifact is acceptance-grade on its face; the only thing
stopping it from reading that way is `INDEX:19`, whose "NOT ACCEPTANCE-GRADE / Untracked / wrong command /
Re-run needed" wording describes a superseded file — and whose correction an APPROVED review (19:10:34Z) has
now blessed. The row rewrite + the `c9-final-approval` report's `:30` fix are the two remaining C9 actions.
