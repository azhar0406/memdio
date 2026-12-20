# P5-C16-L140-200-BB-FIX-S26 — Lines 140–200 (verbatim) of `c16-divergence-review.md` (revised)

**Task:** Quote lines 140–200 of `phase5-results/c16-divergence-review.md` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `sed`/`nl` (line numbers), and
`git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.
**Revision:** 2026-12-18 (UTC) — revised copy of `plans/work-p5-c16-l140-200-bb-s26.md` per the review
`plans/review-work-p5-c16-l140-200-bb-s26.md` (CHANGES_REQUESTED, 3 required changes); see § Revision notes.
The quoted 61-line block below is unchanged from the original and was re-verified byte-exact against the live source at this revision.
## Verdict

The file is **243 lines / 15,496 bytes**, SHA-256 `f8c77bdc…c1da`, tracked and clean (HEAD blob
`5c941869…`). Lines 140–200 (61 lines) are a mid-file window covering:

- the closing of the **D3** analysis — the Python `ecc_decode` code block (141–150), the verdict that
  substantive semantics are APPROVED (documented by N2), and the identification of the Rust `Err(_)` arm as
  an undocumented divergence with no Python counterpart; and
- the opening of deviation **D4** — its heading (178) and the author's own correction that the "silent ECC
  substitution" is **not** in the current file, but in the earlier pre-H8 version, plus a trace of every
  `except` clause across the codec files.

The window ends mid-quote on line 200 (`memdia_rs/__init__.py:357    except Exception:  return None`).
Non-ASCII characters are present: em dash (—, U+2014), en dash (–, U+2013), and arrow (→, U+2192).

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c16-divergence-review.md` |
| Size (bytes) | 15,496 |
| Lines (`wc -l`) | 243 |
| SHA-256 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |
| Git blob | `5c941869a5bed11544ccabb68090d2b9f5bef388` |
| Tracked / clean | yes / 0 changes |

## Lines 140–200 (verbatim, with line numbers)

