# P5-C1-CHECK-SNAPSHOT-CHECK-S26 — work-p5-c1-check-snapshot-s26.md claims, live verification

**Task:** Verify the claims in `plans/work-p5-c1-check-snapshot-s26.md` against the live files.
**Mode:** READ-ONLY. Only this file is written. No source edits, no git mutations, no network,
no cargo/pytest/benchmark run. The `--check` command was **not** re-run; verification is static
re-hashing (`hashlib.sha256` over both the snapshot-tree copy and the live path), size checks
(`os.path.getsize`), manifest JSON parsing, and `git ls-files`/`git status`.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. Claim-by-claim (source: work-p5-c1-check-snapshot-s26.md)

| # | Claim | Live re-check | Match |
|---|---|---|---|
| 1 | C1 golden set = 3 goldens + generator (codec_vectors.json, signals.bin, parity_goldens.rs, gen_parity_goldens.py) | All 4 paths exist live and appear in the manifest `files[]` | ✓ |
| 2 | Snapshot `snapshot_id` = `p5-final-s24-20261217T075112Z-faa149c6` | manifest `snapshot_id` field exact | ✓ |
| 3 | `identity_digest` = `faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88` | manifest `identity_digest` field exact | ✓ |
| 4 | `captured_at_utc` = 2026-12-17T07:51:12Z | manifest field exact | ✓ |
| 5 | `repo.base_commit_HEAD` = `64fae9be3e4e729893fcbe87dc66d3e42e71062e` | manifest `repo.base_commit_HEAD` exact (repo dict also: branch `phase5-parity`, tracked_count 527) | ✓ |
| 6 | Total `files` entries = **1542** | `len(manifest['files'])` ⇒ **1542** | ✓ |
| 7 | codec_vectors.json: tracked, sha `16a46764360f…51ef1`, 2,272,381 B — manifest == snap-tree == live | manifest sha `16a46764360f0229…51ef1`; tree hash `16a46764360f0229…51ef1`; live hash identical; sizes 2,272,381/2,272,381/2,272,381 | ✓ MATCH |
| 8 | signals.bin: tracked, sha `3c2ad100d35d…2d1b1`, 829,440 B | manifest `3c2ad100d35d050d…2d1b1`; tree == live; sizes 829,440 ×3 | ✓ MATCH |
| 9 | parity_goldens.rs: tracked, sha `ada1c0a5e259…3f962`, 324,897 B | manifest `ada1c0a5e259b69e…3f962`; tree == live; sizes 324,897 ×3 | ✓ MATCH |
| 10 | gen_parity_goldens.py (4th): tracked, sha `7234676bb8cb…1f57a`, 24,047 B | manifest `7234676bb8cb10ad…1f57a`; tree == live; sizes 24,047 ×3 | ✓ MATCH |
| 11 | **All four pair across manifest == snapshot-tree == live** | 4/4 hash triples equal, 4/4 size triples equal (python recompute) | ✓ |
| 12 | All four `origin=tracked` in manifest and listed by `git ls-files` at live HEAD | manifest `origin` = `tracked` ×4; `git ls-files --error-unmatch` on all 4 succeeds (ALL4_TRACKED) | ✓ |
| 13 | No divergence between the `64fae9b` capture snapshot and the current live worktree for any C1 golden | 4/4 hash+size equality proves no divergence (HEAD is now `e1b9066`; the four tracked goldens are unchanged between the two HEADs, per identical live hashes) | ✓ |
| 14 | Provenance: `c1-goldens-check-final-s24.txt` (07:52:11Z) records the C1 `--check` command twice, **exit code: 0**, `--check OK: no drift` (both runs) | file 5,093 B, mtime 07:52; L7 header `2026-12-17T07:52:11Z`; L56/L67 both `command: … gen_parity_goldens.py --check`; L61 `exit code: 0`; L63 `--check OK: no drift` (and the second run block) | ✓ |
| 15 | `git status --porcelain` (tracked) shows only the pre-existing ` M status.md`; no new tracked-file change | `git status --porcelain | grep -v '^??'` ⇒ exactly ` M status.md` (untracked `??` entries are other parallel-work reports, not tracked changes) | ✓ |

**All 15 claims reproduce live. 4/4 golden artifacts pair cleanly (manifest ↔ snapshot tree ↔
live), all tracked, no divergence; the `--check` evidence (exit 0, no drift) is consistent with
the pinned goldens. No stale hash, no mis-measured size, no mis-cited provenance line.**

## 2. Conclusions

- **Snapshot of record** fields (id / digest / captured-at / base-commit / 1542 files) all exact.
- **Per-entry pairing**: 4/4 MATCH — `sha256` (manifest == tree == live) and `size`
  (2,272,381 / 829,440 / 324,897 / 24,047) equal across all three sources for
  `codec_vectors.json`, `signals.bin`, `parity_goldens.rs`, `gen_parity_goldens.py`.
- **Provenance**: the frozen `--check` evidence (2 runs, exit 0, `--check OK: no drift`) is
  intact at 5,093 B; the goldens it hashes are the four pinned files, all byte-identical
  snapshot↔live.
- **Read-only posture** holds: no source/plan/decision/evidence edit, no git mutation, no
  `--check` re-run (static re-hash only). The only tracked change in the worktree is the
  pre-existing ` M status.md`.

The source report (`work-p5-c1-check-snapshot-s26.md`) is accurate in full.

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no benchmark or `--check` re-run.*