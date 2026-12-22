# P5-C5-TEST-FILE-S26 — C5 test file exists, 222 lines, SHA-256 recorded

**Task:** verify the C5 test file exists, count its lines, record its SHA-256.
**Mode:** READ-ONLY. Only this report was written. No source, test, plan, decision or evidence file was
edited; no Git-mutating command; no benchmark, no pytest run. Checks were `ls`/`wc`/`sha256sum`,
`git ls-files`/`ls-tree`/`show`/`diff`, and an in-memory `ast.parse` (parse only, nothing imported or
executed).
**Capture:** 2026-12-17 (UTC) · branch `phase5-parity` · HEAD `e1b9066`
(`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`) · root `/home/node/work/memdio`.

**Verdict: the C5 test file exists and its facts are confirmed.** `tests/test_codec_determinism.py` is
present, tracked (blob `5c4c1eb6589e8337cf8a56a9762dd108eb00d2c9`), **222 lines**, **7,668 bytes**, and
**SHA-256 `e572c8578353391ada3006e7f6fe93b86ea19baedf2b1a11b9bca9d09a80653e`**. It is the determinism
suite that criterion 5 names: four `test_*` functions, including fresh-process SHA-256 equality and H1
seed/order goldens, and it parses as valid Python. All three live snapshot copies are byte-identical
to it, and four independent earlier records agree with every value.

---

## 1. Requirement basis

| Source | What it establishes |
|---|---|
| `plans/phase5-exit-criteria.md:9` | **Criterion 5 — Determinism passes**: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0, including fresh-process hashes and seed/order goldens; local-only |
| `plans/phase5-test-mapping.md:7` | `tests/test_codec_determinism.py` → “Python parity suite” → PASS |
| `phase5-results/INDEX.md:15` | Row 5 evidence: `c5-determinism-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` (16) — **PENDING** (CI matrix); the local evidence is `phase5-results/c5-codec-determinism-s24.txt` |
| `plans/work-p5-c5-test-exist-s26.md:34–35` | Prior s26 record: 7,668 B / 222 lines |
| `plans/review-work-p5-c5-determinism-s25.md:17` | Prior record: current test source SHA-256 `e572c857…a80653e`; snapshot copies match |
| `plans/work-p5-c11-test-evidence-s24.md:67` | Prior record: `tests/test_codec_determinism.py` → `e572c8578353391a…a80653e` |
| `plans/work-p5-c5-evidence-ls-s26.md` | Local C5 evidence file: 858 B, 19 lines, SHA-256 `9e2b1353…` |

## 2. File identity (fresh checks)

| Property | Value |
|---|---|
| Path | `tests/test_codec_determinism.py` |
| Exists | **yes** (`ls -l` → `-rw-r--r-- 1 root root 7668 Dec 16 18:55`) |
| Size | **7,668 bytes** |
| Mode | `644` (`100644` in Git) |
| Lines | **222** (see §3) |
| SHA-256 | `e572c8578353391ada3006e7f6fe93b86ea19baedf2b1a11b9bca9d09a80653e` |
| Git blob | `5c4c1eb6589e8337cf8a56a9762dd108eb00d2c9` (`git ls-tree HEAD`) |
| Tracked | **yes** (`git ls-files --error-unmatch` → 0) |
| Last commit touching it | `dfdef82` 2026-12-17T08:28:07Z “wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans” |
| Introduced | `aa45cb3` “test(parity): Python three-way parity, determinism, matrix and loader suites” |
| Decoding | valid UTF-8; 4 non-ASCII bytes (the two `§` characters at lines 77 and 190); no CRLF |

## 3. Line count — three independent methods

| Method | Result |
|---|---|
| `wc -l tests/test_codec_determinism.py` | **222** |
| Byte scan: `data.count(b"\n")` | **222** |
| `str.splitlines()` on the UTF-8 text | **222** |
| File ends with `\n` | yes (so the last line is a complete line) |
| CRLF count | 0 |

222 is the line count under every method; there is no missing-final-newline ambiguity.

## 4. It is the C5 determinism suite

`ast.parse` succeeds (no import executed). Module docstring: “Byte parity and determinism guards for the
Python codec implementations.” Four `test_*` functions:

