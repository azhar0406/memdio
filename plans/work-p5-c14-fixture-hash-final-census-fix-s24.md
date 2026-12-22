# P5-C14-FIXTURE-HASH-FINAL-CENSUS — FIX (s24)

**Task:** address all four numbered `CHANGES_REQUESTED` items of `plans/review-work-p5-c14-fixture-hash-final-census-s24.md` against `plans/work-p5-c14-fixture-hash-final-census-s24.md`.

**Mode:** READ-ONLY. The only workspace write is this file; no source, evidence, JSON, review or plan file was edited, no Git mutation, no network or credential access, no tests or benchmarks. All numbers below were recomputed locally at capture time.

**Capture:** 2026-12-17T11:45:51Z UTC · **HEAD:** `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. All counts/hashes are time-scoped to this capture; concurrent writers can change the worktree afterwards.

**Disposition: PASS — complete 24/24 census, no size or SHA-256 discrepancy.** The prior s24 census is superseded: its claimed mismatch and its partial "24-file" list were wrong (see §2, §3).

## 1. RC1 — authoritative 24-file membership and complete size/hash/evidence census

### 1.1 Authoritative membership

The C14 evidence JSON `phase5-results/c14-phase4-schema-fixture.json` (9,403 B, SHA-256 `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`, `overall: PASS`, criterion 14, plan `plans/phase5-exit-criteria.md`) defines the authoritative membership. It has **4 fixture entries**, each with one `aggregate_path` and five `round_docs` (`n_round_docs: 5`):

- **4 aggregate files** (`fixtures[i].aggregate_path`) + **20 round-document files** (`fixtures[i].round_docs`) = **24 unique paths**.
- All 24 are under `phase4-results/{mac2,a37}/results/{short,long}/` (one aggregate + five timing round docs per machine/workload). None is `phase5-results/c14-phase4-schema-fixture.json` itself or a source-snapshot benchmark file.
- A directory glob is **not** the set: at capture, `phase5-results/**/*.json` = **296** JSON files and `phase4-results/**/*.json` = **84** JSON files. The original s24 §2 list (the evidence JSON plus three `source-snapshot-final-s24/tree/...` benchmark/parity files) was **not** the 24 C14 fixtures and is withdrawn.

### 1.2 What the evidence JSON records, and the hash/size baseline

- The evidence JSON contains **no `sha256`, `size` or hash fields** for the fixtures or its own file (verified by parsing and token search). It records fixture paths, per-fixture checks and verdicts only.
- Per fixture, it records **7/7 checks PASS**, `reaggregation.verdict == PASS`, and `verdict == PASS` for all four fixtures: fixture[0] `short`: PASS, 7 checks allPASS=True, reaggregation=PASS, 5 round_docs, fixture[1] `long`: PASS, 7 checks allPASS=True, reaggregation=PASS, 5 round_docs, fixture[2] `short`: PASS, 7 checks allPASS=True, reaggregation=PASS, 5 round_docs, fixture[3] `long`: PASS, 7 checks allPASS=True, reaggregation=PASS, 5 round_docs.
- Because the evidence JSON has no hashes/sizes, the only authoritative in-repo size+SHA-256 record for these paths is the snapshot manifest `phase5-results/source-snapshot-final-s24/manifest.json` (snapshot id `p5-final-s24-20261217T075112Z-faa149c6`, captured `2026-12-17T07:51:12Z`, base HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e`, **1542 `files[]` entries**, each with `path`/`size`/`sha256`).
- **Manifest integrity verified:** recomputing the manifest `identity_recipe` (SHA-256 over sorted `<path>\t<sha256>\n` lines for all 1542 entries) gives `faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88`, equal to the recorded `identity_digest`.
- Every row below compares the **current live repo-root fixture** and its **snapshot-tree copy** (`phase5-results/source-snapshot-final-s24/tree/<path>`) against that path's manifest `(size, sha256)`. `MATCH` requires both size and SHA-256 to be identical.

### 1.3 Complete census — all 24 members

