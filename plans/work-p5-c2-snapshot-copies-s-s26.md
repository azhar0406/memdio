# P5-C2-SNAPSHOT-COPIES-S-S26 — all snapshot copies of c2-byte-parity-final-s24.txt

**Task:** Locate all snapshot copies of `phase5-results/c2-byte-parity-final-s24.txt` and record
their sizes and SHA-256.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network; no benchmark. All matches and
re-hashes are static reads.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. The exact-name file (its only location)

A live `find` (excluding `.venv`) for the exact name `c2-byte-parity-final-s24.txt` returns
**exactly one** copy:

| Path | Size | SHA-256 | Git |
|---|---:|---|---|
| `phase5-results/c2-byte-parity-final-s24.txt` | **7,551 B** (148 L) | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` | tracked, clean |

There is **no** tree copy under any snapshot directory with the exact name
`c2-byte-parity-final-s24.txt`.

## 2. Manifest membership (the "snapshot copy" question)

- Querying `phase5-results/source-snapshot-final-s24/manifest.json` for entries whose `path` ends
  with `c2-byte-parity-final-s24.txt` found **0** entries.

**The canonical file `c2-byte-parity-final-s24.txt` is therefore not itself a snapshot-listed file.**
It is a live, tracked worktree artifact (sha `b3edf050…`). Its full provenance is established by the
earlier C2 pre-final Shas task, not by a snapshot tree.

## 3. The three related c2-byte-parity*.txt artifacts (context, for disambiguation)

The repo also carries two *other* same-family files, which are **not** copies of the
`-final-` file (different content → different SHAs):

| Path | Size | SHA-256 | Git |
|---|---:|---|---|
| `phase5-results/c2-byte-parity-final-s24.txt` | 7,551 B (148 L) | `b3edf050087c…` | tracked |
| `phase5-results/c2-byte-parity-s24.txt` | 4,249 B | `4d16dd2fdad8…` | tracked |
| `phase5-results/source-snapshot-final-s24/tree/phase5-results/c2-byte-parity-s24.txt` | 4,249 B | `4d16dd2fdad8…` | tracked |

- `c2-byte-parity-s24.txt` (live) **and** its snapshot-tree copy are the **same file**: identical
  size 4,249 B and identical SHA-256 `4d16dd2fdad8…`, so this **is** a genuine snapshot copy pair
  (manifest-listed; tracked).
- The `-final-` file (7,551 B) has **no** 7,551 B / `b3edf050…` counterpart anywhere — it is singular.

## 4. Conclusion

`c2-byte-parity-final-s24.txt` has **exactly one copy**: the live tracked file at
`phase5-results/c2-byte-parity-final-s24.txt`, **7,551 bytes / 148 lines**, SHA-256
`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`. It is **not** listed in the
final-s24 snapshot manifest, so no snapshot-tree copy of this exact file exists. The only snapshot
copy pair in the c2 family is `c2-byte-parity-s24.txt` (4,249 B, sha `4d16dd2fdad8…`), which is
present both live and in `source-snapshot-final-s24/tree/…` with identical size+SHA (a true pair).
**0 unexpected copies; the "-final-" file is singular and manifest-absent (0 mismatches).**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark.*