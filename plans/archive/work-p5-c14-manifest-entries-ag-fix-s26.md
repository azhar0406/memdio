# P5-C14-MANIFEST-ENTRIES-AG-S26 — `c14-phase4-schema-fixture.json` entries in the final-s24 manifest vs live SHA-256 and size

**Task:** verify that the `c14-phase4-schema-fixture.json` entries in the final-s24 manifest
(`phase5-results/source-snapshot-final-s24/manifest.json`) match the live SHA-256 and size.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan, review or INDEX file was
edited; no Git-mutating command; no benchmark, build or test suite; no network call.
**Capture:** **2026-12-17T16:39Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 0. Bottom line

**PASS — no drift.** The final-s24 manifest contains exactly **two** entries for
`c14-phase4-schema-fixture.json`. Both record **size 9,403 B** and SHA-256
`8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`. Each entry resolves to **two live
files** — its repository `path` and its `snapshot_path` under the snapshot root — and **all four files
are byte-identical** at that size and hash, with mode `0o644`, and with a line count of **275 newline characters** (`wc -l` reports 275; Python `splitlines()` reports **276 logical lines** — none of the four copies ends in a trailing LF, so the final line is unterminated). No missing file, no size
mismatch, no hash mismatch.

## 1. The two manifest entries (verbatim JSON)

```json
{"path": "phase5-results/c14-phase4-schema-fixture.json", "snapshot_path": "tree/phase5-results/c14-phase4-schema-fixture.json", "origin": "untracked", "size": 9403, "sha256": "8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb", "mode": "0o644"}
{"path": "phase5-results/source-snapshot-s24/tree/phase5-results/c14-phase4-schema-fixture.json", "snapshot_path": "tree/phase5-results/source-snapshot-s24/tree/phase5-results/c14-phase4-schema-fixture.json", "origin": "untracked", "size": 9403, "sha256": "8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb", "mode": "0o644"}
```

Entry 1 is the canonical evidence file; entry 2 is the copy embedded under the s24 snapshot tree
(a snapshot-of-a-snapshot path). Both carry the same recorded size/hash/origin/mode.

## 2. Live comparison matrix (2 entries × 2 files each)

| # | Manifest path | `size` | Live size | `sha256` | Live SHA-256 | Newlines (logical) | Mode | Match |
|---:|---|---:|---:|---|---|---:|---|:---:|
| 1a | `phase5-results/c14-phase4-schema-fixture.json` (repo path) | 9,403 | **9,403** | `8828a0f0…defcb` | **`8828a0f0…defcb`** | 275 / 276 | `0o644` | ✅ |
| 1b | `tree/phase5-results/c14-phase4-schema-fixture.json` (snapshot) | 9,403 | **9,403** | `8828a0f0…defcb` | **`8828a0f0…defcb`** | 275 / 276 | `0o644` | ✅ |
| 2a | `phase5-results/source-snapshot-s24/tree/phase5-results/c14-phase4-schema-fixture.json` (repo path) | 9,403 | **9,403** | `8828a0f0…defcb` | **`8828a0f0…defcb`** | 275 / 276 | `0o644` | ✅ |
| 2b | `tree/phase5-results/source-snapshot-s24/tree/phase5-results/c14-phase4-schema-fixture.json` (snapshot) | 9,403 | **9,403** | `8828a0f0…defcb` | **`8828a0f0…defcb`** | 275 / 276 | `0o644` | ✅ |

Full hash for all four: **`8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`**.
Snapshot paths are relative to the snapshot root `phase5-results/source-snapshot-final-s24/`; hashes were
computed over the file bytes with SHA-256 (Python `hashlib` / `sha256sum`, agreeing), sizes with
`len(bytes)` / `stat`.

## 3. The four on-disk copies

`find` shows exactly four copies of the fixture, and all four are byte-identical:

| Copy | Path | Birth / mtime (UTC) | Size / hash |
|---|---|---|---|
| canonical | `phase5-results/c14-phase4-schema-fixture.json` | birth 2026-12-16 18:47:20.900 / mtime 18:47:20.901 | 9,403 B / `8828a0f0…defcb` |
| s24 snapshot | `phase5-results/source-snapshot-s24/tree/phase5-results/c14-phase4-schema-fixture.json` | birth 2026-12-17 04:34:00.506 / mtime 2026-12-16 18:47:20.901 | 9,403 B / `8828a0f0…defcb` |
| final-s24 snapshot | `phase5-results/source-snapshot-final-s24/tree/phase5-results/c14-phase4-schema-fixture.json` | birth 2026-12-17 07:51:13.131 / mtime 2026-12-16 18:47:20.901 | 9,403 B / `8828a0f0…defcb` |
| final-s24 snapshot of the s24 copy | `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c14-phase4-schema-fixture.json` | birth 2026-12-17 07:51:13.498 / mtime 2026-12-16 18:47:20.901 | 9,403 B / `8828a0f0…defcb` |

The original content predates both snapshots (mtime 2026-12-16 18:47:20.901Z; final-s24 capture
2026-12-17T07:51:12Z), so an unchanged hash after capture is the expected result, not a coincidence.

## 4. Manifest identity and self-consistency (checks that frame the verdict)

