# Review — P5 Criterion 1 golden input inventory (s25)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c1-inputs-s25.md` against live files at HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`phase5-parity`). The listed generator, reference-module, and golden artifact hashes and sizes match; those files are tracked, clean, and byte-identical to the named final-s24 snapshot copies. The generator constants/counts, two signal refs, four bench keys, and current `--check` result (exit 0, `--check OK: no drift`) were confirmed. The Criterion 1 citation correctly points to `plans/phase5-exit-criteria.md:5`.

## Required changes

1. **Correct comparison semantics and the resulting cross-version explanation** (plan §5 lines 67–73 and §6 line 79). `stable_document()` at `memdio-rs/tests/gen_parity_goldens.py:457–468` retains and compares metadata keys `generator`, `signal_sidecar`, and `signals_sha256`; it excludes `platform`, `python_version`, and `zlib_version`, not the whole metadata block. Rewrite the description accordingly and avoid saying all metadata is excluded. The live successful check does show this particular Debian/Python/NumPy/zlib environment agrees with the checked-in stable content generated on the recorded macOS environment; it does not, by itself, establish general version-independence. Also correct the recorded platform literal: the live JSON says `macOS-27.2.1-arm-64bit-Mach-O`, not `macOS-27.2.1-arm64`.

2. **Fix the import-introspection reproduction command** (plan §8 line 92). As written, it invokes system `python3`, which fails here with `ModuleNotFoundError: No module named 'numpy'`. Use `.venv/bin/python` for this command (and keep `PYTHONDONTWRITEBYTECODE=1` to preserve the stated no-bytecode-write constraint). This matches the interpreter used for the successful introspection and check.

## Verified command/evidence details

- The generator's live hashes/sizes match the plan: generator 24,047 B; `memdio_rs/__init__.py` 12,748 B; encoder 11,060 B; multichannel 13,153 B; ECC 824 B; package markers 21 B and 0 B. All three golden hashes/sizes and vendored `reedsolo.py` hash/size also match.
- Import introspection through `.venv/bin/python` loads six repo modules and no `memdio_rs_native`; generator output contains 46 vectors, 2 signal refs (`C1_B00`, `C1_BFF`) and 4 bench keys. Live Python/NumPy/zlib are 3.11.2/2.4.6/1.2.13; rustfmt is 1.11.0-stable; host is Debian 12 x86_64.
- The snapshot capture time/HEAD cited in §6 agree with its README/git-info. Scoped source/golden paths have no live working-tree changes. The current generator check passes, though this review did not rerun it twice to independently validate the two historical timestamps/output claims in the referenced check report.
