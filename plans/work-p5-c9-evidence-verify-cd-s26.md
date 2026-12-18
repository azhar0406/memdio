# P5-C9-EVIDENCE-VERIFY-CD-S26 — c9-no-tolerance-grep.txt (720 B / 13 L / `a3e5cb74`), live (re-verification)

**Capture cutoff: 2026-12-17 19:31:03Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run beyond the read-only corroboration below. Repo `phase5-parity` @
`e1b9066412d4…`. **Second full live pass** (first: BX at 19:11:03Z, reported 19:13:00Z) — byte-identical.

## 1. Requested identity — all three claims VERIFIED

`phase5-results/c9-no-tolerance-grep.txt`:

| Claim | Live at 19:31:03Z | Verdict |
|---|---|---|
| **720 B** | `stat -c %s` = **720** | **VERIFIED** |
| **13 L** | `wc -l` = `awk END{NR}` = `tr -cd '\n' \| wc -c` = **13**, fully terminated (last byte LF) | **VERIFIED** |
| sha `a3e5cb74` | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` (64-hex) | **VERIFIED** |
| Git | `git ls-files` 1 path; `git status --porcelain` empty; `git show HEAD:<path> \| sha256sum` = same sha | tracked, clean, **HEAD-identical** |
| mtime | **2026-12-16 18:45:20Z** — frozen batch (same second as c10/c11/c15; header records `2026-12-16T18:45:09Z`) | frozen |

## 2. Content and live corroboration

Markers at the same line numbers as the BX pass: `:1–2` `Exact command …` + `! grep -rnE
'pytest\.approx|max_diff *<|1e-[0-9]' …` (inverted, criterion-9 pattern and file set) · `:3–5` complete four-item
header (GNU grep 3.8 / bash 5.2.15; Debian 12 host; UTC timestamp) · `:7–9` **scope note**: verbatim
criterion-9 file set per `plans/phase5-exit-criteria.md` and the 2026-12-13 supervisor decision,
`tests/test_rust_dsp_cross_language.py` explicitly out of scope · `:11` **`Exit code: 0 (expected: inverted grep
found no matches)`** · `:13` `(no output — empty match set)`. **Read-only re-run of the exact pipeline at this
capture returns rc=0** (third independent corroboration: BX 19:11Z also rc=0) — no numeric tolerance anywhere in
the criterion-9 set, then and now.

## 3. INDEX row 9 — still the stalest row in the sweep

`INDEX:19` unchanged: `**PRESENT, NOT ACCEPTANCE-GRADE** | Untracked; its command (grep -r -v ...
plans/phase5-exit-criteria.md) is not the criterion-9 grep: no inverted !, wrong file set. Re-run needed.` —
every descriptor contradicted by the live artifact (correct inverted grep, correct file set, complete header,
tracked, HEAD-identical). The rewrite is blessed by the **19:10:34 APPROVED `review-work-p5-index-c9-row-s26.md`**
(which independently verified 720 B / 13 L / `a3e5cb74…` and flagged the row's tracking and command claims as
stale) — the row edit itself is still outstanding.

## 4. Review state — unchanged at the top

Broad `.*c9` net: **11 APPROVED / 6 CHANGES_REQUESTED**, 0 BLOCKED — identical tally to the BX pass, still the
best ratio in the sweep (strict pattern: 8 AP / 6 CR). Tail unchanged: 18:00:34 CR evidence-sha-check (report
wording) · **18:42:12 APPROVED ev-c9-identity** · 18:59:51 CR c9-final-approval (its source report's `:30`
hash-search claim, not the artifact) · **19:10:34 APPROVED index-c9-row — newest C9 verdict**. Census
19:30:53→cutoff: quiet.

## 5. Verdict

**All three requested facts verify exactly for the second time today — 720 B, 13 fully-terminated lines,
`a3e5cb74…09e1d` — tracked, porcelain-clean, HEAD-blob-identical, mtime-frozen at 2026-12-16 18:45:20Z, with the
complete header, scope note and exit-0 record, and the no-numeric-tolerance claim corroborated live a third time
(rc=0).** C9 remains acceptance-grade on its face; its remaining open items are purely editorial: execute the
INDEX row rewrite the 19:10:34Z approval blessed, and fix the `:30` wording in the c9-final-approval report.
