# P5-C4 Snapshot Copies S (s26)

**Task:** Locate all snapshot copies of both C4 evidence files and record sizes + SHA-256, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T15:45:06Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## All copies found

Search: `find /home/node/work/memdio -name 'c4-codec-matrix-local-debian-py3.11-USE_RUST*.txt' -not -path '*/.venv/*'` → exactly **4** files = 2 live + 2 snapshot copies.

| File | Path | Size | SHA-256 |
|---|---|---:|---|
| A live | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | 2,818 B | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` |
| A snapshot | `phase5-results/source-snapshot-final-s24/tree/phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | 2,818 B | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` |
| B live | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | 2,817 B | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` |
| B snapshot | `phase5-results/source-snapshot-final-s24/tree/phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | 2,817 B | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` |

`cmp` reports live and snapshot copies **identical** for both A (`USE_RUST0`) and B (`USE_RUST1`).

## Snapshot manifest record

`phase5-results/source-snapshot-final-s24/manifest.json` (entries at L2807/L2815):

| path | size | sha256 | origin | mode |
|---|---:|---|---|---|
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | 2,818 | `8787971e…748b` | untracked | 0o644 |
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | 2,817 | `8d94c63b…f246` | untracked | 0o644 |

Size and digest match all live copies exactly. (`origin: untracked` reflects the state when the snapshot was taken.)

## Not present elsewhere

- No `c4-codec-matrix` entry in `phase5-results/source-snapshot-s24/manifest.json` (0 hits) and none in `phase5-results/source-snapshot-s24-provenance-amendment-01.json` (0 hits).

## Verdict

Recorded: 2 snapshot copies (in `source-snapshot-final-s24/tree`), each identical to its live file and to the manifest (A 2,818 B / `8787971e…748b`; B 2,817 B / `8d94c63b…f246`).