| # | Fixture path (live, repo-root) | Live size (B) | Live SHA-256 | Manifest match (live) | Snapshot copy match | Evidence reference |
|---:|---|---:|---|---|---|---|
| 1 | `phase4-results/mac2/results/short/postfix-parity-mac.json` | 9628 | `8c3ddcdff8f6e16d0a721eecee531bb07d6f251a6c67f766bdf6e7642023ccc5` | MATCH | MATCH | fixture[0] aggregate_path (`short`) |
| 2 | `phase4-results/mac2/results/short/postfix-timing-mac-short-r01.json` | 4522 | `8b1a758b699cd4970d471eaccd5470dee1eeafb7f96e9b30f59dbdae0b560fa0` | MATCH | MATCH | fixture[0].round_docs[0] (`short`) |
| 3 | `phase4-results/mac2/results/short/postfix-timing-mac-short-r02.json` | 4519 | `0edd65f61627896d0664cbe1e52d64fd476c0465775911a326acf7193c29e787` | MATCH | MATCH | fixture[0].round_docs[1] (`short`) |
| 4 | `phase4-results/mac2/results/short/postfix-timing-mac-short-r03.json` | 4521 | `9780810ac9ac0aa2a3fb81634730ac834c834d9771b13671b8a43a8fd976cdb1` | MATCH | MATCH | fixture[0].round_docs[2] (`short`) |
| 5 | `phase4-results/mac2/results/short/postfix-timing-mac-short-r04.json` | 4516 | `52dcaa2ccda1022b49c218cf35edaff9475bd66da57ba248a83b12dd58451ade` | MATCH | MATCH | fixture[0].round_docs[3] (`short`) |
| 6 | `phase4-results/mac2/results/short/postfix-timing-mac-short-r05.json` | 4520 | `cbdc338f05099180f7acee1ea302c08ef68cff8e9fe0344ed59346b7b03d37bd` | MATCH | MATCH | fixture[0].round_docs[4] (`short`) |
| 7 | `phase4-results/mac2/results/long/postfix-parity-mac.json` | 9622 | `dda42798da1331c84f8fb7dde319fed39f8a9c231b3d64305dbc57584ac66f40` | MATCH | MATCH | fixture[1] aggregate_path (`long`) |
| 8 | `phase4-results/mac2/results/long/postfix-timing-mac-long-r01.json` | 4524 | `98682d5012bde63bf3372c61b1dd5dd9defaa7992b35b9f4ac57565ba51f7456` | MATCH | MATCH | fixture[1].round_docs[0] (`long`) |
| 9 | `phase4-results/mac2/results/long/postfix-timing-mac-long-r02.json` | 4523 | `7e32e62329c64c429ac178a4d15d567566b997b36a37d333e95bc6fd6fd2a75b` | MATCH | MATCH | fixture[1].round_docs[1] (`long`) |
| 10 | `phase4-results/mac2/results/long/postfix-timing-mac-long-r03.json` | 4518 | `293d52884e604b2fbccbf396e290311cc1360fc98b447c0d85d34ff3d4cb7b97` | MATCH | MATCH | fixture[1].round_docs[2] (`long`) |
| 11 | `phase4-results/mac2/results/long/postfix-timing-mac-long-r04.json` | 4525 | `2cbe6de51984c4732429e5540fdd73626e7532e6c0c7eb05e66a781449b331e8` | MATCH | MATCH | fixture[1].round_docs[3] (`long`) |
| 12 | `phase4-results/mac2/results/long/postfix-timing-mac-long-r05.json` | 4520 | `ecfd2271fdb5d6e1c6c1783a3d88387d3198ad239c5cbf9f32516e0b98f2b21d` | MATCH | MATCH | fixture[1].round_docs[4] (`long`) |
| 13 | `phase4-results/a37/results/short/postfix-parity-a37.json` | 9735 | `c1ff374a9706835c17e4def45dc85e7af9624bf90a0bce73d4f2e028b8262ee6` | MATCH | MATCH | fixture[2] aggregate_path (`short`) |
| 14 | `phase4-results/a37/results/short/postfix-timing-a37-short-r01.json` | 4564 | `fa141f0fa63c1ad6d56c175215e26cfee7bd3fb98d1e77e9854e22c22def7583` | MATCH | MATCH | fixture[2].round_docs[0] (`short`) |
| 15 | `phase4-results/a37/results/short/postfix-timing-a37-short-r02.json` | 4558 | `b8250f134d33745bc3530ad2e564642540c22212874687f1f870e426bd059deb` | MATCH | MATCH | fixture[2].round_docs[1] (`short`) |
| 16 | `phase4-results/a37/results/short/postfix-timing-a37-short-r03.json` | 4565 | `145b770659ec7c5670f0736154e490adfdaf67dd898e8a743f20ebd7bed5065d` | MATCH | MATCH | fixture[2].round_docs[2] (`short`) |
| 17 | `phase4-results/a37/results/short/postfix-timing-a37-short-r04.json` | 4563 | `d782860b633dccf5ee14eaa9b86e841463db3bd875bfdc75d7e5427e37f3bdd6` | MATCH | MATCH | fixture[2].round_docs[3] (`short`) |
| 18 | `phase4-results/a37/results/short/postfix-timing-a37-short-r05.json` | 4559 | `8242835bfecdd36e4fb63e7b294286dc181f6d2e322119d13c229cc7e7da3728` | MATCH | MATCH | fixture[2].round_docs[4] (`short`) |
| 19 | `phase4-results/a37/results/long/postfix-parity-a37.json` | 9713 | `150d596ec7da98aafd5522dd3a9e86808d01a68282c399459d4b8e67631922a0` | MATCH | MATCH | fixture[3] aggregate_path (`long`) |
| 20 | `phase4-results/a37/results/long/postfix-timing-a37-long-r01.json` | 4561 | `a3ebf22133a42d84847d8d4dbc7899a68dd6864b143495d71e23e7d0b39c2a3f` | MATCH | MATCH | fixture[3].round_docs[0] (`long`) |
| 21 | `phase4-results/a37/results/long/postfix-timing-a37-long-r02.json` | 4562 | `2bf46149ff22835d8acc362599703b71a6d8479cf29b233b7bf2af2fc0b9332b` | MATCH | MATCH | fixture[3].round_docs[1] (`long`) |
| 22 | `phase4-results/a37/results/long/postfix-timing-a37-long-r03.json` | 4567 | `aca3cfd3a6fddd39bbc6ece063f85b283f0c1370192ba0e57d5ecbf2fa115ea7` | MATCH | MATCH | fixture[3].round_docs[2] (`long`) |
| 23 | `phase4-results/a37/results/long/postfix-timing-a37-long-r04.json` | 4564 | `1d01b92853ad6685efd16044456fb74025e2b660fd976d718812c51ada549690` | MATCH | MATCH | fixture[3].round_docs[3] (`long`) |
| 24 | `phase4-results/a37/results/long/postfix-timing-a37-long-r05.json` | 4563 | `2df8c4a60866e654e4e52882eee5beb8dae1e7774a59a5de5e7a93b9f613a48e` | MATCH | MATCH | fixture[3].round_docs[4] (`long`) |

