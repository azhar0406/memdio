# E6 staging-integrity verification — operator tree, HEAD 62096dd (read-only, independent)

- **Author:** P-series worker (E6 independent staging-integrity verifier)
- **Date:** 2026-12-11 (UTC)
- **Method:** independently computed every MD5/SHA256 fresh on this operator
  checkout with `md5 -q` / `shasum -a 256`; did NOT trust any previously cached
  value. Nothing was staged, transferred, or run. Reads only.
- **Grounding:** `e6-execution-runbook.md` (S1 restates E5 §3 with renamed
  staging dir + tarball `e6src.tgz`); frozen values per `e5-preflight-runbook.md`
  §2 and `postfix-SOURCE_HASHES.txt` (historical 14-row table) + addendum
  L19–L22 (re-freeze of the three drift rows) + §2.2 drift note.

## HEAD-pin waiver (applies)

The runbook HEAD-pin `6f7ba4806c59c067cccf5d57f94b7a5dc4d44645` is **waived for
this E6 run** (explicit runbook block: "any change outside the gated paths does
not affect the staged tree. The 18-row MD5gate + 3-wheel SHA256gate are the
authoritative integrity checks"). Current `git rev-parse --short HEAD` =
**`62096dd`** (branch `phase0-ci-verify`), full
`62096dd0d60a3b132ad777492445878c83c8939d`. No staging step was executed, so no
stale `/tmp/e6stage` exists and nothing gates off the HEAD number itself.

## (a) 18 gated-path MD5s vs `postfix-SOURCE_HASHES.txt` / E5 §2

expected = frozen manifest current-MD5 column (the approved post-fix freeze).
actual = freshly computed in-pass. Size in bytes from `stat -f %z`.

| # | path | expected MD5 | actual MD5 | size B | verdict |
|---|------|--------------|-----------|--------|---------|
| 1 | `memdio-rs/build.rs` | `8ecf0a8ea337d392625eb87882d64dca` | `8ecf0a8ea337d392625eb87882d64dca` | 8149 | MATCH |
| 2 | `memdio-rs/Cargo.toml` | `c3ab9fad24b76c8c9f5ac1b616bbb4fd` | `c3ab9fad24b76c8c9f5ac1b616bbb4fd` | 3133 | MATCH |
| 3 | `memdio-rs/Cargo.lock` | `f9ab297218649f25379f9416366069ef` | `f9ab297218649f25379f9416366069ef` | 22666 | MATCH |
| 4 | `memdio-rs/rust-toolchain.toml` | `922b98ce0cbbf5a852d2b4621047f717` | `922b98ce0cbbf5a852d2b4621047f717` | 726 | MATCH |
| 5 | `memdio-rs/src/lib.rs` | `2d4695c4ffa1f90340366129f130f79e` | `2d4695c4ffa1f90340366129f130f79e` | 36304 | MATCH |
| 6 | `memdio-rs/src/multichannel.rs` | `d8c15e186a23e9796c1aefb133a15e69` | `d8c15e186a23e9796c1aefb133a15e69` | 46191 | MATCH |
| 7 | `memdio-rs/src/dsp.rs` | `6023dca55fb74a0fb982b890daec167d` | `6023dca55fb74a0fb982b890daec167d` | 13556 | MATCH |
| 8 | `memdio-rs/bench/run_bench.py` | `bd648092b2ddb460c0c6d392df47c6e6` | `bd648092b2ddb460c0c6d392df47c6e6` | 45081 | MATCH |
| 9 | `memdio/core/multichannel.py` | `d77ab2951b521b95bb215c4ee87f6fe6` | `d77ab2951b521b95bb215c4ee87f6fe6` | 12640 | MATCH |
| 10 | `memdio/core/ecc.py` | `0f4788b6ab4e9c31955f5635cdda042e` | `0f4788b6ab4e9c31955f5635cdda042e` | 824 | MATCH |
| 11 | `memdio_rs/_loader.py` | `0c5665b978ea35747f9a396e736b5883` | `0c5665b978ea35747f9a396e736b5883` | 4378 | MATCH |
| 12 | `memdio_rs/__init__.py` | `132eb58e0b8f70b01b77b82f4c7547de` | `132eb58e0b8f70b01b77b82f4c7547de` | 10226 | MATCH |
| 13 | `pyproject.toml` | `80d9c4336e34ccdd66d060de94b41859` | `80d9c4336e34ccdd66d060de94b41859` | 1582 | MATCH |
| 14 | `tests/test_rust_extension.py` | `debf073c2b962b63492ade86576f6f44` | `debf073c2b962b63492ade86576f6f44` | 7117 | MATCH |
| 15 | `tests/test_rust_loader_optin.py` | `992e6f1c50df1228a02143a59df3fbe0` | `992e6f1c50df1228a02143a59df3fbe0` | 8350 | MATCH |
| 16 | `tests/test_rust_loader_selfcheck.py` | `efe770f383573ff57394b77ade65a895` | `efe770f383573ff57394b77ade65a895` | 1509 | MATCH |
| 17 | `tests/test_rust_dsp_cross_language.py` | `8b8f7c76dffd7f765c85d43967533522` | `8b8f7c76dffd7f765c85d43967533522` | 24803 | MATCH |
| 18 | `tests/test_reedsolo_dependency.py` | `0833b0ce779279fda05e49e63520caf7` | `0833b0ce779279fda05e49e63520caf7` | 18098 | MATCH |

**18/18 MATCH.** Rows 11–12 and 8 are the three addendum re-freeze drift rows;
they match their **current (re-frozen)** values, which is what the §2.2
executable gate uses.

### Reference row (NOT in the 18-row gate) — documented drift, reported not hidden

| path | frozen (manifest) | actual (now) | verdict |
|------|------------------|--------------|---------|
| `.github/workflows/rust.yml` | `9961978866e28b0109fbb3258c5aebf5` | `f93482fbde4ba91d2295b79b3b943a2a` | MISMATCH — **reference-only** |

This is the **expected, documented drift**, not an integrity failure. E5 §2.2
(2026-12-10 drift note) and the E6 S1 restatement both exclude `rust.yml` from
the executable 18-row gate: "a CI workflow is not a build/preflight input." The
addendum re-freezes it to `f93482fbde4ba91d2295b79b3b943a2a`. It copies into the
staged tree (§3 `cp .github/workflows/rust.yml`) but the gate checks only the
18 executable rows. **No action required by this drift; it is informational.**

## (b) 3 rebuilt-wheel SHA256s vs E5 §2.1 frozen values

expected = `e5-preflight-runbook.md` §2.1 ("recorded at E4; re-verified 2026-12-10",
archived under `postfix-*` dirs, **never** the stale `mac-rebuild-artifact/` /
`linux-wheel-artifact/` / `target-wheel-artifact/`). actual = freshly computed.

| wheel file (in `postfix-*` dir) | expected SHA256 | actual SHA256 | verdict |
|------|-----------------|---------------|---------|
| `postfix-mac-wheel-artifact/memdio_rs-0.1.0-cp312-cp312-macosx_11_0_arm64.whl` | `1b9f8aba6a356b9d1f405ba7231ad4988200852c7f247d17a7edeecf38543fe3` | `1b9f8aba6a356b9d1f405ba7231ad4988200852c7f247d17a7edeecf38543fe3` | MATCH |
| `postfix-linux-wheel-artifact/memdio_rs-0.1.0-cp311-cp311-manylinux_2_34_x86_64.whl` | `1becd96cc11da290286448a489f2774e388669696ab932bb74e7f886e67b18d2` | `1becd96cc11da290286448a489f2774e388669696ab932bb74e7f886e67b18d2` | MATCH |
| `postfix-pure-wheel-artifact/memdio-0.2.0-py3-none-any.whl` | `48e58543ccf3ed0e60dc128ac70e7c2fbad0756069034d1d8f15d8fd1de83df5` | `48e58543ccf3ed0e60dc128ac70e7c2fbad0756069034d1d8f15d8fd1de83df5` | MATCH |

**3/3 MATCH.** All three are the pure-`postfix-*` rebuild artifacts (the
staging-source set per §2.1's explicit "never the stale …" note); stale
`*rebuild-artifact/` / `*-wheel-artifact/` copies present in the task dir were
deliberately not used.

## (c) Staging-inputs existence

Every path the S1 staging procedure would rsync/cp was confirmed present on the
operator tree before any pack (read-only `[ -f ]` / `ls`). All EXIST:

- Rust package dir: `memdio-rs/` (build.rs, Cargo.toml, Cargo.lock,
  rust-toolchain.toml, src/lib.rs, src/multichannel.rs, src/dsp.rs,
  bench/run_bench.py) — all present.
- Loader package dir: `memdio_rs/` (_loader.py, __init__.py) — present.
- Core package dir: `memdio/core/` (multichannel.py, ecc.py) — present.
- Tests: all five `tests/test_rust_*.py` present.
- Top-level: `pyproject.toml` present.
- CI workflow: `.github/workflows/rust.yml` present (8107 B).
- Three wheels: the three `postfix-*` artifacts present (verified above).

No input is stale `/tmp/e6stage` or absent. The S1 `STAGE=/tmp/e6stage`
stale-check guard (`[ ! -e "$STAGE" ]`) is satisfied: no staging dir was created
in this pass.

## Overall verdict

**PASS — staging integrity is VERIFIED.**

- (a) 18/18 gated MD5s MATCH (the `rust.yml` drift is the expected,
  reference-only, non-gate row — reported and not a failure).
- (b) 3/3 rebuilt-wheel SHA256s MATCH.
- (c) All staging inputs EXIST.
- HEAD-pin waiver correctly applied (62096dd waived; only the gated rows are the
  authoritative check).

This is a **read-only** verdict. No file on the operator tree was modified, no
staging dir was created, nothing was transferred or executed. It does NOT
determine the downstream gate outcome (that requires the on-host run +
`acceptance-rule` per E6 §"Completion record"); it only certifies that the
source on this machine is byte-for-byte the approved frozen set, staging-
ready on both the Mac and Agent37 paths.

## Notes / follow-ups (non-blocking, for the supervisor)

- The E5 freeze HEAD `6f7ba48` differs from the current working-tree HEAD
  `62096dd`. By the explicit waiver, this does not invalidate the 18-row + 3-wheel
  gate; but the working tree is 2 commits ahead of the freeze, so any future
  re-staging should be re-grounded against `git rev-parse HEAD` at that time.
- `rust.yml` drift (`f93482…` vs frozen `996197…`) remains the one open item the
  addendum/c-refreeze tracks (L38 gate-ledger note: "gate's L165 `sums` is
  reference-only"). It does not gate this run.
- Secrets: `mac_ssh.py`, `mac_scp.py`, `a37.py` read credentials from the
  env-server at run time (`ENV_TOKEN` / `MAC_REMOTE` / `MAC_PW`) and never print
  or persist them — confirmed by inspection; none were executed in this pass.