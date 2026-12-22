# Review — P5 C8 evidence SHA-256 (s26)

**Verdict: CHANGES_REQUESTED**

## Required change

1. **Qualify the conclusion that “Criterion 8 evidence [is] complete” (line 40).** The two files' identities and recorded outcomes are verified, but the live C8 acceptance status is not closed: `plans/work-p5-c8-ready-check-fix4-s24.md` §§4–5 says C8 is not certified and the C8/C3 paired snapshot/binary identity remains unverified for final acceptance; `plans/work-p5-exit-table-s26.md:74,236–240` records no current-HEAD rerun (G8). State that the SHA/metadata verification is complete and the historical red/green artifacts are present, while criterion-level certification/final acceptance remains open. Do not equate the verified hashes with closure.

## Verified

- `phase5-results/c8-native-green-run.txt`: 1,212 bytes, 11 lines, SHA-256 `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f`; tracked, clean, mode `0644`; last commit `dfdef82`.
- `phase5-results/c8-red-leg-scratch-venv.txt`: 35,134 bytes, 634 lines, SHA-256 `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`; tracked, clean, mode `0644`; last commit `dfdef82`.
- Green transcript records the stated command, 81 passed, and exit 0. Red transcript records the scratch-venv setup, red full/single legs at exit 1 with `NativeExtensionRequired`, negative control exit 0 with skip, and paired green control 11 passed / exit 0. Timestamp precision and HEAD/provenance descriptions match the transcripts.
- Criterion 8 wording at `plans/phase5-exit-criteria.md:12` is accurately quoted. No source, evidence, or Git state was changed; no test, build, benchmark, or network call was run. Only this review file was written.
