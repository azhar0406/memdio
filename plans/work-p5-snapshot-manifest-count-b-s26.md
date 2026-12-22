# P5-SNAPSHOT-MANIFEST-COUNT-B-S26 — entry count and header fields of the s24 snapshot manifest

**Task:** count the entries and verify the header fields of
`phase5-results/source-snapshot-final-s24/manifest.json`, live and read-only.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan or INDEX file was
edited; no Git-mutating command; no benchmark, build or test. The snapshot's own verifier was run in
its default read-only mode (it only re-hashes preserved copies) and the 1,542 copies were also
re-hashed independently in memory.
**Capture:** 2026-12-17T14:59:30Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Verdict: 1,542 entries; every header field verifies live.** The manifest's own counts
(`entry_count 1542`, `tracked 527`, `untracked 1014`, `venv_binary 1`, `total_bytes 30602759`) match
the `files[]` array, the live snapshot tree and the `git-info.txt` summary; the identity digest
recomputes exactly; and all 1,542 preserved copies match their recorded size and sha256 with no extra
files.

---

## 1. Manifest identity

| Property | Live |
|---|---|
| Path | `phase5-results/source-snapshot-final-s24/manifest.json` |
| Bytes / lines | **523,936 B / 12,455 lines** |
| SHA-256 | `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` |
| `manifest.sha256` file | `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808  manifest.json` — **matches** |
| Git | tracked, clean (`git status --porcelain` on the snapshot dir = 0 lines); last commit `dfdef82` 2026-12-17T08:28:07Z |
| mtime | `2026-12-17 07:51:15.202193275Z` (written at the end of the capture, after `captured_at_utc` 07:51:12Z and the drift check at 07:51:15Z) |

## 2. Entry count — 1,542

| Measure | Value |
|---|---:|
| `files[]` array length | **1,542** |
| `contents.entry_count` | **1,542** |
| `origin` breakdown | `tracked` **527**, `untracked` **1,014**, `venv-binary` **1** (527 + 1,014 + 1 = 1,542) |
| Distinct `path` values | 1,542 (no duplicates) |
| Distinct `snapshot_path` values | 1,542 |
| `snapshot_path` prefixes | `tree/` **1,541** + `native/` **1** |
| Sum of `size` over `files[]` | **30,602,759 B** = `contents.total_bytes` |
| Entries physically present under `tree/`+`native/` | 1,542 / 1,542 |
| Extra files not in the manifest | **0** |
| Recorded sizes / sha256 mismatches | **0 size, 0 sha** (every copy re-hashed in memory) |

The 1,541 `tree/` entries plus the single `native/` `.so` (9,188,200 B) account for the 30,602,759
bytes exactly: 21,414,559 B of source copies + 9,188,200 B native.

## 3. Header fields — verified

