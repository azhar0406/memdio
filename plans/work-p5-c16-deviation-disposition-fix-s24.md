# Phase 5 C16 deviation disposition — fix (session 24)

**Task:** repair the three required changes in `plans/review-p5-c16-deviation-disposition-s24.md`
(CHANGES_REQUESTED) against `plans/work-p5-c16-deviation-disposition-s24.md`.
**Mode:** READ-ONLY. No source, test, evidence or decision file was edited; no Git mutation; no
benchmark. The probe below only imports and calls the installed modules; it writes nothing.
**Branch/HEAD at capture:** `phase5-parity` @ `dfdef82edec067880cca8b6592adbfaa01eddc3f`
(“wip(s24): preserve session 24 work…”, committed 2026-12-17T08:28:07Z by a **concurrent session**,
not by this task). The source paths examined are clean at this commit
(`git status --porcelain -- memdio_rs memdio memdio-rs/src` empty). The earlier disposition’s
`64fae9b` citations were correct at its capture time; HEAD moved afterwards.
**Capture:** 2026-12-17T08:29–08:31Z.

**Verdict:** the ECC divergence is **demonstrated, valid and reproducible on the installed pair**;
D4 is corrected; D1 and D5 remain scoped. C16 stays **BLOCKED** pending a verified resolution.

---

## 0. Review closure map

| Required change | Closed in |
|---|---|
| 1. Record the demonstrated valid-codeword ECC divergence, provenance limits, boundary/corruption/full-frame cases | **§1** (probe table, provenance, semantics, test matrix to add; no exception) |
| 2. Correct D4: no `_rs_decode`; strip-only `ecc_decode` 163–178; current fail-loud `except ImportError`; separate removed silent fallback from current fail-loud handling; ground or label the historical claim | **§2** |
| 3. Scope D1 and D5 properly (no global “no code change”; tests are definitions, not an executed run) | **§3**, **§4** |

---

## 1. Demonstrated ECC divergence (valid codeword, no corruption)

### 1.1 Provenance of the tested pair (limitation stated)

| Item | Value |
|---|---|
| Interpreter | `.venv/bin/python`, Python 3.11.2 |
| Fallback module | `/home/node/work/memdio/memdio_rs/__init__.py` (source, clean at `dfdef82e`) |
| Native package | `.venv/lib/python3.11/site-packages/memdio_rs_native/__init__.py` (re-exports `memdio_rs_native.*`) |
| Native binary | `memdio_rs_native.cpython-311-x86_64-linux-gnu.so`, 9,188,200 B, sha256 `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5`, mtime 2026-12-17T07:47:33Z |
| Native `extension_version()` | `0.1.0` |
| Source state | working tree clean for `memdio_rs/`, `memdio/`, `memdio-rs/src/` at `dfdef82e` (commit 08:28:07Z) |

**Limitation:** no hermetic build record ties that `.so` to `dfdef82e`. The binary predates the
commit by ~41 minutes and was rebuilt during the C12 toolchain work (its hash is the C12-rebuilt
one). The probe therefore demonstrates the behavior of **the installed pair**; attributing it to the
frozen source requires a source-matched rebuild (`maturin build` from `dfdef82e`) followed by the
same probe, recorded with the new `.so` hash. That rebuild has **not** been run in this read-only
task.

### 1.2 Primary reproduction (the review’s case)

```
$ .venv/bin/python - <<'PY'
import memdio_rs as py, memdio_rs_native as nat
code = py.ecc_encode(b"hello")
print(len(code), len(py.ecc_decode(code)), len(nat.ecc_decode(code)), nat.ecc_decode(code))
PY
37 37 5 b'hello'
```

`ecc_encode(b"hello")` → 37 bytes (5 data + 32 parity; a valid partial codeword). The fallback’s
`ecc_decode` returns all 37 bytes; the native `ecc_decode` returns `b"hello"`. No corruption is
involved.

### 1.3 Boundary matrix (same script, `/tmp/opencode/c16fix/probe_ecc.py`, 08:30:17Z)

`py.ecc_encode` and `nat.ecc_encode` produced **identical** bytes in every row (`enc_eq=True`).

| message length | encoded | py `ecc_decode` len / equals input | native `ecc_decode` len / equals input |
|---:|---:|---|---|
| 0 | 0 | 0 / **yes** | 0 / yes |
| 1 | 33 | 33 / **no** | 1 / yes |
| 31 | 63 | 63 / **no** | 31 / yes |
| 32 | 64 | 64 / **no** | 32 / yes |
| 33 | 65 | 65 / **no** | 33 / yes |
| 222 | 254 | 223 / **no** | 222 / yes |
| 223 | 255 | 223 / yes | 223 / yes |
| 224 | 288 | 256 / **no** | 224 / yes |
| 254 | 318 | 286 / **no** | 254 / yes |
| 255 | 319 | 287 / **no** | 255 / yes |
| 256 | 320 | 288 / **no** | 256 / yes |
| 446 | 510 | 446 / yes | 446 / yes |
| 447 | 543 | 479 / **no** | 447 / yes |
| 500 | 596 | 532 / **no** | 500 / yes |

