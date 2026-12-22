# P5-C5-SNAPSHOT-COPIES-S-S26 — snapshot copies of `c5-codec-determinism-s24.txt`

**Task:** locate every snapshot copy of `phase5-results/c5-codec-determinism-s24.txt` and record sizes
and SHA-256 values.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan or INDEX file was edited;
no Git-mutating command; no benchmark, build or test.
**Capture:** 2026-12-17T15:45:14Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Result

| Measure | Value |
|---|---:|
| Files named `*c5-codec-determinism*` in the worktree (excluding `.git/`) | **2** |
| **Snapshot copies of the target** | **1** |
| Primary bytes + copy bytes | 858 + 858 = **1,716** |
| Copy byte-identical to primary (`cmp`) | **yes** |
| Copy recorded in the final-s24 manifest | **yes** (1 entry, size and sha match) |

**One snapshot copy exists** — in `source-snapshot-final-s24/tree/`, i.e. the 07:51Z final freeze.
There is **no** copy in `source-snapshot-s24/tree/` and **no** nested
`…/source-snapshot-s24/tree/…` copy (unlike some C6/C8 evidence, which has a third nested layer).

## 2. The two files

| # | Path | Bytes | Lines | SHA-256 | Role |
|---:|---|---:|---:|---|---|
| 1 | `phase5-results/c5-codec-determinism-s24.txt` | **858** | 19 | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` | **primary** |
| 2 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/c5-codec-determinism-s24.txt` | **858** | 19 | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` | **snapshot copy** (final-s24 tree) |

Both have MD5 `4b1b60b2f0515390b8c22dfe2790d6cd`. `cmp primary copy` reports no difference, so the
copy preserves the exact bytes — the freeze is faithful, not a re-serialization.

## 3. Primary detail

| Property | Value |
|---|---|
| Path | `phase5-results/c5-codec-determinism-s24.txt` |
| Bytes / lines | **858** / **19** |
| SHA-256 / MD5 | `9e2b1353…c17a41` / `4b1b60b2…90d6cd` |
| Git | tracked, clean (`git status --porcelain` = 0 lines); added by `dfdef82` 2026-12-17T08:28:07Z |
| mtime / birth | `2026-12-17 06:50:58.906020837Z` / `06:50:58.905020837Z`, mode 644 |
| Content anchor | `L3` `utc_start=2026-12-17T06:50:49Z`, `L18` `exit_code=0`, `L19` `skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)` |

## 4. Snapshot-copy detail

| Property | Value |
|---|---|
| Path | `phase5-results/source-snapshot-final-s24/tree/phase5-results/c5-codec-determinism-s24.txt` |
| Bytes / lines | **858** / **19** (same as primary) |
| SHA-256 / MD5 | `9e2b1353…c17a41` / `4b1b60b2…90d6cd` (identical to primary) |
| **birth (copy time)** | **`2026-12-17 07:51:13.166987777Z`** — ~1.2 s after the manifest's `captured_at_utc` 07:51:12Z, i.e. the freeze wrote it |
| **mtime** | `2026-12-17 06:50:58.906020837Z` — **preserved from the primary**, which shows the copy was made with metadata-preserving copy semantics (`copy2`-style) |
| Git | tracked, clean (part of the `source-snapshot-final-s24` tree committed by `dfdef82`) |
| Mode | 644 |

## 5. Manifest record (final-s24) and why the s24 manifest has none

`source-snapshot-final-s24/manifest.json` (`files[]`, 1,542 entries, `captured_at_utc`
`2026-12-17T07:51:12Z`) has exactly one C5 entry:

```json
{"path": "phase5-results/c5-codec-determinism-s24.txt",
 "snapshot_path": "tree/phase5-results/c5-codec-determinism-s24.txt",
 "origin": "untracked",
 "size": 858,
 "sha256": "9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41"}
```

- Size and hash match both files; `snapshot_path` resolves to the copy in §4.
- `origin: untracked` is the **capture-time** classification; the primary is tracked today (both
  primary and copy are committed by `dfdef82`), so this field must be read as historical.
- `source-snapshot-s24/manifest.json` (691 entries, `captured_at_utc` `2026-12-17T04:34:00Z`) has
  **0** `c5-codec-determinism` hits: the file was written at 06:50:58Z, ~2 h 17 min after that earlier
  snapshot was frozen. That is why the s24 tree holds no copy and no nested copy exists.

## 6. Claims in other documents, checked

| Document | Claim | Live result |
|---|---|---|
| `plans/work-p5-commit-staging-plan-s24.md:40` | lists `c5-codec-determinism-s24.txt` among "New evidence produced after the snapshot (not in it)" | ✅ correct **for the `source-snapshot-s24` freeze** (04:34Z); the later final-s24 freeze (07:51Z) does contain it |
| `plans/work-p5-c5-evidence-ls-s26.md:39` | "Only one C5-matching file exists in `phase5-results/`" | ⚠ **true only at the top level** — a recursive search finds 2 paths (primary + final-s24 tree copy, §1–§2). No top-level duplicate exists, so the narrowing is harmless, but the recursion changes the count |
| `plans/work-p5-c5-determinism-facts-s26.md:73` | "C5 evidence file | 1 file: `c5-codec-determinism-s24.txt` (858 B, 19 L, tracked)" | ✅ one *distinct artifact*; its snapshot copy is the same artifact, not a second one |
| `plans/review-work-p5-c5-determinism-facts-s26.md:7` | 858 bytes / 19 lines / sha `9e2b1353…` / tracked clean | ✅ matches live |
| `phase5-results/INDEX.md:15` (row 5) | names a 16-file `c5-determinism-USE_RUST…` matrix family, `PENDING` | observation only: this single-file local artifact is not among those 16 names; no INDEX edit made |

## 7. Scope and method

- Commands (all read-only): `find . -path ./.git -prune -o -name '*c5-codec-determinism*' -print`,
  `find … -path '*source-snapshot-s24/tree*' -name 'c5-codec-determinism-s24.txt'`, `ls -l`, `wc -l -c`,
  `sha256sum`, `md5sum`, `stat`, `cmp`, `grep`, `git ls-files --error-unmatch -- …`,
  `git status --porcelain -- …`, `git log`, and in-memory `json` scans of both manifests with
  `.venv/bin/python`.
- Scope is the live worktree at HEAD `e1b9066`; no external archives or backups were consulted.
- No `pytest`, no `cargo`, no build, no benchmark, no network call.

## 8. Read-only statement

Only this report was written. No source, evidence, plan or INDEX file was edited; no Git-mutating
command; the primary and its copy were read only.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T15:45:14Z; sizes/hashes are capture-time.*