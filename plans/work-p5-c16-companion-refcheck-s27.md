# P5-C16-COMPANION-REFCHECK-S27 — sha256 cross-reference of the C16 companion (§A–§G)

**Task:** compute sha256 for every file cited in `phase5-results/c16-divergence-review-completion-s24.md`
sections A–G and list any that changed after the companion's 09:30Z write.
**Capture: 2026-12-18T09:56:29Z.** READ-ONLY: `stat`/`sha256sum`/`grep` only; no source, doc,
evidence or Git change; no commit, build or benchmark. Repo `/home/node/work/memdio`, branch
`phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Only this report was written.

**Companion:** 152 lines / 10,716 B, mtime **2026-12-18 09:30:44Z**, sha256
`7695b39716a156d43d91ca829e8d7e42e3e6950b4639116c4488621f311116a4` (unchanged).

## 0. Result

**Exactly one cited file changed after 09:30:44Z: `status.md` (§G only).** It is cited without a
pinned hash, so no hash assertion in the companion is contradicted — but its live bytes are now
different from both the companion-write state and the 09:50Z state recorded in
`work-p5-tracked-diff-reverify-s27.md`.

The task's example list is **not borne out**: the D5 export-scope fix (09:20:54Z), parity-clauses
fix (09:05:32Z), exception ledger (08:21:13Z), `decisions.md` (08:43:04Z), `PARITY.md` (09:11:28Z),
`memdio-rs/README.md` (09:19:54Z) and `memdio_rs/__init__.py` (08:23:52Z) all predates the companion
write. The "D4 final check" is a **new** file (09:42:10Z), not a cited file that changed.

## 1. Complete sha256 inventory of §A–§G citations

### 1a. Companion's own pins / primary / plan (header, §A, §G)

| File | mtime (UTC) | sha256 | Changed? |
|---|---|---|---|
| `phase5-results/c16-divergence-review.md` (pinned primary) | 12-17 04:28:24 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` | no |
| `plans/work-p5-c16-completion-plan-s24.md` | 12-17 08:38:33 | `7ea6eb1e6845ec0fdc46b85ec0d75c72246e28577943fd86dddb474974d70384` | no |
| `plans/review-p5-c16-completion-plan-s24.md` | 12-17 09:14:00 | `c4ebf4c917dbf8322aaa17f8ebbe36443af84425951ac62f2196da2a97f1568b` | no |
| `plans/work-p5-c16-companion-draft-s27.md` (§H, not §A–G) | 12-18 09:30:58 | `03e753ec221cb4dbeda91aedf4ba08c56c2bb1ff5be60295845263934af42859` | new, +14 s |

### 1b. §A — D5 export scope / README

| File | mtime | sha256 | Changed? |
|---|---|---|---|
| `plans/work-p5-c16-d5-export-scope-s27.md` | 08:25:39 | `21f0e1aee69d1c62ed74c36c34dc535777d62aaafbcec4941028c8738cf75b68` | no |
| `plans/work-p5-c16-d5-export-scope-fix-s27.md` | 09:20:54 | `91e93700c99dea7298e48b8b99c8ea25a0da9cdd1e62af77cbeb2537f81fc4b7` | no |
| `plans/work-p5-d5-env-probe-s27.md` | 08:54:39 | `2bfc51dc8062de1377f83e8fa774a93b308fcd30ab8414a6db423821c0221119` | no |
| `plans/work-p5-c16-d5-readme-fix-s27.md` | 08:32:41 | `bac23c9f1228b0c1c15f019f297f38d54d6ebf574666c30a52213eef18e2cacf` | no |
| `plans/review-work-p5-c16-d5-readme-fix-s27.md` | 09:07:03 | `1b789dd309c69328f908cce9c755d5943509b4de4427dce41771f26d35f1adca` | no |
| `memdio-rs/README.md` (companion pins `2f99c7ad…`) | 09:19:54 | `2f99c7adf722d2f0b97b7f249490cfe73948ded58b11a87873b2c6e218d284c8` | no — pin holds |
| `memdio-rs/src/multichannel.rs` | 12-17 04:34:57 | `bfa3b2f15f1a8747f38f91d0cf0abdbe43ca69c790ea1fbf96db2b6efa5f987a` | no |
| `memdio-rs/src/lib.rs` | 12-17 04:34:57 | `d670863078920ff04a90e936cf7b0a71212e26fd5959f2921ce3b1f714b12461` | no |
| `memdio_rs/_loader.py` | 12-16 12:27:45 | `e675ba994aec59a334e7a8fb571677d5fc2e863c0b1739eee84920a718da59e3` | no |
| `.venv/…/memdio_rs_native/__init__.py` | 12-17 07:47:33 | `30df46521e0b8fcfee638f61c492f59ed0e2ad38895d6f6bef51a21a47070473` | no |
| native `.so` (companion pins `d70bd1e9…`) | 12-17 07:47:33 | `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` | no — pin holds |

