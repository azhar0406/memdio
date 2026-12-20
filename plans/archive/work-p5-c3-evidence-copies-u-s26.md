# P5-C3-EVIDENCE-COPIES-U-S26 — every copy of the C3 byte-parity evidence variants

**Task:** locate all copies of the `c3-native-python-byte-parity*` evidence variants and record their
sizes, SHA-256 values and paths.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan or INDEX file was edited;
no Git-mutating command; no benchmark, build or test. The recorded pytest command was **not**
re-executed.
**Capture:** 2026-12-17T15:51:25Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Result

**Three distinct C3 evidence variants** (different content, not copies of each other), **7 files in
total = 3 primaries + 4 snapshot copies**.

| Variant | Bytes | Lines | SHA-256 | Primary | Copies | Files | Bytes (all files) |
|---|---:|---:|---|---:|---:|---:|---:|
| A — `c3-native-python-byte-parity.txt` | 4,562 | 71 | `e4b223e60651416a420dccf5a3c2b9057361597433a87dbc54233789bf875711` | 1 | **3** | 4 | 18,248 |
| B — `c3-native-python-byte-parity-s24.txt` | 2,919 | 30 | `30b2458797a0b1273d0fa9257989698c20172d88d80b47bf2de4c9b8cdfb5da8` | 1 | **1** | 2 | 5,838 |
| C — `c3-native-python-byte-parity-final-s24.txt` | 5,516 | 73 | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` | 1 | **0** | 1 | 5,516 |
| **total** | | | | **3** | **4** | **7** | **29,602** |

All seven files are **tracked and clean** (`git status --porcelain` = 0 lines each); every copy is
byte-identical to its own variant's primary (`cmp` confirms 4 of 4).

## 2. Full path inventory

| # | Path | Variant | Bytes | Lines | SHA-256 | Role |
|---:|---|---|---:|---:|---|---|
| 1 | `phase5-results/c3-native-python-byte-parity.txt` | A | 4,562 | 71 | `e4b223e6…875711` | primary |
| 2 | `phase5-results/source-snapshot-s24/tree/phase5-results/c3-native-python-byte-parity.txt` | A | 4,562 | 71 | `e4b223e6…875711` | copy (s24 freeze) |
| 3 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/c3-native-python-byte-parity.txt` | A | 4,562 | 71 | `e4b223e6…875711` | copy (final-s24 freeze) |
| 4 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c3-native-python-byte-parity.txt` | A | 4,562 | 71 | `e4b223e6…875711` | copy (nested s24 tree inside final freeze) |
| 5 | `phase5-results/c3-native-python-byte-parity-s24.txt` | B | 2,919 | 30 | `30b24587…b5da8` | primary |
| 6 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/c3-native-python-byte-parity-s24.txt` | B | 2,919 | 30 | `30b24587…b5da8` | copy (final-s24 freeze) |
| 7 | `phase5-results/c3-native-python-byte-parity-final-s24.txt` | C | 5,516 | 73 | `7dbc44e7…046ce75` | primary — **no copy** |

MD5 values: A `9f73e2a78afe2cff79fa315c0ab962d1` (4 files), B `02ea6a1ef17b5694829d5d81a7276f25`
(2 files), C `1af5cd8a9b120ced37d4ce5dde9810a1` (1 file). Mode 644 for all.

## 3. Per-variant detail (content + timing explain the copy counts)

### Variant A — `c3-native-python-byte-parity.txt` (4,562 B, 71 lines) — 3 copies

| Property | Value |
|---|---|
| Birth / mtime | `2026-12-16 18:48:50.017Z` / `2026-12-17 03:46:03.854Z` (created then rewritten in place) |
| Header | `Native/Python byte parity with the native extension required.` / `Criterion 3 (plans/phase5-exit-criteria.md):` / exact command at `:8–9` |
| Tail | `… 11 passed, 0 failed => PASS.` plus a pairing note naming `c8-red-leg-scratch-venv.txt` as the independent negative leg |
| Copies | s24-tree ✓, final-s24-tree ✓, nested-s24-inside-final ✓ (3) |
| Copy births | `04:34:00.506Z` (s24 freeze), `07:51:13.164Z` (final tree), `07:51:13.499Z` (nested) — mtime preserved at `03:46:03.854Z` |

Its mtime (03:46Z) predates **both** freezes (04:34Z and 07:51Z), so it was eligible for both.

### Variant B — `c3-native-python-byte-parity-s24.txt` (2,919 B, 30 lines) — 1 copy

| Property | Value |
|---|---|
| Birth / mtime | `2026-12-17 06:52:39.533Z` / `06:52:39.533Z` (single write) |
| Header | banner + `Criterion 3 evidence: 3. Native Python/Rust byte parity passes (MEMDIO_PARITY_REQUIRE=1)`, `Command`, `Working dir`, `Host`, `UTC : 2026-12-17T06:51Z`, `HEAD 64fae9b` |
| Tail | `EXIT CODE: 0`, `RESULT: PASS - 11 passed, 0 failed, 0 skipped, 0 errors.` |
| Copies | final-s24-tree ✓ only (1) |
| Copy birth / mtime | `2026-12-17 07:51:13.162Z` / preserved `06:52:39.533Z` |

Written 06:52Z — **after** the s24 freeze (04:34Z) but **before** the final freeze (07:51Z), which is
exactly why it has one copy and not three.

### Variant C — `c3-native-python-byte-parity-final-s24.txt` (5,516 B, 73 lines) — 0 copies

