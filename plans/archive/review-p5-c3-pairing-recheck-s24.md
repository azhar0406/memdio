# Review - P5 C3 snapshot-pairing re-check (s24)

**Verdict: CHANGES_REQUESTED**
**Reviewed:** `plans/work-p5-c3-pairing-recheck-s24.md` against the live `memdio-rs/` tree, `phase5-results/source-snapshot-final-s24/` and `plans/work-p5-c12-toolchain-fix-s24.md` §5. Read-only; no cargo/maturin.

## Verified correct

- I recomputed all 9 source hashes with the correct snapshot paths: **9/9 MATCH** (Cargo.toml `326053e5`, Cargo.lock `d424815f`, build.rs `deab561b`, rust-toolchain.toml `c5d4a3a3`, src/lib.rs `d6708630`, src/dsp.rs `114e732a`, src/multichannel.rs `bfa3b2f1`, tests/byte_parity.rs `9bfab806`, tests/dsp_parity_and_ecc.rs `36d90286`). The table values are right.
- `.so`: live and snapshot both `d70bd1e9...d6a5`, size 9,188,200 B, Build ID `142fc95a3dfc257c9e60c4d83a6d8b58426d1da6`. Matches doc §5 and the fix2 `native-provenance.txt` (size/mtime/sha/build-id).
- `byte_parity.rs`: `chunks_exact(4)` at L431-436; the only `as_chunks` text is the stable-equivalent comment (no unstable call).
- No symlinks on the compared paths.

## Required changes

1. **§1 embedded command does not reproduce the §1 table for the 5 nested files** (`:26-43`). The command builds the snapshot path as `tree/memdio-rs/$(basename "${f#memdio-rs/}")`, which strips `src/`/`tests/`. For `memdio-rs/src/lib.rs` it looks for `tree/memdio-rs/lib.rs` (nonexistent), so `sha256sum` fails and the loop prints `DIFFER`, while the table claims MATCH. I ran the loop as written: Cargo.toml/`Cargo.lock`/`build.rs`/`rust-toolchain.toml` MATCH, but src/lib.rs, src/dsp.rs, src/multichannel.rs, tests/byte_parity.rs, tests/dsp_parity_and_ecc.rs print DIFFER. Replace `basename` with the repo-relative path (`${f#memdio-rs/}` unchanged) and rerun so the command produces the claimed 9/9 MATCH.

2. **§3 manifest `contents` structure is misdescribed** (`:190-207`). The document says `contents` is "a dict of path -> value, with the native `.so` path as a key", then later "a flat dict of path -> scalar value (int/string)". Both are wrong: `contents` is `{entry_count, tracked_count, untracked_count, venv_binary_count, total_bytes}` - a counters dict, with no `.so` and no `memdio-rs/` path keys. The native artifact is referenced by the manifest's `native` field and by the one `origin="venv-binary"` entry in `files[]`, not by `contents`. Correct the wording and cite `native`/`files[]`; the conclusion that the manifest references the native artifact is true, the stated mechanism is not.

## Notes

- The core pairing conclusion (no drift) is independently confirmed; the two changes are about a non-runnable embedded command and an inaccurate manifest-structure claim, not the hash results.
