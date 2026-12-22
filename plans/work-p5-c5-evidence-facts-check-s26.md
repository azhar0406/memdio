# P5-C5 Evidence Facts Check (s26)

**Task:** Verify the claims in `plans/work-p5-c5-evidence-facts-s26.md` live, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark (pytest `--collect-only` only). Only this report written.
**Capture:** 2026-12-17T14:28:42Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`, branch `phase5-parity`).

## 1. Evidence file facts (§1)

`phase5-results/c5-codec-determinism-s24.txt`:

| Claim | Live | Match |
|---|---|:---:|
| 858 bytes, 19 lines | `wc -l -c` → 19 / 858 | YES |
| SHA-256 `9e2b1353…c17a41` | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` | YES |
| Git blob `45398588…cc0b0b8` | `git hash-object` → `45398588c2b640dcca17b6580545776a5cc0b0b8` | YES |
| Tracked | `git ls-files` lists it; `git status --porcelain` empty | YES |
| Command L1 | `command=MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py` | YES |

## 2. Exit marker (§2)

L16 `4 passed in 2.42s`, L18 `exit_code=0`, L19 `skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)` — all present verbatim. (L17 is `--- end pytest output ---`; the report's excerpt skips it, which is not a factual error.)

## 3. Test count (§3)

- Evidence pass count: 4. Skip/failure line: 4 passed, 0 skipped, 0 failed.
- `tests/test_codec_determinism.py`: `grep -c '^def test_'` → **4**.
- Live `--collect-only` → **4 tests collected**, exit 0.

Three-way agreement on 4: YES.

## 4. Test file and cross-references (§4)

- Test file: 222 lines, 7,668 bytes, blob `5c4c1eb6589e8337cf8a56a9762dd108eb00d2c9` → matches `work-p5-c5-test-file-s26.md`.
- All five cited C5 reports exist; the 858 B/hash figures appear in `determinism-facts`, `evidence-ls` (`:28` hash) and `hash` reports as claimed.
- INDEX statement: `phase5-results/INDEX.md:15` indeed lists the 16-variant C5 CI matrix as PENDING.

## 5. Verdict

**Approved.** Every claim in `work-p5-c5-evidence-facts-s26.md` reproduces exactly live: 858 B / 19 L / `9e2b1353…`, blob `45398588…`, tracked and clean; exit marker `exit_code=0` with PASS(4/0/0); test count 4 agreed across the evidence, source `def test_` count and a live collect-only; test file 222 L / 7,668 B / blob `5c4c1eb6…`; INDEX still PENDING for the CI matrix. No defect found.
