# work-p5-c16-ecc-fix-s27 — C16 D3-ECC fallback fix: deliverable report + verification

**Task:** Phase 5 exit criterion 16 — close D3-ECC by aligning the pure-Python fallback
`ecc_decode` (and the `decode()` error path) with the native Rust Reed-Solomon semantics.
**Date:** 2026-12-18 · **HEAD:** `e1b9066` · fix **uncommitted** in the worktree.
**Scope:** edit was `memdio_rs/__init__.py` only (+ this report + probe/test evidence files
under `plans/`). No commit/push, no benchmark, `__pycache__` noise ignored.

## 1. Hashes and diff stat

| Item | Value |
|---|---|
| before (`git show HEAD:memdio_rs/__init__.py \| sha256sum`) | `3ba5d3b04489751adc3448d76279abbd90683f6e4f54508e8cc08d746c8e0fdd` |
| after (live file) | `79db5302d717408522ef5eb175b138a88ba2541740e6dc330f806a0a784e6ee4` |
| size | 20,568 B (live) |
| `git diff --stat` | `1 file changed, 198 insertions(+), 13 deletions(-)` (matches supervisor-stated +198/−13) |

## 2. Unified diff summary (functions added / changed; worktree line anchors)

| Function | Lines (live) | Change | Rust mirror |
|---|---|---|---|
| `_gf_div` | 110–118 | **added** — field division `exp[log[a]+255-log[b]]`, 0 if either operand 0 | `Gf::div` `multichannel.rs:396-402` |
| `_poly_mul_gf` | 121–131 | **added** — GF(2^8) convolution, low→high | `Gf::poly_mul` `:222-236` |
| `_poly_eval_gf` | 134–140 | **added** — Horner eval (reversed coeffs) | `Gf::eval_poly` `:239-245` |
| `_rs_encode` | 155–175 | **untouched** (per task: keep `_rs_encode` untouched) | `Gf::encode_chunk` `:121-149` |
| `_rs_berlekamp_massey` | 178–218 | **added** — reedsolo-identical BM (delta loop, Rule B/A, leading-zero drop, `errs*2>nsym` → `ValueError`) | `Gf::berlekamp_massey` `:251-317` |
| `_rs_correct_errata` | 221–253 | **added** — Forney: Omega = last `len(err_loc)` coeffs of `(synd[::-1]+[0])*Λ`; `X_i=α^(n-1-p)`; `y=Ω(X_i⁻¹)·X_i` via reversed-omega Horner (literal mirror); `lp2=Π(1−X_i⁻¹X_j)`; `out[p]^=y/lp2` | `Gf::forney_correct` `:323-392` |
| `_rs_decode_block` | 256–308 | **added** — syndromes `S_k=Σ c[j]·α^(k(n-1-j))` (reverse Horner, high-degree-first), all-zero → verbatim, BM, Chien over `α^0..α^(n-1)`, `len(err_pos)>16 → ValueError`, Forney | `Gf::decode_block` `:165-219` |
| `ecc_decode` | 311–357 | **replaced** — strip-only slice loop → block-boundary loop mirroring `ReedSolomonECC::decode` (docstring updated) | `lib.rs:160-198` |
| `decode` | 530–556 | **changed** — `ecc_decode` wrapped in try/except; on failure `compressed = payload` (raw) before `zlib.decompress`, exactly Rust `unwrap_or_else` | `lib.rs:541-557` esp. `:553-554` |

Behavior now matching native, per Rust source: full 255-B blocks correct up to 16 symbols and
return the corrected 223-B prefix; an unrepairable full block **fails** (native
`ecc_decode_py` → `ValueError`, `lib.rs:612-616`); trailing partial block 33..254 B is
corrected when repairable, else its `block[:-32]` prefix is kept verbatim (`lib.rs:177-194`);
trailing ≤32 B remainder is **dropped** (`while rest.len() > nsym`, `lib.rs:166`) — confirmed
by probe, not guessed: raw inputs of 0/1/16/31/32 B all return `b""` from native.

## 3. Pre-fix vs post-fix probe table

Evidence files (live hashes): `plans/work-p5-c16-probe.py` `52e91923…`,
`plans/work-p5-c16-probe2.py` `97ae6d50…`, `plans/work-p5-c16-probe-prefix.txt` `3dfde52c…`,
`plans/work-p5-c16-probe-postfix.txt` `e781e814…`, `plans/work-p5-c16-probe2-postfix.txt` `95026bc4…`.

### 3.1 Intact `ecc_encode(msg)` → `ecc_decode`, by msg length L (sha = first 16 of output)