**Totals:** 24 files; **129,532 bytes**; **24/24 live size+SHA-256 MATCH** the manifest; **24/24 snapshot copies MATCH**; **0 mismatches, 0 missing**.
The evidence JSON itself is also listed in the manifest (`phase5-results/c14-phase4-schema-fixture.json`: 9,403 B, `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`), and its live bytes match that entry; it is the evidence record, not one of the 24 fixture members.

## 2. RC2 — corrected evidence provenance for the alleged mismatch

- The prior file attributed `d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95` to the C14 fixture/evidence and inferred a 452-byte evidence record. **That provenance is wrong and is withdrawn.**
- `d424815f…` is the SHA-256 of **`memdio-rs/Cargo.lock`** (21,749 B live, recomputed `d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95`; manifest entry `memdio-rs/Cargo.lock` size 21,749 / same SHA-256). The cited `phase5-results/c12-rust-verification-loop.txt` identifies it as the Cargo.lock snapshot input hash at lines 23 and 27 (`#   Cargo.lock sha256 (this snapshot): d424815f…` and `d424815f…  memdio-rs/Cargo.lock`); it also appears in `phase5-results/c12-raw-final-s24-fix2/input-hashes.txt:2` and `phase5-results/c1-goldens-check-final-s24.txt:35` as `memdio-rs/Cargo.lock`.
- No 452-byte C14 fixture or C14 evidence-JSON record was located; the 452 B figure had no evidenced source and is withdrawn. The 21,749 B Cargo.lock is not an evidence JSON either.
- The actual C14 evidence record is `phase5-results/c14-phase4-schema-fixture.json` (9,403 B, `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`), and it matches its own manifest entry. The live fixture files have **no discrepancy** against the manifest, so the claimed "MISMATCH", the inferred "stale snapshot" explanation, and the statement that the live file differs from recorded evidence are all withdrawn.
- Note: `plans/work-p5-c14-fixture-census-s25.md` (a separate concurrent report) reached the same 24/24 match and Cargo.lock provenance; this fix independently recomputed the values from the live files and manifest.

