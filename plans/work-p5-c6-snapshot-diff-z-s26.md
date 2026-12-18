# P5-C6-SNAPSHOT-DIFF-Z-S26 — C6 evidence compared across every snapshot tree

**Task:** compare the snapshot copies of the C6 evidence across all trees and list sizes + SHA-256.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan or INDEX file was edited;
no Git-mutating command; no benchmark, build or test run. The recorded pytest command was **not**
re-executed.
**Capture:** 2026-12-17T16:08:28Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Result

| Measure | Value |
|---|---:|
| Distinct C6 evidence variants | **1** |
| Files carrying it (excluding `.git/`) | **2** |
| — working-tree primary | **1** |
| — snapshot copies **across all trees** | **1** (final-s24 tree only) |
| Copies in `source-snapshot-s24/tree` | **0** |
| Copies in the nested `final-s24/tree/…/source-snapshot-s24/tree` layer | **0** |
| Copies that differ from the primary in size or hash | **0** |
| Combined bytes (primary + copy) | **3,790** (1,895 × 2) |

The evidence is present in **two** trees only — the live working tree and
`source-snapshot-final-s24/tree/` — and those two files are byte-identical. It is **absent** from the
earlier `source-snapshot-s24` tree and from the final freeze's nested re-inclusion of that tree.

## 2. Per-tree comparison

| Tree | Expected path | Present? | Bytes | SHA-256 |
|---|---|:---:|---:|---|
| Working tree (primary) | `phase5-results/c6-loader-pipeline-parity-s24.txt` | **yes** | **1,895** | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` |
| `source-snapshot-s24` (04:34Z freeze) | `phase5-results/source-snapshot-s24/tree/phase5-results/c6-loader-pipeline-parity-s24.txt` | **no** | — | — |
| `source-snapshot-final-s24` (07:51Z freeze) | `phase5-results/source-snapshot-final-s24/tree/phase5-results/c6-loader-pipeline-parity-s24.txt` | **yes** | **1,895** | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` |
| Nested s24 tree **inside** the final freeze | `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c6-loader-pipeline-parity-s24.txt` | **no** | — | — |
| `source-snapshot-final-s24/manifest.json` `files[]` (1,542 entries) | entry `phase5-results/c6-loader-pipeline-parity-s24.txt` | **yes** | 1,895 | `f157e654…c08c0` (matches) |
| `source-snapshot-s24/manifest.json` `files[]` (691 entries) | any `c6-loader-pipeline-parity` entry | **no** (0 hits) | — | — |

The s24 tree does contain the project's **plan** documents with `c6` in their names
(`source-snapshot-s24/tree/plans/phase5-c6-slow-path.md`, `…/phase6-c6-checker-fix-prep-s23.md`,
`…/review-phase6-c6-checker-fix-prep-s23.md`, `…/work-phase6-c6-test-matrix-s23.md`), but **no** C6
evidence file. Recursion into either tree therefore yields exactly one copy of the evidence.

## 3. The two files, side by side

