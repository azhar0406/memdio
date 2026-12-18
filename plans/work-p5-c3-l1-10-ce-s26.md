# P5-C3-L1-10-CE-S26 — Lines 1–10 (verbatim) of `c3-native-python-byte-parity-final-s24.txt`

**Task:** Quote lines 1–10 of `phase5-results/c3-native-python-byte-parity-final-s24.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **73 lines / 5,516 bytes**, SHA-256 `7dbc44e7…ce75`, tracked and clean (HEAD blob
`c26f0384…`). Lines 1–10 (10 lines) are the **comment header** of the criterion-3 native-required
byte-parity evidence record — every line begins with `#`. Line 1 is the title (with an em dash,
U+2014, after `CRITERION 3`); lines 2–7 name the repo, branch, full HEAD SHA, host uname string, OS,
and the UTC capture time of the evidence header; and lines 8–10 give the frozen-snapshot location, the
`snapshot_id`, and the `manifest.json sha256`. The window **contains one non-ASCII character**: an em
dash (—, U+2014) on line 1.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| Size (bytes) | 5,516 |
| Lines (`wc -l`) | 73 |
| SHA-256 | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` |
| Git blob | `c26f0384ac698f46b40b2020ae26d190a78fc58f` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---|
| Lines | `wc -l c3-native-python-byte-parity-final-s24.txt` | 73 |
| Bytes | `wc -c c3-native-python-byte-parity-final-s24.txt` | 5,516 |
| SHA-256 | `sha256sum c3-native-python-byte-parity-final-s24.txt` | `7dbc44e7…ce75` |

## Lines 1–10 (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 1 | `# CRITERION 3 — NATIVE-REQUIRED PYTHON BYTE-PARITY / AUTHORITY / ECC PYTEST (FINAL FREEZE s24)` |
| 2 | `# Repo: /home/node/work/memdio` |
| 3 | `# Branch: phase5-parity` |
| 4 | `# HEAD: 64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)` |
| 5 | `# Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` |
| 6 | `# OS: Debian GNU/Linux 12 (bookworm)` |
| 7 | `# UTC evidence header captured: 2026-12-17T07:52:14Z` |
| 8 | `# Frozen snapshot: phase5-results/source-snapshot-final-s24` |
| 9 | `#   snapshot_id: p5-final-s24-20261217T075112Z-faa149c6` |
| 10 | `#   manifest.json sha256: b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` |

Raw verbatim (no prefix):

```
# CRITERION 3 — NATIVE-REQUIRED PYTHON BYTE-PARITY / AUTHORITY / ECC PYTEST (FINAL FREEZE s24)
# Repo: /home/node/work/memdio
# Branch: phase5-parity
# HEAD: 64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)
# Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux
# OS: Debian GNU/Linux 12 (bookworm)
# UTC evidence header captured: 2026-12-17T07:52:14Z
# Frozen snapshot: phase5-results/source-snapshot-final-s24
#   snapshot_id: p5-final-s24-20261217T075112Z-faa149c6
#   manifest.json sha256: b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808
```

## Notes on the window

- **Line 1** — the title; the dash after `CRITERION 3` is an em dash (U+2014).
- **Line 2** — the repo path `/home/node/work/memdio`.
- **Line 3** — the branch `phase5-parity`.
- **Line 4** — the full HEAD SHA `64fae9be3e4e729893fcbe87dc66d3e42e71062e`, with the abbreviated
  `(64fae9b)`.
- **Line 5** — the host uname string; note the double space after `Fri` (`Fri Sep  4`) as it appears
  in the kernel banner.
- **Line 6** — the OS: Debian GNU/Linux 12 (bookworm).
- **Line 7** — the UTC capture timestamp of the evidence header: 2026-12-17T07:52:14Z.
- **Line 8** — the frozen-snapshot directory
  `phase5-results/source-snapshot-final-s24`.
- **Line 9** — the `snapshot_id`: `p5-final-s24-20261217T075112Z-faa149c6` (indented under line 8).
- **Line 10** — the `manifest.json sha256`: `b3944c7e…435808` (indented under line 8).

## Non-ASCII check

`sed -n '1,10p' c3-native-python-byte-parity-final-s24.txt | grep -P '[^\x00-\x7F]'` matched only line
1 (the em dash) — the single non-ASCII character in the window is the em dash (—, U+2014) on line 1.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M
memdio-issues.md` and ` M status.md` (both present before this task and untouched by it). No file was
created, moved, deleted, or modified; no Git-mutating command was run; no benchmark was executed. The
only new artifact is this report.

## Conclusion

Lines 1–10 of `c3-native-python-byte-parity-final-s24.txt` (5,516 B / 73 L, tracked and clean, blob
`c26f0384…`) are quoted verbatim above. This 10-line window is the file's comment header: the
criterion-3 title (with em dash), the repo, branch, full HEAD SHA, host uname, OS, UTC capture time,
and the frozen-snapshot identity (`snapshot_id` and `manifest.json sha256`). The only non-ASCII
character in the window is the em dash (U+2014) on line 1.