| L | enc | native | fallback PRE | pre | fallback POST | post |
|---|-----|--------|--------------|-----|---------------|------|
| 0 | 0 | ok len=0 `e3b0c44298fc1c14` | ok len=0 `e3b0c44298fc1c14` | MATCH | ok len=0 `e3b0c44298fc1c14` | MATCH |
| 1 | 33 | ok len=1 `084fed08b978af4d` | ok len=**33** `d1dd5c47202a0e90` | DIVERGE | ok len=1 `084fed08b978af4d` | MATCH |
| 31 | 63 | ok len=31 `721f1b54dd0f746e` | ok len=**63** | DIVERGE | ok len=31 `721f1b54dd0f746e` | MATCH |
| 32 | 64 | ok len=32 `ab5f8b5cb9435354` | ok len=**64** | DIVERGE | ok len=32 `ab5f8b5cb9435354` | MATCH |
| 33 | 65 | ok len=33 `90f90857a7d1aad4` | ok len=**65** | DIVERGE | ok len=33 `90f90857a7d1aad4` | MATCH |
| 222 | 254 | ok len=222 `fab74b934213ab5e` | ok len=**223** | DIVERGE | ok len=222 `fab74b934213ab5e` | MATCH |
| 223 | 255 | ok len=223 `fe9ce139a51dbebc` | ok len=223 `fe9ce139a51dbebc` | MATCH | ok len=223 `fe9ce139a51dbebc` | MATCH |
| 224 | 288 | ok len=224 `6f632e4eef47ae29` | ok len=**256** | DIVERGE | ok len=224 `6f632e4eef47ae29` | MATCH |
| 254 | 318 | ok len=254 `eb53f5b9151f073c` | ok len=**286** | DIVERGE | ok len=254 `eb53f5b9151f073c` | MATCH |
| 255 | 319 | ok len=255 `3c8af6e366990771` | ok len=**287** | DIVERGE | ok len=255 `3c8af6e366990771` | MATCH |
| 256 | 320 | ok len=256 `d9c76fa34978cb96` | ok len=**288** | DIVERGE | ok len=256 `d9c76fa34978cb96` | MATCH |
| 287 | 351 | ok len=287 `bec5cd3a247747d6` | ok len=**319** | DIVERGE | ok len=287 `bec5cd3a247747d6` | MATCH |
| 446 | 510 | ok len=446 `06a7451b0e5ae29c` | ok len=446 `06a7451b0e5ae29c` | MATCH | ok len=446 `06a7451b0e5ae29c` | MATCH |
| 447 | 543 | ok len=447 `a988273310a67a5e` | ok len=**479** | DIVERGE | ok len=447 `a988273310a67a5e` | MATCH |
| 500 | 596 | ok len=500 `ba626314ec76f1ea` | ok len=**532** | DIVERGE | ok len=500 `ba626314ec76f1ea` | MATCH |

Pre-fix: 12/15 DIVERGE (old fallback kept parity bytes and raw remainders). Post-fix: **15/15
byte-identical to native**. Full-frame `encode` signals were already `sig_match=True` and
round-trip on both sides at every L (probe §"FULL-FRAME", identical in prefix and postfix files).

### 3.2 Corruption on one full 255-B block (223-B msg, flip = XOR 0xA5)

| corruption | native | PRE | POST |
|---|---|---|---|
| 1 data byte | ok 223 `fe9ce139…` (restored) | ok 223 `6e9c7afd…` (corrupt kept) | ok 223 `fe9ce139…` |
| 1 parity byte | ok 223 `fe9ce139…` | ok 223 `fe9ce139…` | ok 223 `fe9ce139…` |
| 10 parity bytes | ok 223 `fe9ce139…` | ok 223 `fe9ce139…` | ok 223 `fe9ce139…` |
| 16 mixed (8 data + 8 parity) | ok 223 `fe9ce139…` | ok 223 `a189733b…` | ok 223 `fe9ce139…` |
| 17 errors | **ValueError** `too many errors to correct` | ok 223 `afb2e77b…` (no correction) | **ValueError** `reed-solomon: too many errors to correct` |
| 40 errors | ok 223 `3df09b3c…` (deterministic miscorrection) | ok 223 `3a4a63ef…` | ok 223 `3df09b3c…` — **miscorrection reproduced bit-exactly** |

### 3.3 Corruption on a trailing partial block (100-B msg → 132-B block)

| corruption | native | PRE | POST |
|---|---|---|---|
| 1 data byte | ok 100 `d417263d…` (restored) | ok 132 (raw incl. parity) | ok 100 `d417263d…` |
| 1 parity byte | ok 100 `d417263d…` | ok 132 | ok 100 `d417263d…` |
| 16 errors | ok 100 `d417263d…` | ok 132 | ok 100 `d417263d…` |
| 20 errors | ok 100 `b0b5409d…` (unrepairable → verbatim strip) | ok 132 | ok 100 `b0b5409d…` |

