# P5-C15-EVIDENCE-SHA-HIGH-S26 — c15 evidence identity + INDEX row 15, live

**Capture cutoff: 2026-12-17 18:46:48Z** (identity re-measured same minute; identical to all six earlier reads
today). Read-only: only this file written; no source/plan/evidence edit, no Git mutation, no benchmark, no re-run
of the recorded python/grep pair. Repo `phase5-parity` @ `e1b9066412d4…`.

## 1. Requested identity — verified exactly

`phase5-results/c15-parity-doc-set-equality.txt`:

| Claim | Live at 18:46:48Z | Verdict |
|---|---|---|
| 2,342 B | `stat -c %s` = **2,342** | **VERIFIED** |
| 41 L | `wc -l` = **41** (file fully newline-terminated) | **VERIFIED** |
| sha `5d62a968` | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` | **VERIFIED**, 64-hex |
| Git state | `git ls-files` → 1 (tracked); `git status --porcelain` empty | tracked + clean |
| HEAD blob | `git show HEAD:<path> \| sha256sum` = same SHA-256 | byte-identical to commit |
| mtime | **2026-12-16 18:45:20Z** — yesterday evening, 8 s after the in-file `UTC timestamp: 2026-12-16T18:45:12Z` (`:25`) | frozen since capture |

Recorded results re-checked verbatim: `:33` `SET EQUALITY: PASS`, `:34` **`Exit code 1: 0`**, `:37` grep empty
match, `:38` **`Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)`**, `:40–41` `Verdict: PASS …`.
Provenance header (commands `:1–22`, tool versions `:23`, host `:24`, UTC `:25`) is complete.

## 2. INDEX row 15 (`INDEX.md:25`) — still wrong, unchanged since 18:26Z

Live text: `| 15 | Docs/test filename set equality | c15-parity-doc-set-equality.txt | **PRESENT, INCOMPLETE
HEADER** | Untracked; verify it includes both-direction comm output and forbidden-wording grep. Missi…` —
**both governing descriptors are false live**: (a) "INCOMPLETE HEADER" — the header the row itself demands is
present at `:23–25`; (b) "Untracked" — the file is tracked and its content is inside HEAD (blob sha match above).
Only "PRESENT" is correct. This is the same stale-INDEX defect family as `:11`, `:12`, `:22` and the `:26`-vs-`:50`
contradiction; the one-line fix (rewrite row 15 to "PRESENT, complete header; tracked") remains unapplied.

## 3. Review state (context for the row)

18 C15-scoped reviews at cutoff: **8 APPROVED / 10 CHANGES_REQUESTED**, 0 BLOCKED. Two approvals landed since
the 18:26Z census: **18:37:44 `review-work-p5-c15-set-check-s26.md`** and **18:44:59
`review-work-p5-ev-c15-identity-s26.md` (1,356 B) — newest C15 verdict**, an independent identity re-measurement
of exactly the fields in §1. Census 18:46:08→cutoff: quiet (no new reviews at all). The last CR against a C15
report was 17:19:47; no CR has touched the evidence itself all day.

## 4. Verdict

**At 18:46:48Z the artifact verifies exactly as requested — 2,342 B, 41 lines, `5d62a968…f3df`, tracked,
porcelain-clean, byte-identical to its HEAD blob, frozen since 2026-12-16 18:45:20Z — with its green markers
(`Exit code 1: 0`, `Exit code 2: 1` expected, `SET EQUALITY: PASS`, `Verdict: PASS`) all in place.** The only
defect around it is `INDEX.md:25` itself: "INCOMPLETE HEADER / Untracked" are both demonstrably false and have
been since before noon; three consecutive approvals (18:02:20 / 18:37:44 / 18:44:59Z) keep re-confirming the
evidence while the row stays stale.
