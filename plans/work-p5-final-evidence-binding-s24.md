# P5 C1/C2/C3 final evidence — manifest & `.so` hash-binding verification (s24)

**Task:** verify that `phase5-results/c1-goldens-check-final-s24.txt`,
`c2-byte-parity-final-s24.txt`, and `c3-native-python-byte-parity-final-s24.txt` each cite the
final snapshot manifest SHA-256 `b3944c7e…` and the rebuilt native `.so` SHA-256 consistently, and
list any header lacking snapshot identity or containing conflicting hashes.

**Mode:** READ-ONLY. No evidence file, snapshot file, source file or Git state was modified. Only
this report file was written.

**Authoritative source:** `phase5-results/source-snapshot-final-s24/manifest.json` (and its
`manifest.sha256`, `git-info.txt`, `native/` copy).

**Verdict:** **BINDING CONSISTENT — no exceptions.** All three headers carry full snapshot
identity and cite exactly the manifest SHA-256 and rebuilt `.so` SHA-256 from the final snapshot;
no header lacks snapshot identity and no header contains a conflicting hash.

---

## 1. Authoritative anchor values (computed from the final snapshot, not copied from the evidence)

| anchor | value | how verified |
|---|---|---|
| manifest SHA-256 | `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` | `sha256sum` of `manifest.json` directly; equals the value in `manifest.sha256` |
| snapshot ID | `p5-final-s24-20261217T075112Z-faa149c6` | `manifest.json` `snapshot_id` |
| identity digest | `faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88` | `manifest.json` `identity_digest` |
| rebuilt `.so` SHA-256 | `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` | `sha256sum` of both the in-venv `.so` and `source-snapshot-final-s24/native/…so` |
| `.so` size | `9188200` bytes | `stat` of both `.so` copies |
| ELF build ID | `142fc95a3dfc257c9e60c4d83a6d8b58426d1da6` | `manifest.json` `native.elf.build_id`; matches `readelf`-style `Build ID` line in each header |
| build-input hashes | 8 × 64-hex (Cargo.toml/lock, build.rs, rust-toolchain.toml, deny.toml, dsp.rs, lib.rs, multichannel.rs) | `manifest.json` `native.build_provenance.build_inputs_sha256` |
| snapshot capture | `2026-12-17T07:51:12Z` (HEAD `64fae9b`) | `git-info.txt` `captured_at_utc` |

Both on-disk `.so` copies hash to `d70bd1e9…` and are `9188200` bytes, so the "rebuilt `.so`"
value cited in the evidence is independently corroborated by the artifact itself.

---

## 2. Per-file binding matrix

| check | C1 `c1-goldens-check-final-s24.txt` | C2 `c2-byte-parity-final-s24.txt` | C3 `c3-native-python-byte-parity-final-s24.txt` |
|---|---|---|---|
| snapshot identity (`snapshot_id`) present | ✅ | ✅ | ✅ |
| `manifest.json sha256: b3944c7e…` present | ✅ | ✅ | ✅ |
| `manifest.sha256 matches: True` present | ✅ | ✅ | ✅ |
| `identity_digest: faa149c6…` present | ✅ | ✅ | ✅ |
| `.so sha256: d70bd1e9…` present | ✅ | ✅ | ✅ |
| `.so size 9188200` / `mtime 07:47:33Z` | ✅ | ✅ | ✅ |
| ELF build ID `142fc95a…` present | ✅ | ✅ | ✅ |
| all 8 build-input hashes match manifest | ✅ 8/8 | ✅ 8/8 | ✅ 8/8 |
| `source_matches_build_inputs: True` + build window `07:47:29Z..07:47:33Z` | ✅ | ✅ | ✅ |
| entries `1542 (527 tracked, 1014 untracked, 1 native .so)`, `total_bytes=30602759` | ✅ | ✅ | ✅ |
| self-verification `RESULT: PASS` | ✅ | ✅ | ✅ |
| header capture UTC | `07:52:11Z` | `07:52:13Z` | `07:52:14Z` |
| command / exit / verdict | `gen_parity_goldens.py --check` ×2, exit 0 ×2, `C1-VERDICT=PASS` | `cargo test --locked --test byte_parity`, exit 0, 72 passed, `C2-VERDICT=PASS` | `pytest -q tests/test_native_python_byte_parity.py` (`MEMDIO_PARITY_REQUIRE=1`), exit 0, 11 passed, `C3-VERDICT=PASS` |

