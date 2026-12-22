# WORK — L41–80 verbatim of c16-divergence-review.md (s26-BJ)

**Task:** quote lines 41–80 verbatim of `phase5-results/c16-divergence-review.md`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python
(`splitlines`, UTF-8 byte counts/code points). No source, test, evidence, plan, decision or review
file was edited; no Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T17:57:02Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c16-divergence-review.md` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **15,496 B** |
| Lines | **243 newline-terminated + 1 unterminated L244** — `wc -l` = 243, `splitlines()` = 244 (file does **not** end with a newline; the unterminated L244 is the truncated tail). L41–80 is a 40-line interior slice. |
| SHA-256 | **`f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`** |
| MD5 | `254e44a34d997bb437710ac6a0c842df` |
| Git blob / commit / mtime / mode | `5c941869a5bed11544ccabb68090d2b9f5bef388` / `dfdef82` / 2026-12-17T04:28:24Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs, 232 non-ASCII bytes in the file |

## L41–80 — verbatim (line number + `|` prefix added only for display)

```
41|
42|* `memdio-rs/src/lib.rs:520–531` — `encode(text)`:
43|  ```rust
44|  let raw = text.as_bytes();
45|  let compressed = zlib_compress(raw).unwrap_or_else(|_| raw.to_vec());
46|  let ecc_payload = ReedSolomonECC::new().encode(&compressed)
47|      .unwrap_or_else(|_| compressed.clone());
48|  let header = build_header(&ecc_payload);
49|  ```
50|  and `pub fn encode(text: &str) -> Vec<f64>` calls `encode_bytes(&payload)`.
51|* `memdio_rs/__init__.py:344–350` — `encode(text)`:
52|  ```python
53|  raw = text.encode("utf-8")
54|  compressed = zlib.compress(raw, level=6)
55|  ecc_payload = ecc_encode(compressed)
56|  payload = _build_header(ecc_payload) + ecc_payload
57|  return _encode_bytes(payload)
58|  ```
59|
60|The **byte pipeline is intent-identical**: `zlib(6)` → `RS(223)` → `MEM3 <4sBII>` →
61|encode to signal. No zlib/RS/CRC/header/normalization deviation. Both sides decode
62|correctly: `memdio_rs/_encode_bytes` → `memdia-rs decode` (cross-language recovery,
63|N1) and `memdia-rs encode` → `memdia_rs decode` (inverse).
64|
65|**But the data-format layer (how a *blob* is framed, not how a *tone* is generated)
66|is Rust-only.** The Rust `encode` does the **same framing** as the Python fallback
67|(`_build_header` + `ecc_encode` + `zlib`), so S1–S5 are byte-identical. The divergence
68|is this: **Python's `encode(text)` also does the same thing** — the two paths are
69|both framing (zlib + RS + header) before generating the signal.
70|
71|I **RETRACT** this as a "data-format divergence." The pipeline is **identical**.
72|What is *not* identical is **which layer the "signal" encodes**. See D1′ below.
73|
74|**Re-presentation:**
75|
76|### D1′ — **`Mem3Encoder.encode`'s tone signal is decodable by `Mem3Encoder.decode` via the `full pipeline` (`decode_bytes_with_header` -> `parse_header` -> ...), but the `_encode_bytes` / `_decode_bytes` direct pair (which is what the parity suite drives for signal bytes) expects the *framed blob* (header + RS + zlib) as its input, not the raw text.** — **NOT a real divergence** — both sides agree that the direct pair takes a `framed` blob. `memdia_rs/__init__.py:344-350` (`_encode_bytes(payload)`) and `memdia-rs/src/lib.rs:encodeto` (`encode_bytes(&payload)` in lib L326) both take bytes and emit a signal. **No divergence.** I am recording this to be honest about the audit trail **and** to note that `encode`/`decode` (the full-pipeline functions) and `_encode_bytes`/`_decode_bytes` (the byte-to-signal primitives) are **both** on both sides, and the parity suite mixes them (`encode_to_signal` vs `_encode_bytes`) — which is a spec/plan issue, not a code-divergence issue.
77|
78|---
79|
80|### D2 — MEM3 + MC3M decode: FFT zero-padding / bin resolution differs — **APPROVED (N1)**
```

L41–80 content bytes (UTF-8, excluding LF) sum to **2,642 B**. Non-ASCII characters in this slice:
U+2013 en dashes (L42, L51, L67), U+2014 em dashes (L42, L51, L68, L76, L80), U+2192 arrows in the
pipeline description (L60, L62, L63), and U+2032 primes in `D1′` (L72, L76). Indentation: L43–L49
(the Rust code block) and L52–L58 (the Python code block) use 2-space indent, with L47's continuation
at 6 spaces; L41/L59/L64/L70/L73/L75/L77/L79 are empty; L78 is `---`.

**Source text is preserved verbatim, including the very long L76 (994 B / 984 chars — the `D1′`
paragraph), the `memdia_rs` / `memdia-rs` spelling (missing "o"), and `encodeto` in L76** — these are
the original's text, not transcription errors.

The slice is the D1/D1′/D2 portion of the C16 divergence review: L42–L58 two side-by-side code
excerpts (`memdio-rs/src/lib.rs:520–531` Rust `encode`, and `memdio_rs/__init__.py:344–350` Python
`encode`); L60–L69 the analysis that the byte pipeline is intent-identical (`zlib(6)` → `RS(223)` →
`MEM3 <4sBII>` → signal) and both sides decode correctly (N1 cross-language recovery), then that the
data-format layer is Rust-only in framing but Python's `encode` does the same framing so S1–S5 are
byte-identical; L71–L72 the explicit **RETRACT** of the "data-format divergence" claim (pipeline is
identical); L74–L76 the re-presentation and `D1′` ("**NOT a real divergence**" — a spec/plan naming
issue where the parity suite mixes `encode_to_signal` and `_encode_bytes`); L78 separator; L80 the
`D2 — MEM3 + MC3M decode: FFT zero-padding / bin resolution differs — **APPROVED (N1)**` heading.

## Byte-exact verification

A programmatic diff of the 40 quoted lines against the source `splitlines()` confirms **L41–L80 are
byte-exact**, including the empty lines, the `---` separator, the fenced code blocks and their exact
indentation, the en/em dashes, the `→` arrows, the `D1′` prime glyphs, the `memdia_rs` spelling,
`encodeto` in L76, and the full 994-byte L76 paragraph. Line count confirmed two ways: `wc -l` = 243
and `splitlines()` = 244 (they differ because L244 is unterminated, and that line is outside this
requested range).

## Consistency with existing reports

- Identity (15,496 B / 243 newlines + unterminated L244 / SHA `f8c77bdc…c1da` / blob `5c94186` /
  `dfdef82` / mtime 04:28:24Z) matches `phase5-c16-truncation-companion-draft-fix-s24.md:50`,
  `phase5-c16-truncation-companion-draft-s24.md:30`, `review-p5-c16-truncation-audit-s24.md:8`,
  `review-work-p5-c16-approval-status-s26.md:7`, `review-work-p5-c16-latest-facts-s26.md:8`,
  `work-p5-c16-orig-facts-s26.md:9`, and `review-work-p5-c16-d3ecc-decision-scope-fix-s24.md:11`.
- Quoted content matches prior line-level quotes: the D1 retraction at L71 (`review-p5-c16-completion-plan-s24.md:25`),
  the `D1′` "NOT a real divergence" at L76 (`phase5-c16-truncation-companion-draft-fix-s24.md:180`,
  `phase5-c16-truncation-companion-draft-s24.md:158`, `review-index-update-proposal-fix2-s24.md:18`,
  `work-p5-c16-approval-status-s26.md:30`), and the D2 APPROVED (N1) heading at L80. The adjacent
  companion reports `work-p5-c16-l140-200-bb-s26.md` (L140–200) and
  `work-p5-c16-l181-243-bg-s26.md` (L181–243) quote later ranges; no overlap with this slice.
  No conflicting quote found.
- Context note: this is the **truncated original** C16 evidence (pending gate/unfinished D5), not a
  repaired file. This report merely quotes lines; it makes no criterion-status or approval claim.

No discrepancy found.

## Verdict

L41–80 of `phase5-results/c16-divergence-review.md` are quoted verbatim above and verified
byte-exact. Source file: 15,496 B / 243 newline-terminated lines + 1 unterminated L244 / SHA-256
`f8c77bdc…c1da` (MD5 `254e44a3…2cdf`) / blob `5c941869…f388`, tracked-clean at `dfdef82`, mtime
2026-12-17T04:28:24Z. This was a read-only quote and identity check — no test, build, benchmark or
file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c16-l41-80-bj-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
