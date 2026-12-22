# P5 C16 — valid-codeword ECC mismatch audit (session 24)

**Date:** 2026-12-17 UTC · **Capture:** `08:26–08:31Z` · **Branch/HEAD:**
`phase5-parity` @ `d468cfc521fa4dc4585dc77243c09093387bfe8d`
(the HEAD moved from `64fae9b` to `d468cfc` during this window; the files audited are clean —
`git status --porcelain memdio_rs memdio-rs/src memdio/core/ecc.py` is empty).
**Mode:** READ-ONLY. The only repository write is this file. The probe ran from `/tmp/opencode` with
`PYTHONDONTWRITEBYTECODE=1`, so no `__pycache__` was created in the repo. No source edit, no rebuild,
no test run, no Git mutation, no benchmark.

---

## 1. Task and inputs

Locate the **valid-codeword ECC mismatch** evidence in `memdio-issues.md`, the code, and
`decisions.md`; record exact paths, lines, byte behaviour, and the governing rule.

| Input | Lines / size | What it contributes |
|---|---:|---|
| `plans/review-p5-c16-deviation-disposition-s24.md` | 13 lines | required change 1 (`:7`) — the claim under audit |
| `plans/work-p5-c16-deviation-disposition-s24.md` | 142 lines | disposition context (`:39`, `:61–82`) |
| `memdio-issues.md` | 4 lines / 376 B | live issue log — CRC-mismatch symptom only |
| `memdio_rs/__init__.py` | 382 lines / 12,748 B | Python `ecc_encode` / `ecc_decode` / full pipeline |
| `memdio-rs/src/lib.rs` | 40,567 B | Rust `ReedSolomonECC` + PyO3 wrappers |
| `memdio_rs/_loader.py` | 117 lines / 4,378 B | native-vs-fallback surface selection |
| `memdio/core/ecc.py` | 824 B | `reedsolo` correction authority |
| `decisions.md` | — | rulings A/B and the exception rule |
| `plans/phase5-exit-criteria.md`, `PARITY.md`, `plans/phase5-exception-ledger.md` | — | criteria 3/11/16, N1–N3, ledger rule |

---

## 2. Where the evidence actually is (and is not)

### 2.1 `memdio-issues.md` — a different symptom, no codeword evidence

```text
1  # memdio issues log
2  ## 2026-12-11 (session 4)
3  - Worker `8de604c6` reported `memdio decode 35087515` (prior E6 review record) fails with a **CRC mismatch**. New records encode/decode fine (`275d5431`, `26646fe3`). Possible corruption in that one stored object; not reproduced by the supervisor. No secrets involved.
4  - Not a blocker; flagged for a future store-integrity check.
```

This records a **CRC mismatch on one stored object** (`35087515`) that the supervisor did not
reproduce. It says **nothing** about `ecc_encode`/`ecc_decode`, codewords, parity, or a Python/native
mismatch. The valid-codeword evidence is **not in `memdio-issues.md`**; the log only supplies the
adjacent CRC-gate symptom discussed in §7.

### 2.2 The claim under audit

`plans/review-p5-c16-deviation-disposition-s24.md:7`:

> A read-only same-input probe of the installed native extension and the live fallback using
> `code = memdio_rs.ecc_encode(b'hello')` produced 37 encoded bytes;
> `memdio_rs.ecc_decode(code)` returned all 37 bytes, while
> `memdio_rs_native.ecc_decode(code)` returned `b'hello'` (5 bytes). This is a valid partial
> codeword, without corruption.

This is reproduced exactly in §3.

### 2.3 The two code surfaces

| Side | Path | Lines | Behaviour |
|---|---|---|---|
| Python fallback | `memdio_rs/__init__.py` | `56–57` (`RS_DATA_SIZE=223`, `RS_NSYM=32`), `123–143` (`_rs_encode`), `146–160` (`ecc_encode`), **`163–178` (`ecc_decode`)** | `ecc_decode` is a **parity-strip loop**: it appends `block[:223]` for each `223+32` stride and appends any trailing bytes verbatim. It performs **no** RS correction and returns `data` unchanged for any block shorter than one full block. Docstring `:166–168`: “Corruption correction is performed by the frequency codec's CRC check.” |
| Rust native | `memdio-rs/src/lib.rs` | `140–149` (`encode`), **`160–198` (`decode`)**, `604–616` (PyO3 `ecc_encode_py`/`ecc_decode_py`), `694–704` (module registration) | `decode` calls `gf.decode_block` per block (correction), strips `nsym` parity, and on an unrepairable **trailing partial** block keeps the data prefix verbatim (`:187–191`). |
| Loader | `memdio_rs/_loader.py` | `24` (opt-in), `48–70` (native surface incl. `ecc_decode`), `83–100` (fallback surface) | Both backends expose the **same-named `ecc_decode`**; which one is active depends on `MEMDIO_USE_RUST`. |
| Correction authority | `memdio/core/ecc.py` | `6–25` | `reedsolo.RSCodec(32)` wrapper; this is the production correction routine used by `memdio-core`, not by `memdio_rs.ecc_decode`. |

