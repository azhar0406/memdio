# Review — P5 C2 unpinned evidence (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c2-unpinned-s26.md` (SHA-256
`b5c90686b80e1cdf50174b3c418e561aeffb4d2edd00c359314e4e51cfc84a04`) read-only against the live
C2 evidence, final snapshot manifest, Git state, INDEX, criterion, and independent C1/C2/C3 recheck
at HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Verified

- `c2-byte-parity-final-s24.txt` is 7,551 B, SHA-256
  `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`, tracked and clean, committed
  in `dfdef82`; it records `C2-VERDICT=PASS`, HEAD `64fae9b`, and the cited snapshot id.
- The final file is absent from `source-snapshot-final-s24/manifest.json`; the earlier C2 rerun,
  Ubuntu C2 file, and C16 comparison are present. Their stated sizes/hashes and the final file's
  self-recorded snapshot fields are consistent with the live artifacts.
- The post-freeze chronology is supported by more than the header: snapshot capture is
  **2026-12-17T07:51:12Z**, while the final evidence has birth/mtime
  **2026-12-17T07:52:13.274/075Z** and its header/run ends at 07:52:13Z. Thus the recorded run and file
  write are 61 seconds after capture. Absence from that already-frozen manifest is correctly described
  as **snapshot-unpinned**.
- INDEX L12 and L39/L51/L53 have the quoted Ubuntu-present/macOS-pending wording and do not name either
  later local C2 artifact.

## Required changes

1. **Correct the impossible capture label** (`:5`). The report says `2026-12-17T13:5xZ`, meaning
   13:50–13:59Z, but its birth and mtime are **2026-12-17T13:44:03.394/395Z**. The stated capture
   therefore postdates creation/write of the report containing it. Replace the placeholder with the
   actual supportable pre-write capture time/window (or remove the unsupported capture field).

2. **Narrow “only git anchors it”** (`:24,32`). Manifest absence and Git tracking are correct, but the
   full final-file digest is also independently recorded outside Git in
   `plans/work-p5-c123-recheck-s26.md:35`, and that record was independently checked in the APPROVED
   `plans/review-work-p5-c123-recheck-s26.md:12`. Numerous other live reports also carry the digest.
   Say that the file is **not pinned by the final snapshot manifest**, while Git and later hash records
   anchor its bytes; do not erase those non-Git records by claiming Git is the only anchor. No change
   is needed to the verified post-freeze chronology itself.

3. **Separate INDEX omission from macOS status** (`:28,32`). Criterion 2 is expressly **local-only**
   (`plans/phase5-exit-criteria.md:6`), so the later local PASS does not supersede or disprove the
   separately named Ubuntu/macOS matrix artifacts. INDEX is incomplete relative to the later local
   evidence because it omits both `c2-byte-parity-s24.txt` and `c2-byte-parity-final-s24.txt`; its
   macOS-PENDING statements concern a different evidence set and are not contradicted by that PASS.
   Describe the actual omission without calling macOS PENDING stale merely because the local final
   record passes.

No source, evidence, plan input, or Git state was modified; no test, build, or benchmark was run. This
review file is the only file written.
