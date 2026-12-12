# Phase 9 — Frozen Wheel Staging for Mac Re-run (2026-12-12)

Task: stage the two frozen E6 wheels into `.cao-tasks/20261212-phase9-wheels/`
and prove integrity. Status: DONE, all checks PASS.

## Actions

1. Created `.cao-tasks/20261212-phase9-wheels/`.
2. Copied (byte-for-byte, `cp`) exactly two wheels from the canonical Phase 0
   E6 frozen artifact dirs:
   - `.cao-tasks/20261205-phase0-resume/postfix-mac-wheel-artifact/memdio_rs-0.1.0-cp312-cp312-macosx_11_0_arm64.whl`
   - `.cao-tasks/20261205-phase0-resume/postfix-pure-wheel-artifact/memdio-0.2.0-py3-none-any.whl`
3. Verified staged copies with `shasum -a 256` and `stat -f '%z'`.
4. Re-hashed the originals after copying to prove they were not modified.
5. Wrote `SHA256SUMS` and `README.md` (provenance + only-wheels rule) into the
   staging dir.
6. Final gate: `shasum -a 256 -c SHA256SUMS` in the staging dir → both OK;
   directory contains exactly 2 wheels + SHA256SUMS + README.md.

## Verification results

| File | Expected SHA-256 | Actual | Expected size | Actual size |
|---|---|---|---|---|
| memdio_rs-0.1.0-cp312-cp312-macosx_11_0_arm64.whl | 1b9f8aba6a356b9d1f405ba7231ad4988200852c7f247d17a7edeecf38543fe3 | MATCH | 291390 | 291390 |
| memdio-0.2.0-py3-none-any.whl | 48e58543ccf3ed0e60dc128ac70e7c2fbad0756069034d1d8f15d8fd1de83df5 | MATCH | 61538 | 61538 |

Originals re-hash after copy: both identical to expected values (unmodified).

`shasum -a 256 -c SHA256SUMS` output:

```
memdio_rs-0.1.0-cp312-cp312-macosx_11_0_arm64.whl: OK
memdio-0.2.0-py3-none-any.whl: OK
```

## Provenance note

Per memdio note 1ae42b72 (E6 staging-integrity check 2026-12-11, PASS), the
`postfix-*` artifact dirs are the validated frozen copies; stale
`*-rebuild-artifact` / `target-wheel-artifact` copies are excluded. README in
the staging dir states these are the ONLY wheels the Mac re-run may use.

## Minor observation

`memdio decode adc55c6b-a551-4cbd-9acc-631a1deac582` (E6 STEP 2 Mac transfer
note) failed with "CRC mismatch" — unrelated to this task; noted for memory
hygiene. All other memdio operations succeeded.