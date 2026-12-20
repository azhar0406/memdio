# P5-C7-DISTINCT-VARIANTS-V-S26 — distinct variants/copies of `c7-optout-leg-s24.txt`

**Task:** list the distinct variants/copies of `c7-optout-leg-s24.txt` with sizes and SHA-256.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan or INDEX file was edited;
no Git-mutating command; no benchmark, build or test. The recorded pytest command was **not**
re-executed.
**Capture:** 2026-12-17T15:58:00Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Result

| Measure | Value |
|---|---:|
| **Distinct content variants** | **1** |
| Files on disk (excluding `.git/`) | **2** |
| — primaries | **1** |
| — snapshot copies | **1** |
| Files carrying the variant's SHA-256 anywhere in the worktree | **2** (the primary and its copy only) |
| Variants with zero copies | 0 |

**There is exactly one variant of this artifact** (one content identity: 1,256 B, SHA-256
`7cf06505…63ca58`) and **exactly one snapshot copy** of it, in the final-s24 tree. There is no second
variant, no same-family near-name variant (no `c7-optout-leg.txt`, no `-final-s24` sibling), no
s24-tree copy and no nested copy.

## 2. The two files

| # | Path | Bytes | `wc -l` | SHA-256 | MD5 | Role |
|---:|---|---:|---:|---|---|---|
| 1 | `phase5-results/c7-optout-leg-s24.txt` | **1,256** | **16** | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` | `03b86dec5a2c90996a7b9ac91bf410ce` | **primary** |
| 2 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/c7-optout-leg-s24.txt` | **1,256** | **16** | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` | `03b86dec5a2c90996a7b9ac91bf410ce` | **snapshot copy** (final-s24 tree) |

- `cmp primary copy` reports **no difference** → the copy is byte-identical, not a re-serialization.
- Both are **tracked and clean** (`git ls-files --error-unmatch` succeeds; `git status --porcelain` =
  0 lines each), both committed by `dfdef82` (2026-12-17T08:28:07Z), both mode 644.
- Both are **pure ASCII, LF only, no CR**, 16 newlines, trailing newline present (`ends_nl = true`) →
  the file is **not truncated** (contrast: `c16-divergence-review.md` ends mid-line).

## 3. Primary detail

| Property | Value |
|---|---|
| Path | `phase5-results/c7-optout-leg-s24.txt` |
| Bytes / lines | **1,256** / **16** |
| SHA-256 / MD5 | `7cf06505…63ca58` / `03b86dec…10ce` |
| mtime / birth | `2026-12-17 06:51:55.298023526Z` / `06:51:55.297023526Z` (single write) |
| Mode | 644 |
| Content anchors | `:1` command `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py`; `:2` `Versions: Python 3.11.2, pytest 9.2.0`; `:3` `Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC … x86_64 GNU/Linux`; `:4` `UTC: Thu Dec 17 06:51:07 UTC 2026`; `:5` `HEAD: 64fae9b`; `:6` `Snapshot Manifest SHA256: dbaf5a1d…a5cd91`; `:13` **16 dots** `[100%]`; `:14` `16 passed in 14.72s`; `:16` `Exit Code: 0` |

## 4. Snapshot-copy detail (birth = copy time; mtime preserved)

| Property | Value |
|---|---|
| Path | `phase5-results/source-snapshot-final-s24/tree/phase5-results/c7-optout-leg-s24.txt` |
| Bytes / lines / SHA-256 / MD5 | 1,256 / 16 / `7cf06505…63ca58` / `03b86dec…10ce` (identical to primary) |
| **birth** | **`2026-12-17 07:51:13.168181276Z`** — inside the freeze that started at `captured_at_utc` `07:51:12Z` |
| **mtime** | `2026-12-17 06:51:55.298023526Z` — **preserved from the primary** (metadata-preserving copy) |
| Mode / Git | 644 / tracked, clean |

## 5. Why exactly one copy and not three

| Event | UTC |
|---|---|
| `source-snapshot-s24` `captured_at_utc` | `2026-12-17T04:34:00Z` |
| **primary written** | **`2026-12-17T06:51:55.298Z`** |
| `source-snapshot-final-s24` `captured_at_utc` | `2026-12-17T07:51:12Z` (drift check `07:51:15Z`) |
| copy birth | `2026-12-17T07:51:13.168Z` |

The file was written **2 h 17 min after** the s24 freeze, so it cannot appear in that tree (which also
explains the **0** hits in the s24 manifest; a targeted `find` for
`*source-snapshot-s24/tree*` + `c7-optout-leg-s24.txt` returns nothing). It was written **59 min
before** the final freeze, so it was eligible for, and is present in, exactly that one tree. Because
the final freeze's nested re-inclusion of the s24 tree contains only files that existed at 04:34Z, no
nested copy of this file exists either — unlike C16 and C11 evidence, which do have a nested copy.

## 6. Manifest records

`source-snapshot-final-s24/manifest.json` (1,542 entries, `captured_at_utc` `2026-12-17T07:51:12Z`,
sha256 `b3944c7e…435808`) — **1** C7 entry:

| `path` | `snapshot_path` | `origin` | `mode` | `size` | `sha256` |
|---|---|---|---:|---:|---|
| `phase5-results/c7-optout-leg-s24.txt` | `tree/phase5-results/c7-optout-leg-s24.txt` | untracked | 0o644 | **1,256** | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` |