### 1c. §B — corrected deviation register's evidence files

| File | mtime | sha256 | Changed? |
|---|---|---|---|
| `phase5-results/c2-byte-parity-s24.txt` | 12-17 06:51:53 | `4d16dd2fdad8599e3864bf003888d60b9ae303c9b61edfab4eab34c4e2f75b12` | no |
| `phase5-results/c3-native-python-byte-parity-s24.txt` | 12-17 06:52:39 | `30b2458797a0b1273d0fa9257989698c20172d88d80b47bf2de4c9b8cdfb5da8` | no |
| `phase5-results/c3-native-python-byte-parity-final-s24.txt` | 12-17 07:52:14 | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` | no |
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | 12-17 04:35:42 | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | no |
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | 12-17 04:35:51 | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` | no |
| `phase5-results/c11-no-conditional-ecc-grep.txt` | 12-16 18:45:20 | `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e` | no |
| `memdio_rs/__init__.py` (companion pins `79db5302…`) | 08:23:52 | `79db5302d717408522ef5eb175b138a88ba2541740e6dc330f806a0a784e6ee4` | no — pin holds |
| `memdio-rs/src/dsp.rs` | 12-17 04:08:59 | `114e732ac35fb6b56a4c5fd5d33a2f4229a35f1838e6b995af4a41dc76e2fa10` | no |

### 1d. §C — D3 re-analysis / ECC fix / probes

| File | mtime | sha256 | Changed? |
|---|---|---|---|
| `plans/work-p5-c16-d3-live-experiment-s27.md` | 08:32:16 | `dab20b63df985ab37a4f282ee6ceee6e7eec640c380b06fe661d43802eea8eb9` | no |
| `plans/work-p5-c16-d3-live-experiment-fix-s27.md` | 09:10:15 | `6db9e4608396e29835beed27b3a0aff26be8f87908e6444fa4c7cf8e7af162fc` | no |
| `plans/work-p5-c16-d3-controlflow-analysis-s27.md` | 08:23:11 | `6a43afa7cafc734456a1e5b085782195447150adfe52d0d7ce4711fea1f62bf4` | no |
| `plans/work-p5-c16-ecc-fix-s27.md` | 08:45:17 | `e907ebf6cb4bd3ba7aadb4e7b71afcee605b54f220facaba21b08035b271efaf` | no |
| `plans/work-p5-c16-ecc-impl-audit-s27.md` | 09:18:33 | `52146efe6d75b23702832f28aa8e525543339e04f67ddef2cbf6bd0796c8b8f6` | no |
| `plans/work-p5-c16-ecc-fix-s27-pytest.txt` | 08:42:28 | `d63a5c23bbd97788082390341d071439423502808db80a4b5e8487199dbc0774` | no |
| `plans/work-p5-c16-ecc-fix-s27-cargo-byte-parity.txt` | 08:43:00 | `6390f0d958b2593008a11ec63104710f44788f2c3241030954c818ca15783cbd` | no |
| `plans/work-p5-c16-probe-prefix.txt` | 08:21:56 | `3dfde52c74dd2262c9d7801a002b710da2505223f3b1e28af3570df657dc196e` | no |
| `plans/work-p5-c16-probe-postfix.txt` | 08:23:58 | `e781e814f167fffc6100dfa82822a963e5135b30ee9b52522e0caeb4f26cd9c7` | no |
| `plans/work-p5-c16-probe2-postfix.txt` | 08:28:36 | `95026bc4bcd71b46b4ee2ac2b2f2f0c6bc823b8f3a8a8b38720741ef517d589a` | no |
| `tests/test_ecc_decode_contract.py` (companion pins `2c1127cc…`) | 09:09:46 | `2c1127cc5bfeffc2382e96f1ba8572e6736c8ba35cb07981c2f2112eb8ff22dd` | no — pin holds |
| `plans/work-p5-c16-ecc-tests-s27.md` | 09:12:32 | `7184736d65d58ef4db9d839dfd975e9eb12c0639ecbde358407742865e7e9fe9` | no |
| `plans/work-p5-postfix-parity-run-s27.txt` | 09:09:03 | `e4f38a3efcafc13384bb33edaf8e60100c7efb86737a3e00359c88ff3ad300f6` | no (rewritten before companion) |
| `plans/work-p5-postfix-parity-run-s27.md` | 09:09:22 | `c793875a53d2c9417038af4c8f2fcccc3ce3856a0e0e5462e8aad4fcd305499a` | no |