So on the same name, the two shipped modules promise different contracts: **strip-only** (Python)
vs **decode-and-correct** (Rust).

---

## 3. Byte behaviour (reproduced probe)

Environment: `.venv/bin/python` 3.11.2, `PYTHONDONTWRITEBYTECODE=1`, cwd `/tmp/opencode`, installed
`memdio_rs` = `/home/node/work/memdio/memdio_rs/__init__.py` (editable), native =
`.venv/.../memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so`. Loader backend was
`python-fallback` (`fallback_reason: opt-in disabled (MEMDIO_USE_RUST not set)`); the native module
was imported directly.

### 3.1 The exact `b'hello'` case

```python
code = memdio_rs.ecc_encode(b"hello")
```

| Quantity | Value |
|---|---|
| `code` length | **37** bytes = 5 data + 32 parity (RS(255,223) shortened block) |
| `code` hex | `68656c6c6f83a1159e8dd8f11ce833c6d0ae8fa5de089988b583c783a86ffb644f24fddb9a` |
| data prefix | `68656c6c6f` (`b"hello"`), sha256 `2cf24dba…398b9824` |
| parity suffix | `83a1159e8dd8f11ce833c6d0ae8fa5de089988b583c783a86ffb644f24fddb9a` (32 B) |
| `code` sha256 | `807c4b669264811e96cbda2069a9184c396fe15dd98c73ee86662517c5d53616` |
| `memdio_rs.ecc_decode(code)` | **37 bytes, byte-identical to `code`** (same sha256) |
| `memdio_rs_native.ecc_decode(code)` | **`b'hello'` (5 bytes)** |

The input is a **valid codeword**: it was produced by `ecc_encode` itself and no byte was altered.
The divergence is therefore not about corruption tolerance — the two APIs disagree on the decode of
an uncorrupted codeword.

### 3.2 Corruption cases (same 37-byte codeword)

| Mutation | Python `ecc_decode` | Native `ecc_decode` | `memdio.core.ecc.ReedSolomonECC.decode` |
|---|---|---|---|
| data byte `[0] ^= 0xFF` | 37 B, equals the corrupted input (no correction) | `b'hello'` (corrected) | `b'hello'` |
| parity byte `[10] ^= 0xFF` | 37 B, equals the corrupted input | `b'hello'` (corrected) | `b'hello'` |

The `reedsolo` authority agrees with the native side in both cases, so the Python `ecc_decode` is the
outlier on corrupt input as well as on valid input.

### 3.3 Boundary sweep (data generated deterministically; `py_ok` = Python decode equals source)

| Source length | Encoded length | Python decode length | `py_ok` | Native decode length | `nat_ok` |
|---:|---:|---:|:--:|---:|:--:|
| 0 | 0 | 0 | yes | 0 | yes |
| 1 | 33 | 33 | **no** | 1 | yes |
| 32 | 64 | 64 | **no** | 32 | yes |
| 33 | 65 | 65 | **no** | 33 | yes |
| 222 | 254 | 223 | **no** | 222 | yes |
| 223 | 255 | 223 | yes | 223 | yes |
| 224 | 288 | 256 | **no** | 224 | yes |
| 254 | 318 | 286 | **no** | 254 | yes |
| 255 | 319 | 287 | **no** | 255 | yes |
| 446 | 510 | 446 | yes | 446 | yes |

Python decodes correctly only when the encoded length is an exact multiple of 255 (one or more
**full** blocks: 223, 446). Every input with a shortened final block comes back with its parity (and
the next block's bytes) still attached — the failure is structural, not a one-off.

### 3.4 Full-frame path is not affected for a valid frame

`memdio_rs.encode("hello")` produced a **55,680-element** `f64` signal; `memdio_rs.decode(signal)`
returned `"hello"` and `memdio_rs_native.decode(signal)` also returned `"hello"`. The frame path
slices `payload` by the header's `data_len` and applies CRC before ECC (`memdio_rs/__init__.py:359–370`;
`memdio-rs/src/lib.rs:541–557`), so a valid frame is unaffected; the mismatch is in the direct,
public `ecc_decode` API.

---

## 4. Tested-native provenance (the review's required qualification)

