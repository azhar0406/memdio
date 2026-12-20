# P5-C3-TEST-EXIST-S26 — live existence/line-count record for the C3 test file

**Task:** Record that the C3 test file named by `plans/phase5-exit-criteria.md:7` (criterion 3, Python/native byte parity) exists, with its live line count, byte size and sha256, using a read-only command.
**Mode:** READ-ONLY. Only this report was written: no source, plan, decision or evidence file edited; no Git mutation; no benchmark; the test was NOT run.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), `git status` shows only ` M status.md` (plus untracked plan files) — no tracked source/evidence changes.

## 1. Source of truth for the path

`plans/phase5-exit-criteria.md` line 7:

> 3. **Python/native byte parity and authority/ECC guards pass.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` exits 0. **Local-only.**

The path named there is `tests/test_native_python_byte_parity.py`.

## 2. Live facts (read-only, no test run)

| Item | Live value |
|---|---|
| Path | `tests/test_native_python_byte_parity.py` |
| Existence | **exists** (`ls -la`: `-rw-r--r--`, regular file, 17,529 B) |
| Lines | **436** (`wc -l -c` → `436 17529`) |
| Bytes | **17,529** |
| sha256 | `1b7c3a75a83a040336c0e338c23a4f23bebd5a000b6c19145c21db44e8205379` |
| mtime | `2026-12-17 18:55` (`ls -la`) |
| HEAD | `e1b9066` (`wip(s24): final worker outputs and status before close`) |

## 3. Read-only commands used (capture context)

```
cat tests/test_native_python_byte_parity.py (head)   # existence + purpose check
wc -l -c tests/test_native_python_byte_parity.py     # 436 17529
sha256sum tests/test_native_python_byte_parity.py     # 1b7c3a75... (value above)
git log --oneline -1                                # e1b9066
git status --short                                 # M status.md + untracked plans/*
ls -la tests/test_native_python_byte_parity.py       # exists, 17,529 B
```

All were read-only. The test was not executed (this is an existence/line-count record, not a parity run).

## 4. What this task did not do

- No source, plan, decision or evidence file edited; no test run; no benchmark.
- No Git mutation; no commit, branch change or push.
- No claims about whether the C3 criterion passes (the test was not run); only the live existence/size/sha256 facts were recorded.