| Property | Primary (working tree) | Snapshot copy (final-s24 tree) |
|---|---|---|
| Path | `phase5-results/c6-loader-pipeline-parity-s24.txt` | `phase5-results/source-snapshot-final-s24/tree/phase5-results/c6-loader-pipeline-parity-s24.txt` |
| **Bytes** | **1,895** | **1,895** |
| **Lines (`wc -l`)** | **24** | **24** |
| **SHA-256** | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` |
| MD5 | `140b6bb03f8a8aab708af917bb0e6b9a` | `140b6bb03f8a8aab708af917bb0e6b9a` |
| **`cmp` result** | — | **byte-identical** (no difference) |
| Encoding | ASCII, LF only, 0 CR, 0 tabs, trailing newline present | identical |
| Mode | 644 | 644 |
| Git | tracked, clean | tracked, clean |
| mtime | `2026-12-17 07:15:00.089089558Z` | `2026-12-17 07:15:00.089089558Z` (**preserved**) |
| birth | `2026-12-17 07:15:00.088089558Z` | **`2026-12-17 07:51:13.167497649Z`** (the freeze wrote it) |

## 4. Why one copy, and why it sits in the *final* tree only

| Event | UTC | Delta to the evidence |
|---|---|---|
| `source-snapshot-s24` `captured_at_utc` | `2026-12-17T04:34:00Z` | evidence written **2 h 41 min later** |
| **evidence written (primary mtime/birth)** | **`2026-12-17T07:15:00.088–.089Z`** | — |
| `source-snapshot-final-s24` `captured_at_utc` | `2026-12-17T07:51:12Z` | evidence written **36 min 12 s earlier** |
| copy birth | `2026-12-17T07:51:13.167Z` | inside the final freeze |

The file postdates the s24 freeze (so it cannot be in that tree or that manifest) and predates the
final freeze (so it is in that tree and manifest exactly once). Because the nested layer only
re-includes files that existed at 04:34Z, no nested copy exists — unlike the C11 and C16 evidence,
which each have a third, nested copy. This is the same timing rule already documented for
`c5-codec-determinism-s24.txt` (one copy), `c7-optout-leg-s24.txt` (one copy) and
`c2/c3 …-final-s24.txt` (zero copies).

## 5. Content comparison (both files, same bytes)

Because `cmp` reports no difference, every content fact below holds for **both** files:
24 newline-terminated lines, 1,871 bytes of line content + 24 newlines = **1,895**.

| Lines | Content | Bytes |
|---|---|---:|
| `:1–:3` | banner (`=====` ×80) / `Criterion 6 evidence: loader pipeline parity passes in required native parity mode` / banner | 80 / 82 / 80 |
| `:4` | `Command                  : MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py` | 117 |
| `:5` | `Working directory        : /home/node/work/memdio` | 49 |
| `:6–:7` | `UTC start                : 2026-12-17T07:14:38Z` / `UTC end                  : 2026-12-17T07:14:50Z` | 47 / 47 |
| `:8` | `HEAD                     : 64fae9be3e4e729893fcbe87dc66d3e42e71062e` | 67 |
| `:9` | `Snapshot manifest sha256 : dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` | 91 |
| `:10–:13` | `Python … 3.11.2` / `Pytest … 9.2.0` / `Host OS … Debian GNU/Linux 12 (bookworm)` / `Host/uname … Linux a7yr9xquq7 7.0.0-38-generic …` | 40 / 39 / 57 / 137 |
| `:14` | blank | 0 |
| `:15–:18` | `FULL TEST OUTPUT` banner, pytest_asyncio deprecation warning (2 wrapped lines), `warnings.warn(…)` | 76 / 185 / 369 / 76 |
| `:19–:20` | `............` + `[100%]` / **`12 passed in 11.59s`** | 79 / 19 |
| `:21–:22` | `END FULL TEST OUTPUT` banner / blank | 76 / 0 |
| `:23` | **`Exit code: 0`** | 12 |
| `:24` | `Skip/failure check       : 0 skipped, 0 failed` | 46 |

Per-line lengths in order:
`80, 82, 80, 117, 49, 47, 47, 67, 91, 40, 39, 57, 137, 0, 76, 185, 369, 76, 79, 19, 76, 0, 12, 46`
→ sum **1,871**; + 24 newlines = **1,895** ✅.

**Recorded-provenance note.** `:9` cites manifest sha `dbaf5a1d…a5cd91`, which is the **s24** manifest,
not the final-s24 manifest `b3944c7e…435808` — the same pattern as the C7, C10 and C11 evidence, where
the artifact names the snapshot that existed when it ran. `:8` records HEAD `64fae9b` while live HEAD is
`e1b9066`. Both files reproduce those recorded values identically; they are statements *inside* the
evidence, not differences *between* the copies.

**Test-count cross-check (no execution).** `:20`/`:24` record `12 passed … 0 skipped, 0 failed`. A live
`grep -c '^def test_' tests/test_loader_pipeline_parity.py` returns **12**, so the recorded count still
matches the test file's top-level test count (`tests/test_loader_pipeline_parity.py`, 18,049 B, sha
`ce94813c…76d0`, mtime `2026-12-17T03:27:39Z`, i.e. earlier than the 07:14Z run). By contrast
`phase5-results/local-evidence.md:160` still records **11** — stale against both the evidence and the
live file.

## 6. Manifest record (final-s24)

```json
{"path": "phase5-results/c6-loader-pipeline-parity-s24.txt",
 "snapshot_path": "tree/phase5-results/c6-loader-pipeline-parity-s24.txt",
 "origin": "untracked",
 "size": 1895,
 "sha256": "f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0",
 "mode": "0o644"}
```

`snapshot_path` resolves exactly to the copy in §3, and its size/hash/mode match. `origin: untracked` is
the **capture-time** class; both files are tracked today (committed by `dfdef82`). The s24 manifest has
no C6 evidence entry at all, consistent with §4.

## 7. Cross-checks against other documents

| Document | Claim | Live result |
|---|---|---|
| `plans/work-p5-c6-snapshot-copy-s-s26.md` | "One snapshot copy … in the final s24 snapshot … 1,895 / `f157e654…`" | ✅ matches |
| `plans/work-p5-c6-files-s26.md:23,33` | copy present, 1,895 B, `f157e654…`, `cmp` identical; manifest entry matches | ✅ matches |
| `plans/work-p5-c6-evidence-exist-s26.md:75–76` | 2 copies outside `.git` (live + final-s24 tree), both 24 lines / 1,895 B; one manifest entry | ✅ matches |
| `plans/review-work-p5-c6-loader-header-s26.md:9` | 24 lines / 1,895 B / `f157e654…`, tracked clean, final-s24 copy byte-identical | ✅ matches |
| `plans/work-p5-c6-evidence-tail-r-s26.md:50` | one byte-identical copy at the final-s24 tree path | ✅ matches |
| `plans/work-p5-c2-c6-test-hashes-s26.md:16,27` | 1,895 B / `f157e654…` / "yes, identical"; records 12 passed, exits 0 | ✅ matches (live test count also 12) |
| `phase5-results/local-evidence.md:160` | `tests/test_loader_pipeline_parity.py` → **11** | ⚠ **stale** — evidence `:20` says 12 passed and live `^def test_` = 12. Observation only, no edit |

## 8. Scope and method

- Commands (all read-only): `find . -path ./.git -prune -o -name '*loader-pipeline*' -print`,
  `find phase5-results -name '*c6*'`, explicit `[ -e … ]` presence tests for the s24-tree and nested
  paths, `ls -l`, `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `cmp`, `head`, `tail`, `grep -c`,
  `git ls-files --error-unmatch -- …`, `git status --porcelain -- …`, `git rev-parse HEAD`, plus
  in-memory byte/line analysis and `json` scans of both manifests with `.venv/bin/python`.
- Scope is the live worktree at HEAD `e1b9066`; no external archives or backups were consulted.
- No `pytest`, no `cargo`, no build, no benchmark, no network call; the recorded pytest run was not
  re-executed (the live test count came from a `grep -c` of `^def test_`, not from collection).

## 9. Read-only statement

Only this report was written. No source, evidence, plan or INDEX file was edited; no Git-mutating
command; the primary and its copy were read only. The instance name appearing inside the quoted
`Host/uname` content (`a7yr9xquq7`) was read as text only — that instance was never accessed.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T16:08:28Z; sizes/hashes are capture-time.*