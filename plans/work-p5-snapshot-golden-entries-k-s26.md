# P5-SNAPSHOT-GOLDEN-ENTRIES-K-S26 — 4 golden entries in final-s24 manifest vs. live

**Task:** Verify the 4 golden-file entries in the `source-snapshot-final-s24` manifest match the
live paths, sizes and SHA-256.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network; no benchmark. The check is a
static re-hash (`hashlib.sha256`) of both the manifest-listed snapshot-tree copy and the live path,
plus `os.path.getsize` and `git ls-files`. The generator `--check` was **not** re-run.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Snapshot of record

`phase5-results/source-snapshot-final-s24/manifest.json`:

| Field | Value |
|---|---|
| `snapshot_id` | `p5-final-s24-20261217T075112Z-faa149c6` |
| `identity_digest` | `faa149c6a9bf7737…` |
| `files[]` entries | **1542** |

## 2. The 4 golden entries — manifest ↔ snapshot tree ↔ live

| Golden file | Manifest size | Manifest SHA-256 | Tree size/SHA | Live size/SHA | origin | Match |
|---|---:|---|---|---|---|:---:|
| `tests/parity_vectors/codec_vectors.json` | 2,272,381 | `16a46764360f0229…251ef1` | same / same | same / same | tracked | ✅ |
| `tests/parity_vectors/signals.bin` | 829,440 | `3c2ad100d35d050d…82d1b1` | same / same | same / same | tracked | ✅ |
| `memdio-rs/tests/parity_goldens.rs` | 324,897 | `ada1c0a5e259b69e…3f962` | same / same | same / same | tracked | ✅ |
| `memdio-rs/tests/gen_parity_goldens.py` | 24,047 | `7234676bb8cb10ad…43751f57a` | same / same | same / same | tracked | ✅ |

Full digests (identical in all three sources for each file):
- `codec_vectors.json` → `16a46764360f0229971e22d0fa2b9181fd0ac833e44489b04c461bc67e251ef1`
- `signals.bin` → `3c2ad100d35d050d209950c3bd38bcd8dd99535bc742a2a4529fb8218e82d1b1`
- `parity_goldens.rs` → `ada1c0a5e259b69e21d592005ac17c3524ee43f835c74bd9411cbcbb7823f962`
- `gen_parity_goldens.py` → `7234676bb8cb10adec0875c40142ac63d9a2ad8537c7536cf47220143751f57a`

**Result: 4/4 MATCH.** For each golden, `manifest sha == snapshot-tree sha == live sha` and
`manifest size == tree size == live size`.

## 3. Git tracking

All four paths are listed by `git ls-files` at live HEAD (`git ls-files --error-unmatch` succeeds
for each ⇒ **ALL4_TRACKED**). This is consistent with `origin=tracked` in the manifest.

## 4. Conclusion

The 4 golden-file entries in the `source-snapshot-final-s24` manifest all match their live paths,
sizes and SHA-256 (4/4 MATCH): `codec_vectors.json` (2,272,381 B), `signals.bin` (829,440 B),
`parity_goldens.rs` (324,897 B), `gen_parity_goldens.py` (24,047 B). Each is `origin=tracked` and
git-tracked at live HEAD. There is no divergence between the frozen `64fae9b` capture snapshot,
the snapshot-tree copies, and the current live worktree for any golden. **0 mismatches.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no benchmark or generator `--check` re-run.*