## 3. RC3 — corrected method, paths, and historical-vs-live distinction

### 3.1 Non-writing, scoped method

- The prior method `find phase5-results -type f -name '*.json' -print0 | xargs -0 sha256sum > c14_fixture_cash.sha256` (and the `c14_fixture_sizes.txt` companion) is **withdrawn on both counts**: it hashed all phase5-results JSON files (296 at capture; includes nested source snapshots), not the 24 C14 fixtures, and its relative redirection targets would create files in the repository root, contrary to read-only/no-mutation.
- The replacement reads the 24 paths from the evidence JSON and hashes only those paths in memory, printing rows to stdout or raising on any mismatch; it writes nothing to the repo (persist to `/tmp/opencode/...` only if a copy is needed). See §5.

### 3.2 Paths and sizes corrected

- The 24 live fixture paths are those in the §1.3 table (`phase4-results/...`). The snapshot copies are under `phase5-results/source-snapshot-final-s24/tree/` at the same relative path; both sets currently match the manifest, and their bytes are identical to each other for all 24 rows.
- The three files cited in prior §2 are **not C14 fixture members**, and their claimed sizes/hashes were wrong. Actual values at capture (both live and snapshot copy are identical):

| File (live repo-root path) | Live size (B) | Live SHA-256 | Snapshot copy under `source-snapshot-final-s24/tree/` | Snapshot size / SHA-256 | Prior claimed size |
|---|---:|---|---|---:|---|
| `experiments/atto_benchmark/results_combined/atto_benchmark_combined.json` (combined benchmark JSON) | 297,555 | `3a8d25ae0ba4c7e2582bbf0189414cda9969af0278366969fcea9df59d7391e7` | `phase5-results/source-snapshot-final-s24/tree/experiments/atto_benchmark/results_combined/atto_benchmark_combined.json` | 297,555 / `3a8d25ae0ba4c7e2582bbf0189414cda9969af0278366969fcea9df59d7391e7` | 7,551 (wrong) |
| `experiments/atto_benchmark/results_remote_recovered/atto_benchmark_results.json` (remote-recovered results) | 142,064 | `4e1e85b401f5cb6c9c426d8043e65276b23dacb504ae2930b6e9da7057d484dc` | `phase5-results/source-snapshot-final-s24/tree/experiments/atto_benchmark/results_remote_recovered/atto_benchmark_results.json` | 142,064 / `4e1e85b401f5cb6c9c426d8043e65276b23dacb504ae2930b6e9da7057d484dc` | 23,812 (wrong) |
| `tests/parity_vectors/codec_vectors.json` (parity codec vectors) | 2,272,381 | `16a46764360f0229971e22d0fa2b9181fd0ac833e44489b04c461bc67e251ef1` | `phase5-results/source-snapshot-final-s24/tree/tests/parity_vectors/codec_vectors.json` | 2,272,381 / `16a46764360f0229971e22d0fa2b9181fd0ac833e44489b04c461bc67e251ef1` | 2,342 (wrong) |

- The nested path printed in prior §2 (`phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/experiments/atto_benchmark/results_combined/atto_benchmark_combined.json`) is just another snapshot-tree copy of the combined benchmark file (297,555 B / `3a8d25ae…`), not the live path; the live path is `experiments/atto_benchmark/results_combined/atto_benchmark_combined.json`. `codec_vectors.json` is 2,272,381 B / `16a46764…` (not 2,342 B), and the remote-recovered JSON is 142,064 B / `4e1e85b4…` (not 23,812 B), matching the review notes.

