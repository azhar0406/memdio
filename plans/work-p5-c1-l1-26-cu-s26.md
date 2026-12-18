# P5-C1-L1-26-CU-S26 — L1-26 of `c1-goldens-check.txt`

**Task:** quote lines 1-26 verbatim of `phase5-results/c1-goldens-check.txt`.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Item | Live value |
|---|---|
| Path | `phase5-results/c1-goldens-check.txt` |
| Size / lines | 3,003 B / 51 lines |
| SHA-256 | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` |

## L1-26 (verbatim)

```
================================================================================
CRITERION 1 — GOLDEN VECTORS STABLE (no drift)
Evidence file : phase5-results/c1-goldens-check.txt
Host OS       : Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
UTC timestamp : 2026-12-17T03:23:47Z (start) – 2026-12-17T03:23:59Z (end)
Repository    : /home/node/work/memdio · branch phase5-parity
                HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e (full SHA)
Dirty state   : WORKTREE DIRTY at run time — `git status --porcelain` showed
                63 entries just before the run and 72 while composing this file
                (the difference is evidence files created this session). Of
                those entries, 13 are modified tracked files:
                  .github/workflows/parity.yml
                  memdio-rs/src/dsp.rs
                  memdio-rs/src/lib.rs
                  memdio-rs/tests/byte_parity.rs
                  memdio-rs/tests/gen_parity_goldens.py
                  plans/phase5-test-mapping.md
                  scripts/phase5_verify.sh
                  status.md
                  tests/_parity_native.py
                  tests/test_codec_determinism.py
                  tests/test_loader_pipeline_parity.py
                  tests/test_native_python_byte_parity.py
                  tests/test_parity_native_locator.py
                This evidence describes exactly that dirty state; it is not a
                clean-HEAD claim.
```

No line in L1-26 is empty; continuation lines are indented to align with the values. L25 contains an em dash (`—`). All lines end with a single LF.

## Result

L1-26 quoted above: the criterion-1 banner, evidence path, host OS, UTC window, repository/branch/HEAD, the dirty-state block (63/72 porcelain entries, 13 modified tracked files), the "not a clean-HEAD claim" note (L25-26), ending just before the interpreter line (L27). Whole file: 3,003 B, 51 lines, SHA-256 `68f5344e…5b739`.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c1-l1-26-cu-s26.md` | created (this report) |
