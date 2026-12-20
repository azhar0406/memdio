# P5-C16-L181-243-BL-FIX-S26 (FIX of `work-p5-c16-l181-243-bl-s26.md`) — Lines 181–243 (verbatim) of `c16-divergence-review.md`

**This revision applies the three changes of `plans/review-work-p5-c16-l181-243-bl-s26.md`:** two restored
source lines (210, 215), corrected window boundaries, and conclusions attributed to the historical evidence.

**Task:** Quote lines 181–243 of `phase5-results/c16-divergence-review.md` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `sed`/`nl`/`cat -A` (line numbers + whitespace markers),
a Python UTF-8 scan for non-ASCII code points, and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC); fix re-check 2026-12-18T06:00Z, branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **243 newline characters / 244 physical lines / 15,496 bytes** (`wc -l` 243 because the last
physical line L244 is truncated and unterminated; `awk NR` = 244), SHA-256 `f8c77bdc…c1da`, tracked and
clean (HEAD blob `5c941869…`). Lines 181–243 (63 newline-terminated lines; blank L243 is followed by the
truncated, unterminated L244) are **primarily the D4 section** (`### D4` begins at L178): D4 restates and
re-examines D3's silent-fallback finding, and the window's last content line L242 opens **D5**. They contain the author's precise tracing that the *current* `memdio_rs/__init__.py` uses a
hand-rolled GF(2⁸) `ecc_encode`/`ecc_decode` (no `reedsolo` import) and that the "silent ECC
substitution" lived only in the earlier pre-H8 version — backed by a code block enumerating every
`except` clause across the codec files, and the conclusion that no codec file silently strips ECC on
`ImportError`. The window then:

- restates (self-correcting) that the post-H8 code is **byte-identical** to Rust's `ReedSolomonECC`
  via the hand-rolled GF(2⁸) encoder (polynomial + `0x11d` + roots `α^0..α^31` + 223/255 RS chunk),
  APPROVED under A5, with no exception entry needed;
- lists bullets that the current `__init__.py` no longer has the `reedsolo` `ImportError` fallback,
  that Rust's `ReedSolomonECC::decode` keeps a docstring-noted `Err(_)` silent-fallback arm (D3), and
  that the *silent* arm (divergent `Option<String>` on a corrupt partial block) is the residual risk;
- delivers the **D3 verdict**: "D3 is the only Rust silent-fallback that has no Python counterpart.
  D4 rescinded (pre-H8) — the current code has no `reedsolo` `except ImportError` on the codec path";
- opens **D5** — the PyO3 exports `encode_to_signal_py` / `mc3m_bytes_to_slots` /
  `mc3m_slots_to_bytes` are **not** in `memdia_rs`, labelled an UNDOCUMENTED-DEVIATION (intentional);
- and ends on blank line 243 (63 newline-terminated lines); the file continues with a truncated, unterminated L244.

