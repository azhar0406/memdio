# P5 C16 D4 historical-claim grounding (read-only) — s27

Scope: verify or refute the allegation that the pre-H8 `memdio_rs/__init__.py`
silently substituted an internal decoder `_rs_decode` when `reedsolo` import
failed, and check current shipped paths for any silent `ImportError`
substitution.

## Verdict

**Not grounded as stated; the historical claim should be annotated as an
unverified historical claim (and its specific mechanism refuted).** The silent
substitution that did exist historically was in `memdio/core/multichannel.py`
(and the parallel `memdio/core/encoder.py` path), not in
`memdio_rs/__init__.py`, and it substituted a **plain-zlib payload** (no ECC at
all), not an internal decoder `_rs_decode`.

## 1. `memdio_rs/__init__.py` history

There are only three commits touching the file:

- `a015535 feat(bindings): add memdio_rs Rust crate + Python bindings, ...`
- `6f7ba48 fix(lint): clean unused imports/assignments in new modules`
- `7817d95 feat(codec): byte-exact parity across Rust and Python codecs`

Checks:

- `git log -S reedsolo -- memdio_rs/__init__.py` → only `a015535`, and there
  `reedsolo` appears solely in docstrings/comments (L126, L154).
- `git log -S ImportError -- memdio_rs/__init__.py` → **no commits**.
- `git log -S _rs_decode -- memdio_rs/__init__.py` → **no commits**.
- `git show <c>:memdio_rs/__init__.py | grep -n "ImportError\|import reedsolo\|from reedsolo"`
  at `a015535`, `6f7ba48`, `7817d95`, `HEAD` → **none** in every revision.
- The file never imports `reedsolo`; it is a self-contained pure-Python GF(2⁸)
  implementation (`_rs_encode`, later `_rs_decode_block`).

The pre-H8 `ecc_decode` (`a015535:memdio_rs/__init__.py` L163–178, unchanged
through `6f7ba48`) was strip-only:

```
def ecc_decode(data: bytes) -> bytes:
    """... decoding concatenates the data portion of each block and discards parity.
    Corruption correction is performed by the frequency codec's CRC check."""
    out = bytearray()
    i = 0
    while i + RS_NSYM <= len(data):
        block = data[i : i + RS_DATA_SIZE + RS_NSYM]
        out.extend(block[:RS_DATA_SIZE])
        i += RS_DATA_SIZE + RS_NSYM
    if i < len(data):
        out.extend(data[i:])
    return bytes(out)
```

No `try/except`, no decoder substitution. Current `HEAD`
(`memdio_rs/__init__.py` L309–357) uses `_rs_decode_block` unconditionally for
full blocks, and for a trailing partial block catches `ValueError` and keeps the
parity-stripped prefix (documented parity semantics, not an `ImportError`
substitution).

## 2. The H8 commit

There is no commit, diff or message named `H8` in history
(`git log --all --grep H8` → empty). `H8` is a task label for the shared
polynomial sin/cos work (`decisions.md:144–156`, Ruling A). The
`sincos_poly` code in `memdio-rs/src/dsp.rs` and `memdio_rs/__init__.py` was
introduced by `7817d95` (`git log -S sincos_poly` → only `7817d95`). So "pre-H8"
≈ before `7817d95`; `a015535`/`6f7ba48` are the pre-H8 revisions and neither has
the alleged substitution.

## 3. Where a silent `ImportError` substitution actually existed

`memdio/core/multichannel.py` at `45525e6` (pre-fix):

- `_prepare_data` L74–82: `try: from memdio.core.ecc import ReedSolomonECC ...
  except ImportError: payload = compressed` → emits a zlib-only payload.
- `_extract_data` L121–128: `try: ... ecc.decode(payload) ... except ImportError:
  pass` → silently treats the payload as plain zlib.

`7d93cd8 fix(multichannel): enforce Reed-Solomon wire framing + FFT
zero-padding; add round-trip coverage` removed both (`- except ImportError: -
payload = compressed`, `- pass`) and replaced them with loud failure. So the
silent-substitution story is real but belongs to the multichannel/encoder
wire-format path, not to `memdio_rs/__init__.py`, and no `_rs_decode` was
involved.

## 4. Current shipped paths

- `memdio_rs/__init__.py` (HEAD): no `reedsolo` import, no `except ImportError`.
  Only `except ValueError` in the partial-block path (L352) and broad
  `except Exception` in `decode` (L534, L552, L556, returning `None`/failure per
  the public decode contract).
- `memdio_rs/_loader.py`: L75 and L80 raise `ImportError` when opt-in is
  disabled or the compiled extension fails self-check; L83
  `except Exception` selects the pure-Python fallback and records
  `_FALLBACK_REASON`. This is an explicit, reported backend fallback
  (`backend()`/`fallback_reason()`), not a silent decoder substitution.
- `memdio/core/multichannel.py` L146–154: `except ImportError: raise` (re-raises,
  loud), then `except _RSDecodeError`. `_prepare_data` (L90) imports
  `ReedSolomonECC` unconditionally. Docstring L108–117 states the historical
  zlib-only format is deliberately rejected.
- `memdio/core/encoder.py` L179–182 and L220–230: ECC imported and applied
  unconditionally; only `ReedSolomonError`/`zlib.error` are mapped to
  `DecodeError`.
- `memdio/core/ecc.py`: plain `reedsolo` wrapper; an `ImportError` from
  `from reedsolo import RSCodec` propagates.
- Other `except ImportError` in `memdio/core/llm.py` L80 and L105 return `None`
  when an optional LLM SDK is missing; unrelated to ECC/wire format.

## 5. Recommendation

Annotate D4 as: "historical claim unverified for `memdio_rs/__init__.py`
(refuted by history: no `reedsolo` import, no `_rs_decode`, no
`except ImportError` in any revision); the real pre-fix silent fallback was in
`memdio/core/multichannel.py` at `45525e6`, removed by `7d93cd8`." No current
shipped ECC path silently substitutes on `ImportError`.

Read-only: no source or evidence files were edited; no git mutation.
