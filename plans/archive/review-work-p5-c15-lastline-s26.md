# Review — P5 C15 last-line and exit-marker check (s26)

**Verdict: APPROVED**

## Verification

- The evidence file `phase5-results/c15-parity-doc-set-equality.txt` is the only `phase5-results/c15*` file currently present. It is 2,342 bytes, 41 newline-terminated lines, ends in `\n`, and its SHA-256 is `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`, matching the report. It is tracked, clean, and present in the stated `dfdef82` commit. The snapshot manifest records the matching size and digest.
- The evidence's last lines and exit markers are transcribed correctly: set-equality exit 0; forbidden-wording grep exit 1 with no output; final verdict PASS. Re-running the recorded Python check against live files produced `missing []`, `extra []`, `SET EQUALITY: PASS` and exit 0. The forbidden-wording grep produced no output and exit 1.
- The capture HEAD, mtime, and file size/hash claims match live metadata. The manifest's origin field is `untracked` at its earlier snapshot, which is consistent with the report's distinction between the snapshot-time origin and current tracked status.
- The report correctly identifies the inconsistent C15 row in `phase5-results/INDEX.md`, which still calls the file untracked and says its tool/host/UTC header is missing. Those statements conflict with the live file and Git state. This is disclosed as an existing index defect, not misrepresented as a defect in the last-line evidence.

## Required changes

None.
