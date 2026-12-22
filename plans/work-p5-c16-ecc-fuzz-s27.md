# C16 — randomized ECC parity probe on the fixed worktree (s27)

**Task:** independently probe `memdio_rs.ecc_decode` (fixed pure-Python fallback) against
`memdio_rs_native.ecc_decode` (compiled extension) with randomized payloads, 0–20 symbol errors
per RS block, and full-frame text encode/decode.
**Mode:** READ-ONLY. Only this file and scratch under `/home/node/tmp/opencode/c16-ecc-fuzz-s27/`
were written; no source, test, evidence, plan or Git change; no build; no network.
**Capture:** 2026-12-18 · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.
**Interpreter:** `.venv/bin/python` = CPython 3.11.2.

## 1. Artifacts under test (pinned)

| Item | Value |
|---|---|
| Fallback `memdio_rs/__init__.py` (worktree) | 567 L · 24,432 B · sha256 `79db5302d717408522ef5eb175b138a88ba2541740e6dc330f806a0a784e6ee4` · `git status` = ` M` (uncommitted) |
| Same file at `HEAD` (pre-fix) | 12,748 B · sha256 `3ba5d3b04489751adc3448d76279abbd90683f6e4f54508e8cc08d746c8e0fdd` (`git show HEAD:memdio_rs/__init__.py`) |
| Native extension `.so` | `.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` · 9,188,200 B · mtime 2026-12-17T07:47:33Z · sha256 `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` |
| `memdio_rs_native.extension_version()` | `0.1.0` |
| `memdio-rs/README.md` | ` M` (D5 documentation correction; not exercised by this probe) |

The `.so` hash equals the s24 snapshot's `native.sha256`
(`phase5-results/source-snapshot-final-s24/manifest.json`, `native.sha256`) and the c12 provenance
hash (`phase5-results/c12-rust-verification-loop.txt:87`): this probe exercised the **same native
binary** as the frozen evidence, with no rebuild.

## 2. Method

Scripts (scratch, retained):

- `/home/node/tmp/opencode/c16-ecc-fuzz-s27/probe.py` — main probe → `results.json`.
- `/home/node/tmp/opencode/c16-ecc-fuzz-s27/sensitivity_head.py` — sensitivity control against the
  HEAD blob → `sensitivity.json`; exports the blob to `head_memdio_rs.py` (read-only `git show`).

### 2.1 Randomized ECC cases

- **Seeds:** `20261218`, `7`, `424242`; 20 payload lengths per seed, sampled without replacement
  from `0..1013` (`random.Random(seed).sample`), ascending.
- **Payloads:** `bytes(rng.randrange(256) for _ in range(length))` from the same seeded stream.
- **Encoding authority:** `memdio_rs_native.ecc_encode(payload)`; the fallback's
  `ecc_encode(payload)` was compared to it for every case (0 mismatches).
- **Two arms per payload** (120 total cases):
  1. `zero_error_control` — the intact encoded bytes must decode to the original payload;
  2. `corrupted` — inside **each** RS block (full 255-byte blocks and the trailing partial block,
     boundaries as `ecc_decode` walks them: full blocks of 223+32, final block `>32` bytes),
     `k = rng.randint(0, 20)` symbol positions are flipped, each by a random nonzero byte
     `rng.randrange(1, 256)`. Per-case corruption RNG:
     `random.Random(seed * 1_000_003 + idx)` so every case is independently reproducible.
- **Comparison:** each decode call is normalized to `{"ok", bytes}` or `{"exc", class, msg}`; the
  verdict compares `kind`, then `class`, then exact bytes. Exception **messages** are recorded
  separately and never counted as mismatches (see §4).

### 2.2 Full-frame text cases

Fixed 11-text set (empty string, 1 byte, short ASCII, long ASCII, unicode with 3-byte/4-byte
codepoints, control characters incl. NUL/newline/tab, lengths 223 and 224 at the RS chunk boundary,
2,000/3,600/1,500-character multi-block texts). For each text:

- `memdio_rs.encode(text)` vs `memdio_rs_native.encode(text)` compared element-wise through
  `struct.pack("<d", x)` (so `-0.0` vs `0.0` cannot hide);
- `memdio_rs.decode(fb_encode) == text`, `memdio_rs_native.decode(nat_encode) == text`;
- cross checks `native.decode(fb_encode) == text` and `fallback.decode(nat_encode) == text`.

## 3. Exact commands

```bash
cd /home/node/work/memdio
.venv/bin/python /home/node/tmp/opencode/c16-ecc-fuzz-s27/probe.py \
    > /home/node/tmp/opencode/c16-ecc-fuzz-s27/results.json
# exit 0
.venv/bin/python /home/node/tmp/opencode/c16-ecc-fuzz-s27/sensitivity_head.py \
    > /home/node/tmp/opencode/c16-ecc-fuzz-s27/sensitivity.json
# exit 0
```

