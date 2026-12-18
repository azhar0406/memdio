# C16 D3 — live same-input experiment (S27)

Status: read-only experiment; no source/test/evidence edits and no git mutation. Scratch only under
`/home/node/tmp/opencode/c16-d3-s27/`:

- `run_experiment.py` — the harness (v2; v1 under `results.txt` had a mis-derived "unrepairable"
  case, see §5 F0).
- `results-v2.txt` — raw JSON output (the record used below).
- `head_memdio_rs.py` — verbatim `git show HEAD:memdio_rs/__init__.py` (pre-fix authority).

Environment: CPython 3.11.2 (`.venv/bin/python`), repo HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`,
installed wheel extension `memdio_rs_native` at
`.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so`
(sha256 `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5`, identical to the c12
provenance hash at `phase5-results/c12-rust-verification-loop.txt:92`). No build was run.

## 1. The s27 analysis' feasibility claim is wrong

`plans/work-p5-c16-d3-controlflow-analysis-s27.md:92-94` says a live same-input run is "not feasible"
because numpy is missing and a Rust harness cannot be created. Both reasons fail:

- numpy is present in the project venv (`.venv/bin/python` imports `memdio_rs`, which imports numpy at
  `memdio_rs/__init__.py:37`); only the system `/usr/bin/python3` lacks it.
- No Rust harness is needed: `ecc_decode` and `decode` are exposed by the installed wheel
  (`memdio_rs_native`, `lib.rs:686-733`) and by the fallback (`memdio_rs/__init__.py:311,530`), so
  identical byte inputs can be pushed through all three implementations.

The same analysis also says "No concurrent fixes were identified" (`:11`). That is false for the
Python side: the working tree contains an uncommitted rewrite of `ecc_decode` (and helpers) in
`memdio_rs/__init__.py` — `git diff --stat` = **198 insertions, 13 deletions** — and the blob hashes
differ:

| Implementation | sha256 |
|---|---|
| `git show HEAD:memdio_rs/__init__.py` (pre-fix) | `3ba5d3b04489751adc3448d76279abbd90683f6e4f54508e8cc08d746c8e0fdd` |
| working tree `memdio_rs/__init__.py` (post-fix) | `79db5302d717408522ef5eb175b138a88ba2541740e6dc330f806a0a784e6ee4` |
| `memdio-rs/src/lib.rs` (HEAD and worktree, unchanged) | `d670863078920ff04a90e936cf7b0a71212e26fd5959f2921ce3b1f714b12461` |

Pre-fix behaviour is obtained by importing the extracted HEAD blob as a separate module
(`head_memdio_rs`), never by editing the repo. Anchor lines: HEAD `ecc_decode` slices
(`memdio_rs/__init__.py`@HEAD:163-178, `while i + RS_NSYM <= len(data)` at :172, tail kept at
:176-177); working-tree `ecc_decode` mirrors the Rust control flow (`memdio_rs/__init__.py:311-360`,
partial block corrected-if-repairable at :337-357).

Rust anchors: `ReedSolomonECC::decode` `memdio-rs/src/lib.rs:160-198`; `while rest.len() > self.nsym`
(:166); partial block branch (:177-196); unrepairable partial keeps `block[..len-32]` verbatim
(:187-193); full-block failure propagates `Err` (:167-176). `decode_bytes_with_header` checks CRC
**before** ECC (`lib.rs:550`, ECC at :553-554 with `unwrap_or_else(|_| payload.to_vec())`). Python
`decode` has the same order (`memdio_rs/__init__.py:543` CRC gate, `:551` ECC).

## 2. Construction (exact inputs)

Deterministic payload built by `craft(20)` (pseudo-random ASCII, seeded): text length 267 chars,
`zlib.compress(...,6)` length **243**, and `243 % 223 == 20`, so the RS stream is
`255 + (20+32) = 307` bytes = one full block + a **52-byte partial block** (in the required 33..254
window). Cross-checks (`results-v2.txt` `construction`):

```
compressed_sha=47ebefbdf4aa2c52   rs_sha=42e60143e907137f
ecc_encode_equal_fb_vs_nat=true   ecc_encode_equal_fb_vs_head=true
```

Second payload for the full-block case: compressed length 466 → rs length 562 = 255 + 255 + 52.

RS(255,223) carries 32 parity symbols, i.e. **t = 16 correctable symbol errors per block** regardless
of whether the block is full or shortened (v1's assumption `t = floor(d/2)` was wrong and is the reason
v2 relabels the 12-flip case as repairable). Corruption was applied by XOR 0xFF at fixed indices of the
final partial block (start 255) or of the first full block.

## 3. Direct `ecc_decode` same-input results

`native` = installed `memdio_rs_native.ecc_decode`; `post-fix` = working-tree `memdio_rs.ecc_decode`;
`pre-fix` = HEAD blob `ecc_decode`. `eq_orig` = output byte-equals the original 243-byte compressed
payload.

| Case (identical input bytes) | native | post-fix (worktree) | pre-fix (HEAD) |
|---|---|---|---|
| intact, 307 B | ok len=243 sha=47eb… eq_orig=true | ok len=243 sha=47eb… eq_orig=true | ok len=275 sha=dbab… eq_orig=false |
| partial, 1 flip (≤T) | ok len=243 sha=47eb… eq_orig=true | ok len=243 sha=47eb… eq_orig=true | ok len=275 sha=85f4… eq_orig=false |
| partial, 12 flips (≤T) | ok len=243 sha=47eb… eq_orig=true | ok len=243 sha=47eb… eq_orig=true | ok len=275 sha=93bc… eq_orig=false |
| partial, 20 flips (>T) | ok len=243 sha=35c0… eq_orig=false | ok len=243 sha=35c0… eq_orig=false | ok len=275 sha=d64c… eq_orig=false |
| remainder 17 B after 2 full blocks (527 B) | ok len=446 sha=513d… | ok len=446 sha=513d… | ok len=463 sha=01b6… |
| full block, 17 flips (>T), 562 B | **ValueError: too many errors to correct** | **ValueError: reed-solomon: too many errors to correct** | ok len=498 sha=ed95… |

Findings:

- **F1 (pre-fix divergence confirmed).** HEAD `ecc_decode` returns 275 bytes on every 307-byte input
  (223 data + the 52-byte partial block kept whole) and never corrects: straight slicing per
  `__init__.py`@HEAD:172-177. Length differs from native on every partial-block input (275 vs 243), the
  tail remainder is kept (463 vs 446), and a full-block failure does not raise (498 bytes vs
  `ValueError`). This matches D3's predicted risks (`…d3-controlflow-analysis-s27.md:96-101`) and
  contradicts its "no divergence in Err propagation" row.
- **F2 (post-fix convergence).** The working-tree fallback matches the native extension byte-for-byte
  on all six direct cases (same length, same sha, same correction outcome). The only remaining
  difference is the exception message text for an unrepairable full block; `PARITY.md:43` (N2) states
  "Exception/`Err` text is not wire format", so this is not a parity breach.
- **F3 (why suites missed it).** On an *intact* frame the pre-fix fallback still returns the right
  plaintext: its 275-byte output is `compressed_payload ‖ 32 trailing parity bytes`, and
  `zlib.decompress` stops at the end of the zlib stream and ignores the trailing parity. So intact
  round-trips hide the length mismatch; only corrupt/partial shapes expose it.

## 4. `decode(signal)` same-input results

Frames were built exactly as `memdio_rs.encode` does (`memdio_rs/__init__.py:521-528`):
`header = _build_header(rs_payload)` + `rs_payload`; the float signal is synthesized with
`_encode_bytes` (`:449`) and passed to `decode(signal)` (`:530`; native `decode_py`, `lib.rs:597-600`).

| Frame (identical signal bytes) | native | post-fix | pre-fix |
|---|---|---|---|
| intact control | text len=267 sha=ce81… | text len=267 sha=ce81… | text len=267 sha=ce81… |
| realistic 1 flip, header CRC over original bytes | None | None | None |
| realistic 20 flips, header CRC over original bytes | None | None | None |
| contrived repairable 1 flip, CRC recomputed over corrupted bytes | text len=267 sha=ce81… | text len=267 sha=ce81… | **None** |
| contrived repairable 12 flips, CRC recomputed | text len=267 sha=ce81… | text len=267 sha=ce81… | **None** |
| contrived unrepairable 20 flips, CRC recomputed | None | None | None |
| contrived full-block unrepairable, CRC recomputed | None | None | None |

Findings:

- **F4 (D3 is unreachable through `decode` on real frames).** The MEM3 header CRC is computed over
  the RS payload at encode time (`memdio_rs/__init__.py:435`, `lib.rs:521-529`) and verified before
  ECC (`:543`, `lib.rs:550`). Any corruption of the RS bytes therefore fails the CRC and both
  implementations return `None` *before* the ECC step — the two realistic cases above are identical.
  A frame whose CRC still matches corrupted RS bytes is not producible by the encoder; it requires
  recomputing the header CRC over the corrupted bytes (labelled "contrived").
- **F5 (contrived frames do expose the pre-fix divergence).** With a recomputed CRC, the pre-fix
  fallback returns `None` where native returns the original text for repairable partial corruption
  (its uncorrected compressed bytes fail zlib), while the post-fix fallback returns the text and
  matches native. Unrepairable shapes converge to `None` on all three.
- **F6 (no silent wrong plaintext).** In no case did a decoder return text different from the
  original; divergence pre-fix is accept/reject, not silent corruption.

## 5. Corrections to the D3 analysis and experimental caveats

- **F0 (v1 harness error, kept in the record).** The first run
  (`/home/node/tmp/opencode/c16-d3-s27/results.txt`) used the assumption "12 flips in a 52-byte block
  = unrepairable". That is wrong: the shortened block still carries 32 parity symbols (t=16), so
  native and post-fix corrected it to the original payload (sha 47eb…). v2 uses 20 flips for the
  unrepairable case and adds the intact/remainder controls.
- Correction to `…d3-controlflow-analysis-s27.md:49-57` (Python "does not perform any actual RS
  correction"): true for HEAD (`:163-178`) but false for the working tree (`:311-360`), which
  implements correction and mirrors Rust.
- Correction to `:92-94` (not feasible): feasible and executed; see §1.
- Correction to `:11` (no concurrent fix): the uncommitted `memdio_rs/__init__.py` rewrite exists
  (blob hashes in §1).
- Best obtainable probe note: the public `decode` API exposes only text or `None`, so byte-level
  comparisons were made through the public `ecc_decode` binding, with `decode` used to show the
  CRC gate. Signal synthesis uses the parity-pinned Python `_encode_bytes`; the intact control
  returning the exact 267-char text confirms the byte round-trip is lossless.

## 6. Bottom line

D3 was a **real divergence at HEAD** (both at the `ecc_decode` surface and, in CRC-consistent frames,
at `decode`), and it is **already fixed in the working tree** by the uncommitted `ecc_decode` rewrite:
post-fix fallback output is byte-identical to the native extension on every identical input tested,
with only non-wire exception text differing (`PARITY.md:43`). On realistic frames the divergence was
never reachable because CRC precedes ECC on both sides. Any C16 record should therefore describe D3
as "closed by the working-tree `ecc_decode` parity rewrite (uncommitted at the time of this run;
HEAD blob `3ba5…`, worktree blob `79db…`)" rather than as an open divergence.