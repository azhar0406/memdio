# P5-C3-MANIFEST-ENTRIES-U-S26 — verify `c3-native-python-byte-parity*.txt` entries in the final-s24 manifest

**Task:** verify the `c3-native-python-byte-parity*.txt` entries in
`phase5-results/source-snapshot-final-s24/manifest.json` against live sha256 and size.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan or INDEX file was edited;
no Git-mutating command; no benchmark, build or test. The recorded pytest command was **not**
re-executed.
**Capture:** 2026-12-17T15:55:31Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Result

| Measure | Value |
|---|---:|
| Manifest entries matching `c3-native-python-byte-parity*.txt` | **3** |
| Live files checked (each entry: `path` + `snapshot_path`) | **6** |
| Size matches | **6 / 6** |
| SHA-256 matches | **6 / 6** |
| **Verdict** | **ALL MATCH — PASS** |
| Sum of the three entries' `size` fields | **12,043 B** (2,919 + 4,562 + 4,562) |

**Every `c3-native-python-byte-parity*.txt` manifest entry matches the live file at both its
repo-relative `path` and its `snapshot_path`, in size and SHA-256.** No mismatch, no missing file, no
extra entry.

## 2. The three matched entries

| # | `path` | `snapshot_path` | `origin` | `mode` | `size` | `sha256` | Live `path` | Live `snapshot_path` |
|---:|---|---|---|---|---:|---|---|---|
| 1 | `phase5-results/c3-native-python-byte-parity-s24.txt` | `tree/phase5-results/c3-native-python-byte-parity-s24.txt` | untracked | 0o644 | **2,919** | `30b2458797a0b1273d0fa9257989698c20172d88d80b47bf2de4c9b8cdfb5da8` | 2,919 ✔ / sha ✔ | 2,919 ✔ / sha ✔ |
| 2 | `phase5-results/c3-native-python-byte-parity.txt` | `tree/phase5-results/c3-native-python-byte-parity.txt` | untracked | 0o644 | **4,562** | `e4b223e60651416a420dccf5a3c2b9057361597433a87dbc54233789bf875711` | 4,562 ✔ / sha ✔ | 4,562 ✔ / sha ✔ |
| 3 | `phase5-results/source-snapshot-s24/tree/phase5-results/c3-native-python-byte-parity.txt` | `tree/phase5-results/source-snapshot-s24/tree/phase5-results/c3-native-python-byte-parity.txt` | untracked | 0o644 | **4,562** | `e4b223e60651416a420dccf5a3c2b9057361597433a87dbc54233789bf875711` | 4,562 ✔ / sha ✔ | 4,562 ✔ / sha ✔ |

Raw verification output (recomputed live with a streaming SHA-256 over each file):

```
--- entry 1  phase5-results/c3-native-python-byte-parity-s24.txt
  live path         : size=2919 OK  sha=30b2458797a0b127…fb5da8 OK
  live snapshot_path: size=2919 OK  sha=30b2458797a0b127…fb5da8 OK
--- entry 2  phase5-results/c3-native-python-byte-parity.txt
  live path         : size=4562 OK  sha=e4b223e60651416a…875711 OK
  live snapshot_path: size=4562 OK  sha=e4b223e60651416a…875711 OK
--- entry 3  phase5-results/source-snapshot-s24/tree/phase5-results/c3-native-python-byte-parity.txt
  live path         : size=4562 OK  sha=e4b223e60651416a…875711 OK
  live snapshot_path: size=4562 OK  sha=e4b223e60651416a…875711 OK
ALL LIVE MATCH MANIFEST: True
```

`snapshot_path` resolution: the manifest's `snapshot_path` values are relative to the snapshot
directory, so each was checked as
`phase5-results/source-snapshot-final-s24/<snapshot_path>`. All three resolve to existing files whose
size and SHA-256 equal the recorded values.

## 3. Why three entries, and which C3 variant is *not* in the manifest

The three entries are **not** three copies of one artifact — they cover the two snapshot-eligible C3
variants, plus the final freeze's verbatim re-inclusion of the s24 tree (which makes variant A appear
twice, as two distinct physical paths):

| Variant | File | Bytes | SHA-256 | In final-s24 manifest? | Why |
|---|---|---:|---|---|---|
| A | `phase5-results/c3-native-python-byte-parity.txt` | 4,562 | `e4b223e6…875711` | **yes — entries 2 and 3** | mtime `2026-12-17T03:46:03Z` predates both freezes; entry 3 is the s24-tree copy nested inside the final freeze |
| B | `phase5-results/c3-native-python-byte-parity-s24.txt` | 2,919 | `30b24587…b5da8` | **yes — entry 1** | written `06:52:39Z`, after the s24 freeze (04:34Z) but before the final one (07:51Z) |
| C | `phase5-results/c3-native-python-byte-parity-final-s24.txt` | 5,516 | `7dbc44e7…046ce75` | **no — 0 entries** | born `07:52:14.895Z`, **62 s after** the final capture `07:51:12Z`, so it is post-snapshot evidence |

