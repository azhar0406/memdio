# P5 C16 D4 history-ground FIX (s27) — §2 wording corrected, grounded history restated

**Applies:** item 2 of `plans/work-p5-c16-d4-final-check-s27.md:44` (fix the §2
`git log -S sincos_poly` wording) and item 3's grounded-history substance, restated with live
read-only `git` citations captured 2026-12-18 at HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.
**Mode:** read-only; only this file and `plans/work-p5-c16-d4-citation-audit-s27.md` were
written; no companion, source or test edit; no git mutation. Every command below was re-run live
in this session (see the companion audit for the per-citation table).

## 1. Corrected §2 wording (replaces `plans/work-p5-c16-d4-history-ground-s27.md:64-68`)

Original (imprecise): “The `sincos_poly` code … was introduced by `7817d95`
(`git log -S sincos_poly` → only `7817d95`).”

Corrected, executable as quoted:

```
git log -S sincos_poly -- memdio-rs/src/dsp.rs memdio_rs/__init__.py   → 7817d95 only
```

Repo-wide, `git log -S sincos_poly` returns **15 commits**, not one. Of the 15, exactly one is
the source introduction (`7817d95 feat(codec): byte-exact parity across Rust and Python codecs`,
2026-12-13; adds 7 `sincos_poly` lines in `memdio-rs/src/dsp.rs`, 5 in `memdio_rs/__init__.py`);
`aa45cb3 test(parity): …` adds `tests/test_native_python_byte_parity.py` which names the symbol
in comments; `dfdef82 wip(s24): …` refreshes `phase5-results/source-snapshot-final-s24/tree/**`
snapshot copies; the remaining 12 are s24 wip/status/docs commits whose plans/status text
mentions `sincos_poly`. The conclusion is unchanged — “pre-H8” ≈ before `7817d95` — but the
command must be quoted with its file-scope (`-- memdio-rs/src/dsp.rs memdio_rs/__init__.py`)
or the repo-wide count of 15 must be reported. `H8` itself matches no commit
(`git log --all --grep H8` → empty); it is the task label of the shared-polynomial sin/cos
work authorized by decision **A** of vote `v1797096661`, recorded at `decisions.md:144-156`
(the literal string “Ruling A” appears only in the `plans/work-p5-c16-l1-40-*` quote files,
not in `decisions.md`).

## 2. Grounded history, with live citations

**D4 mechanism (`memdio_rs/__init__.py` silently swapped an internal `_rs_decode` when the
`reedsolo` import failed) is REFUTED.**

- Only three commits ever touch the file: `a015535` (2026-12-10, crate + bindings),
  `6f7ba48` (2026-12-10, lint fix), `7817d95` (2026-12-13, codec parity) — live
  `git log --oneline -- memdio_rs/__init__.py`.
- `git log -S reedsolo -- memdio_rs/__init__.py` → `a015535` only, where `reedsolo` occurs
  solely in docstrings/comments (`a015535:…:126,154`; shifted `125,153` at `6f7ba48`); no
  revision imports it. `git log -S ImportError -- …` → empty; `git log -S _rs_decode -- …` →
  empty; blob scans of `a015535`, `6f7ba48`, `7817d95`, HEAD find no `ImportError` line.
- Pre-H8 `ecc_decode` was strip-only at `a015535:memdio_rs/__init__.py:163-178`, byte-identical
  (live `diff`) at `6f7ba48:memdio_rs/__init__.py:162-177` — no `try/except`, no substitution.

**The real silent zlib fallback (the “historical claim” corrected to):**

- `memdio/core/multichannel.py` at `45525e6` (2026-07-05, `fix(core): typed DecodeError,
  in-memory FLAC, delete contract`): `_prepare_data` (def `:70`) —
  `:76 from memdio.core.ecc import ReedSolomonECC`, `:79 except ImportError:`,
  `:80 payload = compressed` → zlib-only payload; `_extract_data` (def `:86`) —
  try `:107`, import `:108-109`, decode `:111`, `:113 except ImportError:`, `:114 pass` →
  payload silently treated as plain zlib. (Note: the original §3 cited the `_extract_data`
  handler as “L121–128”; ground truth is `:107-114`.)
- Removed by `7d93cd8` (2026-12-10, `fix(multichannel): enforce Reed-Solomon wire framing +
  FFT zero-padding; add round-trip coverage`): its diff deletes `- except ImportError:`,
  `- payload = compressed`, `- pass` from `memdio/core/multichannel.py` and replaces them with
  loud failure.
- The parallel path in `memdio/core/encoder.py` at `45525e6` (`:113` import,
  `:116 except ImportError:`, `:117 payload = compressed`; second handler `:156`) was removed
  by `7817d95`, whose diff adds the rule verbatim: “must fail loudly with a typed ImportError
  rather than silently returning the raw payload.”

**Current shipped paths (live, captured this session):**

- `memdio/core/multichannel.py:146-153`: imports `reedsolo ReedSolomonError`,
  `:150 except ImportError:` → `:152 raise` (loud). `memdio/core/encoder.py:180,219`: ECC
  import unguarded — an `ImportError` propagates. `memdio/core/ecc.py:3`: bare
  `from reedsolo import RSCodec`. Only `memdio/core/llm.py:80,105` keep
  `except ImportError: return None` (optional LLM SDKs, unrelated to ECC).
- **Label correction:** the original §4 described `memdio_rs/__init__.py` “current **HEAD**
  L309–357 … `_rs_decode_block` … `except ValueError` (L352) … `except Exception`
  (L534, L552, L556)”. Those line numbers are the **working tree** — the C16 ECC fix is still
  uncommitted. Committed `e1b9066:memdio_rs/__init__.py` contains no `_rs_decode_block` and no
  `except ValueError` (its only handlers are `except Exception` at `:357,371`). Both versions
  are free of any `ImportError` substitution, so the conclusion holds; the state label must be
  “working tree”, and `_loader.py`'s lines are `:75`/`:80` `raise ImportError(...)` and `:83`
  `except Exception` (original cited `L75/L80/L83` — those anchors are accurate; line 79 is
  `_FALLBACK_REASON = _why`, line 81 is blank).

## 3. Bottom line

D4: mechanism refuted for `memdio_rs/__init__.py`; the historical silent-zlib fallback is real,
lived in `memdio/core/multichannel.py` at `45525e6` (removed by `7d93cd8`) and
`memdio/core/encoder.py` (removed by `7817d95`), and no current shipped ECC path silently
substitutes on `ImportError`. The exact proposed companion §B register annotation is in
`plans/work-p5-c16-d4-citation-audit-s27.md` §3. Scope caveat retained:
`phase5-results/c11-no-conditional-ecc-grep.txt` (399 B, encoder-only, exit 0) does not itself
prove the decode paths; those are live checks at the capture HEAD.
