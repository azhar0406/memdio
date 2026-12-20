# P5 final-snapshot pairing — `memdio-rs/` source files and hashes (session 26)

**Task:** P5-SNAPSHOT-PAIRING-S26 — verify the live tree against the final snapshot pairing for
`memdio-rs/` source files and hashes, read-only, at HEAD.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision or evidence file
was edited; no git mutation; no test, build, benchmark or network call.
**Capture:** 2026-12-17T13:03-13:05Z. **Worktree:** `/home/node/work/memdio`, branch
`phase5-parity`, `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Only tracked modification is
`M status.md` (pre-existing); `memdio-rs/` itself is clean in `git status`.
**Snapshot of record:** `phase5-results/source-snapshot-final-s24/manifest.json`
(`snapshot_id p5-final-s24-20261217T075112Z-faa149c6`, manifest SHA-256
`b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`, identity digest
`faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88`, captured
2026-12-17T07:51:12Z at base commit `64fae9be…`).

---

## 1. Verdict

**PASS — complete four-way pairing for all 31 `memdio-rs/` manifest entries.**

| Check | Result |
|---|---|
| Manifest entries under `memdio-rs/` | 31 (914,741 bytes total) |
| Live file exists | 31/31 |
| Live size + SHA-256 = manifest | 31/31 |
| Snapshot tree copy (`…/tree/memdio-rs/…`) SHA-256 = manifest | 31/31 |
| Live SHA-256 = committed `HEAD` blob | 31/31 |
| Live `memdio-rs/` files absent from manifest | 0 |
| Manifest entries missing live | 0 |
| Snapshot self-verification (default read-only mode) | `RESULT: PASS` — 1,542/1,542 files, 30,602,759 bytes |

No drift, no missing entry, no extra live file. All 31 paths are git-tracked, and
`git diff --stat dfdef82..HEAD -- memdio-rs` is empty, so the bytes verified here are the bytes
committed at HEAD.

---

## 2. Method

1. Parsed `phase5-results/source-snapshot-final-s24/manifest.json` (schema fields include
   `files`, `identity_digest`, `include_policy`, `exclusions`).
2. Selected entries whose `path` starts with `memdio-rs/`.
3. For each entry: `os.path.exists` + byte size + SHA-256 of the live path; SHA-256 of
   `phase5-results/source-snapshot-final-s24/<snapshot_path>`; `git show HEAD:<path>` SHA-256.
4. Walked the live `memdio-rs/` tree (excluding `target/`, `.git/`, `__pycache__/` — the manifest's
   own exclusion set) and diffed against the manifest path set.
5. Ran `python3 phase5-results/source-snapshot-final-s24/verify_snapshot.py` (default mode reads
   only; it does not write) to re-verify the snapshot's internal integrity.

The snapshot's own `include_policy` is relevant to the pairing: "All files tracked by git at HEAD
64fae9b, including uncommitted working-tree edits (content copied from the worktree, not the HEAD
blobs)" plus untracked non-ignored files. That is why pairing is checked against the manifest's
recorded bytes, not against `git show 64fae9b:<path>` alone (see §4).

---

## 3. Per-file pairing table

`size` is bytes; `match` columns are live-vs-manifest, tree-copy-vs-manifest, HEAD-blob-vs-live.

| # | Path | Size | SHA-256 | live | tree | HEAD |
|---:|---|---:|---|:--:|:--:|:--:|
| 1 | `memdio-rs/Cargo.lock` | 21,749 | `d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95` | ✓ | ✓ | ✓ |
| 2 | `memdio-rs/Cargo.toml` | 4,267 | `326053e5692fa6367bdefbbacd0b0c378f701c1e74c7cab7db6c1e94da3cc223` | ✓ | ✓ | ✓ |
| 3 | `memdio-rs/README.md` | 2,760 | `fbf6e9ee8eac2390bfd0f226dd2892fc83473f70eb5df6ad831d1d9014449896` | ✓ | ✓ | ✓ |
| 4 | `memdio-rs/bench/agent37_repeat_runner.sh` | 41,260 | `48d7003288f76f9421a8b7953eae2b8416ca7328c478969534f3937714d4ea5e` | ✓ | ✓ | ✓ |
| 5 | `memdio-rs/bench/benchmark.rs` | 3,690 | `656c0b1cba6bd84e6b9851a9d66593f94a23d6d8fc7eb86bf8f3a8630e031516` | ✓ | ✓ | ✓ |
| 6 | `memdio-rs/bench/collect_attestation.py` | 18,925 | `b20006ecce94373b57a2dd3072d5847e884484f00951451800f16dbe98ec86a9` | ✓ | ✓ | ✓ |
| 7 | `memdio-rs/bench/compose_parity.py` | 24,834 | `e65fc0eee4c372f7dcf70f5181d6e31a39852dd560ff60a3000fb1cf188bca95` | ✓ | ✓ | ✓ |
| 8 | `memdio-rs/bench/mac_repeat_runner.sh` | 21,346 | `e8cecfa7048db8a718fdfeb6cd9a70ab2e99a146cf84bada39169a8eb4b634eb` | ✓ | ✓ | ✓ |
| 9 | `memdio-rs/bench/results_to_claims.py` | 19,319 | `db968be94ce25151a2463eff2542384b66a33421e9b0da384367c15b5180975e` | ✓ | ✓ | ✓ |
| 10 | `memdio-rs/bench/run_bench.py` | 45,081 | `4d1573b1557cffc49689f04b996996507476c74ed5d21e5587e487f110c29913` | ✓ | ✓ | ✓ |
| 11 | `memdio-rs/bench/run_repeats.py` | 76,024 | `771cd858bfc664bb98e4582da323f9f9089b865c0918051bce325f7753d1a97b` | ✓ | ✓ | ✓ |
| 12 | `memdio-rs/bench/stats_reference.py` | 6,354 | `989cf49de6bd231b21c8b959253ca9ba209a89aaac758bc2e6896d908b921b3b` | ✓ | ✓ | ✓ |
| 13 | `memdio-rs/bench/test_compose_parity.py` | 27,396 | `625fac2f651a3a47e5d531a84dc99f954c4e10a83f217e2f0aaee60ed8fb1c0c` | ✓ | ✓ | ✓ |
| 14 | `memdio-rs/bench/test_results_to_claims.py` | 13,350 | `fd034d4efd37204bbc658b1c5c7a4687e3143e88ad3a24d833507c41f37e90c7` | ✓ | ✓ | ✓ |
| 15 | `memdio-rs/bench/test_run_bench.py` | 18,122 | `4f8fabf46fa1a10ce7cf57108e5795168729359ba407b92b7ef3a30921e934b9` | ✓ | ✓ | ✓ |
| 16 | `memdio-rs/bench/test_run_repeats.py` | 22,125 | `0ff194da967ad224409a1e7efcc23fa6e7d3ba31fa8c4f4af55f752bd6ede4c8` | ✓ | ✓ | ✓ |
| 17 | `memdio-rs/bench/test_stats_crosscheck.py` | 10,669 | `231a0581710b968e77d0ba89ba6fead1c0817944474d43f44716a0d619b416e5` | ✓ | ✓ | ✓ |
| 18 | `memdio-rs/bench/test_stats_reference.py` | 16,668 | `49a61023d3db716d62afb60ef4ace4356d37f14448b2956171fe09db3f9b502b` | ✓ | ✓ | ✓ |
| 19 | `memdio-rs/bench/test_verify_manifest.py` | 10,827 | `c935e89e512f9fe65c3c418838c17db67de39ca1c38bb1e5cd5434464c689bc8` | ✓ | ✓ | ✓ |
| 20 | `memdio-rs/bench/verify_manifest.py` | 9,959 | `4e18324f1582b344628e8af381fc1bacd0c2cb5a2f77d695c96d1f0540414689` | ✓ | ✓ | ✓ |
| 21 | `memdio-rs/build.rs` | 8,237 | `deab561bc6e48bc3f7ca8e4ca9c15ec3783fcfd5a0b7085f61c99e689919c379` | ✓ | ✓ | ✓ |
| 22 | `memdio-rs/rust-toolchain.toml` | 1,047 | `c5d4a3a35d649b5dbd721670eda393de2266a1a8cbe192a793d413fe7a43b9bd` | ✓ | ✓ | ✓ |
| 23 | `memdio-rs/src/dsp.rs` | 18,188 | `114e732ac35fb6b56a4c5fd5d33a2f4229a35f1838e6b995af4a41dc76e2fa10` | ✓ | ✓ | ✓ |
| 24 | `memdio-rs/src/lib.rs` | 40,567 | `d670863078920ff04a90e936cf7b0a71212e26fd5959f2921ce3b1f714b12461` | ✓ | ✓ | ✓ |
| 25 | `memdio-rs/src/multichannel.rs` | 46,457 | `bfa3b2f15f1a8747f38f91d0cf0abdbe43ca69c790ea1fbf96db2b6efa5f987a` | ✓ | ✓ | ✓ |
| 26 | `memdio-rs/tests/byte_parity.rs` | 22,600 | `9bfab8061eddb8202b2840ecd20026b7888ed1880781e272c0259a0d5d9f739e` | ✓ | ✓ | ✓ |
| 27 | `memdio-rs/tests/codec_roundtrip.rs` | 1,421 | `4602ae3cf8802c8f8b76b0051631cf915be40b532109c0c5ff1a305e095653e2` | ✓ | ✓ | ✓ |
| 28 | `memdio-rs/tests/dsp_parity_and_ecc.rs` | 11,921 | `36d90286b1e9896e099e638aadec81ad48af957213e54b5b3480b69b1f6c6a85` | ✓ | ✓ | ✓ |
| 29 | `memdio-rs/tests/dsp_roundtrip.rs` | 634 | `341875e2ff4964da56fe0fb57b0780d8e03ae14fe801099315ef6c216cd45e2e` | ✓ | ✓ | ✓ |
| 30 | `memdio-rs/tests/gen_parity_goldens.py` | 24,047 | `7234676bb8cb10adec0875c40142ac63d9a2ad8537c7536cf47220143751f57a` | ✓ | ✓ | ✓ |
| 31 | `memdio-rs/tests/parity_goldens.rs` | 324,897 | `ada1c0a5e259b69e21d592005ac17c3524ee43f835c74bd9411cbcbb7823f962` | ✓ | ✓ | ✓ |

All 31 paths are in `git ls-files memdio-rs` (31 tracked); no manifest entry was untracked at
capture, and no tracked path is absent from the manifest.

---

## 4. HEAD-label reconciliation (64fae9b vs e1b9066)

The snapshot was taken at base commit `64fae9b` but with working-tree content; the include policy
states this explicitly. Consequently:

- `git diff --name-only 64fae9b..HEAD -- memdio-rs` lists **10** paths
  (`Cargo.lock`, `Cargo.toml`, `build.rs`, `rust-toolchain.toml`, `src/dsp.rs`, `src/lib.rs`,
  `src/multichannel.rs`, `tests/byte_parity.rs`, `tests/dsp_parity_and_ecc.rs`,
  `tests/gen_parity_goldens.py`). Those are the capture-time uncommitted edits, committed unchanged
  in `dfdef82edec067880cca8b6592adbfaa01eddc3f` (2026-12-17T08:28:07Z) — so they legitimately
  differ from the `64fae9b` blobs while matching the manifest.
- `git diff --stat dfdef82..HEAD -- memdio-rs` is **empty**: no `memdio-rs` change between the
  commit that preserved the evidence and current HEAD.
- Live bytes equal the `HEAD` blobs for all 31 files (§3), so the snapshot's recorded content is
  exactly what is committed at `e1b9066`.

Therefore a reader should not treat "manifest recorded at 64fae9b" as "bytes of the 64fae9b
commit"; the pairing that matters is live = manifest = snapshot tree = current HEAD blob, and it
holds for all 31 entries.

---

## 5. Scope boundaries and residuals

1. **Scope is `memdio-rs/` only.** The native extension
   (`.venv/lib/python3.11/site-packages/memdio_rs_native/…so`) lives outside `memdio-rs/` and is
   preserved in the manifest's separate `native` block; it is not part of this table. (Its recorded
   SHA-256 is `d70bd1e9…bfd6a5`, 9,188,200 B; other session-26 reports verify it.)
2. **Exclusions.** `memdio-rs/target/`, `.git/`, `__pycache__/` and other ignored artifacts are
   excluded by the manifest policy and by this walk; their absence is intentional, not a gap.
3. **Point-in-time.** The shared worktree is being edited by other workers. `memdio-rs/` was clean
   at capture, but re-run the hashes before relying on them later.
4. **This is a byte/pairing verification, not an execution proof.** No test, build or benchmark was
   run; it does not establish that any test passed, only that the source bytes in the live tree are
   the snapshot's bytes.
5. **No extra-file negation risk:** the walk excluded only the manifest's own exclusion set; a file
   appearing later under `memdio-rs/` would show as an extra and would correctly fail this check.

---

## 6. Read-only statement

Only `plans/work-p5-snapshot-pairing-s26.md` (this file) was created. Commands executed were
read-only: `git rev-parse/status/ls-files/show/diff`, `sha256sum`, `ls`, `os.walk`,
Python JSON/hash reads, and `phase5-results/source-snapshot-final-s24/verify_snapshot.py` (default
mode, reads only). No file in the repository was modified; no test, build, benchmark, network call
or git mutation was performed.

**File created:** `plans/work-p5-snapshot-pairing-s26.md`.
