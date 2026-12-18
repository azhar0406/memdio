# P5 C16 D4 CITATION AUDIT (s27) — independent re-verification of every citation

**Auditor:** session 29, 2026-12-18, read-only. Repo `/home/node/work/memdio`, branch
`phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Every command below was run
live in this session against the real repo; no git mutation, no source/test/companion edit.
This audit covers `plans/work-p5-c16-d4-history-ground-s27.md` (5,618 B, sha256
`53398767bde2aedf740fed4c052a0b17cff8619e92df59c09dd0d419c76854f6` — re-hashed live, matches
the identity recorded in `plans/work-p5-c16-d4-final-check-s27.md:4`) and the citations made in
that final check. `plans/work-p5-c16-d4-citation-audit-s27.md` did not exist before this file
(`ls` failed at capture), confirming final-check §1.

## 1. Citation-by-citation results

| # | Citation (source) | Live command re-run | Live result | Verdict |
|---|---|---|---|---|
| 1 | “only three commits touch `memdio_rs/__init__.py`” (HG §1) | `git log --oneline -- memdio_rs/__init__.py` | exactly `a015535`, `6f7ba48`, `7817d95` | GROUNDED |
| 2 | `-S reedsolo` → only `a015535`, docstring-only mentions (HG §1; FC §2) | `git log -S reedsolo --oneline -- memdio_rs/__init__.py`; `git show … \| grep -n reedsolo` at 4 revisions | `a015535` only; hits are comment/docstring lines `:126,:154` (at `a015535`, `7817d95`, HEAD) / `:125,:153` (at `6f7ba48`); no import | GROUNDED |
| 3 | no `ImportError` in any revision (HG §1) | `git log -S ImportError -- …`; blob greps at `a015535`/`6f7ba48`/`7817d95`/HEAD | log empty; zero `ImportError` lines in any blob | GROUNDED |
| 4 | no `_rs_decode` in history (HG §1) | `git log -S _rs_decode -- …` | empty | GROUNDED |
| 5 | strip-only pre-H8 `ecc_decode` at `a015535:…:163-178`, byte-identical at `6f7ba48:162-177` (HG §1; FC §2) | `sed -n` ranges extracted from both blobs, `diff` | byte-identical; `def ecc_decode` confirmed at `a015535:163` | GROUNDED |
| 6 | no commit named `H8` (HG §2) | `git log --all --grep H8` | empty | GROUNDED |
| 7 | “`git log -S sincos_poly` → only `7817d95`” (HG §2) | repo-wide and scoped variants | **repo-wide: 15 commits** (`e97064c 3c78fc2 f2e140a 46c4375 fe6fb6f e2e7ea6 868db9a 4563094 084a120 fba1087 b413cdf dfdef82 c1ec536 aa45cb3 7817d95`); scoped `-- memdio-rs/src/dsp.rs memdio_rs/__init__.py` → `7817d95` only | IMPRECISE — fixed in `plans/work-p5-c16-d4-history-ground-fix-s27.md` §1: quote the scoped command or report the 15. Of the 15: 1 source intro (`7817d95`), 1 test-comment commit (`aa45cb3`), 1 snapshot-refresh commit (`dfdef82`), 12 plans/status-text commits |
| 8 | silent fallback at `45525e6:memdio/core/multichannel.py`, `_prepare_data` L74-82, `_extract_data` L121-128 (HG §3) | `git show 45525e6:memdio/core/multichannel.py \| grep -n …` | real lines: `_prepare_data` def `:70`, import `:76`, `except ImportError:` `:79`, `payload = compressed` `:80`; `_extract_data` def `:86`, try `:107`, import `:108-109`, `:113 except ImportError:`, `:114 pass` | GROUNDED, line-numbers corrected (`_extract_data` range is `:107-114`, not `121-128`; FC's `:107-114` was right) |
| 9 | `7d93cd8` removed both handlers (HG §3; FC §2) | `git show 7d93cd8 -- memdio/core/multichannel.py` | diff deletes `- except ImportError:`, `- payload = compressed`, `- pass`; commit = `7d93cd8 2026-12-10 fix(multichannel): enforce Reed-Solomon wire framing + FFT zero-padding; add round-trip coverage` | GROUNDED |
| 10 | same fallback in `encoder.py` at `45525e6:…:116-117,156`, removed by `7817d95` (FC §2; HG §3 “parallel path”) | `git show 45525e6:memdio/core/encoder.py \| grep -n …`; `git show 7817d95 -- …` | import `:113`, `except ImportError:` `:116`, `payload = compressed` `:117`, second `except ImportError:` `:156`; `7817d95` deletes them and adds “must fail loudly with a typed ImportError rather than silently returning the raw payload” | GROUNDED |
| 11 | current `multichannel.py` re-raises (HG §4 “L146-154”; FC §3 “:150-152”) | `grep -n` + `sed -n '146,156p'` on worktree | `:146` reedsolo import, `:150 except ImportError:`, `:152 raise`, `:153 except _RSDecodeError` | GROUNDED |
| 12 | current `encoder.py` ECC unconditional (HG §4 “L179-182, L220-230”) | `grep -n` worktree | imports `:180,:219`; `ecc.encode :183`, `ecc.decode :224`; no `except ImportError` anywhere in file | GROUNDED (lines `:180-183`/`:219-224`) |
| 13 | `ecc.py` plain wrapper (HG §4) | `grep -n` | `:3 from reedsolo import RSCodec`, unguarded | GROUNDED |
| 14 | `llm.py:80,105` unrelated handlers (HG §4) | `grep -n` | both are `except ImportError:` around optional LLM SDK imports | GROUNDED |
| 15 | `_loader.py` L75/L80 raise, L83 except (HG §4) | `sed -n '73,84p'` | real lines: `:75 raise ImportError("opt-in disabled…")`, `:80 raise ImportError(f"compiled extension failed self-check…")`, `:83 except Exception as _exc` (line 79 is `_FALLBACK_REASON = _why`, line 81 is blank) | GROUNDED — original HG anchors `L75/L80/L83` accurate, no correction needed |
| 16 | “current HEAD … L309-357 … `_rs_decode_block` … L352 ValueError … L534/552/556” (HG §4; FC §3 says “working tree”) | worktree grep vs `git show e1b9066:memdio_rs/__init__.py` | worktree: `_rs_decode_block :256`, `except ValueError :352`, `except Exception :534,:552,:556`; **HEAD blob has none of these** — no `_rs_decode_block`, only `except Exception :357,:371` | STATE-LABEL ERROR: the cited lines are the uncommitted working tree (the C16 ECC fix). Conclusion (no ImportError substitution) holds at HEAD too (row 3). Corrected in the fix report |
| 17 | `c11-no-conditional-ecc-grep.txt` 399 B, encoder-only (FC §4.4) | `find` + `wc -c` + `cat` | `phase5-results/c11-no-conditional-ecc-grep.txt`, 399 B: `! grep -n 'except ImportError' memdio/core/encoder.py`, exit 0, captured 2026-12-16T18:45:09Z | GROUNDED — decoder-path claims rest on live checks, not this file |
| 18 | companion still marks D4 history absent (FC §4.3) | `sed -n '184p;380p' plans/phase5-c16-truncation-companion-draft-fix-s24.md` | `:184` D4 register row: “The historical pre-H8 claim is **unverified** — no separate source records it”; `:380` “…allegation withdrawn on the checked paths; historical pre-H8 claim **unverified**”. The sentence “**D4 history record** — no s27 artifact documents the D4 `except ImportError` history… needed to firm the §B D4 row…” is at `plans/work-p5-c16-completion-readiness-s27.md:69-70` (see row 19; `:105` likewise) | GROUNDED (path and quotation corrected; evidence reallocated to the live lines) |
| 19 | readiness report lists D4 history missing (FC §4.3) | `sed -n` `plans/work-p5-c16-completion-readiness-s27.md` | “…**D4 history** is still absent.” (`:105`) / D4-record-missing lines at `:69-70` | GROUNDED |
| 20 | H8 label = shared-polynomial work, “`decisions.md:144–156`, Ruling A” (HG §2) | `sed -n '144,156p' decisions.md` | lines `:144-156` are vote record `v1797096661` (OQ-2/OQ-3): **Decision: A — authorize H7 + H8 (shared polynomial sin/cos)**, “A won 5 votes to 2 (C) and 1 (B)”. The literal string “Ruling A” appears only in `plans/work-p5-c16-l1-40-*s26.md`, not in `decisions.md` | GROUNDED (paraphrase noted) |

**Count summary: 20 citations audited — 18 GROUNDED (4 with corrected line numbers/labels/paths:
rows 8, 12, 18, 20; row 15's original `L75/L80/L83` anchors re-verified accurate),
1 IMPRECISE wording (row 7, fixed), 1 STATE-LABEL error (row 16, fixed). The 15-commit repo-wide
`sincos_poly` fact and the `7d93cd8`/`45525e6`/`7817d95` chain are confirmed with live
`git show`/`git log` output. No citation was found to be fabricated.**

## 2. Verdict

The D4 historical claim is **refuted as stated and grounded as corrected**: the
`memdio_rs/__init__.py` `_rs_decode`-substitution mechanism never existed in any revision; the
real pre-fix silent zlib fallback lived in `memdio/core/multichannel.py` at `45525e6`
(removed by `7d93cd8`, 2026-12-10) and in `memdio/core/encoder.py` at `45525e6` (removed by
`7817d95`, 2026-12-13). No current shipped ECC path substitutes silently on `ImportError`.

## 3. Proposed companion §B D4 register annotation (exact text)

Proposed verbatim replacement for the “historical claim unverified” wording at
`plans/phase5-c16-truncation-companion-draft-fix-s24.md:184` / `:380` region (companion file **not**
edited here; text proposed only):

> **D4 — historical silent `ImportError` substitution.** Mechanism REFUTED for
> `memdio_rs/__init__.py` (only `a015535`/`6f7ba48`/`7817d95` touch it; no revision imports
> `reedsolo` — docstring-only mentions at `a015535:memdio_rs/__init__.py:126,154` — and
> `git log -S _rs_decode` / `-S ImportError` on the file are empty). Real antecedent: silent
> zlib fallback in `memdio/core/multichannel.py` at `45525e6` (`_prepare_data :79-80`
> `except ImportError: payload = compressed`; `_extract_data :113-114` `except ImportError:
> pass`), removed by `7d93cd8`; parallel fallback in `memdio/core/encoder.py` at `45525e6`
> (`:116-117`, `:156`), removed by `7817d95` (loud typed-`ImportError` required). Current
> shipped ECC paths fail loudly (`memdio/core/multichannel.py:150-152` re-raises;
> `memdio/core/encoder.py:180,219` unguarded imports); the ECC-correcting
> `memdio_rs/__init__.py` state is the uncommitted working tree, and its committed HEAD blob
> likewise carries no `ImportError` substitution. Evidence:
> `plans/work-p5-c16-d4-history-ground-s27.md`, its fix `plans/work-p5-c16-d4-history-ground-fix-s27.md`,
> this audit `plans/work-p5-c16-d4-citation-audit-s27.md`,
> `phase5-results/c11-no-conditional-ecc-grep.txt`. Scope caveat: the c11 grep is encoder-only
> (399 B); decode-path checks are live at the capture HEAD.

## 4. Audit inputs untouched

`git diff --name-only` after this audit is unchanged from capture (7 modified tracked files);
no companion, source, test or evidence file was modified; no git mutation was performed.