### 1e. §D–§F — decisions, ledger, evidence set, exit criterion

| File | mtime | sha256 | Changed? |
|---|---|---|---|
| `decisions.md` | 08:43:04 | `ca76a4978655ddadf755b136d87e41bac0729f363224365769ff85b3ec874164` | no |
| `plans/phase5-exception-ledger.md` | 08:21:13 | `4d4b97d3590d00a1f6f0065004240e51f179ab919858e3ea142313522a0f3f1c` | no |
| `PARITY.md` | 09:11:28 | `92e07106e7b234f534a2e3c825755da5fe3edf1c6e34c83abdcd76cf3071e9e4` | no |
| `plans/work-p5-parity-clauses-quote-s27.md` | 09:04:39 | `058006ca8052f4a4599865198f9186c719cef7a7c1b00086092b905ab52c68ac` | no |
| `plans/work-p5-parity-clauses-quote-fix-s27.md` | 09:05:32 | `a121eca1cd47802892c293a8ef64d0f928212277640c6dec3c94e5fe0019dd2a` | no |
| `plans/work-p5-c16-ecc-test-coverage-s27.md` | 08:35:46 | `7a2369716cec7ded7d87acc4fb846ed61276d3aaca476915d067a74b898559e6` | no |
| `plans/work-p5-c16-native-surface-list-s27.md` | 08:56:10 | `b4d4b4184050a4c289f12de3ea8887cefc28a3466f9bda6402d6b8013efe2c4d` | no |
| `plans/work-p5-c16-postfix-recipe-s27.md` | 08:37:40 | `2c4d8d755116cb44857a11b42b69034e34be35e2ef2f438d38c4d8ef7258aa0b` | no |
| `plans/work-p5-c16-completion-readiness-s27.md` | 08:30:11 | `8e951d47c6c455d02a7421e816593316233348c79a964eb86d85c5178dfc524e` | no |
| `plans/work-p5-c16-d4-history-ground-s27.md` | 08:33:35 | `53398767bde2aedf740fed4c052a0b17cff8619e92df59c09dd0d419c76854f6` | no |
| `plans/phase5-exit-criteria.md` | 12-16 12:49:57 | `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df` | no |
| `memdio-issues.md` | 12-17 16:03:02 | `d6534d59c69033a263946d6fa2f6caa84efb7f4b3d0553eedb10ce8b685ce8a5` | no |
| **`status.md`** | **09:55:40** | **`852bf4fc0ebf919b5a7d3ee204b9cda9235d06708bf01d37c33359380c2ccd6f`** | **CHANGED after 09:30** |

### 1f. §G — HEAD-provenance Rust source files

