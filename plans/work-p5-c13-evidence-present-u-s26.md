# P5-C13-EVIDENCE-PRESENT-U-S26 — do `phase5-results/c13*` files exist?

**Task:** check whether `phase5-results/c13*` files exist live and record the absence with the `find` exit code.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Check

```
$ find phase5-results -maxdepth 2 -name 'c13*' 2>&1
(no output)
$ echo $?
0
```

**`find` exits 0 with no output.** Exit 0 means the search completed without error; it does **not** mean anything matched. No `phase5-results/c13*` file exists.

Corroborating checks:

| Check | Output | Exit |
|---|---|---:|
| `git ls-files 'phase5-results/c13*'` | empty | 0 |
| `git log --all --oneline -- 'phase5-results/c13*'` | empty (never committed) | — |
| `ls -d phase5-results/ci` | `No such file or directory` | 2 |

## Interpretation

Criterion 13 is the CI-only parity-matrix criterion; its required evidence (`c13-parity-ci-run.json`, `c13-parity-ci-run.txt`, `phase5-results/ci/<run-id>/matrix-jobs.json`) is absent from the tree and from history. `phase5-results/INDEX.md:23` likewise marks it CI-ONLY, and `:50` lists c13 among the entirely missing. The nonzero `ls` exit (2) is the reliable absence signal; `find`'s 0 is just "search ran fine".

## Result

No `phase5-results/c13*` files exist (`find` exit 0, empty output; `git ls-files` empty; no history; `phase5-results/ci/` absent).

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c13-evidence-present-u-s26.md` | created (this report) |
