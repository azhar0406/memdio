# WORK — P5 C16 ECC divergence probe re-run (session 25, read-only)

**Task:** re-run the ECC divergence probe (Python fallback vs native extension) read-only and record the exact outputs and source hashes.
**Mode:** READ-ONLY. No source, test, evidence, plan or `.so` file was modified except this report. The probe only imports and calls the installed modules; it writes nothing. No build, no benchmark, no Git mutation.
**When:** 2026-12-17T11:45:29Z (single probe invocation; report written 11:47Z).
**Repo / branch / HEAD:** `/home/node/work/memdio`, `phase5-parity`, **`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`)**.
**Interpreter:** `.venv/bin/python` → Python 3.11.2.
**Probe script:** `/home/node/tmp/opencode/p5-c16-ecc-probe-s25/probe_ecc.py` (copy of the s24 scratch probe `/tmp/opencode/c16fix/probe_ecc.py`), sha256 `aecf2f8d5edecaefb8c9f8512ec231a5e4e593bd7ea4aaab40680f9b950a13e6`. It compares `memdio_rs` (Python fallback) with `memdio_rs_native` on identical inputs across 14 message lengths, 3 corruption cases and 3 full-frame texts.

## 1. Exact command

```bash
cd /home/node/work/memdio
.venv/bin/python /home/node/tmp/opencode/p5-c16-ecc-probe-s25/probe_ecc.py
```

Exit code **0**. Output captured to `/home/node/tmp/opencode/p5-c16-ecc-probe-s25/probe.out`.

## 2. Probe output (verbatim, complete)

```text
len0                     msg=   0 enc=   0 enc_eq=True  py_dec=   0 py_ok=True  nat_dec=   0 nat_ok=True
len1                     msg=   1 enc=  33 enc_eq=True  py_dec=  33 py_ok=False nat_dec=   1 nat_ok=True
len31                    msg=  31 enc=  63 enc_eq=True  py_dec=  63 py_ok=False nat_dec=  31 nat_ok=True
len32                    msg=  32 enc=  64 enc_eq=True  py_dec=  64 py_ok=False nat_dec=  32 nat_ok=True
len33                    msg=  33 enc=  65 enc_eq=True  py_dec=  65 py_ok=False nat_dec=  33 nat_ok=True
len222                   msg= 222 enc= 254 enc_eq=True  py_dec= 223 py_ok=False nat_dec= 222 nat_ok=True
len223                   msg= 223 enc= 255 enc_eq=True  py_dec= 223 py_ok=True  nat_dec= 223 nat_ok=True
len224                   msg= 224 enc= 288 enc_eq=True  py_dec= 256 py_ok=False nat_dec= 224 nat_ok=True
len254                   msg= 254 enc= 318 enc_eq=True  py_dec= 286 py_ok=False nat_dec= 254 nat_ok=True
len255                   msg= 255 enc= 319 enc_eq=True  py_dec= 287 py_ok=False nat_dec= 255 nat_ok=True
len256                   msg= 256 enc= 320 enc_eq=True  py_dec= 288 py_ok=False nat_dec= 256 nat_ok=True
len446                   msg= 446 enc= 510 enc_eq=True  py_dec= 446 py_ok=True  nat_dec= 446 nat_ok=True
len447                   msg= 447 enc= 543 enc_eq=True  py_dec= 479 py_ok=False nat_dec= 447 nat_ok=True
len500                   msg= 500 enc= 596 enc_eq=True  py_dec= 532 py_ok=False nat_dec= 500 nat_ok=True
data_corrupt             enc=255 native[ok len=223 eq=True] py len=223 eq=False
parity_corrupt           enc=255 native[ok len=223 eq=True] py len=223 eq=True
parity_many              enc=255 native[ok len=223 eq=True] py len=223 eq=True
frame 'hello': py_sig=55680 nat_sig=55680 sig_eq=True nat(py)=True py(nat)=True
frame 'memdio parity 123': py_sig=67200 nat_sig=67200 sig_eq=True nat(py)=True py(nat)=True
frame 'café ☕ 123': py_sig=63360 nat_sig=63360 sig_eq=True nat(py)=True py(nat)=True
```

## 3. Primary reproduction case (documented `hello` example)

```text
$ .venv/bin/python - <<'PY'
import memdio_rs as py, memdio_rs_native as nat
code = py.ecc_encode(b"hello")
print("enc_len", len(code), "py_dec_len", len(py.ecc_decode(code)),
      "nat_dec_len", len(nat.ecc_decode(code)), "nat_dec", nat.ecc_decode(code))
print("py_dec_eq_input", py.ecc_decode(code)==b"hello")
print("native_version", nat.extension_version())
PY
enc_len 37 py_dec_len 37 nat_dec_len 5 nat_dec b'hello'
py_dec_eq_input False
native_version 0.1.0
```

