# Review — P5 C1 snapshot-check fact-check (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct the read-only status comparison to the source report's capture time.** The checker verifies the current tree and says its single tracked change is ` M status.md`, but the live tree now has ` M memdio-issues.md` and ` M status.md`. The source snapshot report was captured earlier (its mtime is 14:02:29Z); `memdio-issues.md` changed at 16:03:02Z, after that capture. The checker must distinguish its own current observation from the source report's earlier point-in-time claim, rather than describing the source report as accurate “in full” based on the later state. Record the tracked-state change as post-capture drift.

## Verified

- Snapshot manifest fields reproduce: ID `p5-final-s24-20261217T075112Z-faa149c6`, digest `faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88`, capture `2026-12-17T07:51:12Z`, base HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e`, 1,542 files.
- All four paths are `origin=tracked` in the manifest and Git-tracked. Manifest, snapshot-tree copy, and live file match exactly in SHA-256 and size for each: `codec_vectors.json` (2,272,381 B), `signals.bin` (829,440 B), `parity_goldens.rs` (324,897 B), and `gen_parity_goldens.py` (24,047 B). The generator is correctly identified as a fourth artifact included for completeness, not one of the three generated goldens.
- The final C1 evidence file is 5,093 B / 80 lines, mtime 07:52:11Z; its two run blocks record the `--check` command, exit code 0, and `--check OK: no drift`.
- The source report explicitly says `--check` was not rerun and describes the pairing as static. Its evidence is consistent with the pinned artifacts, but the fact-check should preserve that distinction rather than imply behavior was freshly measured.
- The check report's capture HEAD `e1b9066` and branch match live. Its other static identity, size, hash, and provenance claims reproduce.

Only this review file was written.