The window is **not pure ASCII**: it contains an em dash (—, U+2014), an en dash (–, U+2013), a
superscript eight (⁸, U+2078), and a Greek small letter alpha (α, U+03B1).

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c16-divergence-review.md` |
| Size (bytes) | 15,496 |
| Lines (`wc -l`) | 243 |
| SHA-256 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |
| Git blob | `5c941869a5bed11544ccabb68090d2b9f5bef388` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---|
| Lines | `wc -l c16-divergence-review.md` | 243 |
| Bytes | `wc -c c16-divergence-review.md` | 15,496 |
| SHA-256 | `sha256sum c16-divergence-review.md` | `f8c77bdc…c1da` |

## Lines 181–243 (verbatim, with line numbers)

```
181:
182:	I will be precise. The file is `memdio_rs/__init__.py`. Its `ecc_encode` (L146–158) is
183:	hand-rolled (Galois field, 255-prime, `gf_exp`/`gf_log`) and does **not** import
184:	`reedsolo`. `memdio_rs/__init__.py:163-178` (`ecc_decode`) parses the systematic-RS
185:	blocks, appending the trailing partial verbatim. It does not import `reedsolo` either.
186:
187:	The *Python fallback package* **that does silently substitute** is `memdio_rs/_loader.py`:
188:	it is a **named** fallback, gated by `MEMDIO_USE_RUST=1` and by `_codec_selfcheck`
189:	(round-trip 2 strings). When self-check passes, Rust is used; otherwise, pure Python.
190:	This **is** the "loader fallback selection" the task lists under N3 (`PARITY.md:44`) —
191:	**APPROVED** (rule N3, "Python selects the module" — not a byte-format issue).
192:
193:	So where is the silent ECC substitution? **`memdia_rs/__init__.py:261-269`** (`_parse_header`)
194:	and the codec pipeline — no.  Looking again carefully, **the "silent substitution of
195:	`_rs_decode` for a `reedsolo` failure" is in the earlier (pre-H8) version of the file;
196:	the current file does not have it.** I traced every `except ImportError` and every
197:	`except Exception` in the 4 Rust + 4 Python codec files:
198:
199:	```
200:	memdia_rs/__init__.py:357    except Exception:  return None
201:	memdia_rs/__init__.py:371    except Exception:  return None
202:	memdia_rs/_loader.py:48     except Exception as _exc:  fallback (recorded, explicit)
203:	memdia_rs/_loader.py:75     raise ImportError("opt-in disabled")
204:	memdia_rs/_loader.py:83     raise ImportError(f"self-check: {_why}")
205:	memdia_rs/_loader.py:86     _py = importlib.import_module("memdia_rs")
206:	```
207:
208:	There is **no `except ImportError` in any codec file that silently strips ECC.**
209:	The one `except ImportError` at `memdia_rs/_loader.py:75` is *intentional*: it's the
210:	"you said `MEMDIO_USE_RUST unset`, so we don't even try to load" path. And it's the
211:	**FAIL LOUD** for "self-check only runs if the user opted in."
212:
213:	Correcting myself: **the *pre-H8* `memdia_rs/__init__.py` (R3-era) silently fell back
214:	`reedsolo.encode -> _rs_encode` on `ImportError`. The current shipped file
215:	(per the `memdia_rs/h8.diff` H8 diff quoted in the instructions) uses the hand-rolled
216:	GF(2⁸) encoder (`_rs_encode` / `_rs_decode`) unconditionally, matching Rust's
217:	`ReedSolomonECC::encode/decode` (`lib.rs:139–178` + `multichannel::Gf::encode_chunk`
218:	`multichannel.rs:151-260`) **byte-for-byte** (this is S4 / S7, A4 / A5). The H8 diff
219:	literally says: "This replaces the (a) hand-rolled implementation **and (b) the
220:	`reedsolo` fallback**."  So:
221:
222:	- ECC encode/decode: **Python and Rust are byte-identical** via the hand-rolled GF(2⁸)
223:	  polynomial + generator `0x11d` + roots `α^0..α^31` + 223/255 RS chunk. **APPROVED**
224:	  under A5 (per-surface byte-identical), **no exception entry needed** (this is
225:	  exactly what Ruling A's H7+H8 closed). Any claim of an "ECC except-ImportError
226:	  silent fallback" in the current code is a **PRE-H8** artifact, not a shipped path.
227:	- `memdia_rs/__init__.py` ECC path: **does not** have the reedsolo `ImportError`
228:	  fallback anymore (the H8 diff removed it).
229:	- `memdia_rs/src/lib.rs` `ReedSolomonECC::decode`: has the docstring-noted `Err(_)`
230:	  silent-fallback arm (D3 above) — but Ruling B / N2 already classifies decode-*reject*
231:	  semantics as N2 (behaviour-equivalent) and the acceptance predicate stays
232:	 -byte-exact-recovery. The *silent* arm is the risk: on a corrupt final partial block,
233:	  Python `ReedSolomonECC.decode` (the *fallback* in `memdia_rs` — which is the hand-rolled
234:	  `ReedSolomonECC` class in the SAME file, L?–?) and Rust `ReedSolomonECC::decode`
235:	  (lib.rs L160–198) can return different `Option<String>` for the same input.  This
236:	  **is** the D3 finding above, re-stated.
237:
238:	**Verdict: D3 is the only Rust silent-fallback that has no Python counterpart.
239:	D4 rescinded (pre-H8) — the H8 diff applied; the current code has no `reedsolo`
240:	`except ImportError` on the codec path.**
241:
242:	### D5 — `encode_to_signal_py` / `mc3m_bytes_to_slots` / `mc3m_slots_to_bytes` (PyO3 exports) are **not** in `memdia_rs` — **UNDOCUMENTED-DEVIATION (intentional, `plans/phase5-exit-criteria` does not forbid it)**
243:
```

## Notes on the window

- **Lines 181–185** — the author's precision pass: the current `memdio_rs/__init__.py` `ecc_encode`
  (L146–158) is hand-rolled (Galois field, 255-prime, `gf_exp`/`gf_log`) and does **not** import
  `reedsolo`; `ecc_decode` (L163–178) parses systematic-RS blocks and also does not.
- **Lines 187–191** — the *named* fallback that **does** silently substitute is `memdio_rs/_loader.py`
  (`MEMDIO_USE_RUST=1` + `_codec_selfcheck`, round-trip 2 strings); this is the N3 "loader fallback
  selection" — **APPROVED**.
- **Lines 193–197** — the silent ECC substitution is **not** in `__init__.py:261-269` (`_parse_header`)
  or the codec pipeline; it lived only in the earlier pre-H8 version. The author traced every
  `except ImportError` / `except Exception` across the 4 Rust + 4 Python codec files.
- **Lines 199–206** — the enumerated `except` clauses: `__init__.py:357`/`371` (`except Exception`),
  `_loader.py:48` (explicit fallback), `_loader.py:75`/`83` (`raise ImportError`), `_loader.py:86`
  (`importlib.import_module`).
- **Lines 208–211** — no codec file silently strips ECC on `ImportError`; `_loader.py:75` is the
  intentional opt-in gate ("you said `MEMDIO_USE_RUST` unset, so we don't even try to load") — the
  "**FAIL LOUD**" for "self-check only runs if the user opted in."
- **Lines 213–226** — self-correction: the pre-H8 file silently fell back `reedsolo.encode -> _rs_encode`;
  the current (post-H8) file uses the hand-rolled GF(2⁸) encoder byte-for-byte with Rust's
  `ReedSolomonECC` (H8 diff "replaces the (a) hand-rolled implementation **and (b) the `reedsolo`
  fallback**"). ECC encode/decode Python+Rust byte-identical, APPROVED under A5, no exception entry
  needed.
- **Lines 227–236** — bullets: current `__init__.py` no longer has the `reedsolo` `ImportError`
  fallback; `lib.rs` `ReedSolomonECC::decode` keeps the docstring-noted `Err(_)` silent-fallback arm
  (D3), classified as N2; the *silent* arm (divergent `Option<String>` on a corrupt partial block) is
  the residual risk — the D3 finding re-stated.
- **Lines 238–240** — the **D3 verdict**: "D3 is the only Rust silent-fallback that has no Python
  counterpart. D4 rescinded (pre-H8) — the current code has no `reedsolo` `except ImportError` on the
  codec path."
- **Line 242** — the **D5** heading: the PyO3 exports `encode_to_signal_py` / `mc3m_bytes_to_slots` /
  `mc3m_slots_to_bytes` are **not** in `memdia_rs`, an UNDOCUMENTED-DEVIATION (intentional).
- **Line 243** — blank; it is the last newline-terminated line, followed in the file by the truncated, unterminated L244.

## Non-ASCII inventory (window L181–243)

| Code point | Name | Lines |
|---|---|---|
| U+2014 | EM DASH `—` | 190, 191, 194, 230, 233, 239, 242 |
| U+2013 | EN DASH `–` | 182, 217, 234, 235 |
| U+2078 | SUPERSCRIPT EIGHT `⁸` | 216, 222 |
| U+03B1 | GREEK SMALL LETTER ALPHA `α` | 223 |

(Other non-ASCII characters — section sign, middle dot, multiplication sign, prime, rightwards arrow,
greater-than-or-equal — appear elsewhere in the file but none fall within lines 181–243.)

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved,
deleted, or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact
is this report.

## Conclusion

Lines 181–243 of `c16-divergence-review.md` (15,496 B; 243 newline characters, 244 physical lines;
tracked and clean, blob `5c941869…`) are quoted verbatim above. This 63-line window is primarily the
**D4** section (which restates D3): within the quoted historical text it contains the precise
hand-rolled-GF(2⁸) tracing, the enumerated `except` clauses, the author's post-H8 byte-identical
verdict, the author's "D3 is the only Rust silent-fallback with no Python counterpart; D4 rescinded"
verdict, and the opening of **D5** (the PyO3 exports absent from `memdia_rs`). Non-ASCII characters in the window: em dash (U+2014), en
dash (U+2013), superscript eight (U+2078), and Greek alpha (U+03B1), as inventoried above.