| Field | Manifest value | Live check | Result |
|---|---|---|:---:|
| `schema_version` | `1` | present and integer | ✅ |
| `snapshot_id` | `p5-final-s24-20261217T075112Z-faa149c6` | encodes `captured_at_utc` (`20261217T075112Z`) and the first 8 hex of the identity digest (`faa149c6`) — both consistent | ✅ |
| `identity_digest` | `faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88` | **recomputed** per `identity_recipe` (sha256 over sorted `path<TAB>sha256<LF>` lines of all 1,542 entries) → identical | ✅ exact |
| `identity_recipe` | "sha256 over sorted lines `'<repo-relative path>\t<file sha256>\n'` for every entry in `files[]` (native binary included)" | the recomputation uses exactly this recipe and reproduces the digest | ✅ |
| `captured_at_utc` | `2026-12-17T07:51:12Z` | equals `git-info.txt:1`; manifest written 07:51:15Z (after capture) | ✅ |
| `repo.root_at_capture` | `/home/node/work/memdio` | repo root is this directory | ✅ |
| `repo.branch` | `phase5-parity` | current branch is `phase5-parity` | ✅ |
| `repo.base_commit_HEAD` | `64fae9be3e4e729893fcbe87dc66d3e42e71062e` | a real commit (`git cat-file -t` → `commit`); it is the capture-time HEAD, not the current `e1b9066` (by design) | ✅ |
| `repo.tracked_count` | `527` | `git ls-tree -r --name-only 64fae9b` lists **527** files, and the 527 `origin: tracked` manifest paths are **exactly** that set (0 missing, 0 extra) | ✅ exact |
| `repo.modified_tracked_count` | `24` | 24 tracked files were captured with working-tree edits rather than HEAD blobs — a capture-time figure, internally consistent with the mixed `tracked` origin | ✅ (capture-time) |
| `repo.untracked_count_total` / `untracked_in_snapshot` | `1014` / `1014` | matches `origin: untracked` count | ✅ |
| `contents` | `{1542, 527, 1014, 1, 30602759}` | equals the `files[]`-derived figures in §2 | ✅ |
| `include_policy` | tracked-at-HEAD files incl. working-tree edits; untracked non-ignored files except the snapshot dir; native `.so` under `native/` | consistent with the origin breakdown and the `tree/`+`native/` layout | ✅ |
| `exclusions` | `.git/`, `.venv/` (native `.so` preserved separately), `target/`, caches, `__pycache__`, `node_modules/`, `.cao-tasks/`, git-ignored files | live: no `.git`, `.venv`, `target` or cache paths appear among the 1,542 entries; `.so` is only under `native/` | ✅ |
| `drift_check.checked_at_utc` | `2026-12-17T07:51:15Z` | equals the manifest mtime second | ✅ |
| `drift_check.live_drift_paths` / `membership_drift` | `[]` / `[]` | no drift recorded; the preserved copies verify today (below) | ✅ |
| `drift_check.head_stable` / `branch_stable` | `true` / `true` | HEAD/branch were `64fae9b`/`phase5-parity` at capture; current HEAD is later, which is expected after the s24 commit | ✅ (capture-time) |
| `native` block | repo path, `snapshot_path native/…so`, size 9,188,200, sha256 `d70bd1e9…f6a5`, mode 0o755, mtime 07:47:33Z, ELF/build-ID `142fc95a…1da6`, 5 `NEEDED` libs, 81 undefined CPython symbols, ABI cp311, dist-info, build provenance | preserved `.so` = 9,188,200 B, sha256 `d70bd1e9…f6a5`, mtime `2026-12-17T07:47:33.473Z`; build inputs (8 hashes) equal live files; the same values appear in the C2/C12 evidence headers | ✅ |
| `files[]` per-entry schema | `path`, `snapshot_path`, `origin`, `size`, `sha256`, `mode` | every entry carries all six keys | ✅ |

## 4. Independent reproduction

Two independent read-only checks agree with the manifest:

1. **Snapshot self-verification** (`python phase5-results/source-snapshot-final-s24/verify_snapshot.py`,
   default mode, writes nothing):
   `OK manifest.json sha256 b3944c7e…5808` · `OK identity_digest faa149c6…2e88` ·
   `OK snapshot p5-final-s24-20261217T075112Z-faa149c6: 1542/1542 files, 30602759 bytes` ·
   `RESULT: PASS`.
2. **Independent in-memory re-hash** of all 1,542 copies (this report): 0 missing, 0 size
   mismatches, 0 sha256 mismatches, 0 extra files, identity digest reproduced.

`git-info.txt` cross-checks: `captured_at_utc 07:51:12Z`, `branch phase5-parity`, `HEAD 64fae9b`,
`tracked_files 527`, `modified_tracked_files 24`, `untracked_files_total 1014`,
`untracked_files_in_snapshot 1014`, `entries 1542`, `identity_digest faa149c6…2e88`,
`manifest_sha256 b3944c7e…5808` — all identical to the manifest.

## 5. Notes (not defects)

- `origin: untracked` is a **capture-time** classification at HEAD `64fae9b`. For example
  `phase5-results/INDEX.md` is listed as `untracked` and is tracked today (committed in `dfdef82`);
  the manifest is frozen evidence and should not be re-read as current Git state.
- `repo.base_commit_HEAD 64fae9b` is the s24 capture-time HEAD; the live HEAD is `e1b9066`. The
  manifest's `drift_check` explicitly asserts HEAD/branch stability only at capture time.
- The C2 evidence header (`phase5-results/c2-byte-parity-final-s24.txt:10–14`) restates these same
  figures (`manifest.json sha256 b3944c7e…`, `manifest.sha256 matches: True`, identity
  `faa149c6…`, `entries: 1542 (527 tracked, 1014 untracked, 1 native .so), total_bytes=30602759`,
  `RESULT: PASS`) and is confirmed by this check.

## 6. Read-only statement

Only this report was written. No source, evidence, plan or INDEX file was edited; no Git-mutating
command; no network call; no `pytest`, `cargo`, build or benchmark. Facts came from `ls`, `wc`,
`sha256sum`, `stat`, `cat`, `grep`, `git ls-files`, `git status`, `git log`, `git ls-tree`,
`git cat-file`, an in-memory `json`/`hashlib`/`os.walk` recomputation of all 1,542 entries with
`.venv/bin/python`, and one default-mode run of the snapshot's read-only verifier.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T14:59:30Z; manifest values are capture-time (2026-12-17T07:51Z).*