### 3.4 Frame-level `decode()` and fuzz (probe2, post-fix — `work-p5-c16-probe2-postfix.txt`)

- CRC-valid corrupted frames (387-byte text → multi-block): intact / 1 data byte / 16 mixed →
  both return the text; 17 errors / 40 errors / trailing-partial-20-errors → **both `None`**;
  trailing-partial-1-error → both return the text. 7/7 PARITY=OK. This exercises the
  `decode()` fallback-to-raw-payload path (Rust `lib.rs:553-554`) exactly.
- Randomized fuzz (22 distinct lengths 0..1013, 0..20 symbol errors incl. >16):
  **400/400 identical** (value + exception type) native vs fallback.
- Correctable fuzz (255-B block, 1..16 random errors): **200/200 restored identically** both sides.

## 4. Contract mapping (PARITY.md §1.2 S4/S7, §1.3 N2)

| Contract | Requirement (PARITY.md) | Satisfied by |
|---|---|---|
| **S4** (row L31) | RS(255,223), 223-byte chunks, 32 parity, systematic `data‖parity`, no final-chunk padding | `_rs_encode`/`ecc_encode` **untouched**; encode equality re-proved in the runs of §5 (`test_rs_blocks_three_way`, determinism suite, `s4_rs_encoding_matches_goldens_for_zlib_outputs`) |
| **S7** (row L34) | ECC **correction output** for ≤16 symbol errors per 255-byte block must be exactly equal | `_rs_decode_block` + `_rs_berlekamp_massey` + `_rs_correct_errata` mirror `Gf::decode_block/berlekamp_massey/forney_correct` (`multichannel.rs:165-392`) statement-for-statement; §3.2 rows 1/parity/16-mixed byte-equal including the 40-error deterministic miscorrection |
| **N2** (row L43) | same accept/reject at the same stage; when both accept, identical output bytes; **exception/`Err` text is not wire format** | `ecc_decode` block-splitting mirrors `ReedSolomonECC::decode` (`lib.rs:160-198`): full block Err→raise; 33..254 partial Err→verbatim strip; ≤32 remainder dropped; `decode()` mirrors `decode_bytes_with_header` `:541-557` incl. the `:553-554` raw-payload fallback. §3.1/3.4: accept/reject identical at every probed stage, accepted outputs byte-identical |

**ValueError message text vs native:** same exception *class* (`ValueError`) raised at the same
stage, but our message carries a `reed-solomon: ` prefix (e.g. ours
`reed-solomon: too many errors to correct`, native `too many errors to correct`). **Parity does
NOT require identical exception text**: PARITY.md:43 states "Exception/`Err` text is not wire
format"; N2 constrains only same-stage accept/reject plus identical *output bytes*. All four
raised messages (`block shorter than parity`, `too many errors to correct`, `syndromes non-zero
but no error locations (unrecoverable)`, `errata locator prime zero (unrecoverable)`) match the
native error *conditions* 1:1 (`multichannel.rs:169,210,213,312-314,386`).

## 5. Required test runs (exact commands, exit codes, summary lines)

1. `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py tests/test_rust_extension.py tests/test_ecc.py`
   → **exit 1**; summary: **`1 failed, 47 passed in 15.16s`** (full output:
   `plans/work-p5-c16-ecc-fix-s27-pytest.txt`).
   - The one failure: `tests/test_rust_extension.py::TestRustSourceCompiles::test_cargo_build`
     (`assert 101 == 0`). **Environmental, not caused by this fix**: the test shells
     `cargo build --release` because `maturin`… `maturin` is absent on this host
     (`which maturin` → nothing); its documented fallback injects macOS-only
     `RUSTFLAGS (-L native=/opt/homebrew/…/python@3.14 … -l python3.14)` and the build scripts
     then fail to link. Direct reproduction of the same subprocess on this Linux host:
     `rust-lld: error: unable to find library -lpython3.14` → `could not compile … (build
     script)` — identical root cause at HEAD with or without this Python-only diff (the test
     never imports `memdio_rs/__init__.py`; it compiles `memdio-rs/`, which is untouched).
     Reported exactly; **no assertion weakened, no test edited** (tests are a separate task).
2. `(cd memdio-rs && cargo test --locked --test byte_parity)`
   → **exit 0**; summary: **`test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0
   filtered out; finished in 0.03s`** (full output:
   `plans/work-p5-c16-ecc-fix-s27-cargo-byte-parity.txt`). Includes
   `s4_rs_encoding_matches_goldens_for_zlib_outputs`, all S7 corruption-repair goldens and
   `s8_framed_*` (incl. `s8_framed_C6_1MIB`).

