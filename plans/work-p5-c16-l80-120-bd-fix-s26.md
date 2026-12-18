# P5-C16-L80-120-BD-FIX-S26 — Corrected verification report (per review)

**Task:** Quote lines 80-120 verbatim of `c16-divergence-review.md`, corrected per review.
**Basis:** review `plans/review-work-p5-c16-l80-120-bd-s26.md` (CHANGES_REQUESTED). Two fixes applied
(see below).
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks. Only this report file was written.

## Review findings and fixes

1. **Quote was truncated at L112 (33 of 41 lines).** The original quoted only L80-L112 (the whole D2
   entry plus the D3 header and the `memdio-rs/src/lib.rs:160-198` line). The assignment is L80-L120
   (41 lines). This corrected report quotes all **41** lines, including the nested ```` ```rust ````
   fence (L113) and the code body L114-L120:
   - L113 ` ```rust `
   - L114 `let rest = data;`
   - L115 `let mut out = Vec::with_capacity(rest.len());`
   - L116 `let mut i = 0;`
   - L117 `while rest.len() >= RS_NSYM {`
   - L118 `    let block_end = if rest.len() >= RS_DATA_CHUNK + RS_NSYM {`
   - L119 `        i + RS_DATA_CHUNK + RS_NSYM          // full 255-byte`
   - L120 `    } else {`
2. **Conclusion corrected.** The prior report asserted "Lines 80-120 ... recorded verbatim" before the
   full quote was present. It now states the truth only after the complete 41-line verbatim block is
   shown.

## Live file identity

| Property | Value |
|---|---|
| Path | `phase5-results/c16-divergence-review.md` |
| Size (bytes) | 15,496 |
| SHA-256 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |
| Git blob | `5c941869a5bed11544ccabb68090d2b9f5bef388` (HEAD `e1b9066`) |
| Tracked / clean | yes / (baseline mods below, none mine) |

Non-ASCII in the window L80-120: em dashes (U+2014) on L80(×2), L95, L100, L110(×2); en dashes
(U+2013) on L82, L84, L91, L102, L103; middle dot (U+00B7) and ≥ (U+2265) on L85. **No trailing
whitespace** on any line of the window.

## Verbatim extraction (L80-L120, 41 lines)

The block below is the exact lines 80-120 of `phase5-results/c16-divergence-review.md`. It contains the
whole D2 entry (L80-106), the `---` break (L108), the D3 header (L110), the `memdio-rs/src/lib.rs:160-198`
line (L112), the nested ```` ```rust ```` fence (L113), and the code body L114-120.

```text
### D2 — MEM3 + MC3M decode: FFT zero-padding / bin resolution differs — **APPROVED (N1)**

`memdio_rs/__init__.py:313–339` (`_decode_freq_hz`) uses **`np.fft.rfft` on a 960-sample
segment** (no zero-pad). Its frequency grid is `rfftfreq(960, 1/SAMPLE_RATE)` = 480 bins
at 50 Hz spacing. `memdio-rs/src/lib.rs:406–517` (`decode_segment` -> `segment_fft_magnitudes`,
L206–233 in `memdia-rs/src/dsp.rs` reused) **zero-pads to ≥ 4× the segment** (the
`target = n * 4`, `while padded_len < target { padded_len *= 2; }` loop), giving 1024 bins
at 46.875 Hz for a 960-sample segment. These are **different grids**; parabolic-interpolation
peak-frequency estimates therefore land at different sub-bin values on the two backends,
and in principle a 6-bit boundary value can flip between Numpy and Rust.

`PARITY.md:42` (N1) and `memdio_rs/src/dsp.rs:25–30` classify this as **N1 (behaviour-equivalent,
decode-side FFT magnitudes/peak bin)**: "Nothing serializes the magnitude array; pocketfft
vs hand-rolled radix-2 differs by ULPs across numpy versions/platforms. Bit-identical
magnitudes are not a spec and are not required." The acceptance predicate is **byte-exact
recovery of the recovered payload** ("byte-exact recovery — decode returns the original
payload bytes/text exactly (`==`)"). The live test asserts exactly this
(`tests/test_codec_parity_matrix.py:378` `test_native_decode_cross_backend` style, and
`tests/test_codec_determinism.py:149` `assert _decode_bytes(mem_signal) == framed`).

Verdict: **APPROVED** — class N1, zero tolerance on the *recovered bytes*, not on the
FFT-domain. No `decisions.md` entry needed beyond the N1 carve-out in `PARITY.md`. Note
that `memdio_rs/src/dsp.rs:25–30` carries the full justification of the L1 zero-pad in
the shipped code; the Python side (`memdia_rs/__init__.py:313–339`) **does not**
zero-pad, which is intentional because `np.fft.rfft` on 960 is not radix-2 anyway, and
on the Python side the recovery is asserted to still be byte-exact. The *magnitude grids
differ*; the *payloads agree*; the *N1 classification* already covers this.

---

### D3 — `ReedSolomonECC::decode` (Rust) has a silent-fallback "trailing partial block" path that Python's `memdia_rs` `ecc_decode` does not have — **UNDOCUMENTED-DEVIATION (severe)**

`memdio-rs/src/lib.rs:160-198` (`ReedSolomonECC::decode`):
```rust
let rest = data;
let mut out = Vec::with_capacity(rest.len());
let mut i = 0;
while rest.len() >= RS_NSYM {
    let block_end = if rest.len() >= RS_DATA_CHUNK + RS_NSYM {
        i + RS_DATA_CHUNK + RS_NSYM          // full 255-byte
    } else {
```

## Byte-exact check

`difflib.unified_diff` of the live lines L80-120 against the block above: **0 lines differ** (41/41 byte-identical, in order).

## Conclusion

Lines 80-120 (all 41 lines) of `phase5-results/c16-divergence-review.md` have been recorded verbatim above, including the nested ```` ```rust ```` fence (L113) and the code body L114-120. This corrects the prior truncated quote (L80-112) and its inaccurate conclusion. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no benchmark. `git status --porcelain` shows only pre-existing baseline modifications `M decisions.md`, `M memdio-issues.md`, `M status.md` (none authored by this task) plus this new untracked report file.