| Property | Value |
|---|---|
| Birth / mtime | `2026-12-17 07:52:14.895Z` / `07:52:14.896Z` (single write) |
| Header | `# CRITERION 3 — NATIVE-REQUIRED PYTHON BYTE-PARITY / AUTHORITY / ECC PYTEST (FINAL FREEZE s24)`, `# Repo`, `# Branch`, `# HEAD 64fae9b`, `# Host`, `# OS Debian 12`, `# UTC evidence header captured: 2026-12-17T07:52:14Z`, `# Frozen snapshot: phase5-results/source-snapshot-final-s24` |
| Tail | `VERIFY SUMMARY: run 1: exit code 0; output_bytes=793`, `C3-VERDICT=PASS` |
| Copies | **none** |

The file was created at **07:52:14Z**, i.e. **62 s after** the final snapshot's `captured_at_utc`
07:51:12Z (drift check 07:51:15Z). It therefore could not be copied into that freeze and is not in the
s24 freeze either (created ~3 h 18 min later). This is the same post-snapshot pattern already
recorded for `c2-byte-parity-final-s24.txt`; the file is tracked and clean, but **not
snapshot-pinned**.

## 4. Manifest coverage

`source-snapshot-final-s24/manifest.json` (1,542 entries, captured 07:51:12Z) — **3** C3 entries:

| `path` | `snapshot_path` | `origin` | `size` | `sha256` |
|---|---|---|---:|---|
| `phase5-results/c3-native-python-byte-parity-s24.txt` | `tree/phase5-results/c3-native-python-byte-parity-s24.txt` | untracked | 2,919 | `30b24587…b5da8` |
| `phase5-results/c3-native-python-byte-parity.txt` | `tree/phase5-results/c3-native-python-byte-parity.txt` | untracked | 4,562 | `e4b223e6…875711` |
| `phase5-results/source-snapshot-s24/tree/phase5-results/c3-native-python-byte-parity.txt` | `tree/phase5-results/source-snapshot-s24/tree/phase5-results/c3-native-python-byte-parity.txt` | untracked | 4,562 | `e4b223e6…875711` |

`source-snapshot-s24/manifest.json` (691 entries, captured 04:34:00Z) — **1** C3 entry
(`phase5-results/c3-native-python-byte-parity.txt` → `tree/phase5-results/c3-native-python-byte-parity.txt`,
4,562 B, same hash).

So **all 4 copies are manifest-backed** with matching size and hash, and the uncopied variant C is
absent from both manifests — consistent with §3. `origin: untracked` is the capture-time class; every
file is tracked today (committed by `dfdef82`), so the field is historical.

## 5. Content relationship between the variants (why 3, not 1 + 2 copies)

The three variants are **different documents recording the same criterion-3 command**, not copies:

| Variant | Style | Run context |
|---|---|---|
| A | narrative (`Native/Python byte parity with the native extension required.`), full pytest output | regenerated against the current source state per `plans/work-p5-c3-rerun-s23.md`; pairing note points at the c8 red leg |
| B | banner + labelled fields (`Command`, `Working dir`, `Host`, `UTC`, `HEAD`), short output | session-24 run at `2026-12-17T06:51Z`, HEAD `64fae9b`, `RESULT: PASS - 11 passed` |
| C | `#`-comment header, "FINAL FREEZE s24" heading, `C3-VERDICT=PASS` + verify summary | final-freeze capture at `2026-12-17T07:52:14Z`, explicitly naming `source-snapshot-final-s24` |

The three are also cited as distinct artifacts in
`plans/work-p5-c10-c11-status-recheck-fix-s24.md:131,139` ("final frozen state; earlier
`c3-native-python-byte-parity-s24.txt` (pre-freeze) and `c3-native-python-byte-parity.txt`") and their
sizes (2,919 / 5,516 B) appear in `plans/phase5-c16-truncation-companion-draft-fix-s24.md:390`.
Therefore "copies of the variants" = 4 snapshot copies; a count of 7 must not be read as 7 copies.

## 6. Corroboration and cautions

- `plans/review-p5-c3-final-evidence-s24.md:10` records variant C as 5,516 B, sha `7dbc44e7…`, mtime
  07:52:14Z — matches live.
- `plans/review-work-p5-c123-recheck-s26.md:12` records 5,516 B / `7dbc44e7…` for the same file —
  matches live.
- **Caution on counting:** `find phase5-results -maxdepth 1 -name 'c3*'` sees the 3 primaries only and
  would miss all 4 copies; the prefix match `c3-native-python-byte-parity*` also matches three
  different base names, so a single "copies" count is only meaningful per variant (§1).
- **INDEX observation:** `phase5-results/INDEX.md:13` names
  `c3-native-python-byte-parity.txt` + `ci/<run-id>/native-byte-parity-py3<minor>-<os>.log` as
  `PRESENT`; the snapshot copies are not listed anywhere in that INDEX. No edit made.
- No copy of any variant exists outside `phase5-results/` (repo-wide `find`, excluding `.git/`, returns
  exactly the 7 paths in §2).

## 7. Scope and method

- Commands (all read-only): `find . -path ./.git -prune -o -name '*c3-native-python-byte-parity*'
  -print`, `ls -l`, `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `cmp` (4 checks), `head`, `tail`,
  `grep`, `git ls-files --error-unmatch -- …`, `git status --porcelain -- …`, `git log`, plus
  in-memory `json` scans of both manifests with `.venv/bin/python`.
- Scope is the live worktree at HEAD `e1b9066`; no external archives or backups were consulted.
- No `pytest`, no `cargo`, no build, no benchmark, no network call.

## 8. Read-only statement

Only this report was written. No source, evidence, plan or INDEX file was edited; no Git-mutating
command; all seven files were read only.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T15:51:25Z; sizes/hashes are capture-time.*