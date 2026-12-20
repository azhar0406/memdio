# Review — P5 C12 raw directory file list I (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct the `results.tsv` SHA-256 transcription.** In the table at L20, the reported digest contains non-hex characters (`...13bb8...`) and does not match the live file. The actual SHA-256 is `283d66a7fe05a339e2efab7a31ccf88113bb830630ee4db069ce37468fadaf50`. Replace the typo and recheck the full hash string.

## Verified

- The `fix2` directory contains exactly the 13 listed files. I independently recalculated the sizes and SHA-256 digests for all entries; every listed value matches except the malformed `results.tsv` digest.
- The displayed `results.tsv` hash as written is not valid hexadecimal, while the actual digest above is valid and reproducible.
- The report correctly limits its claim to a static read-only inventory; no toolchain commands or benchmarks are claimed to have been rerun.

Only this review file was written. `memdio search` failed because the memory database was locked; review continued.
