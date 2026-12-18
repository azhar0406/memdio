# P5-SNAPSHOT-FINAL-COUNT-K-S26 — entries, size and sha256 of the final s24 snapshot manifest

**Task:** count, live and read-only, the entries of
`phase5-results/source-snapshot-final-s24/manifest.json`, and record its size and SHA-256.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan or INDEX file was
edited; no Git-mutating command; no benchmark, build or test. The snapshot's own verifier was run in
its default (write-nothing) mode.
**Capture:** 2026-12-17T15:23:09Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Result

| Measure | Value |
|---|---:|
| **Entries (`files[]` array length)** | **1,542** |
| Bytes | **523,936** |
| Lines | **12,455** |
| **SHA-256** | **`b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`** |

Entry breakdown: `tracked` **527** + `untracked` **1,014** + `venv-binary` **1** = **1,542**; the
1,542 recorded sizes sum to **30,602,759 B**, equal to `contents.total_bytes`.

## 2. File identity

| Property | Live |
|---|---|
| Path | `phase5-results/source-snapshot-final-s24/manifest.json` |
| Bytes / lines | **523,936 B / 12,455 lines** (single trailing newline, LF only, no CR) |
| SHA-256 | `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` |
| `manifest.sha256` sidecar | `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808  manifest.json` — **matches** |
| Git | tracked (`git ls-files --error-unmatch -- <path>` succeeds), clean (`git status --porcelain` on the snapshot dir = 0 lines); last commit `dfdef82` 2026-12-17T08:28:07Z |
| mtime / birth | `2026-12-17 07:51:15.202193275Z` / `2026-12-17 07:51:15.157193273Z` (written 45 ms after creation, after `captured_at_utc` 07:51:12Z and the drift check at 07:51:15Z) |
| Mode | 644 |

## 3. Entry count — how it is established

| Measure | Value |
|---|---:|
| `len(files)` | **1,542** |
| `contents.entry_count` | **1,542** |
| `origin` counts | tracked 527 · untracked 1,014 · venv-binary 1 |
| Distinct `path` values | 1,542 (no duplicates) |
| Distinct `snapshot_path` values | 1,542 |
| `snapshot_path` prefixes | `tree/` 1,541 + `native/` 1 |
| Sum of per-entry `size` | **30,602,759 B** = `contents.total_bytes` |
| Files physically present under `tree/` + `native/` | **1,541 + 1 = 1,542** |
| Extra files on disk not in the manifest | 0 |
| Missing files | 0 |

## 4. Header fields — cross-checked live

| Field | Manifest value | Live check | Result |
|---|---|---|:---:|
| `schema_version` | `1` | integer, as documented in the README | ✅ |
| `snapshot_id` | `p5-final-s24-20261217T075112Z-faa149c6` | embeds `captured_at_utc` (`20261217T075112Z`) and the identity prefix `faa149c6` | ✅ |
| `captured_at_utc` | `2026-12-17T07:51:12Z` | equals `git-info.txt:1` | ✅ |
| `identity_digest` | `faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88` | **recomputed** from the stated recipe (sha256 over sorted `path<TAB>sha256<LF>` lines of all entries) → identical | ✅ exact |
| `repo.root_at_capture` / `branch` | `/home/node/work/memdio` / `phase5-parity` | repo root and current branch match | ✅ |
| `repo.base_commit_HEAD` | `64fae9be3e4e729893fcbe87dc66d3e42e71062e` | `git cat-file -t` → `commit`; it is the capture-time HEAD (current HEAD is later, by design) | ✅ capture-time |
| `repo.tracked_count` | `527` | `git ls-tree -r --name-only 64fae9b` lists **527** paths, and the 527 `origin: tracked` manifest paths are **exactly** that set (0 missing, 0 extra) | ✅ exact |
| `repo.modified_tracked_count` | `24` | capture-time figure for tracked files captured with working-tree edits | ✅ capture-time |
| `repo.untracked_count_total` / `untracked_in_snapshot` | `1014` / `1014` | equals the `origin: untracked` count | ✅ |
| `contents` | `{1542, 527, 1014, 1, 30602759}` | equals the `files[]`-derived figures in §3 | ✅ |
| `include_policy` / `exclusions` | tracked-at-HEAD incl. working-tree edits; untracked non-ignored except the snapshot dir; native `.so` separately | consistent with the origin split and the `tree/`+`native/` layout; no `.git`, `.venv`, `target` or cache paths among the 1,542 entries | ✅ |
| `drift_check` | `checked_at_utc` `2026-12-17T07:51:15Z`; `live_drift_paths` `[]`; `membership_drift` `[]`; `head_stable`/`branch_stable` `true` | `checked_at_utc` equals the manifest mtime second; no drift recorded | ✅ capture-time |
| `native` | `snapshot_path native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so`, size **9,188,200**, sha256 `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5`, mode 0o755, plus ELF/ABI/dist-info/build-provenance blocks | the preserved `.so` is 9,188,200 B with the same sha256 (9,188,200 = 30,602,759 − 21,414,559 source bytes) | ✅ |

## 5. Independent reproduction

- **Snapshot self-check** (`python phase5-results/source-snapshot-final-s24/verify_snapshot.py`,
  default mode, writes nothing):
  `OK manifest.json sha256 b3944c7e…5808` · `OK identity_digest faa149c6…2e88` ·
  `OK snapshot p5-final-s24-20261217T075112Z-faa149c6: 1542/1542 files, 30602759 bytes` ·
  `RESULT: PASS`.
- **`git-info.txt`** repeats every headline figure identically: `captured_at_utc 07:51:12Z`,
  `branch phase5-parity`, `HEAD 64fae9b`, `tracked_files 527`, `modified_tracked_files 24`,
  `untracked_files_total 1014`, `untracked_files_in_snapshot 1014`, `entries 1542`,
  `identity_digest faa149c6…2e88`, `manifest_sha256 b3944c7e…5808`.
- **README** states the same: `Entries | 1542 (527 tracked, 24 modified, 1014 untracked, 1 native
  .so)`, `Total content bytes | 30602759`, `manifest.json sha256 | b3944c7e…5808`.

## 6. Notes (not defects)

- `origin: untracked` is a **capture-time** classification at HEAD `64fae9b`; some of those paths
  (e.g. `phase5-results/INDEX.md`) are tracked today. The manifest is frozen evidence and must not be
  re-read as current Git state.
- `repo.base_commit_HEAD` is the s24 capture HEAD; the live HEAD is `e1b9066`, which is expected
  after the s24 commit.
- An earlier report in this session
  (`plans/work-p5-snapshot-manifest-count-b-s26.md`) recorded the same figures. This report
  **re-measured them live** (file hash, JSON parse, identity recomputation, tree count, verifier run)
  rather than reusing that file's numbers; the agreement is real, not copied.

## 7. Read-only statement

Only this report was written. No source, evidence, plan or INDEX file was edited; no Git-mutating
command; no network call; no `pytest`, `cargo`, build or benchmark. Facts came from `ls`, `wc`,
`sha256sum`, `stat`, `cat`, `grep`, `find`, `git ls-files`, `git status`, `git log`, `git cat-file`,
`git ls-tree`, an in-memory `json`/`hashlib` recomputation with `.venv/bin/python`, and one
default-mode run of the snapshot's read-only verifier.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T15:23:09Z; manifest values are capture-time (2026-12-17T07:51Z).*