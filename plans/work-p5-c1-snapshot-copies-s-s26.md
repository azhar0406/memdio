# P5-C1 Snapshot Copies S (s26)

**Task:** Locate all snapshot copies of `c1-goldens-check-final-s24.txt` and record sizes + SHA-256, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T15:47:35Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## The named file: no snapshot copies

`find /home/node/work/memdio -name 'c1-goldens-check-final-s24.txt' -not -path '*/.venv/*'` → **exactly one file**, the live one:

| Path | Size | SHA-256 |
|---|---:|---|
| `phase5-results/c1-goldens-check-final-s24.txt` (live only) | **5,093 B** | **`0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea`** |

There is **no copy of this file in any snapshot tree**. The file was written 2026-12-17 07:52 (after the 07:51 final-s24 snapshot), so it postdates both snapshot captures; it is tracked and clean (last commit `dfdef82`).

## Older C1 goldens files that do have snapshot copies

(`find … -name 'c1-goldens*'`): these are the earlier variants, not the `-final-s24` file.

| Path | Size | SHA-256 |
|---|---:|---|
| `phase5-results/c1-goldens-check.txt` | 3,003 B | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` |
| `phase5-results/source-snapshot-s24/tree/phase5-results/c1-goldens-check.txt` | 3,003 B | `68f5344e…b739` |
| `phase5-results/source-snapshot-final-s24/tree/phase5-results/c1-goldens-check.txt` | 3,003 B | `68f5344e…b739` |
| `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c1-goldens-check.txt` (nested) | 3,003 B | `68f5344e…b739` |
| `phase5-results/c1-goldens-check-s24.txt` | 1,264 B | `17d6f8244275c4c85101901940d52e2abc624187a1add01657ccfbe6bec4ecbe` |
| `phase5-results/source-snapshot-final-s24/tree/phase5-results/c1-goldens-check-s24.txt` | 1,264 B | `17d6f824…ecbe` |

Manifest records agree: final-s24 manifest has `c1-goldens-check-s24.txt` (1,264 B) and `c1-goldens-check.txt` (3,003 B), both `origin: untracked`; the stable-s24 manifest has `c1-goldens-check.txt` (3,003 B). No manifest mentions `c1-goldens-check-final-s24.txt`, and the provenance amendment has 0 hits.

## Verdict

Recorded: `c1-goldens-check-final-s24.txt` exists only live (5,093 B, sha256 `0b8f76d4…6aea`), with **zero snapshot copies**; earlier C1 goldens variants are what the snapshots contain.
