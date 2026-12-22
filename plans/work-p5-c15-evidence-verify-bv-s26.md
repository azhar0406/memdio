# P5-C15-EVIDENCE-VERIFY-BV-S26 — c15 evidence facts (2,342 B / 41 L / `5d62a968`), live

**Capture cutoff: 2026-12-17 19:01:31Z** (identity re-measured 19:00:21Z — ninth byte-identical read today; the
file has not moved since its capture mtime yesterday). Read-only: only this file written; no source/plan/evidence
edit, no Git mutation, no benchmark. Repo `phase5-parity` @ `e1b9066412d4…`.

## 1. Requested facts — verified exactly

`phase5-results/c15-parity-doc-set-equality.txt`:

| Claim | Live at 19:00:21Z | Verdict |
|---|---|---|
| 2,342 B | `stat -c %s` = **2,342** | **VERIFIED** |
| 41 L | `wc -l` = **41** and `awk END{NR}` = **41** → fully newline-terminated | **VERIFIED** |
| sha `5d62a968` | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` | **VERIFIED**, 64-hex |
| Git | `git ls-files` → 1 (tracked); `git status --porcelain` for the path empty (status 0); `git show HEAD:<path> \| sha256sum` = same sha | tracked, clean, **byte-identical to HEAD** |
| mtime | **2026-12-16 18:45:20Z** — the only *yesterday*-frozen artifact in this verification family (8 s after its in-file `UTC timestamp: 2026-12-16T18:45:12Z`, `:25`) | frozen |

Recorded-result markers re-checked line-exact: `:33` `SET EQUALITY: PASS`, `:34` **`Exit code 1: 0`**, `:37`
`(no output — empty match set)`, `:38` **`Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)`**,
`:40–41` `Verdict: PASS …`. Provenance header complete: exact commands `:1–22` (python set-difference both ways;
`grep -niE 'approximate[[:space:]]+parity' PARITY.md`), `Tool version: Python 3.11.2 (.venv…); GNU grep 3.8;
GNU bash 5.2.15` `:23`, host `:24`, UTC `:25`. Live corroboration at cutoff: the forbidden wording still does not
appear in `PARITY.md` (grep count **0**), so the inverted-grep result remains reproducible in spirit — the
recorded commands themselves were **not** re-run (read-only task).

## 2. INDEX row 15 — third capture today showing the same false descriptors

`INDEX.md:25` at 19:01:31Z still reads `**PRESENT, INCOMPLETE HEADER** | Untracked; …` — "INCOMPLETE HEADER"
false (the demanded header sits at `:23–25`), "Untracked" false (row §1). One-line rewrite still pending;
same stale-INDEX family as `:11`, `:12`, `:22` (stale BLOCKED clause) and the `:26`-vs-`:50` contradiction.

## 3. Review state

18 C15-scoped reviews: **8 APPROVED / 10 CHANGES_REQUESTED**, 0 BLOCKED — unchanged since the 18:46:48Z capture.
Newest verdict remains **APPROVED `review-work-p5-ev-c15-identity-s26.md` (1,356 B, 18:44:59Z)**; before it the
APPROVED chain 18:02:20 (`lines`) and 18:37:44 (`set-check`). Census 18:59:48→cutoff: two reviews landed
(`index-c2-row`, `c9-final-approval`) — neither C15-scoped, so nothing moved. No CR has targeted the evidence
itself today; every CR hit a report.

## 4. Verdict

**All three requested facts verify exactly at 19:00:21Z — 2,342 B, 41 terminated lines, `5d62a968…f3df` —
tracked, porcelain-clean, HEAD-blob-identical, with both exit records (`Exit code 1: 0` / `Exit code 2: 1`
with the expected-no-match rationale) and the PASS verdict line intact.** C15 remains the strongest evidence
position in the set: green, self-explanatory, inverted-grep-aware, under an APPROVED identity review 16 minutes
old. Its sole blemish is `INDEX:25` itself, now documented false at three separate captures today (18:26Z,
18:46Z, 19:01Z).