| Line | Test | Criterion-5 element |
|---:|---|---|
| 108 | `test_ecc_reedsolo_equals_handrolled` | ECC backend equivalence |
| 181 | `test_codec_fresh_processes_have_identical_sha256` | **fresh-process hashes** (child interpreter runs the codec chain and prints SHA-256) |
| 189 | `test_bench_ordering_matches_h1_goldens` | **seed/order goldens** (`derive_seed`, `shuffle_cells`, `codec_order` vs the H1 golden book) |
| 205 | `test_native_ecc_matches_both_python_implementations` | native vs pure-Python equivalence |

The child-process script embeds `import hashlib` inside its own source string (current file line 132),
which is why removing the module-level import (see §6) is behavior-neutral.

## 5. Copies and prior-record agreement

Exactly four copies exist outside `.git`, and all four are byte-identical:

| Copy | SHA-256 (first 16) | Lines |
|---|---|---:|
| `tests/test_codec_determinism.py` (live) | `e572c8578353391a` | 222 |
| `phase5-results/source-snapshot-s24/tree/tests/test_codec_determinism.py` | `e572c8578353391a` | 222 |
| `phase5-results/source-snapshot-final-s24/tree/tests/test_codec_determinism.py` | `e572c8578353391a` | 222 |
| `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/tests/test_codec_determinism.py` | `e572c8578353391a` | 222 |

| Earlier record | Claim | Live result |
|---|---|---|
| `work-p5-c5-test-exist-s26.md:34–35,62` | 7,668 B / 222 lines | **matches** |
| `review-work-p5-citations-noncn-fix-s24.md:9` | 7,668 B / 222 lines | **matches** |
| `review-work-p5-c5-determinism-s25.md:17` | SHA-256 `e572c857…a80653e`; snapshot copies match | **matches** (live + 3 copies) |
| `work-p5-c11-test-evidence-s24.md:67` | SHA-256 prefix `e572c857…` | **matches** |
| `work-p5-c5-evidence-ls-s26.md` | Evidence file 858 B / 19 lines / SHA-256 `9e2b1353…` | **matches** (858 B, 19 lines, `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`) |

## 6. Evidence-run delta (disclosure, not a mismatch)

`phase5-results/c5-codec-determinism-s24.txt` records the criterion-5 run: command
`MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py`, `HEAD=64fae9b`,
`4 passed in 2.42s`, exit 0. Two facts bound that record:

1. **The evidence file pins no test-file hash.** It records HEAD and the snapshot-manifest SHA-256, but
   not the SHA-256 of `tests/test_codec_determinism.py`.
2. **The test file changed once after that HEAD.** `git show 64fae9b:tests/test_codec_determinism.py`
   is 223 lines, SHA-256 `ba8d5be75d228fb32c154d50e845fb8fa4ab46a38df68b2f0bbd8de7114d5080`; the
   current file is 222 lines, SHA-256 `e572c857…`. The whole delta is one removed top-level line —
   `import hashlib` — in commit `dfdef82`:
   `@@ -2,7 +2,6 @@ … -import hashlib`. The import is unused at module level (the only use is inside
   the child-process script string), so the delta is behavior-neutral.

Because the evidence run used a **dirty worktree** (its own text notes a historical dirty state), the
bytes actually exercised cannot be proven from the record. This does **not** change any requested fact:
the current file exists, is 222 lines, and hashes to `e572c857…`. It is recorded here only so no reader
mistakes the evidence run for a byte-pinned run of the current file.

## 7. Result

| Requested fact | Result |
|---|---|
| C5 test file exists | **yes** — `tests/test_codec_determinism.py`, tracked, `100644` |
| Line count | **222** (wc -l, newline count, and `splitlines` agree; file ends with `\n`) |
| SHA-256 | **`e572c8578353391ada3006e7f6fe93b86ea19baedf2b1a11b9bca9d09a80653e`** |
| Size / blob | 7,668 B / `5c4c1eb6589e8337cf8a56a9762dd108eb00d2c9` |
| Criterion-5 identity | 4 tests incl. fresh-process SHA-256 and H1 seed/order goldens; valid Python |

Read-only respected: only this report was written; no file was edited; no Git mutation; no benchmark or
test execution.

---

*Read-only verification. Values are capture-time facts at HEAD `e1b9066` on the shared worktree.*