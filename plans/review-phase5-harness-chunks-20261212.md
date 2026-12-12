# Review — plans/phase5-harness-chunks.md (independent, 2026-12-12)

Spot-checked all 6 chunks (H1–H6) against the current working copy. Files opened:
`memdio-rs/tests/{gen_parity_goldens.py absent,_parity_native.py absent,byte_parity.rs absent,
parity_goldens.rs absent,dsp_parity_and_ecc.rs,codec_roundtrip.rs}`,
`tests/{_parity_native.py absent,test_rust_dsp_cross_language.py,test_native_python_byte_parity.py
absent,test_codec_determinism.py absent,test_codec_parity_matrix.py absent,test_loader_pipeline_parity.py
absent}`,
`memdio-rs/src/{lib.rs,multichannel.rs,dsp.rs}`, `memdio_rs/{__init__.py,_loader.py}`,
`memdio/core/{encoder.py,multichannel.py,ecc.py}`, `.github/workflows/{rust.yml,ci.yml}`,
`memdio-rs/bench/run_repeats.py`, `memdio-rs/Cargo.toml`, `docs/releases/phase0/` (dir exists).
No source, plan, or artifact was changed. Only this file was written.

## Per-chunk verdict table

| Chunk | Files owned | Existence check | Proving-test writable vs current tree | Frozen-gate / host | Verdict |
|---|---|---|---|---|---|
| **H1** | create `memdio-rs/tests/gen_parity_goldens.py`, `tests/_parity_native.py`; generate `tests/parity_vectors/codec_vectors.json`, `memdio-rs/tests/parity_goldens.rs` | new files all ABSENT ✓; generated targets ABSENT ✓ | Locator mirrors `tests/test_rust_dsp_cross_language.py` L105–145 (`rust` fixture + `_find_extension` native-module locator — present) ✓; `--check` drift gate + `import tests._parity_native` + scratch-venv hard-fail all writable ✓ | none | **PASS** |
| **H2** | create `memdio-rs/tests/byte_parity.rs` (no `Cargo.toml` change; `include!`s H1 goldens) | ABSENT ✓ (new) | `cargo test --locked --test byte_parity` against generated `parity_goldens.rs` ✓; no new crate dep ✓ | none | **PASS** |
| **H3** | create `tests/test_native_python_byte_parity.py`, `tests/test_codec_determinism.py` | both ABSENT ✓ | R2: `ecc_encode` in `memdio_rs/__init__.py` L145 ✓, `reedsolo.RSCodec` in `memdio/core/ecc.py` L3/L15 ✓, `ecc_encode(300)==364` correct (255+109); bench `codec_order` L161 / `derive_seed` L171 / `shuffle_cells` L181 ✓; R1 no-`_PyMC`-authority guard ✓ | none | **PASS** |
| **H4** | create `tests/test_codec_parity_matrix.py`, `tests/test_loader_pipeline_parity.py` | both ABSENT ✓ | R8 `MultiChannelEncoder._prepare_data` at `memdio/core/multichannel.py` L70 ✓; R3 pin (red-until-H5, acceptable); RS(255,223) corrects ≤16 (1/8/16 ok, 17 reject) ✓; loader `unset/0/1/true/yes/on/foo`→`using_rust`/`fallback_reason` in `memdio_rs/_loader.py` ✓ | none | **PASS** |
| **H5** | edit `memdio-rs/tests/dsp_parity_and_ecc.rs`, `tests/test_rust_dsp_cross_language.py`, `memdio_rs/__init__.py`, `memdio/core/encoder.py`, `memdio-rs/src/lib.rs` | all 5 present ✓ | 1e-9 at dsp L92/L95 ✓, 1e-6 at test L338/L471 ✓, `_encode_bytes` L211 ✓, lib.rs L79 docstring ✓; **decode `except ImportError` is at L156, not L146–150** (see D1) | none | **CHANGES_REQUESTED** (D1) |
| **H6** | create `.github/workflows/parity.yml`, `PARITY.md`; edit `.github/workflows/rust.yml` (ci.yml unchanged) | new ABSENT ✓; rust.yml present ✓; ci.yml present ✓ | `yaml.safe_load` ✓; R5 red-leg in scratch venv ✓; **set-equality glob `tests/test_*parity*.py` misses H3's `test_codec_determinism.py`** (see D2) | GHA only — Agent37/Mac Mini never invoked ✓ | **CHANGES_REQUESTED** (D2) |