Rule: the fallback is correct only when every block is full (input length a multiple of 223). For a
short final block it appends the block’s parity bytes to the payload (`block[:223]` when the block is
`data+32`). The native decoder strips correctly on every length.

### 1.4 Corruption cases (255-byte block, message 223 bytes)

| case | native | fallback |
|---|---|---|
| data byte flipped (`code[0] ^= 0xFF`) | **corrects**, returns the original 223 bytes (`eq=True`) | strip-only: returns corrupted prefix (`eq=False`) |
| one parity byte flipped (`code[223]`) | corrects (`eq=True`) | returns data prefix (`eq=True`; parity ignored) |
| ten parity bytes flipped | corrects (`eq=True`) | returns data prefix (`eq=True`) |

So the divergence is two-dimensional: (a) valid partial-codeword length, (b) error correction
semantics (native corrects; the fallback documents “strip-only”, but the exported name is the same).

### 1.5 Full-frame / CRC paths (clean input)

For `"hello"`, `"memdio parity 123"`, `"café ☕ 123"`: `py.encode` and `nat.encode` produced
byte-identical signals (55,680 / 67,200 / 63,360 samples); `nat.decode(py.encode(t))` and
`py.decode(nat.encode(t))` both returned the text. Clean full-frame round-trip therefore hides the
helper divergence: the fallback decodes the zlib stream and ignores the trailing parity bytes, and
zlib tolerates trailing data. With a corrupted data byte the fallback has no correction path (the
frame CRC path rejects rather than repairs), while native repairs — a shipped behavioral difference
under corruption.

### 1.6 Cause, in source

`memdio_rs/__init__.py:163–178` (`ecc_decode`) loops `block[:RS_DATA_SIZE]` (223) regardless of the
final block length; the correct strip for a short final block is `block[:len(block)-RS_NSYM]`.
`RS_DATA_SIZE=223`, `RS_NSYM=32`. The native decoder applies Reed-Solomon correction. Both are
exported by `memdio_rs/_loader.py` under the same names (`ecc_encode`, `ecc_decode`), which is why
this is a shipped public-surface divergence, not an internal helper detail.

### 1.7 Required follow-up (no exception)

- Add the regression matrix above (0/1/32/33/222/223/224/254/255/446/447, data/parity/multi-parity
  corruption, full-frame CRC) as exact tests; fix the fallback strip (and decide whether the fallback
  must also correct, which changes the documented contract) or obtain an explicit user ruling.
- Rebuild the native extension from the frozen source, re-run the probe, record the new `.so` hash
  and the source commit before attributing results to frozen source.
- **No exception is approved.** `N2` covers malformed-blob accept/reject structure, not this valid-
  input length/response difference.

---

## 2. D4 — corrected implementation facts and closure scope

### 2.1 Facts (verified at `dfdef82e`)

| Claim | Verified state |
|---|---|
| `memdio_rs/__init__.py` has `_rs_encode` | **yes**, `def _rs_encode` at **L123**; used by `ecc_encode` at L159 |
| `memdio_rs/__init__.py` has `_rs_decode` | **no** — no such symbol; `ecc_decode` is the strip-only loop at **L163–178** |
| `memdio/core/multichannel.py` current ImportError handling | **`except ImportError:` at L150** (within the cited L139–154), followed by `raise` at L152 — **fail-loud**, not a silent substitution |
| Python correction authority | `memdio/core/ecc.py` uses `reedsolo.RSCodec` unconditionally (`ReedSolomonECC.encode/decode`) |
| Loader fallback | `memdio_rs/_loader.py:48–102` selects native only on opt-in + self-check, else imports `memdio_rs` under N3 |

### 2.2 Corrected statement

The earlier sentence “current `memdio_rs/__init__.py` uses hand-rolled `_rs_encode`/`_rs_decode`” is
**wrong**: there is no `_rs_decode`. What exists is a hand-rolled encoder plus a strip-only decoder
with the partial-block defect in §1.

The removed **silent** ImportError substitution and the current **fail-loud** `except ImportError`
are different things: the current handler re-raises because a missing `reedsolo` makes an RS-framed
blob undecodable; it never treats the payload as plain zlib. A grep hit for `except ImportError`
must not be read as evidence of a live silent fallback.

