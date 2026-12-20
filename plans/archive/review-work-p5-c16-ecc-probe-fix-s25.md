# Review — P5 C16 ECC probe fix (s25)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct the fallback partial-block mechanism** (`plans/work-p5-c16-ecc-probe-fix-s25.md:80`). The loop runs whenever at least 32 bytes remain and appends `block[:223]`, including for incomplete blocks; it does not return every partial block whole. The report's own `len222` row shows a 254-byte encoded block yielding 223 bytes, not 254. Describe the slice and remainder accurately: a short block contributes up to 223 bytes, potentially retaining some parity; fewer than 32 trailing bytes are appended verbatim.
2. **Limit claims to what the probe measures** (`:76,82–84`). The parity-only cases return the original data, but that output alone does not prove native corrected parity rather than discarded it; the script checks one flipped and ten flipped parity bytes, not all counts up to ten. Say those two samples decoded successfully. Full-frame `sig_eq` compares lists of float samples by value, not serialized bytes; report equal sample sequences, or perform and document an explicit byte comparison. Matching two outputs from the same installed binary does not establish that nothing in the whole tree changed the behavior; scope the conclusion to the sampled installed-pair runs.
3. **Correct the verbatim-output label** (`:19–42`). The recorded scratch output has trailing spaces on the length rows that are absent from the report. Either preserve the output exactly or state that trailing whitespace was normalized.

## Verified

The prior review's count correction is made: 11 of 14 length rows differ, with three matching. Source and probe hashes reproduce, as do the 20 recorded output rows when the probe is independently run with bytecode writes disabled; that output is byte-identical to the scratch capture. The source-matching and full-frame coverage caveats remain relevant. No source or Git state was changed; no build or benchmark was run.
