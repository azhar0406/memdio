# Review — P5 C2 hash and size record (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c2-hash-s26.md` (SHA-256 `a1be98652b4a724265de2064ce26c25940b06b449f137b6bc6e2f35f96accdf1`) read-only against the live top-level
`phase5-results/c2-byte*.txt` inventory, INDEX, and current evidence mapping.

## Verified

- Exactly the three listed files exist. All three recorded SHA-256 values are correct.
- `c2-byte_parity-ubuntu.txt` is 4,538 B and `c2-byte-parity-s24.txt` is 4,249 B as reported.
- `c2-byte_parity-macos.txt` is absent; the PENDING statement agrees with `phase5-results/INDEX.md:12`.

## Required changes

1. **Correct the final file size and total everywhere** (`work-p5-c2-hash-s26.md:59,91,110,112,191`).
   Live `c2-byte-parity-final-s24.txt` is **7,551 bytes**, not 7,521; its recorded hash
   `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` is correct. The three-file
   total is **16,338 bytes**, not 16,308. Use 7.6 KB only if an approximate decimal-KB conversion is
   desired; retain the exact byte count as primary.
2. **Correct the evidence-role and duplicate claims and remove the unsupported deletion advice**
   (`:10,40-64,85-92,120-123,134-152,187-191`). Distinct hashes establish three distinct artifacts,
   not byte duplicates. More importantly, `plans/work-p5-report-draft-s26.md:45-49` identifies
   `c2-byte-parity-final-s24.txt` as the final local-Debian evidence (7,551 B, same hash) and
   `work-p5-phase5-final-report-draft-s24.md:37` calls `c2-byte_parity-ubuntu.txt` historical.
   Do not invert those roles by calling the final-freeze artifact a disposable duplicate and the older
   Ubuntu artifact the sole canonical evidence. Describe the INDEX expected-name file separately from
   later versioned/final evidence, and do not recommend removing evidence in this hash-only inventory.
3. **Remove or correct the unsupported timestamps and phase label** (`:1,32-33,48-49,60-61,200-203`).
   The task is P5, not “Phase 2.” The displayed Created/Modified values do not match live filesystem
   metadata. Actual mtimes are 2026-12-17 03:28:32.463046593 UTC (Ubuntu), 06:51:53.613023445 UTC
   (s24), and 07:52:13.275746618 UTC (final). In particular, the Ubuntu file's birth time is
   2026-12-16 18:48:26.168136420 UTC, not the claimed 2026-12-17 03:28:02. Simplest: omit creation
   and modification fields because the requested deliverable needs only path, SHA-256, and size.
4. **Make the counts and header summary internally consistent** (`:16-20,42-64,120-126,187-191`).
   The summary says only one file has a proper header while all three per-file rows say PROPER.
   Define the intended header standard and give one consistent count. Also replace “3 files found
   (2 ubuntu, 1 duplicate)” with the corrected three-artifact role description from item 2.

No source, evidence, plan, or Git state was modified; no test or benchmark was run. This review file
is the only file written.
