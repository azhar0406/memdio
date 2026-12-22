# Phase 5 top-level evidence SHA-256 and size inventory (s26)

**Task:** Record a SHA-256 and byte-size inventory of the regular files directly inside
`phase5-results/`. **Mode:** Read-only inventory; no source, plan, decision, or evidence file was
modified. No Git mutations or benchmarks were run. This report is the only file written.

**Captured:** 2026-12-17T13:34:00Z (UTC). **Scope:** direct children of `phase5-results/` only; nested directory
contents are intentionally excluded. Every regular file at this level is included regardless of
extension or whether it is an index, log, data file, or helper artifact. Symlinks are not followed
or included as regular files.

## Inventory summary

| Measure | Count / value |
|---|---:|
| Top-level regular files inventoried | 37 |
| Top-level directories excluded (contents not inventoried) | 8 |
| Top-level symlinks excluded | 0 |
| Top-level other filesystem entries excluded | 0 |
| Sum of inventoried file sizes | 224,790 bytes |

## File inventory

`SHA-256` is lowercase hexadecimal over the exact file bytes read. Sizes are bytes.

| Top-level file | Size (bytes) | SHA-256 |
|---|---:|---|
| `INDEX.md` | 8095 | `d4801f33c4d9f9b9d68f9483da72fc932c35bf5e12d96908befcf6f40f9555cb` |
| `audit_index.py` | 4472 | `9ae47b0ba61cb2c40840bf2d39cb779d2a2ff6231954765d836d7bf7e6a3d716` |
| `audit_index_fix.py` | 5080 | `261cfe01fd216c0f83db420d018f619d40c0921b410e58a2d25b31b27c64335c` |
| `c1-goldens-check-final-s24.txt` | 5093 | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` |
| `c1-goldens-check-s24.txt` | 1264 | `17d6f8244275c4c85101901940d52e2abc624187a1add01657ccfbe6bec4ecbe` |
| `c1-goldens-check.txt` | 3003 | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` |
| `c10-no-pymc-grep.txt` | 447 | `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` |
| `c11-no-conditional-ecc-grep.txt` | 399 | `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e` |
| `c12-raw-clippy.txt` | 299 | `2a77cbdc5a00acc6333d2c5d7c4bebdcbf2a9de8321cb05d971ef8e5c72aaca1` |
| `c12-raw-extra.txt` | 740 | `6c20a80e554161ec758756e6032153a1c5828cf6cea4d6d4ab49e98d7d5f6022` |
| `c12-raw-fmt.txt` | 3601 | `486f7f6c99f54a3c129d784f40a6bd1be2b9ceab1d9e86b32985ee5d4af6e497` |
| `c12-raw-machete-deny.txt` | 442 | `515b1d942360819a1c88f3d9535270a3f77b1b53341bb674546fbae4eb8ed764` |
| `c12-raw-test.txt` | 25155 | `26d539178fb5dbf2b884f0ce8c18c63bc72a2a71543ef306168738fe30ac2ca6` |
| `c12-raw-versions.txt` | 835 | `797ff188bf786f137089a71e1d07421ba9fa00368f044f877f001ea480e73969` |
| `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` | 23812 | `d32760b87a10cf85f102f771899393cc908d37388e3a32c76106ea2f820946e0` |
| `c12-rust-verification-loop.txt` | 6875 | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` |
| `c14-phase4-schema-fixture.json` | 9403 | `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` |
| `c15-parity-doc-set-equality.txt` | 2342 | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` |
| `c16-divergence-review.md` | 15496 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |
| `c2-byte-parity-final-s24.txt` | 7551 | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` |
| `c2-byte-parity-s24.txt` | 4249 | `4d16dd2fdad8599e3864bf003888d60b9ae303c9b61edfab4eab34c4e2f75b12` |
| `c2-byte_parity-ubuntu.txt` | 4538 | `f93049874d5ddde46d34bdf87fc20b9f7946040acd9c41c683f5b398812143dd` |
| `c3-native-python-byte-parity-final-s24.txt` | 5516 | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` |
| `c3-native-python-byte-parity-s24.txt` | 2919 | `30b2458797a0b1273d0fa9257989698c20172d88d80b47bf2de4c9b8cdfb5da8` |
| `c3-native-python-byte-parity.txt` | 4562 | `e4b223e60651416a420dccf5a3c2b9057361597433a87dbc54233789bf875711` |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | 2818 | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | 2817 | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` |
| `c5-codec-determinism-s24.txt` | 858 | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` |
| `c6-loader-pipeline-parity-s24.txt` | 1895 | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` |
| `c7-optout-leg-s24.txt` | 1256 | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` |
| `c8-native-green-run.txt` | 1212 | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` |
| `c8-red-leg-scratch-venv.txt` | 35134 | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` |
| `c9-no-tolerance-grep.txt` | 720 | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` |
| `local-evidence.md` | 17082 | `d9b40b0ddd52a4806bbf4b2fac08794d65549e2ad73f776ca86d0629c30bee86` |
| `source-snapshot-s24-provenance-amendment-01.json` | 4762 | `a84a5cf77a0cb97ba093e750471dd6e425897e59ab1815698a273ff6765018a5` |
| `source-snapshot-s24-provenance-amendment-01.sha256` | 115 | `c609f2429d2c6b9edafdc8191934cdef6b3edb5611584a2d841039bb8dc4a3bd` |
| `source-snapshot-s24-verify-v2.py` | 9933 | `b092ede6f97d9f06983e81587a96baa636071a0faf7b4aa9b03823b89c4d97ba` |

## Reproduction method

Enumerated only direct children of `phase5-results/`; selected entries whose `lstat` mode is a
regular file; streamed each selected file in 1 MiB chunks through SHA-256; and read its byte size.
No file contents were changed. Nested directories were counted but not traversed. As this is a
point-in-time inventory, later edits can change the recorded size or digest.
