# P5-C3-EVIDENCE-FACTS-AR-S26 — Size / lines / SHA-256 of all `c3-native-python-byte-parity*` primaries

**Task:** Verify the size, line count, and SHA-256 of every primary
`c3-native-python-byte-parity*` evidence file under `phase5-results/`.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Primaries found

Three top-level primary evidence files match `c3-native-python-byte-parity*`:

```
phase5-results/c3-native-python-byte-parity-final-s24.txt
phase5-results/c3-native-python-byte-parity-s24.txt
phase5-results/c3-native-python-byte-parity.txt
```

## Verified facts (size / lines / SHA-256)

| Primary | Lines (`wc -l`) | Bytes (`wc -c`) | SHA-256 | Git blob | Tracked / clean |
|---|---:|---:|---|---|:---:|
| `c3-native-python-byte-parity-final-s24.txt` | 73 | 5,516 | `7dbc44e7…ce75` | `c26f0384…c58f` | yes / 0 |
| `c3-native-python-byte-parity-s24.txt` | 30 | 2,919 | `30b24587…b5da8` | `4e11a73a…22a3` | yes / 0 |
| `c3-native-python-byte-parity.txt` | 71 | 4,562 | `e4b223e6…711` | `25637f05…fb0` | yes / 0 |

Full SHA-256 values (on disk, `sha256sum`):

| Primary | SHA-256 (`sha256sum`) |
|---|---|
| `c3-native-python-byte-parity-final-s24.txt` | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` |
| `c3-native-python-byte-parity-s24.txt` | `30b2458797a0b1273d0fa9257989698c20172d88d80b47bf2de4c9b8cdfb5da8` |
| `c3-native-python-byte-parity.txt` | `e4b223e60651416a420dccf5a3c2b9057361597433a87dbc54233789bf875711` |

> Note: the "Git blob" column is the blob's SHA-1 as reported by `git rev-parse HEAD:<path>` (git's object
> id), which is a different hash from the file's SHA-256 and is expected to differ. The SHA-256 above is the
> on-disk file hash; both are reproduced here for completeness.

## Git tracking

| Primary | Tracked | Clean |
|---|:---:|:---:|
| `c3-native-python-byte-parity-final-s24.txt` | yes | 0 changes |
| `c3-native-python-byte-parity-s24.txt` | yes | 0 changes |
| `c3-native-python-byte-parity.txt` | yes | 0 changes |

All three primaries are tracked and clean (no working-tree changes).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

All three `c3-native-python-byte-parity*` primaries under `phase5-results/` were verified live and are
tracked and clean:

- `c3-native-python-byte-parity-final-s24.txt` — **73 lines / 5,516 B**, SHA-256 `7dbc44e7…ce75`, blob
  `c26f0384…`
- `c3-native-python-byte-parity-s24.txt` — **30 lines / 2,919 B**, SHA-256 `30b24587…b5da8`, blob
  `4e11a73a…`
- `c3-native-python-byte-parity.txt` — **71 lines / 4,562 B**, SHA-256 `e4b223e6…711`, blob `25637f05…`