Matches the s24 disposition record (`37 37 5 b'hello'`): a valid 37-byte partial codeword (5 data + 32 parity) round-trips in native (5 bytes) but comes back as the full 37 bytes in the fallback.

## 4. Source and binary hashes at this HEAD

| Artifact | sha256 | Notes |
|---|---|---|
| `memdio_rs/__init__.py` (fallback, `ecc_encode` L146, `ecc_decode` L163–178) | `3ba5d3b04489751adc3448d76279abbd90683f6e4f54508e8cc08d746c8e0fdd` | tracked, clean; last touched `7817d95` (2026-12-13) |
| `memdio_rs/_loader.py` | `e675ba994aec59a334e7a8fb571677d5fc2e863c0b1739eee84920a718da59e3` | tracked, clean |
| `memdio-rs/src/lib.rs` (native ECC source) | `d670863078920ff04a90e936cf7b0a71212e26fd5959f2921ce3b1f714b12461` | tracked, clean (same hash as the C12 evidence snapshot) |
| `memdio_rs_native.cpython-311-x86_64-linux-gnu.so` | `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` | 9,188,200 B, mtime 2026-12-17T07:47:33Z, `extension_version()` = 0.1.0 |
| Probe script | `aecf2f8d5edecaefb8c9f8512ec231a5e4e593bd7ea4aaab40680f9b950a13e6` | scratch copy of the s24 probe |

`git status --porcelain -- memdio_rs memdio-rs/src` was empty **before and after** the run (diff of both snapshots: `SRC_STATUS_UNCHANGED`). The `.so` hash and mtime are unchanged by the probe. The widened repo-wide dirty count (52 entries) is other agents' concurrent untracked plan files, not this task.

## 5. Reproducibility versus the s24 probe

`diff` of this run's output against `/tmp/opencode/c16fix/probe.out` (s24, captured 08:30Z at HEAD `dfdef82e`) after trailing-whitespace normalization: **IDENTICAL**. So the divergence is stable across `dfdef82e` → `e1b9066` and across the same installed `.so`; nothing in the current tree changes it.

## 6. Interpretation (three distinct facts)

1. **Length semantics on valid partial codewords (11 of 14 lengths).** The fallback `ecc_decode` (`memdio_rs/__init__.py:163–178`) strips parity only for *complete* 223+32 blocks (`while i + RS_NSYM <= len(data)`) and appends any trailing remainder verbatim. For every non-multiple-of-223 payload, the last partial block is returned whole (data + parity), so `py_ok=False` whenever the tail block has parity. Native returns exactly the original payload (`nat_ok=True` everywhere). `len223` and `len446` agree because they are exact multiples of 223. Note: `len0` also agrees (0 = 0×223), but is the trivial multiple case.

2. **Correction semantics.** Native RS corrects a single flipped data byte (`data_corrupt` → `eq=True`) and up to ten flipped parity bytes (`parity_many` → `eq=True`); the fallback performs **no** correction — it ignores parity entirely, so `data_corrupt` returns a corrupted prefix (`py_ok=False`) and parity corruption appears harmless only because parity is discarded.

3. **Full-frame public path agrees on the sampled inputs.** `encode()`/`decode()` for `"hello"`, `"memdio parity 123"`, `"café ☕ 123"` produce byte-identical signals (55,680 / 67,200 / 63,360 samples) and cross-decode correctly in both directions. The divergence therefore sits on the exposed `ecc_encode`/`ecc_decode` helpers and on short/partial blocks, not on these three full-frame cases.

## 7. Bound and caveats

- **Provenance limit (unchanged):** the installed `.so` is the C12-rebuilt binary (mtime 07:47Z) and is not tied to `e1b9066` by a build record. This probe demonstrates the **installed pair**; attributing results to a specific commit still requires a source-matched `maturin` rebuild plus the same probe. No rebuild was run here.
- Coverage is a fixed sample: 14 lengths, 3 corruption patterns on one 255-byte block, 3 full-frame texts. It does not exhaustively prove equivalence of the full-frame CRC path or of all corrupt-final-block cases (C16 D3 remains separately open).
- Not re-run: `cargo test`, benchmark, CI.

## 8. Conclusion

**Divergence reproduced live at `e1b9066` (2026-12-17T11:45:29Z), byte-identically to the s24 record.** The fallback exposes valid partial-codeword length drift and no correction, while native strips and corrects; the sampled full-frame public path matches. C16's **D3-ECC stays OPEN and continues to block the criterion** (no source fix has landed for `memdio_rs.ecc_decode`); this re-run adds no new class of divergence and changes no evidence file. No source edits were made.

## 9. Files

| Path | Status |
|---|---|
| `plans/work-p5-c16-ecc-probe-fix-s25.md` | created (this report) |
| `/home/node/tmp/opencode/p5-c16-ecc-probe-s25/{probe_ecc.py,probe.out,status-src-before.txt,status-src-after.txt}` | scratch |
