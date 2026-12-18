# P5-C3-NATIVE-TEST-S26 — C3 native byte-parity test file: 436 lines, 17,529 bytes (live)

**Task:** verify the C3 native byte-parity test file's line count and byte size, live and read-only.
**Mode:** READ-ONLY. Only this report was written. No source, test, plan, decision, index or evidence
file was edited; no Git-mutating command; no benchmark and no pytest run. Checks used `ls`, `wc`,
`stat`, `sha256sum`, `find`, `git ls-files`/`ls-tree`/`cat-file`/`log`/`diff`, and in-memory Python
(`ast.parse` only — nothing imported or executed).
**Capture:** 2026-12-17 (UTC) · branch `phase5-parity` · HEAD `e1b9066`
(`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`) · root `/home/node/work/memdio`.

**Verdict: 436 lines and 17,529 bytes, confirmed live by multiple independent methods.**
The C3 test file `tests/test_native_python_byte_parity.py` is **436 lines** (`wc -l`, newline count and
`str.splitlines()` all agree; file ends with `\n`; no CRLF) and **17,529 bytes** (`stat`, `wc -c`, raw
`len(bytes)` and `git cat-file -s` on its blob all agree). SHA-256
`1b7c3a75a83a040336c0e338c23a4f23bebd5a000b6c19145c21db44e8205379`, blob
`ad877012337406fa48a776a18dfc2b794ed05a21`, tracked and clean at HEAD. Four copies (live + 3 snapshot
trees) are byte-identical and both manifests record `size: 17529` with the same SHA-256. All accurate
prior records agree; one earlier s26 report's `18,432 bytes` figure is wrong and is flagged in §7.

---

## 1. Requirement basis

