# P5 C15 — live check of `work-p5-c15-set-facts-s26.md`

**Task:** verify the claims in `plans/work-p5-c15-set-facts-s26.md` against live files, read-only.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, decision,
evidence, review or fixture file was edited, created, moved or deleted; no Git mutation; no network
call; no test, build or benchmark. The set-equality and wording commands were re-run as read-only
scans (the Python form writes nothing; `diff` was redirected to a scratch file outside the repo).
**Capture:** 2026-12-17T14:38–14:44Z (UTC from `date -u`). **Repo:** `/home/node/work/memdio`,
branch `phase5-parity`, `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); tracked tree
differs from HEAD only by ` M status.md`.

**Citations.** `facts` = `plans/work-p5-c15-set-facts-s26.md`; `exit :N` =
`plans/phase5-exit-criteria.md`; `ev` = `phase5-results/c15-parity-doc-set-equality.txt`.

---

## 0. Bottom line

**Every C15 claim in the facts report reproduces exactly.** The shell set-equality command returns
an empty diff at exit 0 with the same four names on both sides (9 raw mentions → 4 unique); the
duplicate-sensitivity control fails with exactly 7 diff lines and 5 duplicate entries; dash really
does reject the process substitution; the Python form from the evidence file prints empty
`missing`/`extra` and `SET EQUALITY: PASS` at exit 0; both forbidden-wording greps exit 1; and the
evidence file is 41 lines / 2,342 B / sha `5d62a968…f3df`, tracked and clean, with the stated
attribution commits. One methodological defect: the "stricter form" grep is written with `\|` inside
`grep -E`, which matches a literal pipe, not alternation, so that command cannot match "approx" and
its exit 1 is vacuous — the genuine alternation form also exits 1, so the conclusion stands.

| Claim (`facts`) | Live re-check | Result |
|---|---|---|
| Criterion text at `exit :19` (C15, local-only, filenames equal, no "approximate parity") | `sed -n '19p'` | **VERIFIED** — quoted accurately, including the "confirm no 'approximate parity' wording" clause |
| Shell command: `diff` of the sorted `basename` of `ls tests/test_*parity*.py` against the sorted unique `grep -oE` extraction from `PARITY.md` → empty diff, exit 0 | re-ran under `bash -c` | **VERIFIED** — no output, exit 0 |
| Left side (4): codec_parity_matrix, loader_pipeline_parity, native_python_byte_parity, parity_native_locator | `ls tests/test_*parity*.py` | **VERIFIED** — exactly those four files |
| Right: 9 raw mentions → 4 unique, identical to left | line counts over the `grep -oE` output before and after `sort -u` (9, then 4) | **VERIFIED** |
| Without `-u`: diff exits 1, 5 duplicate entries, 7 output lines including hunk headers | `diff` without `sort -u`, exit + `wc -l` captured | **VERIFIED** — exit 1, 7 lines (`1a2,3` + 2 names, `2a5,7` + 3 names) |
| Bash required; `/usr/bin/sh` (dash) fails with `Syntax error: "(" unexpected` | `sh -c 'diff <(…) <(…)'` | **VERIFIED** — exact error |
| Python form from `ev` → `missing []`, `extra []`, `SET EQUALITY: PASS`, exit 0 | re-ran the same `-c` program verbatim | **VERIFIED** — identical output, exit 0; `listed` has 6 entries, `listed_parity` 4, `actual` 4 |
| `grep -niE 'approximate[[:space:]]+parity' PARITY.md` → exit 1, empty | re-ran | **VERIFIED** |
| "Stricter" `grep -niE 'approximate\|approx' PARITY.md` → exit 1, empty | re-ran | **TRUE BUT VACUOUS** — under `-E` the backslash makes the pipe literal, so the pattern is the string "approximate" + pipe + "approx"; the real alternation form (unescaped pipe) also exits 1 with no match, so the intended conclusion holds |
| `ev`: 41 lines, 2,342 B, sha `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`, tracked, clean | `wc`, `sha256sum`, `git status --porcelain` | **VERIFIED** (all exact; status empty) |
| `PARITY.md` last change `df4d6f9` 2026-12-13T01:03:19+05:30; `tests/` last `dfdef82` 2026-12-17T08:28:07+00:00 | `git log -1 --format` per path | **VERIFIED** — both hashes and timestamps exact; the split-attribution explanation (a combined path log would show `dfdef82`) is correct |
| Records checked exist: `work-p5-c10-c15-verify-fix-s26.md` (latest C15 verification), `review-work-p5-c10-c15-verify-s26.md`, `ev` | `ls -l` | **VERIFIED** (`work-p5-c10-c15-verify-fix-s26.md` 16,638 B, 14:00:48Z; review 3,708 B, 13:53:17Z) |

---

## 1. Set equality, both forms

The shell form compares `basename`-ed, sorted test filenames against every `test_…parity….py`
mention in `PARITY.md`, de-duplicated with `sort -u`. Live: four files on disk, four unique
mentions, empty diff, exit 0. The report's duplicate-sensitivity control is also exact: dropping
`sort -u` leaves 9 right-side lines against 4 left, producing five duplicates and seven diff output
lines, exit 1. So the report's claim that `sort -u` turns this into a set comparison rather than a
multiset-vs-set comparison is correct.

The dash check is right as well: the command relies on process substitution, which POSIX `sh` on
Debian (dash) rejects with `Syntax error: "(" unexpected`. That is a shell-portability fact about
the command, not a defect in the evidence.

The Python form reproduced identically from the evidence file's own program: `listed` contains six
`tests/test_*.py` names (including `test_codec_determinism.py` and
`test_rust_dsp_cross_language.py`, which are not parity-named), `listed_parity` and `actual` are the
same four names, and both differences are empty with `SET EQUALITY: PASS` at exit 0.

## 2. Wording check — one vacuous command

Criterion 15 forbids "approximate parity" wording. The required form
`grep -niE 'approximate[[:space:]]+parity' PARITY.md` exits 1 with no output, which is the
load-bearing check and it holds.

The report adds a "stricter form" `grep -niE 'approximate\|approx' PARITY.md` and says "Both were
run separately; the two claims are true." Both statements are literally true, but the second
command does not test what it appears to test: in POSIX ERE (which `-E` selects), `\|` matches a
literal `|` character, so the pattern is the string `approximate|approx`, which cannot occur in
normal prose. Its exit 1 is therefore vacuous evidence about "approx" wording.

The underlying question is still fine: `grep -niE 'approximate|approx' PARITY.md` (real
alternation) also exits 1 with no match, which I ran to confirm. No wording defect exists in
`PARITY.md`; only the command form in the report needs correcting if it is ever quoted as a
stricter gate.

## 3. Evidence identity and attribution

- `phase5-results/c15-parity-doc-set-equality.txt`: 41 newline-terminated lines, 2,342 B,
  `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`, tracked, no working-tree
  change. Its recorded commands match what the report says it re-ran; its own verdict block
  (`Exit code 1: 0`, `Exit code 2: 1`) is internally consistent.
- Attribution: `git log -1 -- PARITY.md` = `df4d6f9 2026-12-13 01:03:19 +0530`;
  `git log -1 -- tests/` = `dfdef82 2026-12-17 08:28:07 +0000`. A combined log over both paths
  returns `dfdef82`, which is exactly the trap the report's correction describes.

## 4. Corrected status statement

- **C15 set equality: PASS (local).** Shell and Python forms agree, in both directions, on the same
  four parity test filenames; the evidence file is intact and unmodified.
- **Forbidden wording: PASS.** No "approximate parity" and no "approx" occurrence in `PARITY.md`.
- **Document defect:** the "stricter form" grep in `facts §3` uses `\|` under `-E` and is vacuous;
  replace it with `grep -niE 'approximate|approx' PARITY.md` if a stricter check is wanted.
- **No other defect:** every other figure in the facts report reproduces.

## 5. Read-only statement

No file other than this report was written inside the repo; no Git mutation, no network call, no
test, build or benchmark. The `diff` control used a scratch file under `/tmp`, outside the project.
Facts came from `ls`, `wc`, `sha256sum`, `sed`, `grep`, `git log`, `git status`, `bash -c`, `sh -c`
and one verbatim `.venv/bin/python -c` run of the recorded program. Caveat: `PARITY.md` and `tests/`
are clean now; the check is capture-bound at 14:38–14:44Z.
