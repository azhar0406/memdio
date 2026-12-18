# P5 C16 D4 final check (s27) — read-only

**Mode:** read-only. No source, evidence or plan edit; this file is the only write.
**Inputs:** `plans/work-p5-c16-d4-history-ground-s27.md` (5,618 B, sha256 `53398767bde2aedf740fed4c052a0b17cff8619e92df59c09dd0d419c76854f6`), the D4 material in `plans/work-p5-c16-d1d1-retraction-audit-s27.md`, `plans/work-p5-c16-completion-readiness-s27.md`, `plans/work-p5-c16-companion-draft-s27.md` / `-precheck-s27.md`, `plans/phase5-exception-ledger.md` and `plans/work-p5-c16-status-s25.md:78`.
**Capture:** 2026-12-18 · root `/home/node/work/memdio` · HEAD `e1b9066`.

## 1. Status: the companion file is absent, and so is its review

- `plans/work-p5-c16-d4-citation-audit-s27.md` does **not exist** (`ls` fails; no other `*d4*` file under `plans/`).
- No review names `d4-history-ground` (`grep -rln 'd4-history-ground' plans/review*` → none).

So the history-ground report is **unreviewed**, and the citation audit that would corroborate it was never written. This check re-verifies its claims directly instead.

## 2. Is the history claim grounded?

The D4 allegation: pre-H8 `memdio_rs/__init__.py` silently substituted an internal decoder `_rs_decode` when `reedsolo` import failed.

| Claim | Live evidence | Result |
|---|---|---|
| `memdio_rs/__init__.py` never imported `reedsolo` | `git log -S reedsolo -- memdio_rs/__init__.py` → only `a015535`, where `reedsolo` appears only in docstrings (L126, L154) | GROUNDED |
| No `ImportError` handling in any revision | `git log -S ImportError -- memdio_rs/__init__.py` → empty; `git show <rev>:… | grep ImportError` none at `a015535`, `6f7ba48`, `7817d95`, HEAD | GROUNDED |
| No `_rs_decode` in history | `git log -S _rs_decode -- memdio_rs/__init__.py` → empty | GROUNDED |
| Pre-H8 `ecc_decode` was strip-only | `a015535:memdio_rs/__init__.py:163-178` (body byte-identical at `6f7ba48:162-177`), no `try/except` | GROUNDED |
| Real silent substitution existed in `memdio/core/multichannel.py` | `45525e6:memdio/core/multichannel.py:75-80` (`except ImportError: payload = compressed`) and `:107-114` (`except ImportError: pass`); `7d93cd8` removed `except ImportError:` / `payload = compressed` / `pass` | GROUNDED |
| It was in `encoder.py` too | `45525e6:memdio/core/encoder.py:116-117,156`; removed by `7817d95` | GROUNDED |
| H8 has no commit named `H8` | `git log --all --grep H8` → empty | GROUNDED |

**Verdict of the reported claim: refuted as stated, grounded as corrected.** D4's *mechanism* (`_rs_decode` in `memdio_rs/__init__.py`) is refuted by history; the *historical silent-zlib fallback* is real and was in the multichannel/encoder wire path at `45525e6`, removed by `7d93cd8` (multichannel) and `7817d95` (encoder).

**One imprecision in the report (§2):** it says `git log -S sincos_poly` → only `7817d95`. Repo-wide the count is **15** commits (later commits only mention `sincos_poly` in plans/status text); scoped to the source files it is indeed only `7817d95` (`git log -S sincos_poly -- memdio-rs/src/dsp.rs memdio_rs/__init__.py`). The conclusion holds; the command as quoted is broader than its result.

## 3. Current shipped paths

- `memdio_rs/__init__.py` (working tree): no `reedsolo` import, no `except ImportError`; only `except ValueError` (partial block, L352) and `except Exception` in `decode` (L534, L552, L556).
- `memdio/core/multichannel.py:150-152`: `except ImportError: raise` (loud). `memdio/core/encoder.py:219-220`: no handler; the import propagates.
- `memdio/core/llm.py:80,105`: `except ImportError: return None` for optional LLM SDKs (unrelated to ECC).
- No shipped ECC/codec path silently substitutes a payload on `ImportError`.

## 4. What remains before D4 can be marked closed

D4 is not in the exception ledger (no D4 row; the ledger covers E1–E5 only), so closure is in the companion draft's register (§B) and the D1/D3/D5 dispositions.

1. **Write the citation audit or a review of the history-ground report.** The report is unreviewed and its would-be corroborator is absent; one independent check (as §2 above) is needed before the record is accepted.
2. **Fix the §2 `git log -S sincos_poly` wording** to scope it to the source files (or report the repo-wide 15).
3. **Annotate the D4 register row** with the grounded history: "pre-H8 silent zlib fallback existed in `memdio/core/multichannel.py` at `45525e6` (removed by `7d93cd8`) and `encoder.py` (removed by `7817d95`); refuted for `memdio_rs/__init__.py` (no `reedsolo` import, no `_rs_decode`, no `except ImportError` in any revision)". Currently the companion carries "historical claim unverified" (`phase5-c16-truncation-companion-draft-fix-s24.md:184,380`) and `work-p5-c16-completion-readiness-s27.md:69-70,105` still lists the D4 history record as missing.
4. **Keep the scope caveat:** `c11-no-conditional-ecc-grep.txt` is encoder-only (399 B) and does not itself prove the decode paths; the decode-path checks are live checks at the capture HEAD.

Not a closure prerequisite: the c11 grep, the D5 export-scope classification and the D3 ECC fix are separate items.
