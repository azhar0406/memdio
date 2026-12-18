# Review — P5 C12 canonical evidence and stale transcript paths (s26)

**Verdict: APPROVED**

## Verification

- The canonical `phase5-results/c12-rust-verification-loop.txt` matches the reported size (6,875 bytes), line count (107), SHA-256 (`743c2444…6fe79`), mtime, tracked/clean state, PASS marker, generated timestamp, recorded HEAD, tool versions, five command outcomes, test totals, native-parity result, and shared-library metadata. The 12 recorded source/configuration input hashes and the `.so` hash all match live files (13/13). The recorded commit is an ancestor of current HEAD.
- The prior canonical matches its reported 23,812 bytes / 531 lines, hash, and PASS markers. The six root transcripts’ live sizes, line counts, hashes, mtimes, and tracking status agree with the table; their contents confirm the old missing-tool failures. The four cited snapshot copies have the stated sizes, line counts, hashes, and verdicts, including the 1.79 FAIL copy and its nested duplicate.
- All six raw-log directory file counts, byte totals, tracked-file counts, and the `fix2` `results.tsv` timestamps/exit codes match. The log files are ignored and untracked; the `.tsv`/`.txt` records are tracked. The counts of 123 tracked C12 paths, 14 top-level entries (8 files + 6 directories), and 30 C12 files recursively also reproduce.
- `INDEX.md` line references and size statements match live content. Its recorded mtime predates the canonical refresh, explaining the stale BLOCKED status and tracking summary; it states no canonical-file size. The report's distinctions between the current canonical, preserved prior record, old transcripts, and snapshot copies are accurate.
- No source, evidence, or Git state was changed; no build, test, probe, benchmark, or network call was run. Only this review file was written.