`probe.py` returns exit 2 if any mismatch, encode divergence, full-frame failure or failed
zero-error control exists; it returned **0**.

## 4. Results — fixed worktree

| Measure | Value |
|---|---:|
| ECC cases | **120** (60 zero-error controls + 60 corrupted) |
| RS blocks exercised | **157** |
| Error counts per block | every value **0–20** present (histogram in `results.json.error_histogram`) |
| Decode outcomes | 113 `ok`/`ok`, 7 `ValueError`/`ValueError` |
| **Byte/class mismatches** | **0** |
| Failed zero-error controls | **0** |
| `ecc_encode` mismatches | **0** |
| Full-frame texts | **11** |
| Encode identical / roundtrips / both cross-decodes | 11/11 each, **0 failures** |
| Exception-message-only differences | **7** (identical class, prefix only) |

Payload lengths exercised (`results.json.lengths_by_seed`):

- seed `20261218`: 14, 34, 154, 261, 274, 285, 294, 394, 397, 457, 478, 496, 590, 674, 704, 805,
  869, 925, 934, 1009
- seed `7`: 38, 49, 59, 74, 88, 96, 154, 219, 331, 374, 404, 428, 444, 519, 548, 596, 666, 840, 931, 970
- seed `424242`: 47, 142, 207, 232, 276, 325, 349, 355, 390, 413, 464, 516, 536, 557, 566, 719,
  877, 902, 961, 1001

### 4.1 Mismatch detail

**None** at the compared surface: every decode produced either identical bytes or the same
exception class. The seven exception pairs (all `ValueError` on both sides):

| seed | idx | payload len | fallback message | native message |
|---:|---:|---:|---|---|
| 20261218 | 9 | 457 | `reed-solomon: syndromes non-zero but no error locations (unrecoverable)` | `syndromes non-zero but no error locations (unrecoverable)` |
| 20261218 | 14 | 704 | same | same |
| 424242 | 4 | 276 | same | same |
| 424242 | 5 | 325 | same | same |
| 424242 | 6 | 349 | same | same |
| 424242 | 7 | 355 | same | same |
| 424242 | 13 | 557 | same | same |

The only difference is the `reed-solomon: ` prefix. `PARITY.md:196` classifies reject semantics as
**structural** — "both sides agree on accept vs reject at the same stage; error text is not
compared" — so this is not a parity deviation. No `DecodeError`/`ValueError` class asymmetry
occurred in the sample.

## 5. Sensitivity control (proves the probe detects the pre-fix divergence)

Same 60 corrupted cases (same seeds, lengths and error plans) run against the **HEAD** fallback
blob `3ba5d3b0…` (12,748 B, exported with `git show`, mounted as a module):

| Measure | HEAD fallback vs native |
|---|---:|
| Cases | 60 |
| **Mismatches** | **60 / 60** |
| Outcome pairs | 53 `ok`/`ok` (bytes differ) + 7 `ok`/`ValueError` |
| Example | payload 14 B: HEAD returns 46 B (raw data+parity), native returns 14 B |

So the probe distinguishes the unfixed implementation from the fixed one; the zero-mismatch result
in §4 is not vacuous. This corroborates the D3 finding in
`plans/work-p5-c16-d3-live-experiment-s27.md:151-159` (real divergence at HEAD, closed by the
worktree `ecc_decode` rewrite).

## 6. Limitations

- Single host (Debian 12, x86_64), single interpreter (CPython 3.11.2), single native build
  (`d70bd1e9…`, unchanged from s24). No other Python minor or OS was exercised.
- Random sampling, not exhaustive: 120 ECC cases over 157 blocks is evidence, not proof.
- Comparison is on `ecc_decode`/`ecc_encode` and the full-frame text path; wire-level CRC-first
  rejection paths were not corrupted here, and decode-side float magnitude surfaces (N1) remain
  structural by decision.
- Exception classes are compared; messages only recorded (per `PARITY.md:196`).
- Scratch artifacts are not committed; `results.json`/`sensitivity.json` are the raw records.

## 7. Bottom line

On the fixed worktree, `memdio_rs.ecc_decode` is **byte-identical** to `memdio_rs_native.ecc_decode`
across 120 randomized cases (0–20 symbol errors per RS block, all error counts present) and the
full-frame text path is identical in both directions; the only observable difference is the
non-wire `reed-solomon: ` exception-message prefix, which PARITY classifies as structural. The
probe detects the pre-fix HEAD blob as divergent in 60/60 cases, so the result is discriminating.