# WORK — C10 exit marker and command facts (session 26, read-only)

**Task:** verify the C10 exit marker and command facts from the header-verify report (`plans/work-p5-c10-header-lines-s26.md`) live.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no benchmark. Only this report was written.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Facts in the evidence file

`phase5-results/c10-no-pymc-grep.txt` (9 lines, 447 B, tracked, clean):

| Line | Content |
|---|---|
| L1–2 | `Exact command (run from /home/node/work/memdio):` / `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'` |
| L3 | `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| L7 | `Exit code: 0 (expected: inverted grep found no matches)` |
| L8–9 | `Output:` / `(no output — empty match set)` |

## 2. Live re-run (under Bash, as the command needs a pipeline)

```bash
grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md; echo "first_rc=$?"
grep -rn '_PyMC' … | grep -v 'DSP'; ps=("${PIPESTATUS[@]}")
! grep -rn '_PyMC' … | grep -v 'DSP'; echo "proof_rc=$?"
```

| Fact | Recorded | Live | Verdict |
|---|---|---|---|
| Raw first grep | — | exit **0**, two matches, both DSP-labelled (`PARITY.md:20`, `PARITY.md:46`) | matches prior C10 analysis |
| Filtered pipeline | empty output | empty output; `PIPESTATUS` = **0 1** | ✅ |
| Proof exit (L7) | 0 | **0** | ✅ |
| Tool versions (L3) | GNU grep 3.8; bash 5.2.15(1) | identical | ✅ |
| Command (L1–2) | as shown | reproduces verbatim | ✅ |

## 3. Notes on wording (not header defects)

1. L7's parenthetical "inverted grep found no matches" is imprecise: the raw grep **does** find two matches; they are removed by `grep -v 'DSP'`. The exit 0 is backed by first=0 / filter=1, not by a match-free file set.
2. L9 "no output — empty match set" refers to the **filtered** output; the raw match set is two DSP lines. Both are consistent with the documented C10 predicate ("no non-DSP `_PyMC` line remains").
3. A plain `sh` (dash) shell rejects `PIPESTATUS`/arrays (`Syntax error: "(" unexpected`); the command must be run under Bash, as the fix2 recheck states.

## 4. Result

The exit marker (L7 = 0) and command facts reproduce: proof exit 0 with `PIPESTATUS` 0/1, empty filtered output, and matching grep/bash versions. The header's exit line is correct; only its "found no matches" wording is loose, since the raw grep has two DSP-only matches.

## 5. Commands used (read-only)

```bash
sed -n '1,2p;7,9p' phase5-results/c10-no-pymc-grep.txt
bash <<'EOF'
grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md; echo "first_rc=$?"
grep -rn '_PyMC' … | grep -v 'DSP'; ps=("${PIPESTATUS[@]}"); echo "${ps[0]} ${ps[1]}"
! grep -rn '_PyMC' … | grep -v 'DSP'; echo "proof_rc=$?"
grep --version; bash --version
EOF
```

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p5-c10-exit-facts-s26.md` | created (this report) |