```
140:	```python
141:	def ecc_decode(data: bytes) -> bytes:
142:	    i = 0
143:	    while i + RS_NSYM <= len(data):
144:	        block = data[i : i + RS_DATA_SIZE + RS_NSYM]
145:	        out.extend(block[:RS_DATA_SIZE])
146:	        i += RS_DATA_SIZE + RS_NSYM
147:	    if i < len(data):
148:	        out.extend(data[i:])   # trailing partial: append as-is, no correction attempt
149:	    return bytes(out)
150:	```
151:	The Python version **does not even attempt** RS correction on a trailing partial block —
152:	it appends the raw bytes, trusting the caller's CRC / zlib gate (which is identical to
153:	the Rust intent).
154:	(blank)
155:	**Verdict: substantive semantics are APPROVED and documented** by N2 (`PARITY.md:43` —
156:	reject semantics are structural; error text is not compared) **and by the fact that the
157:	Python `_extract_data` and Rust `decode_bytes_with_header`** both do CRC → RS → zlib,
158:	and both **reject** when zlib cannot decompress (`let decompressed = zlib_decompress(...)`
159:	is `Option`, so a bad block propagates). However, **the Rust `Err(_)` arm** documented
160:	only in the docstring ("rather than failing the whole decode"; `memdio_rs/src/lib.rs:187-191`)
161:	**has no Python counterpart and no `decisions.md` entry.** The two sides can return
162:	different `Ok(String)` values for the **same corrupt input**:
163:	(blank)
164:	* Python: `zlib.decompress` raises → `_extract_data` catches it as `zlib.error` →
165:	  `ValueError` (the *unrecoverable* path). The function returns `None` (or raises for
166:	  `BinaryEncoder.decode`).
167:	* Rust: `decode_bytes_with_header` returns `Ok` if `zlib_decompress` succeeds on the
168:	  unrepaired payload (i.e., if the corruption touched only the *parity* region), and
169:	  `None` if it fails.
170:	(blank)
171:	**This is an undocumented, intentional, load-bearing divergence.** It is not listed in
172:	`decisions.md` or in `plans/phase5-exception-ledger.md` as E6/E7/etc. It is the
173:	**only** file:line I can cite where the two paths can produce *different* `Ok` results
174:	for identical input, with no compensation elsewhere.
175:	(blank)
176:	---
177:	(blank)
178:	### D4 — `memdia_rs`'s `ecc_decode` does NOT skip an `ImportError` — but the Python **fallback package** silently substitutes `_rs_decode` **when the `reedsolo` import fails** — **UNDOCUMENTED-DEVIATION (severe, load-bearing)**
179:	(blank)
180:	`memdia_rs/__init__.py:299-339` — no, this is not where the silent substitution is.
181:	(blank)
182:	I will be precise. The file is `memdio_rs/__init__.py`. Its `ecc_encode` (L146–158) is
183:	hand-rolled (Galois field, 255-prime, `gf_exp`/`gf_log`) and does **not** import
184:	`reedsolo`. `memdio_rs/__init__.py:163-178` (`ecc_decode`) parses the systematic-RS
185:	blocks, appending the trailing partial verbatim. It does not import `reedsolo` either.
186:	(blank)
187:	The *Python fallback package* **that does silently substitute** is `memdio_rs/_loader.py`:
188:	it is a **named** fallback, gated by `MEMDIO_USE_RUST=1` and by `_codec_selfcheck`
189:	(round-trip 2 strings). When self-check passes, Rust is used; otherwise, pure Python.
190:	This **is** the "loader fallback selection" the task lists under N3 (`PARITY.md:44`) —
191:	**APPROVED** (rule N3, "Python selects the module" — not a byte-format issue).
192:	(blank)
193:	So where is the silent ECC substitution? **`memdia_rs/__init__.py:261-269`** (`_parse_header`)
194:	and the codec pipeline — no.  Looking again carefully, **the "silent substitution of
195:	`_rs_decode` for a `reedsolo` failure" is in the earlier (pre-H8) version of the file;
196:	the current file does not have it.** I traced every `except ImportError` and every
197:	`except Exception` in the 4 Rust + 4 Python codec files:
198:	(blank)
199:	```
200:	memdia_rs/__init__.py:357    except Exception:  return None
```

## Non-ASCII inventory in this window

| Code point | Char | First occurrence | Lines |
|---|---|---|---|
| U+2014 | em dash `—` | L151 | 151, 155, 178, 180, 190, 191, 194 — 9 occurrences across 7 lines (L178 carries three; each other listed line one) |
| U+2013 | en dash `–` | L182 | 182 |
| U+2192 | right arrow `→` | L157 | 157, 164 |

## Read-only confirmation

The full `git status --porcelain` output (re-run for this revision, 2026-12-18) currently holds 4043 entries: exactly two tracked changes, both pre-existing shared-worktree baselines that this task did not touch — ` M memdio-issues.md` and ` M status.md` (both present before this task and untouched by it) — plus 4040 untracked `??` entries (other phase5 session outputs, e.g. the phase5-results/ and plans/ evidence files; none of them was produced, moved, deleted or modified by this task; the untracked count is a point-in-time snapshot and rises as other tasks write their reports). No file was created, moved, deleted or modified by this task with the single exception of this revised report file itself; no Git-mutating command was run; no benchmark was executed. This report (`plans/work-p5-c16-l140-200-bb-fix-s26.md`) is this task’s only new workspace artifact.

## Revision notes (2026-12-18)

1. **Non-ASCII inventory completed.** The U+2014 row now lists all seven lines carrying em dashes in the live window — L151, L155, L178 (three), L180, L190, L191 and L194: 9 occurrences across 7 lines (re-counted live for this revision). The U+2013 (L182, once) and U+2192 (L157 twice, L164 twice) rows were already complete and are unchanged.
2. **Git status statement corrected.** The original claimed the full `git status --porcelain` output shows only the two tracked modifications; the current output additionally contains a large number of untracked `??` entries. The statement is now scoped to the two tracked changes and states the point-in-time total and untracked counts.
3. **Report-file creation clarified.** No workspace file was created, moved, deleted or modified by this task with the single exception of this revised report file itself.

All other content (identity table, the quoted 61-line block, the en-dash/right-arrow inventory entries, the D3/D4 summary) is unchanged from the original and was re-verified against the live source: source still 15,496 B / 243 LF, SHA-256 `f8c77bdc…c1da`, blob `5c941869…`, tracked and clean; 61/61 quoted lines byte-exact with `(blank)` markers as empty lines.

## Conclusion

Lines 140–200 of `c16-divergence-review.md` (15,496 B / 243 L, tracked and clean, blob `5c941869…`) are
quoted verbatim above. This 61-line window closes deviation **D3** (the Python `ecc_decode` block, the
APPROVED-semantics verdict, and the Rust `Err(_)` arm as an undocumented divergence) and opens deviation
**D4** — whose heading asserts a silent `_rs_decode` substitution, but whose body the author corrects: the
current file has no such substitution (only the earlier pre-H8 version did), and every `except` clause across
the codec files was traced. Non-ASCII characters (—, –, →) appear as noted.