| Source | What it establishes |
|---|---|
| `plans/phase5-exit-criteria.md:7` | **Criterion 3 — Python/native byte parity and authority/ECC guards pass.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` exits 0. **Local-only.** |
| `plans/phase5-test-mapping.md:8` | `tests/test_native_python_byte_parity.py` → “Python parity suite” → PASS |
| `PARITY.md:149,182` | :149 lists `tests/test_native_python_byte_parity.py`; :182 gives the criterion-3 command (`… pytest -q …` → exit 0) |
| `phase5-results/INDEX.md:13` | Row 3 (Native/Python byte parity + guards) → **PRESENT**, header checks pass |
| `plans/phase5-ci-evidence-plan.md:26` | Names the recorded local evidence artifact for criterion 3 |

The task asks only for the test file's live **line count** and **bytes**; identity facts are recorded
alongside them so the numbers are unambiguous and re-checkable.

## 2. File identity (fresh, live)

| Property | Value |
|---|---|
| Path | `tests/test_native_python_byte_parity.py` |
| Exists | **yes** (`-rw-r--r-- 1 root root 17529 Dec 16 18:55`) |
| **Bytes** | **17,529** |
| **Lines** | **436** |
| SHA-256 | `1b7c3a75a83a040336c0e338c23a4f23bebd5a000b6c19145c21db44e8205379` |
| Git blob | `ad877012337406fa48a776a18dfc2b794ed05a21` (`git ls-tree HEAD`, mode `100644`) |
| Blob size | 17,529 (`git cat-file -s`) |
| Mode / mtime | `644` / 2026-12-16 18:55:18Z |
| Tracked | **yes** (`git ls-files --error-unmatch` → 0) |
| Worktree vs HEAD | clean (`git diff --quiet HEAD` → 0) |
| Commit history | `dfdef82` 2026-12-17T08:28:07Z (last touch); introduced in `aa45cb3` 2026-12-13 |

## 3. Line count — three independent methods

| Method | Result |
|---|---|
| `wc -l tests/test_native_python_byte_parity.py` | **436** |
| Byte scan: `data.count(b"\n")` | **436** |
| `str.splitlines()` on the UTF-8 text | **436** |
| Ends with `\n` | yes (last line complete) |
| CRLF count | 0 |
| Encoding | valid UTF-8; 89 non-ASCII bytes, all deliberate — the docstring's `—`/`§`, the C0–C6 labels and the text test vectors (`mémoire`, `日本語`, `😀`, `مرحبا`) |

436 is the line count under every method; there is no missing-final-newline or line-ending ambiguity.

## 4. Byte count — four independent methods

| Method | Result |
|---|---|
| `stat -c %s` | **17,529** |
| `wc -c` | **17,529** |
| `len(Path(...).read_bytes())` | **17,529** |
| `git cat-file -s ad877012…` (blob length) | **17,529** |
| Final/s24 manifest entry `size` | **17,529** |

The 89 non-ASCII bytes explain why the byte count exceeds the character count but do not affect it;
all four byte-level methods report 17,529.

## 5. It is the criterion-3 suite

`ast.parse` succeeds (parse only; nothing imported or executed). The module docstring is
“Phase 5 H3/P5-B — three-way native/Python byte parity and R1 authority guard.” It defines 27
functions, **11** of them `test_*`:

| Test | Criterion-3 element |
|---|---|
| `test_zlib_stream_c0_c5`, `test_zlib_stream_c6_1mib` | zlib byte parity |
| `test_crc32_c0_c6` | CRC32 parity |
| `test_rs_blocks_three_way` | RS(255,223) three-way blocks |
| `test_ecc_reedsolo_equals_handrolled` | ECC backend equality |
| `test_header_surface_c0_c6` | MEM3 header surface |
| `test_mem3_frame_three_way_text`, `test_mc3m_framing_and_slots` | framing byte parity |
| `test_normalized_signal_three_way` | normalized signal array |
| `test_r1_authority_register_rows_are_live`, `test_r1_pymc_is_never_a_format_authority` | **authority guards** (no `_PyMC` format authority) |

That set matches the criterion's “byte parity and authority/ECC guards”. The C3 evidence artifact
(`phase5-results/c3-native-python-byte-parity-final-s24.txt`, `11 passed in 1.29s`, exit 0) records
**11 passed**, equal to the current 11 test functions.

## 6. Copies and manifests (all consistent with 436 / 17,529)

Exactly four copies exist outside `.git`, and all four are byte-identical and tracked:

| Copy | SHA-256 (first 16) | Lines | Bytes |
|---|---|---:|---:|
| `tests/test_native_python_byte_parity.py` (live) | `1b7c3a75a83a0403` | 436 | 17,529 |
| `phase5-results/source-snapshot-s24/tree/tests/test_native_python_byte_parity.py` | `1b7c3a75a83a0403` | 436 | 17,529 |
| `phase5-results/source-snapshot-final-s24/tree/tests/test_native_python_byte_parity.py` | `1b7c3a75a83a0403` | 436 | 17,529 |
| `…/final-s24/tree/phase5-results/source-snapshot-s24/tree/tests/test_native_python_byte_parity.py` | `1b7c3a75a83a0403` | 436 | 17,529 |

Manifest records: the s24 manifest (691 entries) has one hit; the final manifest (1,542 entries) has two
(the live path `origin: tracked` and the nested s24 path); the nested s24 manifest has one. Every entry
says `size: 17529` and `sha256: 1b7c3a75…5379`. The final evidence header's native-extension and
snapshot digests are unrelated to this file's metrics and are not restated here.

## 7. Cross-checks against prior records

| Record | Claim | Live result |
|---|---|---|
| `review-work-p5-c3-hash-s26.md:12` | SHA-256 `1b7c3a75…`, mode `0644`, mtime Dec 16 18:55 UTC, criterion command match live | ✅ |
| `review-work-p5-citations-noncn-fix-s24.md:7` | 17,529 B / 436 lines | ✅ |
| `work-p5-c15-file-ls-s26.md:33` | 17,529 B · 436 lines · `1b7c3a75…` · mtime 2026-12-16 18:55 | ✅ |
| `work-p5-c123-recheck-s26.md:186` | `1b7c3a75…` · 17,529 B | ✅ |
| `work-p5-c11-test-evidence-s24.md:68` | `1b7c3a75…5379` | ✅ |
| `review-p5-c3-final-evidence-s24.md:41` | test-file hash pair live == snapshot tree | ✅ (all 4 copies) |
| `work-p5-c3-snapshot-pairing-s26.md:16` | live `1b7c3a75…` == snapshot `1b7c3a75…` | ✅ |
| `work-p5-c8-ready-check-fix-s23.md:32–33` | blob `ad877012…` equals c3's recorded blob ID | ✅ |

**Defect disclosed (not fixed — read-only).** `plans/work-p5-c3-hash-s26.md` states the test module is
**18,432 bytes** at :31, :52, :65–68, :83 and :100. That value is wrong: `ls -lh` prints the rounded
`18K`, which is not an exact byte count. `plans/review-work-p5-c3-hash-s26.md` already raised
CHANGES_REQUESTED on exactly this point and recorded the correct 17,529 B; the live measurement in §4
confirms 17,529. The stale report remains on disk unedited by this task; its hash, mode, mtime and
command claims are correct.

## 8. Version delta (disclosure, not a mismatch)

The C3 evidence ran at `HEAD=64fae9b` on 2026-12-17T06:51Z. The file's mtime (**2026-12-16 18:55:18Z**)
precedes that run, so the run scanned the current 436-line / `1b7c3a75…` content; the committed blob at
`64fae9b` was nevertheless the older 439-line version (`485aae429b751ac15cad3538c2f0c53e48d2c512554e7322c569331af2eb8eda`),
a dirty-worktree divergence committed later in `dfdef82`. The whole delta is three deleted lines —
unused `import string`, unused `import numpy as np`, and one blank line — with **11 `test_` functions
before and after**, so the evidence's `11 passed` still describes today's suite exactly. None of this
changes the requested metrics: 436 lines and 17,529 bytes.

## 9. Result

| Requested fact | Result |
|---|---|
| C3 test file exists | **yes** — `tests/test_native_python_byte_parity.py`, tracked, clean at HEAD |
| **Line count** | **436** (`wc -l`, newline count and `splitlines` agree; ends with `\n`; no CRLF) |
| **Bytes** | **17,529** (`stat`, `wc -c`, `len(bytes)`, git blob size and manifests agree) |
| SHA-256 / blob | `1b7c3a75a83a040336c0e338c23a4f23bebd5a000b6c19145c21db44e8205379` / `ad877012337406fa48a776a18dfc2b794ed05a21` |
| Criterion-3 identity | 11 tests spanning zlib/CRC32/RS/header/framing/signal parity and the two R1 authority guards |
| Exceptions | stale `work-p5-c3-hash-s26.md` byte count (18,432 → 17,529, already under CHANGES_REQUESTED); committed-vs-worktree delta at `64fae9b` (3 deleted lines) |

Read-only respected: only this report was written; no file edited, no Git mutation, no test or
benchmark run.

---

*Read-only verification. Values are capture-time facts at HEAD `e1b9066` on the shared worktree.*