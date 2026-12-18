# WORK — C10 exit marker and command facts (session 26, read-only, fix 2)

**Task:** correct `plans/work-p5-c10-exit-facts-fix-s26.md` per `plans/review-work-p5-c10-exit-facts-fix-s26.md` (CHANGES_REQUESTED, 2 changes).
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no benchmark. This report itself is the only file created.
**Capture:** 2026-12-18T04:01:13Z UTC, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Facts in the evidence file (unchanged, live)

`phase5-results/c10-no-pymc-grep.txt` (9 lines, 447 B, tracked, clean):

| Line | Content |
|---|---|
| L1–2 | `Exact command (run from /home/node/work/memdio):` / `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'` |
| L3 | `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| L7 | `Exit code: 0 (expected: inverted grep found no matches)` |
| L8–9 | `Output:` / `(no output — empty match set)` |

## 2. Correction 1: dash parameter expansion (replaces old L45 row)

Old row said `${PIPESTATUS[0]}` in dash "printed literally, status 0". That is only true with the expansion **suppressed by quoting**. Live, exact invocations:

```
$ dash -c 'echo "${PIPESTATUS[0]}"'      # double-quoted: dash parses it as expansion
dash: 1: Bad substitution                 # (stderr)
exit status 2

$ dash -c 'echo ${PIPESTATUS[0]}'        # unquoted: same
exit status 2

$ dash -c 'echo '"'"'${PIPESTATUS[0]}'"'"''   # i.e. echo '${PIPESTATUS[0]}' (single-quoted literal)
${PIPESTATUS[0]}
exit status 0
```

So the corrected statement is: **dash does not support `${PIPESTATUS[0]}`; it exits 2 with `Bad substitution`. The literal string `${PIPESTATUS[0]}` is printed only when expansion is suppressed by quoting** (e.g. `echo '${PIPESTATUS[0]}'`).

## 3. Correction 2: complete, reproducible commands (no ellipses)

Full operand set used everywhere: `tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md`.

### 3a. Bash (run as `bash -c '<command>'`)

```bash
grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md; echo "first_rc=$?"
grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'; ps=("${PIPESTATUS[@]}"); echo "${ps[0]} ${ps[1]}"
! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'; echo "proof_rc=$?"
```

Live results: raw first grep exit **0** with two matches (`PARITY.md:20`, `PARITY.md:46`, both DSP-labelled); filtered pipeline prints nothing and `PIPESTATUS` = **0 1**; negated proof exit **0**.

### 3b. Dash (`/bin/sh` → dash; run as `dash -c '<command>'`)

```bash
grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'; echo "unneg=$?"
! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'; echo "proof=$?"
ps=("${PIPESTATUS[@]}")
echo "${PIPESTATUS[0]}"
```

Live results: unnegated pipeline exit **1**; negated pipeline exit **0**; array capture rejected with status **2** (`Syntax error: "(" unexpected`); `echo "${PIPESTATUS[0]}"` status **2** (`Bad substitution`).

These dash commands use the **full criterion operand set** (not just `PARITY.md`), so the claim that the criterion command itself was checked under dash is now substantiated: dash pipeline exit 1, negated proof exit 0.

## 4. Notes on wording (unchanged)

1. L7's "inverted grep found no matches" is loose: the raw grep finds two DSP matches, removed by `grep -v 'DSP'`; the proof exit 0 comes from stages 0/1.
2. L9 "no output" refers to the filtered output.
3. Bash is needed only for `PIPESTATUS`/array capture; the criterion pipeline itself runs under dash.

## 5. Result

Both review items are applied: the dash parameter-expansion row is corrected (`Bad substitution`, exit 2; literal only when quoting suppresses expansion), and every listed command is complete and reproducible, with dash checks run over the full operand set. No evidence-file fact changed: L7 exit 0 is correct; only its wording is loose.