## Conflicts

**No cross-chunk file conflicts.** Each chunk owns a disjoint file set:
H1 `gen_parity_goldens.py` + `tests/_parity_native.py` (its generated outputs are never
hand-edited elsewhere); H2 `byte_parity.rs`; H3 the two byte/determinism files; H4 the two
matrix/loader files; H5 five single files; H6 two workflows + `PARITY.md`. No two chunks
share a file and **no chunk edits `memdio-rs/Cargo.toml`**. The only cross-chunk coupling is
the intended data dependency (H2–H4/H6 consume H1's generated `parity_goldens.rs` via
`include!`/import, which the plan says is never hand-edited).

## Defects

- **D1 — H5 decode `except ImportError` line range is off target.** The plan says to remove the
  conditional-ECC skips at "`L111–116` encode, `L146–150` decode". The encode side is correct
  (`try:` at L112, `except ImportError` at **L116**, inside the cited range). The decode side's
  `try:` starts at **L150** but its `except ImportError: decompressed_payload = payload` skip is
  at **L156** — outside the cited `L146–150`. A worker editing L146–150 would drop the `try`
  start and miss the actual skip clause. Fix: cite decode skip at L156 (decode `try` block
  L150–158). Substance (both skips must go) is correct.

- **D2 — H6 PARITY.md set-equality check uses a glob that drops `test_codec_determinism.py`.**
  Acceptance is "filenames listed in `PARITY.md` set-equal `tests/test_*parity*.py`". The glob
  matches `test_native_python_byte_parity.py`, `test_codec_parity_matrix.py`,
  `test_loader_pipeline_parity.py` but **not** H3's `test_codec_determinism.py` (no "parity"
  substring). If `PARITY.md` lists the determinism test, the check false-fails. Inherited
  verbatim from source-plan exit #16; recommend the listed set match the glob exactly (or
  widen the glob) so the determinism file is not silently excluded from either side.

- **Minor (cosmetic):** H6 cites the `rust.yml` matrix as "L64–65"; the actual `os:` line is
  L63 and `python-version:` is L64 (substance — matrix untouched — is correct). Also H5's
  encode skip `L111–116` is exactly right, so the asymmetry is decode-only.

## Substance verdict

Sound. Every file the plan lists exists (for "edit" targets) or is correctly new/absent (for
"create"/"generate" targets); the proving tests are all writable against the current tree with
the cited symbols/line-regions real (`ecc_encode` L145, `MultiChannelEncoder._prepare_data`
L70, loader `using_rust`/`fallback_reason`, 1e-9 at L92/L95, 1e-6 at L338/L471, lib.rs L79
docstring). No chunk reads or writes `docs/releases/phase0/*` (which exists), and none SSHes
into or benchmarks on Agent37/Mac Mini — H6 uses GHA runners only. Remote-host determinism
evidence (source exit #14) is correctly deferred. The two defects are line-precision only;
the chunk design (file-disjoint, each proven by one runnable test, frozen-gate and host
constraints honoured) is valid.

## Verdict

**CHANGES_REQUESTED** — two minor citation-precision items to fix before the chunk plan is
treated as line-accurate: (D1) H5 decode `except ImportError` is at L156, not L146–150;
(D2) H6 `PARITY.md` set-equality glob must not silently drop `test_codec_determinism.py`.
All other checks PASS; no file conflicts; no frozen-gate or benchmark-host touches.