### 2.3 Historical pre-H8 claim

The primary review’s assertion that an earlier file silently substituted on ImportError was **not
independently grounded in this pass** (no commit or blob establishing it is cited here). It is
retained only as the primary review’s **unverified historical claim**. Before any C16 citation, the
owner must produce the historical source/commit or drop the sentence.

### 2.4 What may close

Only the specific allegation “a shipped Python codec path silently substitutes a different codec on
ImportError” may be closed, after the three shipped paths above are checked (they are). Any live
silent substitution found later reopens it. D4’s closure does **not** imply the ECC API divergence in
§1 is closed — the opposite: §1 is a new, demonstrated finding on the fallback’s `ecc_decode`.

---

## 3. D1 — retraction recorded, equivalence not proven, no global “no code change”

The C16 review retracts the “Rust `encode()` omits ECC/zlib” claim (`c16-divergence-review.md`
L38–76, retraction L71–76) and shows both paths frame zlib + RS + header. That supports “no framing
divergence”, **not** “all bytes and edge cases are equivalent”. The only byte-equality evidence in
this pass is the three-text full-frame probe (§1.5) — a sample, not an exhaustive proof.

**Action (corrected scope):** relabel D1 as “retracted framing claim”; reconcile the C16
review/crosscheck rows and the manual inventory first, then state the residual scope. Do **not**
direct a global “no code change” conclusion from the retraction alone; the inventory and the test
evidence must agree before D1 is removed from the active count.

---

## 4. D5 — API-surface asymmetry, evidence is definitions only

| Surface | Verified |
|---|---|
| Native `encode_to_signal_py` | `fn` at `memdio-rs/src/lib.rs:670`, registered at **L717** (`m.add_function(wrap_pyfunction!(encode_to_signal_py, m)?)`) — a PyO3 export |
| Slot helpers | `pub fn mc3m_bytes_to_slots` at `memdio-rs/src/multichannel.rs:582`, `pub fn mc3m_slots_to_bytes` at **L600** — Rust `pub` helpers, **not** registered PyO3 functions in the evidence reviewed |
| Python counterparts | `MultiChannelEncoder.encode` (`memdio/core/multichannel.py:188–190`), `_bytes_to_slots`/`_slots_to_bytes` (`:161–186`) |
| Cross-language tests | **definitions**: `test_full_mc3m_rust_encode_python_decode` (`tests/test_rust_dsp_cross_language.py:461`), `test_full_mc3m_long_multiblock_roundtrip` (`:511`), `test_full_mc3m_native_binding_verified` (`:521`) |

The earlier disposition called these “tested”; that overstates the evidence. They are existing test
**definitions**; no executed current run is cited here. D5 remains an **API-surface asymmetry**
(native-only name/registration vs Python method), not a demonstrated codec divergence. Closing it
requires: (i) exact helper-pair output equivalence on the §1 boundary inputs; (ii) a decision that
the names are internal/harness interfaces (or wrappers/approval if contractual); (iii) a recorded
run, not the mere presence of tests.

---

## 5. Disposition status

| Item | Status after this fix |
|---|---|
| D1 | Retraction confirmed; record correction pending; **no** global no-code-change directive; equivalence unproven |
| D3 (corrupt partial-block `Err` arm) | Unchanged: same-surface confirmation still required; N2 is not approval |
| **D3-ECC (new, demonstrated)** | **OPEN, blocks C16** — valid partial-codeword length divergence + correction-semantics divergence; fix or explicit ruling; source-matched rebuild before attributing to frozen source |
| D4 | Silent-substitution allegation closable for shipped paths; corrected facts recorded; historical claim unverified |
| D5 | Surface asymmetry; tests are definitions; equivalence/contract decision pending |
| Criterion 16 | **BLOCKED** — not PASS |

---

## 6. Reproduction commands (all read-only)

```bash
cd /home/node/work/memdio
.venv/bin/python /tmp/opencode/c16fix/probe_ecc.py      # full matrix; no files written
.venv/bin/python -c 'import memdio_rs as p, memdio_rs_native as n; c=p.ecc_encode(b"hello"); print(len(c), len(p.ecc_decode(c)), len(n.ecc_decode(c)))'
sha256sum .venv/lib/python3.11/site-packages/memdio_rs_native/*.so
git status --porcelain -- memdio_rs memdio memdio-rs/src
```

Captured output for the matrix is in §1.3–§1.5; the binary hash in §1.1; source cleanliness verified
empty at 08:29Z. No file under the repository was created or modified by these commands.

*Read-only disposition fix. The installed-pair ECC divergence is recorded, not excused; C16 remains
blocked.*
