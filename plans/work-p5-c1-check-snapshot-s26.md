# P5-C1-CHECK-SNAPSHOT-S26 — C1 golden files paired to the snapshot manifest

**Mode:** READ-ONLY. Only this file was written. No source, plan, decision or evidence file
edited; no Git mutation; no benchmark; `--check` was **not** re-run (the proof below is a static
re-hash against the manifest and snapshot tree).
**Capture:** 2026-12-17 (s26 inspection), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Task

Verify that the C1 golden files pair to the final snapshot manifest
`phase5-results/source-snapshot-final-s24/manifest.json` — i.e. that each golden's recorded
`manifest.sha256` and `size` reproduce byte-for-byte in (a) the snapshot tree copy and (b) the
live worktree.

## C1 golden set (per C1 definition)

Criterion 1 ("golden vectors are stable") binds to three generated/checked goldens plus the
generator that emits them:

1. `tests/parity_vectors/codec_vectors.json`
2. `tests/parity_vectors/signals.bin`
3. `memdio-rs/tests/parity_goldens.rs`
4. `memdio-rs/tests/gen_parity_goldens.py` — tracked as the 4th artifact (the generator; not one
   of the three "golden" entries, verified here for completeness).

## Snapshot of record

`phase5-results/source-snapshot-final-s24/` — the frozen p5-final capture:

| Field | Value |
|---|---|
| `snapshot_id` | `p5-final-s24-20261217T075112Z-faa149c6` |
| `identity_digest` | `faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88` |
| `captured_at_utc` | 2026-12-17T07:51:12Z |
| `repo.base_commit_HEAD` | `64fae9be3e4e729893fcbe87dc66d3e42e71062e` |
| total `files` entries | 1542 |

## Per-entry pairing (manifest ↔ snapshot tree ↔ live)

`origin=tracked` in the manifest for all four; `git ls-files` lists all four at live HEAD.

| Golden | origin | manifest sha256 | snap-tree sha256 | live sha256 | size | Match |
|---|:---:|---|---|---|---:|:---:|
| `tests/parity_vectors/codec_vectors.json` | tracked | `16a46764360f…51ef1` | `16a46764360f…51ef1` | `16a46764360f…51ef1` | 2,272,381 | ✓ |
| `tests/parity_vectors/signals.bin` | tracked | `3c2ad100d35d…2d1b1` | `3c2ad100d35d…2d1b1` | `3c2ad100d35d…2d1b1` | 829,440 | ✓ |
| `memdio-rs/tests/parity_goldens.rs` | tracked | `ada1c0a5e259…3f962` | `ada1c0a5e259…3f962` | `ada1c0a5e259…3f962` | 324,897 | ✓ |
| `memdio-rs/tests/gen_parity_goldens.py` (4th) | tracked | `7234676bb8cb…1f57a` | `7234676bb8cb…1f57a` | `7234676bb8cb…1f57a` | 24,047 | ✓ |

**All four pair across all three sources** (manifest record == snapshot-tree copy == live file,
and the recorded size equals the snapshot-tree size equals the live size). `sha256` of each was
re-measured live with `hashlib.sha256` over the snapshot-tree copy and the live path; sizes with
`os.path.getsize`. No divergence between the `64fae9b` capture snapshot and the current live
worktree for any C1 golden artifact.

## Provenance (why these pairings certify C1)

- The `--check` evidence `phase5-results/c1-goldens-check-final-s24.txt` (captured at the frozen
  snapshot, 07:52:11Z) records the C1 command twice:
  - `.venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check`
  - **exit code: 0**, `--check OK: no drift` (both runs).
- That is exactly what "golden vectors are stable" (C1) requires; the golden inputs it hashes are
  the four files above, all of which are byte-identical in the snapshot and live. So the stable
  `--check` result is backed by the golden inputs being pinned to the manifest.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline,
present before this task and untouched by it). No new tracked-file change; the only new artifact
is this report. No source, plan, decision or evidence file was modified; no Git-mutating command
was run; no benchmark executed; the `--check` command was not re-run (the hash proof is a static
re-hash, not a re-measurement of criterion 1's behavior).

## Conclusion

**MATCH (4/4).** Every C1 golden artifact's `sha256` and `size` in
`phase5-results/source-snapshot-final-s24/manifest.json` reproduce byte-for-byte in both the
snapshot tree and the live worktree, and all four are `origin=tracked` (listed by `git ls-files`).
This pairs the golden set to the snapshot manifest cleanly and is consistent with the `--check`
evidence (exit 0, `--check OK: no drift`) that certifies C1. No golden hash is stale and no C1
golden divergence was detected.
