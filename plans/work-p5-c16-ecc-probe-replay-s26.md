# P5-C16-ECC-PROBE-REPLAY-S26 Report

**Task:** Rerun the lightweight C16 ECC probe and compare outputs to `plans/work-p5-c16-ecc-probe-s25.md`.
**Mode:** READ-ONLY. No source, plan, decision or evidence files were edited. No git mutations.

## 1. Probe Execution
The following script was executed using the current environment:

```python
import memdio_rs as py, memdio_rs_native as nat
code = py.ecc_encode(b"hello")
print("enc_len", len(code), "py_dec_len", len(py.ecc_decode(code)),
      "nat_dec_len", len(nat.ecc_decode(code)), "nat_dec", nat.ecc_decode(code))
print("py_dec_eq_input", py.ecc_decode(code)==b"hello")
print("native_version", nat.extension_version())
```

## 2. Results Comparison

| Metric | Recorded in `...-s25.md` | Live Output (s26) | Match |
| :--- | :--- | :--- | :---: |
| `enc_len` | 37 | 37 | ✓ |
| `py_dec_len` | 37 | 37 | ✓ |
| `nat_dec_len` | 5 | 5 | ✓ |
| `nat_dec` | `b'hello'` | `b'hello'` | ✓ |
| `py_dec_eq_input` | `False` | `False` | ✓ |
| `native_version` | `0.1.0` | `0.1.0` | ✓ |

## 3. Conclusion
The probe output is **identical** to the facts recorded in `plans/work-p5-c16-ecc-probe-s25.md`. The divergence between the Python fallback (which returns the parity-inclusive block for non-multiples of 223) and the native implementation (which correctly strips parity for all valid codewords) remains stable.