The three header capture times (`07:52:11Z`, `07:52:13Z`, `07:52:14Z`) all postdate the snapshot
capture (`07:51:12Z`) and the `.so` build window end (`07:47:33Z`), so the binding is temporally
coherent: artifact built → snapshot captured → evidence headers written.

---

## 3. Headers lacking snapshot identity or containing conflicting hashes

**NONE.** Explicit negative findings:

- **No header lacks snapshot identity.** Every one of the three files contains exactly one
  `snapshot_id: p5-final-s24-20261217T075112Z-faa149c6` line, plus the manifest SHA-256, identity
  digest, `.so` SHA-256, and the full build-provenance block.
- **No conflicting 64-hex hash.** A scan of every `\b[0-9a-f]{64}\b` token in each whole file found
  exactly 11 distinct values in each — the manifest SHA-256, identity digest, `.so` SHA-256, and
  the 8 build-input hashes — all of which equal the manifest-derived allow-list. Unknown/conflicting
  64-hex count: **0 / 0 / 0** for C1/C2/C3.
- **No conflicting hash-like token of any length.** A wider scan (`[0-9a-fA-F]{8,}`) found only
  benign non-hash values, listed here so they are not mistaken for conflicts:
  - `30602759` — decimal `total_bytes`, not a hash;
  - `4d91de4e4`, `d73d2caf9` — rustc/cargo short commit IDs from the version block;
  - `faa149c6` — the snapshot-ID suffix;
  - `b0eef8420fb18c3e` (C2 only) — Rust test binary suffix in
    `Running tests/byte_parity.rs (target/debug/deps/byte_parity-b0eef8420fb18c3e)`, i.e. verbatim
    cargo output, not a content hash.
- **Cross-file consistency:** for every header field checked (snapshot ID, manifest SHA-256,
  identity digest, `.so` SHA-256, size, mtime, build ID, entries, self-verification,
  `source_matches_build_inputs`, build window, build task) the three files agree exactly
  (`same=True` for all 12 fields).

---

## 4. Scope note — what this binding does and does not prove

- Verified here is **content identity**: the evidence headers bind to the one final snapshot
  manifest and the one rebuilt `.so`. A matching hash does **not** itself prove the test outcome;
  the PASS verdicts rest on the recorded commands, exit codes 0, and `72`/`11` passed test lines
  in the same files (§2), which are outside the hash-binding scope of this task.
- The raw build log cited in the headers (`phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.log`)
  is gitignored (`*.log`) and is not inside the snapshot; `source_matches_build_inputs: True` is a
  snapshot-time input-identity statement, not a reproducible build proof. These limitations are
  carried forward from the prior freeze audit and are unchanged by this check.
- Only the three named final evidence files were audited; no other evidence file was found under
  `phase5-results/*final-s24.txt`, and all three passed.

---

## 5. Reproduction commands (read-only)

```bash
cd /home/node/work/memdio
S=phase5-results/source-snapshot-final-s24
sha256sum "$S/manifest.json"                    # b3944c7e… (equals $S/manifest.sha256)
sha256sum .venv/lib/python3.11/site-packages/memdio_rs_native/\
memdio_rs_native.cpython-311-x86_64-linux-gnu.so \
          "$S/native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so"   # d70bd1e9… both
for f in phase5-results/c{1,2,3}-*-final-s24.txt; do
  grep -E 'snapshot_id:|manifest.json sha256:|sha256:|identity_digest:|elf_build_id:' "$f"
done
# scan for any 64-hex hash not in the manifest-derived allow-list -> expected: none
```

---

## 6. Conclusion

All three final evidence files (C1 goldens, C2 Rust byte parity, C3 native-required Python byte
parity) cite `b3944c7e…` (manifest) and `d70bd1e9…` (rebuilt `.so`) consistently, with full snapshot
identity and matching build provenance. **No header lacking snapshot identity and no conflicting
hash was found.** Read-only: no evidence, snapshot, source or Git file was changed.

---

*Prepared for P5-C1-C2-C3-EVIDENCE-MANIFEST-BINDING (s24). Read-only binding audit.*