## 6. Residual items (not weakened, tracked elsewhere)

- Fallback-corruption/repair assertions belong to the **ecc tests** s27 task; this fix's
  corruption equivalence is currently proven by the probe/fuzz files above, not yet by a
  committed pytest case (readiness map §3 item 3, `work-p5-c16-completion-readiness-s27.md`).
- `test_cargo_build` needs either `maturin` on the PATH or a Linux-safe RUSTFLAGS leg — test
  infra task, out of scope here.
- `memdio_rs/__init__.py` module docstring line 8 still claims "same function names and
  constants" (API-surface wording, D5 territory; owned by the README/scope decision, not D3-ECC).

*No git commit/push; no benchmark; only this report (plus evidence outputs under `plans/`) written.
Rust guide `/home/node/work/memdio/rust-ai-tooling.md` read this session; Rust was not edited.*

---

## FIX2 addendum (2026-12-18T~09:47Z, s27) — the single correction applied by this revision

**Authority:** `plans/work-p5-c16-probe-verify-s27.md` finding 1 (`:93`, `:100-107`):
the frame-level text is `"the quick brown fox..."` x 9 = 43 x 9 = **387** bytes
(`work-p5-c16-probe2.py:23`), not 405; the wrong number originated in that probe's
inline comment and was copied into this report at L91. Task instruction: change
"405-byte text" -> "387-byte text" ONLY; the behaviour claim stands. Probe evidence
files and .txt outputs were **not** edited (protected per instruction) - the probe's
own `:23` comment therefore still reads 405 and remains the one known-bad comment
in the evidence set.

**The complete diff (original -> fix2), one line + this addendum:**

```diff
-L91: - CRC-valid corrupted frames (405-byte text -> multi-block): intact / 1 data byte / 16 mixed ->
+L91: - CRC-valid corrupted frames (387-byte text -> multi-block): intact / 1 data byte / 16 mixed ->
```

(The live file uses U+2192; shown as `->` here for diff readability. L91 is the ONLY
occurrence of "405" in the original; above the fold the revision is byte-identical to
`sed 91s/405-byte/387-byte/` of the original — asserted programmatically at write time.)

**Re-verification performed for this revision (read-only):**

1. Probe artifact hashes — all 5 match the values recorded in
   `plans/work-p5-c16-probe-verify-s27.md` (5/5): `work-p5-c16-probe.py`
   `52e919230d6481fd…`, `work-p5-c16-probe2.py` `97ae6d50298854e6…`,
   `probe-prefix.txt` `3dfde52c74dd2262…`, `probe-postfix.txt` `e781e814f167fffc…`,
   `probe2-postfix.txt` `95026bc4bcd71b46…`.
2. Probe reproducibility: re-ran `work-p5-c16-probe2.py` against the live tree —
   output byte-identical to the saved `probe2-postfix.txt` (both sha256 `95026bc4…`).
3. Tables match the evidence: §3.3 rows (1 parity / 16 errors -> `ok 100
   d417263d…`; 20 errors -> `ok 100 b0b5409d…` unrepairable-verbatim, evidence
   `native_restores_intact=False`) appear verbatim in `probe-postfix.txt`; §3.4
   7/7 `PARITY=OK` and fuzz `400/400 identical` appear in `probe2-postfix.txt`
   lines 2-8 and 11. The only report inaccuracy was the byte count on L91.
4. Provenance hashes at L13-14 confirmed live: after-file sha `79db5302…e6ee4`
   equals `sha256sum memdio_rs/__init__.py`; before sha `3ba5d3b0…8e0fdd` equals
   `git show HEAD:memdio_rs/__init__.py | sha256sum`.
5. Structural nuance, honest note: at the ECC level the frame test compresses first
   (measured: 387 B text -> 55 B `zlib_compress` -> 87 B `ecc_encode`), i.e. one
   55-byte partial chunk; the "multi-block" phrasing (kept per instruction) is true
   of the 387-byte text against 255-byte RS codewords (255 + 132) as the verify
   report states, and the 7/7 PARITY=OK behaviour claim is unaffected either way.

**Files:** `plans/work-p5-c16-ecc-fix-s27.md` — original, untouched
(`149` lines, 12376 B, sha256
`e907ebf6cb4bd3ba7aadb4e7b71afcee605b54f220facaba21b08035b271efaf`, re-hashed after
this write). `plans/work-p5-c16-ecc-fix2-s27.md` — this revised report (only write).
No probe or evidence edits, no source edits, no git mutation, no benchmark.