Variant C's absence is a positive finding, not a gap: a case-insensitive scan of the manifest for
`c3-native-python-byte-parity` returns exactly the three entries above and the string
`final-s24` appears in **none** of them. This matches
`plans/work-p5-c123-recheck-s26.md:36` ("post-snapshot evidence, not a manifest entry") and
`plans/work-p5-c3-snapshot-copies-s-s26.md:17` ("Neither snapshot manifest … lists
`c3-native-python-byte-parity-final-s24.txt`") — both corroborated live.

## 4. Manifest self-integrity (context for trusting the comparison)

| Property | Value | Check |
|---|---|---|
| Path | `phase5-results/source-snapshot-final-s24/manifest.json` | — |
| Bytes / lines | **523,936** / **12,455** | — |
| SHA-256 | **`b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`** | matches `manifest.sha256` sidecar (`b3944c7e…435808  manifest.json`) |
| `schema_version` / `snapshot_id` | `1` / `p5-final-s24-20261217T075112Z-faa149c6` | — |
| `captured_at_utc` / drift check | `2026-12-17T07:51:12Z` / `2026-12-17T07:51:15Z`, `head_stable: true`, `live_drift_paths: []`, `membership_drift: []` | — |
| `contents.entry_count` | **1,542** | equals `len(files)` = 1,542 |
| `contents.total_bytes` | **30,602,759** | verifier confirms |
| `identity_digest` | `faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88` | **recomputed from `files[]`** (`sha256` over sorted `path\tsha256\n` lines) → identical |
| Snapshot verifier (`phase5-results/source-snapshot-final-s24/verify_snapshot.py`, read-only default) | `OK manifest.json sha256 b3944c7e…`, `OK identity_digest faa149c6…`, `OK … 1542/1542 files, 30602759 bytes`, **`RESULT: PASS`** | — |
| Snapshot directory dirty state | `git status --porcelain -- phase5-results/source-snapshot-final-s24` = **0 lines** | clean |

So the manifest used for the comparison is byte-intact, self-consistent and verified; the matched
sizes/hashes are therefore meaningful, not artifacts of a corrupted manifest.

## 5. Cross-check against the s24 (earlier) manifest

`phase5-results/source-snapshot-s24/manifest.json` — 691 entries, 211,935 B, sha256
`dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`, `captured_at_utc`
`2026-12-17T04:34:00Z` — has **1** C3 entry:

| `path` | `origin` | `size` | `sha256` | Live check |
|---|---|---:|---|---|
| `phase5-results/c3-native-python-byte-parity.txt` | untracked | 4,562 | `e4b223e6…875711` | size ✔ / sha ✔ (same file as final-manifest entry 2) |

This is the same physical file, and it is the *source* of final-manifest entry 3: the final freeze
copied the whole s24 tree verbatim, so that file is present in the final manifest once as its own path
(entry 2) and once as the nested s24-tree path (entry 3). That is legitimate double-accounting of two
distinct paths, not a duplicated or conflicting record.

## 6. Notes and cautions

- **`origin: untracked` is historical.** It is the capture-time classification. All three files — and
  variant C — are **tracked and clean today** (committed by `dfdef82`, 2026-12-17T08:28:07Z); earlier
  verification in `plans/work-p5-c3-evidence-copies-u-s26.md` recorded `git status --porcelain` = 0
  lines for all seven C3 files. Reading `origin` as current state would be wrong.
- **`mode: "0o644"`** is recorded on all three entries and matches the live filesystem mode.
- **No per-entry mtime is recorded** in the manifest (`files[]` keys are `path`, `snapshot_path`,
  `origin`, `size`, `sha256`, `mode` only), so verification is necessarily size + hash, as the task
  asks.
- **Prefix breadth:** the glob `c3-native-python-byte-parity*.txt` spans three distinct base names
  (A, B, C); "3 entries" counts manifest records, not copies of a single artifact. See §3.
- **INDEX:** `phase5-results/INDEX.md:13` lists `c3-native-python-byte-parity.txt` as `PRESENT` and
  `:61` asserts its evidence header fields; neither the extra manifest entries nor the snapshot
  copies are enumerated there. Observation only — no edit made.

## 7. Scope and method

- Commands (all read-only): `.venv/bin/python` in-memory JSON load of both manifests plus streaming
  `hashlib.sha256` over each referenced file, `os.path.getsize`, `fnmatch` filtering on basename,
  `sha256sum`, `wc -l -c`, `grep`, `git status --porcelain -- …`, `git rev-parse HEAD`, and the
  snapshot's own `verify_snapshot.py` in its default read-only mode.
- Scope is the live worktree at HEAD `e1b9066`; no external archives or backups were consulted.
- No `pytest`, no `cargo`, no build, no benchmark, no network call; nothing was re-executed to
  regenerate evidence.

## 8. Read-only statement

Only this report was written. No source, evidence, plan or INDEX file was edited; no Git-mutating
command; the manifest, its sidecar and the six referenced files (plus the s24 manifest) were read
only.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T15:55:31Z; sizes/hashes are capture-time.*