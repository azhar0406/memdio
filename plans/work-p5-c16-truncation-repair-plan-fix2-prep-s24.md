# WORK — P5 C16 truncation repair plan fix2, verify prep (session 24)

**Task:** read `plans/review-work-p5-c16-truncation-repair-plan-fix-s24.md` (2 RCs) and prepare exact read-only checks for the reviewer: the ECC divergence carry-forward with its attribution limit, and the usage/test-search commands.
**Mode:** READ-ONLY. No source, evidence or plan edit, no test/benchmark run, no Git mutation. This file is the only write.
**Date:** 2026-12-17T10:26Z · **Branch:** `phase5-parity` @ `97c5c8c` · **Host:** Debian GNU/Linux 12, x86_64.
**Reviewed fix:** `plans/work-p5-c16-truncation-repair-plan-fix-s24.md` (24,357 B) · **Review verdict:** CHANGES_REQUESTED.

---

## 1. Verdict

Both RCs are checkable read-only and are **grounded** as stated:

- **RC1** is grounded in `plans/review-p5-c16-deviation-disposition-s24.md:7` and `plans/work-p5-c16-deviation-disposition-fix-s24.md` §1 and §5. The fix's §B table still says D3 "not classified" and §C concludes "D3 is open, not confirmed divergent" (fix `:151-175`) without carrying the demonstrated installed-pair ECC divergence. The facts exist in reviewed documents; the fix does not carry them forward.
- **RC2** is grounded: the fix's §4.2 (`:321-358`) lists only `grep 'wrap_pyfunction!(mc3m'`, the loader import list and `sed` ranges. It never searches the six D5 names across shipped trees and tests, and lists no ECC/partial-block/corruption/CRC/zlib test search.

Exact checks are in §2–§4. Every command below was run once here at 10:26Z (HEAD `97c5c8c`); counts depending on the file set are marked.

---

## 2. RC1 — ECC divergence carry-forward (facts to quote, with the attribution limit)

### 2.1 Facts already recorded by reviewed documents

| Fact | Source | Exact value |
|---|---|---|
| Same-input probe, installed pair | `review-p5-c16-deviation-disposition-s24.md:7`; disposition fix `:53-57` | `code = memdio_rs.ecc_encode(b"hello")` → 37 bytes; `memdio_rs.ecc_decode(code)` → 37 bytes; `memdio_rs_native.ecc_decode(code)` → `b"hello"` (5) |
| Boundary matrix | disposition fix §1.3 | fallback wrong for every short final block (1, 31, 32, 33, 222, 224, 254, 255, 256, 447, 500); correct only when the input is a multiple of 223 (0, 223, 446) |
| Corruption cases | disposition fix §1.4 | native corrects a flipped data byte; fallback returns the corrupted prefix |
| Full-frame / CRC | disposition fix §1.5 | clean round-trips agree (zlib tolerates trailing parity); under corruption native repairs, fallback's frame CRC rejects |
| D3-ECC status | disposition fix `:207` | **OPEN, blocks C16** |
| Cause | `memdio_rs/__init__.py:163-178` loops `block[:223]` regardless of final-block length; constants `RS_DATA_SIZE=223`, `RS_NSYM=32` at `:56-57` |

### 2.2 Attribution limit (must be stated with every quote)

The installed `.so` is **not source-matched**. Re-checked now:

```
$ sha256sum .venv/lib/python3.11/site-packages/memdio_rs_native/*.so
d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5
$ stat -c '%s %y' …/<same>.so
9188200 2026-12-17 07:47:33.473182702 +0000
$ .venv/bin/python -c 'import memdio_rs_native as n; print(n.extension_version())'
0.1.0
```

`d70bd1e9…`, 9,188,200 B, mtime 07:47:33Z, `extension_version()` `0.1.0` — identical to the reviewed value. It is the C12-rebuilt binary, predating the `dfdef82e` commit (08:28:07Z); no hermetic build record ties it to a source commit. The ECC **source** is byte-identical between `dfdef82e` and live HEAD (static check `plans/work-p5-c16-ecc-static-check-s24.md` §3.1), but that does not tie the binary to it. So the public installed-pair API divergence is **demonstrated**, while **source-matched attribution** still requires a reviewed rebuild (`maturin build` from a pinned clean commit) plus the same probe with the new `.so` hash recorded.

Remaining open items (quote as open, not observed): source-matched attribution, CRC-valid corrupt-partial reachability, full-frame `Ok`/`None` difference, zlib-stage outcomes.

### 2.3 Exact read-only checks for the reviewer

```bash
cd /home/node/work/memdio
# 1. Installed-pair identity and probe (read-only; uses the live .so)
sha256sum .venv/lib/python3.11/site-packages/memdio_rs_native/*.so
stat -c '%s %y' .venv/lib/python3.11/site-packages/memdio_rs_native/*.so
.venv/bin/python - <<'PY'
import memdio_rs as py, memdio_rs_native as nat
code = py.ecc_encode(b"hello")
print(len(code), len(py.ecc_decode(code)), len(nat.ecc_decode(code)), nat.ecc_decode(code))
PY
# expected: 37 37 5 b'hello'
# 2. Cause in source
sed -n '163,178p' memdio_rs/__init__.py
sed -n '56,57p' memdio_rs/__init__.py
# 3. Reviewed facts the fix must carry
grep -n 'D3-ECC' plans/work-p5-c16-deviation-disposition-fix-s24.md
sed -n '7p' plans/review-p5-c16-deviation-disposition-s24.md
# 4. Does the fix already carry them? (checked 10:26Z: no match; only L174 survives)
grep -n 'D3-ECC\|installed-pair\|37 37 5\|source-matched' plans/work-p5-c16-truncation-repair-plan-fix-s24.md
grep -n 'not confirmed divergent' plans/work-p5-c16-truncation-repair-plan-fix-s24.md
```

Observed at 10:26Z: the first `grep` returns nothing, and the second returns only `:174` ("Conclusion: **D3 is open**, not confirmed divergent"). RC1 passes only if the completion's §B/§C/§F and checklist contain the demonstrated divergence **and** the source-matched limitation, and L174 is rewritten to distinguish the demonstrated installed-pair divergence from the open source-matched questions.

---

## 3. RC2 — exact usage searches for the six D5 names

Run from `/home/node/work/memdio`, over the live shipped trees (`memdio/`, `memdio_rs/`, `memdio-rs/src/`) and tests (`tests/`, `memdio-rs/tests/`):

```bash
for n in mc3m_encode_py mc3m_decode_py encode_to_signal_py decode_from_signal_py mc3m_bytes_to_slots mc3m_slots_to_bytes; do
  echo "-- $n"
  grep -rn --include='*.py' --include='*.rs' "$n" memdio memdio_rs memdio-rs/src memdio-rs/tests tests | grep -v '/target/'
done
# loader exposure of the same names (expect none)
grep -n 'mc3m\|encode_to_signal\|decode_from_signal\|slots' memdio_rs/_loader.py
```

Observed at 10:26Z (file-set-dependent counts; re-run):

| Name | Where found |
|---|---|
| `mc3m_encode_py` | `lib.rs:712` (register), `lib.rs:782` (fn); tests `test_native_python_byte_parity.py:140,368`, `test_codec_parity_matrix.py:64,240,281` |
| `mc3m_decode_py` | `lib.rs:713`, `lib.rs:787`; no test reference |
| `encode_to_signal_py` | `lib.rs:670,717`; `tests/_parity_native.py:62`, `test_rust_dsp_cross_language.py` (many) |
| `decode_from_signal_py` | `lib.rs:678,718`; `tests/_parity_native.py:63`, `test_rust_dsp_cross_language.py` (many) |
| `mc3m_bytes_to_slots` | `lib.rs:42` (re-export), `multichannel.rs:582` (def), `dsp.rs:35,244,438`; `byte_parity.rs`, `dsp_parity_and_ecc.rs`, `gen_parity_goldens.py` |
| `mc3m_slots_to_bytes` | `lib.rs:42`, `multichannel.rs:600`; no test reference |

`_loader.py`: **no match** for any of the six names (`grep` prints nothing) — the shipped Python loader exposes none of them. This confirms the fix's loader-import argument and extends it to a whole-tree search: the shipped Python tree has no caller of the six names; callers are tests and the Rust crate itself.

**Dirty-state limitation:** the tree is shared and dirty (`git status` for `memdio_rs`, `memdio`, `memdio-rs` was clean at 10:26Z, but HEAD advances between agents); record HEAD with any quoted count. Untracked or newly written test files can add references.

---

## 4. ECC / partial-block / corruption / CRC / zlib test search

```bash
grep -rln 'ecc_decode\|ecc_encode' tests memdio-rs/tests --include='*.py' --include='*.rs'
grep -rn 'corrupt\|partial\|crc32' tests/test_codec_parity_matrix.py memdio-rs/tests/dsp_parity_and_ecc.rs
grep -rln 'zlib_decompress\|zlib.compress' tests --include='*.py'
grep -rn 'ecc_decode' tests/*.py
```

Observed at 10:26Z:

- ECC tests: `tests/_parity_native.py`, `test_codec_parity_matrix.py`, `test_native_python_byte_parity.py`, `test_rust_extension.py`, `test_codec_determinism.py`, `test_loader_pipeline_parity.py`; Rust `memdio-rs/tests/dsp_parity_and_ecc.rs`.
- Corruption: `test_codec_parity_matrix.py:349` `test_p_c06_c4_corruption` exercises the **native** `rust.ecc_decode` (1/8/16 correctable, 17 rejected) against golden `RS_CORRUPTED` vectors; the Python side uses `_rs_decode` (reedsolo at `:169`), not the fallback `memdio_rs.ecc_decode`.
- Fallback `memdio_rs.ecc_decode` is tested only in `test_rust_extension.py:77,80,87,95,114`, always as `[:len(data)]` prefix or full-block equality; `test_short_final_chunk_not_padded` (def `:89`, assertion `:95`) is a short-final-block case but asserts only the prefix, which the parity bytes satisfy. No test asserts a short-final-block fallback decode **equals** the input, so the demonstrated divergence is not covered.
- Rust CRC-vs-ECC: `dsp_parity_and_ecc.rs` §`crc_vs_ecc` (`:208+`) covers `mc3m_decode` vs `mc3m_decode_ecc` correction.
- zlib: `test_codec_parity_matrix.py`, `test_native_python_byte_parity.py`, `test_loader_pipeline_parity.py`, `test_rust_dsp_cross_language.py`, `test_rust_extension.py`, `test_reedsolo_dependency.py`.

---

## 5. Files

| Path | Status |
|---|---|
| `plans/work-p5-c16-truncation-repair-plan-fix2-prep-s24.md` | This prep (new) |
| `plans/work-p5-c16-truncation-repair-plan-fix-s24.md`, `plans/review-work-p5-c16-truncation-repair-plan-fix-s24.md`, `plans/review-p5-c16-deviation-disposition-s24.md`, `plans/work-p5-c16-deviation-disposition-fix-s24.md`, `plans/work-p5-c16-ecc-static-check-s24.md`, `memdio_rs/__init__.py`, `memdio-rs/src/lib.rs` | Read only |

Read-only. No source/evidence/plan edit, no test or benchmark run, no Git mutation.
