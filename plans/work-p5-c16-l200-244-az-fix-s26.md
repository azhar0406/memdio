# P5-C16-L200-244-AZ-FIX-S26 (FIX of `work-p5-c16-l200-244-az-s26.md`)

**Task:** Re-issue the L200-244 quote of `phase5-results/c16-divergence-review.md` in full (45 lines), completing what `plans/work-p5-c16-l200-244-az-s26.md` truncated at L205, per `plans/review-work-p5-c16-l200-244-az-s26.md`.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-18T03:23:02Z, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Item | Live value |
|---|---|
| Path | `phase5-results/c16-divergence-review.md` |
| Size | 15,496 B |
| Lines | 243 LF bytes / 244 text lines (`awk NR` = 244; last line unterminated) |
| SHA-256 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |
| Tracked / clean | yes / no changes to this file |

## L200-244 (verbatim, all 45 lines)

```
memdia_rs/__init__.py:357    except Exception:  return None
memdia_rs/__init__.py:371    except Exception:  return None
memdia_rs/_loader.py:48     except Exception as _exc:  fallback (recorded, explicit)
memdia_rs/_loader.py:75     raise ImportError("opt-in disabled")
memdia_rs/_loader.py:83     raise ImportError(f"self-check: {_why}")
memdia_rs/_loader.py:86     _py = importlib.import_module("memdia_rs")
```

There is **no `except ImportError` in any codec file that silently strips ECC.**
The one `except ImportError` at `memdia_rs/_loader.py:75` is *intentional*: it's the
"you said `MEMDIO_USE_RUST unset`, so we don't even try to load" path. And it's the
**FAIL LOUD** for "self-check only runs if the user opted in."

Correcting myself: **the *pre-H8* `memdia_rs/__init__.py` (R3-era) silently fell back
`reedsolo.encode -> _rs_encode` on `ImportError`. The current shipped file
(per the `memdia_rs/h8.diff` H8 diff quoted in the instructions) uses the hand-rolled
GF(2⁸) encoder (`_rs_encode` / `_rs_decode`) unconditionally, matching Rust's
`ReedSolomonECC::encode/decode` (`lib.rs:139–178` + `multichannel::Gf::encode_chunk`
`multichannel.rs:151-260`) **byte-for-byte** (this is S4 / S7, A4 / A5). The H8 diff
literally says: "This replaces the (a) hand-rolled implementation **and (b) the
`reedsolo` fallback**."  So:

- ECC encode/decode: **Python and Rust are byte-identical** via the hand-rolled GF(2⁸)
  polynomial + generator `0x11d` + roots `α^0..α^31` + 223/255 RS chunk. **APPROVED**
  under A5 (per-surface byte-identical), **no exception entry needed** (this is
  exactly what Ruling A's H7+H8 closed). Any claim of an "ECC except-ImportError
  silent fallback" in the current code is a **PRE-H8** artifact, not a shipped path.
- `memdia_rs/__init__.py` ECC path: **does not** have the reedsolo `ImportError`
  fallback anymore (the H8 diff removed it).
- `memdia_rs/src/lib.rs` `ReedSolomonECC::decode`: has the docstring-noted `Err(_)`
  silent-fallback arm (D3 above) — but Ruling B / N2 already classifies decode-*reject*
  semantics as N2 (behaviour-equivalent) and the acceptance predicate stays
 -byte-exact-recovery. The *silent* arm is the risk: on a corrupt final partial block,
  Python `ReedSolomonECC.decode` (the *fallback* in `memdia_rs` — which is the hand-rolled
  `ReedSolomonECC` class in the SAME file, L?–?) and Rust `ReedSolomonECC::decode`
  (lib.rs L160–198) can return different `Option<String>` for the same input.  This
  **is** the D3 finding above, re-stated.

**Verdict: D3 is the only Rust silent-fallback that has no Python counterpart.
D4 rescinded (pre-H8) — the H8 diff applied; the current code has no `reedsolo`
`except ImportError` on the codec path.**

### D5 — `encode_to_signal_py` / `mc3m_bytes_to_slots` / `mc3m_slots_to_bytes` (PyO3 exports) are **not** in `memdia_rs` — **UNDOCUMENTED-DEVIATION (intentional, `plans/phase5-exit-criteria` does not forbid it)**

`memdia-rs/src/lib.rs:641-735` (`#[
```

Empty lines in the range: L207, L212, L221, L237, L243. L244 is the file's last line and is unterminated (no trailing LF); L200-L243 each end with a single LF.

## Result

All 45 lines L200-244 are quoted verbatim above, verified programmatically as an exact substring of the live file: L200-L205 the tail of the code list, L206 the closing fence, L208-L211 the no-silent-ECC-strip paragraph, L213-L220 the H8 correction (GF(2^8), byte-for-byte, the quoted H8 diff sentence), L222-L228 the ECC bullet list, L229-L236 the D3 restatement, L238-L240 the verdict, L242 the D5 heading, L244 the start of the final line. Whole file: 15,496 B, 243 LF / 244 text lines, SHA-256 `f8c77bdc...c1da`.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c16-l200-244-az-fix-s26.md` | created (this report) |
