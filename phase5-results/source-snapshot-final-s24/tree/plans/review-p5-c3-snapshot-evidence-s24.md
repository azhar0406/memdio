# Review — P5 C3 snapshot evidence (Session 24)

**Verdict: CHANGES REQUESTED.** The command and passing test output reproduce, but the evidence does not establish parity against the native extension built from the referenced source snapshot.

## Required change

1. Resolve the native-binary/source mismatch before this is used as Criterion 3 acceptance for snapshot s24. The referenced snapshot work report (`plans/work-p5-stable-snapshot-s24.md`, §2) states the captured `.so` was built at 03:38:16Z, before `memdio-rs/src/lib.rs` and `src/dsp.rs` were edited at 04:08Z; it explicitly says the binary does not correspond to snapshot source and must not support a native-parity claim for that source. The C3 work report's statement that the extension hash matches the snapshot copy only proves binary identity, not that it was built from the snapshot source. Either rebuild from the exact snapshot source in an authorized isolated environment, record the new binary provenance/hash, and rerun C3, or label this run as historical/observational and leave C3 acceptance against snapshot s24 open.

## Verified

- Criterion 3 is local-only and specifies the native-required pytest command.
- The evidence records the exact command, host, UTC, HEAD, versions, output, exit 0, and 11 passed with no skips.
- Independently reran the test with pytest cache disabled: exit 0, 11 passed.
- The recorded native hash matches both the live `.so` and the snapshot's preserved `.so`; the snapshot manifest hash also matches. However, the snapshot provenance explicitly documents that this binary predates source edits, so this does not establish source/binary pairing.
- The live `tests/test_native_python_byte_parity.py` content matches the snapshot copy. The test-source match does not resolve the stale native artifact.

No benchmark or rebuild was run. No source, test, or evidence file was changed; only this review verdict file was created.