| Property | Value |
|---|---|
| Manifest path | `phase5-results/source-snapshot-final-s24/manifest.json` |
| Size / entries | **523,936 B** / **1,542** entries (`contents.entry_count` = 1,542) |
| Entry breakdown | 527 `tracked` + 1,014 `untracked` + 1 `venv-binary` (the native `.so`, which is also one of the 1,542 `files[]` entries) |
| `snapshot_id` | `p5-final-s24-20261217T075112Z-faa149c6` |
| `captured_at_utc` | `2026-12-17T07:51:12Z` |
| `repo.base_commit_HEAD` / branch | `64fae9be3e4e729893fcbe87dc66d3e42e71062e` / `phase5-parity` |
| SHA-256 of manifest | **`b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`** |
| Sidecar `manifest.sha256` | same `b3944c7e…435808  manifest.json` ✅ |
| Recomputed identity digest | **`faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88`** = declared `identity_digest` ✅ (recipe: sorted `<path>\t<sha256>\n` over all 1,542 `files[]` entries) |
| Sum of `files[].size` | **30,602,759** = declared `contents.total_bytes` ✅ |
| `drift_check.live_drift_paths` / `membership_drift` | `[]` / `[]`; `head_stable` / `branch_stable` = `true` |
| Git state of manifest | tracked, clean (`git ls-files --error-unmatch` exit 0; no working-tree diff) |

Because the manifest re-hashes correctly end-to-end and its sidecar matches, the two fixture rows are
being read from an intact manifest, not a corrupted copy.

## 5. Provenance: `origin: untracked` is a capture-time fact, and it was true

| Check | Result |
|---|---|
| Path present in capture-time commit `64fae9b`? | **No** — `git cat-file -e 64fae9b:<path>` exits **128** for both entry paths, so neither file was committed at capture |
| Path present in live HEAD `e1b9066`? | **Yes** — `git cat-file -e e1b9066:<path>` exits **0** for both |
| Current tracking | all four copies tracked, clean; introduced by commit **`dfdef82`** (2026-12-17 08:28:07Z, *after* the 07:51:12Z capture); HEAD blob for each path is **`dd901da2e0b2493b88a89f1dae1aac176a555dd4`** |
| Working tree baseline at capture | only ` M memdio-issues.md`, ` M status.md` (unrelated) |

So `origin: "untracked"` was accurate at 07:51:12Z; the files were committed 37 minutes later without
content changes (same size/hash before and after). “Untracked in the manifest” must not be read as
“untracked today”.

## 6. c14 census of the manifest (no third fixture entry)

`files[]` contains **17** paths whose name includes `c14`:

- **2** are the fixture entries above (`phase5-results/c14-phase4-schema-fixture.json` and its nested s24
  copy).
- **15** are plan documents:
  - **9 at repository root:** `plans/work-p5-c14-{s23,acceptance-note-s23,command-check-s23,repro-fix-s23,repro-fix2-s24,revalidate-s23}.md` (6) and `plans/review-p5-c14-{command-check-s24,command-repro-s23,repro-fix2-s24}.md` (3);
  - **6 under the embedded s24 tree:** `phase5-results/source-snapshot-s24/tree/plans/work-p5-c14-{acceptance-note,command-check,repro-fix,revalidate,s23}-s23.md` (5) and `phase5-results/source-snapshot-s24/tree/plans/review-p5-c14-command-repro-s23.md` (1).

There is **no** third entry for the fixture JSON and no alias/variant filename in the manifest.

## 7. Cross-manifest context (not required, recorded for completeness)

`phase5-results/source-snapshot-s24/manifest.json` (captured 2026-12-17T04:34:00Z, 691 entries) has
**one** entry for the fixture: `path phase5-results/c14-phase4-schema-fixture.json`,
`snapshot_path tree/phase5-results/c14-phase4-schema-fixture.json`, `origin untracked`, `size 9403`,
`sha256 8828a0f0…defcb`, `mode 0o644` — identical to final-s24 entry 1. The extra final-s24 entry is the
snapshot-of-a-snapshot copy, not a content difference.

## 8. Predecessors and what this AG adds

| Report | Size / birth | Relation |
|---|---|---|
| `plans/work-p5-c14-manifest-entries-u-s26.md` | 1,682 B / 15:57 | Same task; reports the same 2 entries and the same match, full hash `8828a0f0…defcb`, notes 4 on-disk copies. Independently confirmed here. |
| `plans/work-p5-c14-manifest-diff-ad-s26.md` | 5,375 B / 16:30 | Compares the s24 and final-s24 entries; same size/hash/origin/mode and the same 2-vs-1 entry structure. |
| `plans/review-work-p5-c14-fixture-census-s25.md` | 2,536 B / 12:57 | Independently recomputed the manifest identity digest `faa149c6…` and the fixture’s 9,403 B / `8828a0f0…`; consistent. |

Additions in this AG report: the **2×2 entry→file matrix** (`path` and `snapshot_path` checked
separately, all four files), the **mode and line-count checks** (275 newline characters / 276 logical lines), the **capture-vs-live Git provenance
proof** (`git cat-file -e` at `64fae9b` vs `e1b9066`, blob `dd901da2…`), the **manifest SHA/sidecar and
identity-digest re-derivation**, the **total-bytes check (30,602,759)**, and the **17-entry c14 census**
proving no third fixture entry.

## 9. Scope and method

- Read-only commands: `json` parsing with `.venv/bin/python`, `hashlib.sha256`, `len`, `os.stat`,
  `sha256sum`, `find`, `ls`, `stat`, `wc`, `git ls-files --error-unmatch`, `git status --porcelain`,
  `git rev-parse`, `git cat-file -e`, `git log -1 -- …`.
- Scope is the live worktree at HEAD `e1b9066`; no external archives or backups consulted. Manifest and
  fixture bytes were hashed, never executed; no schema checks, tests, builds or benchmarks were run.
- The manifest’s own `files[]` rows were read directly from JSON; no row was edited or re-serialised.

## 10. Read-only statement

Only `plans/work-p5-c14-manifest-entries-ag-s26.md` was written. No source, evidence, plan, review or
INDEX file was edited; no Git-mutating command was run; the manifest, the four fixture copies and both
prior reports were read only.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T16:39Z; sizes, hashes, modes and Git states are capture-time.*