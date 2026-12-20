# P5-C6-EVIDENCE-EXIST-CHECK-S26 — Verify C6 evidence-existence claims live

**Task:** Verify the claims in `plans/work-p5-c6-evidence-exist-s26.md` against live files.
**Mode:** READ-ONLY. No source, plan, decision, evidence or snapshot file was edited; no Git-mutating
command; no benchmark. Reads used `ls`, `wc`, `sha256sum`, `find`, `git rev-parse`/`ls-files`/`status`/`log`,
`stat`, `sed`, and in-memory Python.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

**Every claim in `work-p5-c6-evidence-exist-s26.md` reproduces live.** The C6 evidence of record
`phase5-results/c6-loader-pipeline-parity-s24.txt` exists, is tracked and clean, is **1,895 bytes** and
**24 lines** under all three counting methods (ends with `\n`, pure ASCII, 0 CRLF), with SHA-256
`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` and Git blob
`cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe`. It has exactly **2** copies outside `.git`, one matching entry
in the final manifest (size 1895, same SHA-256, `origin: untracked`), no entry in the s24 manifest, and
the manifest hash it records on line 9 hashes live to the same value. Content lines record
`Exit code: 0` / `12 passed in 11.59s`. All cross-referenced records agree.

## 1. Existence and metrics (fresh, live)

| Property | Claim | Live value | Match |
|---|---|---|:---:|
| Path | `phase5-results/c6-loader-pipeline-parity-s24.txt` | same | ✓ |
| Exists | yes (`ls -l` → `-rw-r--r--`) | `-rw-r--r--`, 1895 B | ✓ |
| Size | **1,895 bytes** | `wc -c` 1895 | ✓ |
| Lines | **24** (`wc -l`, `count(\n)`, `splitlines()`) | 24 / 24 / 24 | ✓ |
| SHA-256 | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` | identical | ✓ |
| Git blob | `cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe` | identical | ✓ |
| Mode / mtime | `644` / 2026-12-17 07:15:00Z | `100644`/`644`, 07:15:00 | ✓ |
| Tracked / clean | yes (`ls-files --error-unmatch` → 0) | tracked, porcelain empty | ✓ |
| Last commit | `dfdef82` 2026-12-17T08:28:07Z | `dfdef82 08:28:07` | ✓ |

## 2. Line count — three methods (reproduced)

`wc -l` = 24, `data.count(b"\n")` = 24, `str.splitlines()` = 24; ends with `\n`; 0 CRLF; 0 non-ASCII bytes
(pure ASCII). No missing-final-newline ambiguity.

## 3. Copies, manifests and scope

| Item | Claim | Live result | Match |
|---|---|---|:---:|
| Copies outside `.git` | 2 (live + final snapshot tree) | exactly 2: live + `source-snapshot-final-s24/tree/…` | ✓ |
| Final manifest entry | size 1895, `sha256 f157e654…`, `origin untracked`, `snapshot_path tree/…` | 1 match, all fields identical | ✓ |
| s24 manifest (691 entries) | **no** entry (file written after that snapshot) | 691 entries, no c6-loader entry | ✓ |
| Evidence line 9 manifest hash | `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` | live `source-snapshot-s24/manifest.json` hashes to exactly this | ✓ |
| Other C6 evidence artifacts | none — only this file | `ls phase5-results/c6*` returns only this file | ✓ |

## 4. Content the file records (context)

- Line 4: `Command : MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py`
- Line 8: `HEAD : 64fae9be3e4e729893fcbe87dc66d3e42e71062e`
- Lines 19–20: `............ [100%]` / `12 passed in 11.59s`
- Lines 23–24: `Exit code: 0` / `Skip/failure check : 0 skipped, 0 failed`

Required header fields (command, tool versions, host OS, UTC) are all present, plus HEAD and the
snapshot-manifest hash.

## 5. Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No new tracked-file change; the only new artifact is this report.
No source, plan, decision or evidence file was modified; no Git-mutating command was run; no benchmark.

## 6. Conclusion

The C6 evidence-existence claims are all verified live: the file exists, is tracked and clean, is
1,895 bytes and 24 lines (three methods agree, ends with `\n`, pure ASCII), with the recorded SHA-256 and
Git blob, exactly two copies outside `.git`, a single final-manifest match and no s24-manifest entry, the
recorded manifest hash reproducing live, and content recording `Exit code: 0` / `12 passed in 11.59s`.
Every cross-referenced record agrees.