| Item | Value |
|---|---|
| `.so` | `.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` |
| size / mtime | 9,188,200 B / `2026-12-17T07:47:33Z` |
| sha256 | `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` |
| snapshot copy | `phase5-results/source-snapshot-final-s24/native/…so` — same sha256; manifest `native.sha256` at `manifest.json:49` |
| evidence | `phase5-results/c3-native-python-byte-parity-final-s24.txt:17`; `phase5-results/c12-rust-verification-loop.txt:85–92` |
| live sources vs final snapshot | byte-identical for all four audited files: `memdio_rs/__init__.py` `3ba5d3b0…e0fdd` (12,748 B), `memdio-rs/src/lib.rs` `d6708630…12461` (40,567 B), `memdio_rs/_loader.py` `e675ba99…da59e3` (4,378 B), `memdio/core/ecc.py` `a13ee10e…7bcddf` (824 B) |

The probe therefore ran against the **final-freeze rebuilt binding** (`d70bd1e9…`) whose source
inputs are byte-identical to the live tree at this capture. LIMITATION: the `.so` was built at
07:47Z, before HEAD moved `64fae9b → dfdef82 → d468cfc`; those commits do not touch the audited
source files (clean `git status`), but any future rebuild must be re-probed rather than assumed
identical. The source-level finding (`ecc_decode` strip loop vs `ReedSolomonECC::decode`) is
readable in live source regardless of the binary.

---

## 5. Rule reference and why this is unadjudicated

| Rule | Location | Scope / consequence |
|---|---|---|
| Criterion 3 — Python/native byte parity and authority/ECC guards | `plans/phase5-exit-criteria.md:7` | parity is asserted by `tests/test_native_python_byte_parity.py`; the probe shows a public same-name API returning different bytes on valid input |
| Criterion 11 — no conditional ECC wire-format path | `plans/phase5-exit-criteria.md:15` | its proof is a grep for `except ImportError` in `memdio/core/encoder.py`; it does **not** test `ecc_decode` semantics, so it cannot discharge this finding |
| Criterion 16 — no divergent shipped path or unapproved exception | `plans/phase5-exit-criteria.md:20` | requires every intentional deviation to have an approved `decisions.md` entry and Phase 5 evidence |
| Ruling A — full byte parity, no exception | `decisions.md:144–156` (decision `:155`, reason `:156`) | if parity proves infeasible, report back **before** recording an exception |
| Ruling B — per-surface exact assertions incl. RS blocks | `decisions.md:127–141` | RS blocks must match exactly; it does not define `ecc_decode` API semantics |
| N1–N3 behaviour-equivalent surfaces | `PARITY.md:42–44` | N2 covers only **malformed-blob accept/reject structure**, not valid-codeword decode semantics |
| Exception ledger rule | `plans/phase5-exception-ledger.md:17–19` | no exception without explicit user approval; no entry exists for this mismatch |

Conclusion: the mismatch is an **undocumented semantic divergence of a shipped public API on valid
input**, outside the N2 scope and without any ruling or ledger entry. It is not a tolerance
question; it is a contract mismatch (`ecc_decode` = strip vs = decode-and-correct).

---

## 6. Related observation — CRC gate runs before ECC in both frame paths

`decode_bytes_with_header` checks `crc32(payload) != expected_crc` **before** `ecc.decode(payload)`
(`memdio-rs/src/lib.rs:549–553`; same order in `memdio_rs/__init__.py:365–368`), and `payload` is the
ECC codeword (`__init__.py:346–349`). Any corruption of the codeword — including corruption that RS
could repair — therefore returns `None`/fails as a **CRC mismatch** before correction is attempted.
This is consistent with the `memdio-issues.md:3` symptom (`memdio decode 35087515` → CRC mismatch),
but the stored object's bytes are not available here, so the link is **a hypothesis, not a
finding**. It is a shared (not Python-vs-Rust) behaviour and is not covered by this task.

---

## 7. Gaps and limits

1. **No database access.** Record `35087515` from `memdio-issues.md` was not opened; the CRC
   symptom cannot be attributed to the ECC mismatch without its bytes.
2. **One binary.** The probe used the installed `.so` `d70bd1e9…`; the frozen-source build identity
   is recorded but a source-matched rebuild was not performed (read-only task).
3. **Partial unrepairable blocks.** The Rust fail-soft arm (`lib.rs:187–191`) was not exercised with
   an uncorrectable trailing block; that is a separately documented path (D3), not this valid-codeword
   case.
4. **No parity-suite run.** `tests/test_native_python_byte_parity.py` was not executed; the probe is
   direct API evidence only.
5. **No decision taken.** C16 remains blocked; no exception is proposed or approved here.

---

## 8. What this task did not do

It did not edit source, tests, `memdio-issues.md`, `decisions.md`, `PARITY.md`, or any evidence file;
did not rebuild the extension; did not run pytest, cargo, maturin, or a benchmark; did not move or
delete anything; and did not run a Git-mutating command. The probe was read-only and wrote only
`/tmp/opencode/c1audit/probe.py` (outside the repository); the only repository write is this audit.