| File | mtime | sha256 | Changed? |
|---|---|---|---|
| `memdio-rs/src/{dsp.rs,lib.rs,multichannel.rs}` | 12-17 04:08 / 04:34 / 04:34 | `114e732a…`, `d6708630…`, `bfa3b2f1…` (full values in §1b/1c) | no |
| `memdio-rs/tests/byte_parity.rs` | 12-17 07:16:48 | `9bfab8061eddb8202b2840ecd20026b7888ed1880781e272c0259a0d5d9f739e` | no |
| `memdio-rs/tests/dsp_parity_and_ecc.rs` | 12-17 04:33:32 | `36d90286b1e9896e099e638aadec81ad48af957213e54b5b3480b69b1f6c6a85` | no |

## 2. Files that changed after the 09:30:44Z companion write

### 2.1 `status.md` — the only §A–§G citation that moved

- Companion §G (line 144) lists `status.md` among uncommitted working-tree changes **without a
  hash**. No hash assertion in the companion is therefore broken.
- Observed sizes/hashes: at 09:50:00Z → 1,192,388 B, sha `edb56db8c8ac25fd4273f372d9a930532fad88f6727a97b196638c9bbe928faa`
  (recorded in `plans/work-p5-tracked-diff-reverify-s27.md`); at 09:55:40Z → **1,194,929 B, sha
  `852bf4fc0ebf919b5a7d3ee204b9cda9235d06708bf01d37c33359380c2ccd6f`**. It is an append ledger
  under concurrent authorship, so further drift is expected; any companion re-issue should cite
  it as a live value, not a frozen pin.
- HEAD blob remains `24b71cf202ffcbda0b9e8852fdfeded41d046245e7874c3d6ef3ea1442b76e30`; the file
  is still one of the seven modified tracked files.

### 2.2 Cited pins that were checked and still hold

`memdio-rs/README.md` `2f99c7ad…`, `memdio_rs/__init__.py` `79db5302…`, native `.so`
`d70bd1e9…`, contract test `2c1127cc…`, primary evidence `f8c77bdc…` — all byte-identical to the
companion's stated values.

### 2.3 Post-companion artifacts relevant to a companion review (new, not cited in §A–§G)

| Time | File | sha256 | Relevance |
|---|---|---|---|
| 09:39:28 | `plans/work-p5-c16-companion-citation-check-s27.md` | `0d61da2f55ddf1f132386e578ae768d514c1e289e46f8212cb6f63cd8180eca1` | 50+ citations verify, 4 findings; §E/§F labels stale on `ecc-tests` review |
| 09:41:07 | `plans/work-p5-c16-probe-verify-s27.md` | `3221e51f51dc64c0d45f1d3c4b07cb13aa698f38c95de2af96009fc1bc53e102` | probe evidence hash-identical; one text finding |
| 09:41:42 | `plans/review-work-p5-c16-native-surface-list-fix-s27.md` | `b8cb42dbd0150f2e35383b5d23f98fdc407e58494c022859b316ea471fd956cb` | CHANGES_REQUESTED (2 items) |
| 09:42:03 | `plans/review-work-p5-index-c13-c16-proposal-s27.md` | `9153138bf58c29d7e6d0713ef7ef8b22a8b92db6228464783c6e58082d6676c0` | APPROVED (index rows only) |
| 09:42:10 | `plans/work-p5-c16-d4-final-check-s27.md` | `32769ef2720cb2714ab6d04ec1b7d26b3eb78e10b36d0f87cf6676ca435bd812` | D4 claim grounded as corrected; 3 actions remain |

These are successors/checks written *after* the companion; none invalidates a cited hash. The
companion's §F "Explicitly PENDING reviews" list is stale for `work-p5-c16-ecc-tests-s27` (now
reviewed CHANGES_REQUESTED) and should be refreshed at the next revision.

## 3. Conclusion

Every distinct file cited across companion §A–§G was hashed live. **Only `status.md` changed
after the 09:30:44Z write**, and it carries no pinned hash in the companion, so no factual assertion
in §A–§G is invalidated. Every pinned hash (primary evidence, README, module, `.so`, contract test)
still reproduces. The task's suggested examples (ecc fix2, parity-clause fix, D4 final check,
ledger, decisions) are either pre-09:30 files or new post-companion artifacts, not changed citations.
For companion review prep, the actionable items are the stale §E/§F review labels (§2.3) and the
live `status.md` value (§2.1). Read-only; no file was modified and no Git-mutating action was taken.