`source-snapshot-s24/manifest.json` (691 entries, `captured_at_utc` `2026-12-17T04:34:00Z`, sha256
`dbaf5a1d…a5cd91`) — **0** C7 entries, matching §5. Neither manifest holds any other `c7*` basename
entry. `origin: untracked` is the **capture-time** class; the file is tracked today at `dfdef82`.

## 7. Content provenance note (worth flagging, not a defect in the copies)

The artifact's own header at `:6` records `Snapshot Manifest SHA256: dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` — that is the **s24** manifest digest
(`source-snapshot-s24/manifest.json`, captured 04:34Z), **not** the final-s24 manifest digest
`b3944c7e…435808`. So the run it documents is bound, by its own header, to the earlier snapshot, while
the file itself was captured later by the final freeze. It also records `HEAD: 64fae9b` whereas live
HEAD is `e1b9066`. These are statements about the **artifact's recorded provenance**; the copies
faithfully reproduce them. Nothing in this task required re-running the command, and the recorded
`16 passed / Exit Code: 0` was **not** re-executed here.

## 8. Claims in other documents, checked against live state

| Document | Claim | Live result |
|---|---|---|
| `plans/work-p5-c7-files-s26.md:21` | one current C7 evidence file, 1,256 B / 16 lines / `7cf06505…` / tracked | ✅ matches |
| `plans/work-p5-c7-snapshot-copies-s-s26.md:15` and `…-t-s26.md:15` | "one snapshot copy … found in the final s24 snapshot" | ✅ matches (§2, §5) |
| `plans/review-work-p5-c7-status-live-s26.md:23` | a recursive `find` "also returns **nested snapshot copies** of the same s24 file plus plan documents" | ⚠ **imprecise for this artifact**: live there is exactly **one** copy (final-s24 tree). The only nested-layered `c7` paths recursion reaches are *plan documents* under `…/source-snapshot-s24/tree/plans/`, not copies of the evidence file. The load-bearing point (no C7 rerun at `e1b9066`) is unaffected |
| `plans/work-p5-c7-manifest-entries-u-s26.md` | final-s24 entry 1,256 B / `7cf06505…` matches live | ✅ matches |
| `phase5-results/INDEX.md:17` (row 7) | names an 8-file `c7-optout-leg-USE_RUST0-py3{11..14}-{ubuntu,macos}.txt` matrix, `PENDING` | observation only: this single-file local artifact is not one of those 8 names; `INDEX.md:50,55` also list c7 as missing/pending rerun. No INDEX edit made |

## 9. Scope and method

- Commands (all read-only): `find . -path ./.git -prune -o -name '*c7-optout-leg*' -print` and
  `-name '*optout*'` / `-name '*c7*'` variants, `find phase5-results -name '*c7*'`, `find …
  -path '*source-snapshot-s24/tree*' -name 'c7-optout-leg-s24.txt'`, `ls -l`, `wc -l -c`, `sha256sum`,
  `md5sum`, `stat`, `cmp`, `nl`, `grep`, a whole-worktree SHA-256 scan of small files for the variant
  digest, `git ls-files --error-unmatch -- …`, `git status --porcelain -- …`, `git log`, and in-memory
  `json` scans of both manifests with `.venv/bin/python`.
- Scope is the live worktree at HEAD `e1b9066`; no external archives or backups were consulted.
- No `pytest`, no `cargo`, no build, no benchmark, no network call.

## 10. Read-only statement

Only this report was written. No source, evidence, plan or INDEX file was edited; no Git-mutating
command; the primary and its copy were read only. The instance name appearing inside the quoted
evidence header line (`:3`) was read as text only — that instance was never accessed.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T15:58:00Z; sizes/hashes are capture-time.*