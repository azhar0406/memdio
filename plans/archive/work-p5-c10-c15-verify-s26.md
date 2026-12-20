# WORK — P5 C10/C15 status verification (session 26, read-only)

**Task:** verify the claims in `plans/work-p5-c10-c15-status-s25.md` against live files.
**Mode:** READ-ONLY. No source, test, `PARITY.md`, decision, evidence or plan file was edited; no Git mutation; no test suite, build, benchmark or network call. Only this report file was written.
**Capture:** 2026-12-17 (session 26), `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`) — the same HEAD the s25 note cites.
**Criteria source:** `plans/phase5-exit-criteria.md:14` (C10), `:19` (C15) — line numbers correct.

## 1. Claim-by-claim result

| # | Claim (s25 note) | Live check | Verdict |
|---|---|---|---|
| 1 | C10 filtered command exits 0 | `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'` → rc 0 | ✅ |
| 2 | Raw grep has exactly two matches, both `DSP` | `PARITY.md:20` and `PARITY.md:46`, both containing `DSP`; nothing in the parity test files or `test_codec_parity_matrix.py` | ✅ |
| 3 | The quoted raw match text | Both lines match the note's quotes (`PARITY.md:20` `_PyMC` … L163–171; `:46` N5 row with `NotImplementedError` / no framing bytes) | ✅ |
| 4 | C10 evidence `phase5-results/c10-no-pymc-grep.txt`: 447 B, command, grep 3.8 / bash 5.2.15, host, UTC 2026-12-16T18:45:09Z, exit 0, empty output, committed by `dfdef82` | File is 447 B, all fields present as stated, mtime Dec 16 18:45; last commit touching it is `dfdef82` | ✅ |
| 5 | C15 shell set equality diff exits 0 (4 vs 4) | `diff <(ls tests/test_*parity*.py \| xargs -n1 basename \| sort) <(grep -oE 'test_[A-Za-z0-9_]*parity[A-Za-z0-9_]*\.py' PARITY.md \| sort -u)` → rc 0; both sides: `test_codec_parity_matrix.py`, `test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py`, `test_parity_native_locator.py` | ✅ |
| 6 | Python set-equality form PASS, missing `[]`, extra `[]` | The saved evidence file's command is exactly that form and prints `missing []`, `extra []`, `SET EQUALITY: PASS` | ✅ |
| 7 | Forbidden wording `approximate parity` → rc 1; stricter `approximate\|approx` → rc 1 | `grep -niE 'approximate\|approx' PARITY.md` → rc 1 (no match) | ✅ |
| 8 | C15 evidence `c15-parity-doc-set-equality.txt`: 2,342 B, Python 3.11.2 / grep 3.8, UTC 2026-12-16T18:45:12Z, PASS, forbidden grep exit 1, committed by `dfdef82` | File is 2,342 B and contains all those fields and exit codes | ✅ |
| 9 | Inputs unchanged since the evidence capture: `PARITY.md` and `tests/` last changed by `dfdef82` (08:28Z), clean in the worktree | `git log -1 -- PARITY.md tests/` = `dfdef82`; `git status --porcelain PARITY.md tests/` empty | ✅ |
| 10 | Cross-references `plans/work-p5-c9-c10-c11-c15-recheck-s25.md` §2 / §4 | File exists (5,110 B) | ✅ (existence; section contents not re-audited) |
| 11 | C13 has no green CI run; C16 is a manual review | Out of scope for this task; noted only, not re-verified | — |

## 2. Defects

None found. Every checkable claim reproduces at `e1b9066`.

Minor notes (not defects):
- The shell `diff` line uses bash process substitution; under `/bin/sh` (`dash`) it fails with a
  syntax error. It is only valid when run with bash, which the note's evidence file records
  (`GNU bash 5.2.15`). Worth stating the shell explicitly if the command is reused.
- The note's "today's rerun" cannot be proven from the files (no new evidence file was written); this
  verification independently reproduced both results instead.

## 3. Verdict

`plans/work-p5-c10-c15-status-s25.md` is accurate: C10 and C15 both hold locally at `e1b9066`
(grep exit 0 with only DSP-filtered matches; set equality in both directions; no approximate wording),
and its evidence-file citations match the files on disk.

## 4. Commands used (read-only)

```bash
grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md
! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'
bash -c 'diff <(ls tests/test_*parity*.py | xargs -n1 basename | sort) <(grep -oE "test_[A-Za-z0-9_]*parity[A-Za-z0-9_]*\.py" PARITY.md | sort -u)'
grep -niE 'approximate|approx' PARITY.md
ls -l phase5-results/c10-no-pymc-grep.txt phase5-results/c15-parity-doc-set-equality.txt
cat phase5-results/c10-no-pymc-grep.txt phase5-results/c15-parity-doc-set-equality.txt
git log --oneline -1 -- PARITY.md tests/
git status --porcelain PARITY.md tests/
```

## 5. Files

| Path | Status |
|---|---|
| `plans/work-p5-c10-c15-verify-s26.md` | created (this report) |