## 4. RC4 — ignore claim substantiated (scoped to all 24)

- Claim as stated in the prior file ("No gitignored entries among these files") is now substantiated for the actual set: `git check-ignore -v -- <all 24 fixture paths>` returned exit status **1** with empty stdout/stderr, i.e. **none of the 24 paths matches any ignore rule** at capture.
- Independently, `git ls-files` lists all **24/24** paths as tracked, and `git status --porcelain -- <24 paths>` is empty. This scopes only to the 24 C14 fixture paths; it is not a claim about all of `phase5-results`.

## 5. Read-only reproduction commands

From `/home/node/work/memdio` (no redirection into the repository):

```bash
git rev-parse HEAD
python3 - <<'PY'
import json, hashlib, pathlib
root = pathlib.Path(".")
ev = json.load(open("phase5-results/c14-phase4-schema-fixture.json"))
man = json.load(open("phase5-results/source-snapshot-final-s24/manifest.json"))
by = {e["path"]: e for e in man["files"]}
paths = []
for f in ev["fixtures"]:
    paths.append(f["aggregate_path"])
    paths.extend(f["round_docs"])
assert len(paths) == len(set(paths)) == 24
ok = 0
for p in paths:
    b = (root / p).read_bytes()
    h = hashlib.sha256(b).hexdigest()
    m = by[p]
    live = (len(b), h) == (m["size"], m["sha256"])
    sb = (root / "phase5-results/source-snapshot-final-s24/tree" / p).read_bytes()
    snap = (len(sb), hashlib.sha256(sb).hexdigest()) == (m["size"], m["sha256"])
    print(p, len(b), h, "live=" + str(live), "snap=" + str(snap))
    ok += live and snap
print("total", len(paths), "all_ok", ok == 24)
PY
git check-ignore -v -- $(python3 -c 'import json; e=json.load(open("phase5-results/c14-phase4-schema-fixture.json")); print(" ".join([f["aggregate_path"] for f in e["fixtures"]] + [d for f in e["fixtures"] for d in f["round_docs"]]))')
# exit 1 with no output means none of the 24 is ignored
```

The same script can compute the manifest identity digest over all `files[]` entries (see §1.2); the recorded value reproduced exactly. No output file is created by these commands.

## 6. Prior s24 census claims withdrawn / corrected

| Prior claim | Corrected finding |
|---|---|
| "24 C14 fixture JSON files" listed in §2 (4 rows, one inspected) | Authoritative membership is 24 paths from the evidence JSON (4 aggregates + 20 round docs); prior rows were the evidence JSON plus 3 unrelated snapshot files. |
| 23 rows unenumerated / "(to be filled)" / pending totals | All 24 rows enumerated with size+SHA-256 and 24/24 manifest/snapshot matches; total 129,532 B. |
| `c14-phase4-schema-fixture.json` recorded evidence hash `d424815f…` 452 B, **MISMATCH** | Provenance error: `d424815f…` is `memdio-rs/Cargo.lock` (21,749 B); the C14 evidence JSON is 9,403 B / `8828a0f0…` and matches its manifest entry. No mismatch; stale-snapshot explanation withdrawn. |
| `find phase5-results -type f -name '*.json'` as method, writing `c14_fixture_cash.sha256` / `c14_fixture_sizes.txt` | Hashes 296 JSON files, not 24; relative outputs would write repo-root files. Replaced by scoped in-memory, non-writing script. |
| Snapshot files sized 7,551 / 23,812 / 2,342 B | Actual: 297,555 / 142,064 / 2,272,381 B; live and snapshot copies identical; none is a C14 fixture. |
| "No gitignored entries" (based on `.gitignore` check) | Substantiated: `git check-ignore -v -- <24 paths>` exit 1, no matches; all 24 tracked and clean. |

*Only `plans/work-p5-c14-fixture-hash-final-census-fix-s24.md` was written. The 24 fixture files, evidence JSON, manifest and all reviewed documents were left untouched; no Git mutation was performed.*
