# P5 C4 — codec-matrix evidence facts (rx, s26)

**Task:** verify live that `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` is
2,818 B / 34 lines and `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` is
2,817 B / 34 lines; write `plans/work-p5-c4-evidence-facts-rx-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no benchmark. Both recorded pytest commands were
re-executed read-only (no bytecode, no pytest cache: `PYTHONDONTWRITEBYTECODE=1`, `-p no:cacheprovider`;
`.pytest_cache` mtime unchanged, tracked modifications unchanged).
**Capture:** 2026-12-18T04:39–04:50Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citations.** `c4a :N` = `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt`;
`c4b :N` = `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt`.

---

## 0. Verdict

**Both records are exactly as stated — 2,818 B / 34 lines and 2,817 B / 34 lines — and the reported
result reproduces today: `--collect-only` finds the same 12 tests, and both recorded commands exit 0 with
`12 passed`, 0 skipped, output identical to the record once the runtime figure is normalised. New this
pass: the two legs differ only in a `MEMDIO_USE_RUST` value that this suite never reads.**

| Property | `c4a` (USE_RUST=0) | `c4b` (USE_RUST=1) |
|---|---|---|
| Bytes | **2,818** | **2,817** |
| Lines | **34** | **34** |
| SHA-256 | **`8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b`** (prefix `8787971e`) | **`8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246`** (prefix `8d94c63b`) |
| Git blob | `46270b042a10f257a6221623ad6e6a1615c42d98` | `0b56d602425c1a3d287835d11d46760c93f09717` |
| Tracked / clean | tracked, `git status --porcelain` empty | tracked, porcelain empty |
| Committed in | `dfdef82`; path absent at `64fae9b` | `dfdef82`; path absent at `64fae9b` |
| mtime (UTC) | 2026-12-17 04:35:42.434967537 | 2026-12-17 04:35:51.347967962 |
| Snapshot copies | final tree only; s24 manifest **0** entries | final tree only; s24 manifest **0** entries |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 `c4a` is 2,818 B | **VERIFIED** | `stat -c %s`, `wc -c`, `git cat-file -s HEAD:c4a` and the final-tree copy all read 2,818 |
| K2 `c4a` is 34 lines | **VERIFIED** | `wc -l` 34, `awk END{NR}` 34; last byte `\n` |
| K3 `c4a` SHA-256 starts `8787971e` | **VERIFIED** | Full digest given above |
| K4 `c4b` is 2,817 B | **VERIFIED** | `stat -c %s`, `wc -c`, `git cat-file -s HEAD:c4b` all read 2,817 |
| K5 `c4b` is 34 lines | **VERIFIED** | `wc -l` 34, `awk END{NR}` 34; last byte `\n` |
| K6 `c4b` SHA-256 starts `8d94c63b` | **VERIFIED** | Full digest given above |
| K7 Both tracked, committed, clean | **VERIFIED** | `git ls-files -s` mode 100644, blobs above; `git hash-object` reproduces both; porcelain empty for both; `git log -1` → `dfdef82` 2026-12-17 08:28:07Z |
| K8 Both records are new in `dfdef82` | **VERIFIED** | `git rev-parse 64fae9b:<path>` returns an empty rev (path absent at the base commit) for both |
| K9 Snapshot placement | **VERIFIED** | Present in the **final** tree only (s24 tree: absent for both), **0** s24-manifest entries and exactly **2** final-manifest entries — 2,818 B and 2,817 B; the 04:35Z mtimes precede the 07:51:12Z capture |
| K10 The two files differ in exactly four lines | **VERIFIED** | `diff`: `:1`–`:2` (the `USE_RUST=0/1` title and the evidence-filename line), `:8` (the env prefix in the recorded command), `:21` (`12 passed in 14.66s` vs `12 passed in 9.34s`). The 1-byte size delta equals `len("14.66s") - len("9.34s")` = 6 − 5 |
| K11 12 collected tests are the 12 `def test_` bodies | **VERIFIED** | `grep -cE '^def test_'` = 12, `parametrize` = 0, `pytest.skip` = 0 in the suite; `--collect-only -q` reports `12 tests collected in 0.02s` with the same twelve names as `c4a :28–32` |
| K12 The "12 passed" result reproduces | **VERIFIED (re-execution)** | `MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` → rc **0**, `12 passed in 13.20s`; `MEMDIO_USE_RUST=1 …` → rc **0**, `12 passed in 13.63s`; both runs show the same `............ [100%]` line and the same three `pytest_asyncio` warning lines as `c4a :16–21` |
| K13 Live output equals the recorded block | **VERIFIED** | The recorded output block is 795 B (`c4a`) / 794 B (`c4b`); after normalising only the `in N.NNs` runtime, the live stdout has the same 5 non-empty lines, in the same order, byte for byte — a `difflib` comparison is empty |
| K14 "0 skipped" reproduces | **VERIFIED** | The string `skipped` occurs **0** times inside the recorded BEGIN/END output block, and **0** times in the live replay; the 3 file-wide hits are the verdict prose (`0 skipped` at `:25`, the quoted `"skipped"` at `:26`) which sits outside the output block |
| K15 Header versions and host are accurate | **VERIFIED** | Python 3.11.2 (`.venv/bin/python`), `pytest 9.2.0`, `/etc/os-release` `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"`, `uname -a` → `Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep 4 09:10:14 UTC 2026 x86_64 GNU/Linux`; the record's note that `Ubuntu` appears only in the kernel build string is correct |
| K16 Criterion 4 is the one exercised | **VERIFIED** | `plans/phase5-exit-criteria.md:8`: "Codec matrix, including exact signal normalization and MC3M framing, passes. Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` exits 0. **Local-only.**" — both records run that module with `MEMDIO_PARITY_REQUIRE=1` and both exit 0 |
| K17 `MEMDIO_USE_RUST` cannot affect this suite (new check — D1) | **VERIFIED** | `memdio_rs/__init__.py` (382 L, sha `3ba5d3b0…`) imports only `math`, `struct`, `zlib`, `typing`, `numpy` — no `_loader`, no environment read; `import memdio_rs` with `MEMDIO_USE_RUST=0` and with `=1` leaves `"memdio_rs._loader" not in sys.modules` in both cases and the package exposes no `using_rust` attribute; `memdio/` has **0** occurrences of the variable; the suite imports `memdio_rs` directly (`:36`) and its `rust` fixture is `require_native()` → `memdio_rs_native` (`:63`, `tests/_parity_native.py:224`) |
| K18 The gate itself is live and hard (`MEMDIO_PARITY_REQUIRE=1`) | **VERIFIED** | `tests/_parity_native.py:67` reads only `MEMDIO_PARITY_REQUIRE`; when truthy every failure path raises `NativeExtensionRequired` / `RuntimeError` and never skips (`:225–245`), consistent with `c4a :14` |
| K19 INDEX row matches the records (new check) | **VERIFIED** | `phase5-results/INDEX.md:14` names **both** files as "(2)", says "Both legs exit 0, 12/12 passed, 0 skipped; proper evidence header" — accurate, and unlike the c10/c15 rows it is not stale |

**Count:** 19 of 19 claims verified (K12/K13/K14/K17 by read-only re-execution, K9 by manifest parsing,
K10 by `diff`, K11/K18 by reading the suite and gate), 0 partial, 0 wrong. Five notes (D1–D5).

## 1. Shape of each record (34 lines)

| Lines | Content |
|---|---|
| 1–14 | Header comments: criterion 4 quote and session, recorded UTC, working dir, exact command with the `MEMDIO_USE_RUST=0/1` prefix, interpreter, pytest version, host OS (`Debian`, with the "never ubuntu" note), `uname -a`, gate note |
| 15–22 | `--- BEGIN FULL OUTPUT ---` … `--- END FULL OUTPUT ---`: the three-line `pytest_asyncio` deprecation warning, blank, `............ [100%]`, `12 passed in 14.66s` / `9.34s` |
| 23–24 | `Exit code: 0` and a blank line |
| 25–26 | Result line (12 passed / 0 failed / 0 skipped / 0 errored) and the claim that `skipped` is absent from the run output |
| 27–32 | The required-test set — twelve names, exactly the suite's twelve `def test_` functions |
| 33–34 | Skip-policy verdict: with 0 skips the "fail if a required test is skipped" rule does not trigger |

Neither record carries a `HEAD`, branch or repository line (0 matches for `^(HEAD|Branch|Repository)`),
matching the other s24 batch records.

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Moderate (the two "legs" exercise no backend difference)** | `MEMDIO_USE_RUST` is read only by `memdio_rs/_loader.py:24`, and nothing in the codec-matrix import chain reaches that module: the suite imports the pure-Python `memdio_rs` package (`memdio_rs/__init__.py`, no loader import, no env read — empirically `_loader` is not even in `sys.modules` under either value), while the native side always comes from `require_native()`. So `USE_RUST=0` and `USE_RUST=1` run the identical test path, and the only observed difference is the runtime figure (14.66 s vs 9.34 s; live 13.20 s vs 13.63 s, i.e. noise). The pair still proves stability across two runs and both satisfy criterion 4, but it is not a Python-vs-Rust backend matrix; the genuine opt-in split is tested in `tests/test_loader_pipeline_parity.py` |
| D2 | Minor (command spelling vs criterion) | Criterion 4 prescribes `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py`; both records add `MEMDIO_USE_RUST=0/1` and invoke `.venv/bin/python -m pytest`. The interpreter is the same and `MEMDIO_PARITY_REQUIRE=1` is present, so the proof obligation is met, but an exact-string check against the criterion fails |
| D3 | Minor (no revision pin) | Neither record names `HEAD` or a branch, and neither path existed at `64fae9b` (added in `dfdef82`), so the evidence pins a wall-clock time (2026-12-17T04:35Z) rather than a commit. Mitigation: both files are now tracked and clean, and the suite plus its inputs are pinned in the final snapshot manifest |
| D4 | Informational (timestamp wording and timing arithmetic) | `c4a :5` says the runs were "executed minutes earlier", but the stamps are seconds: recorded UTC 04:35:06Z, file mtimes 04:35:42.435 and 04:35:51.348 (+36.4 s, +45.3 s). The two writes are 8.913 s apart while the second run reports 9.34 s, so the legs cannot both have been written immediately after their own run in strict sequence — most likely both ran first and the records were composed afterwards, or the figures are ±0.4 s imprecise. No effect on PASS |
| D5 | Informational (self-referential "skipped" claim) | `c4a :26` says "the string `skipped` does not appear anywhere in the run output". That is true of the BEGIN/END block (0 occurrences, confirmed live), but the same file uses the word three times in its own verdict prose, so a naive `grep skipped` over the file reports 3 hits. The sentence is correctly scoped to the output block |

None of the notes changes the fact set: both files are byte-exact against the stated sizes, line counts
and hashes; both are tracked, committed and clean, present in the final snapshot only and added in
`dfdef82`; the suite collects and passes the same 12 tests in a read-only replay with output equal to the
record apart from the runtime figure; and criterion 4's `MEMDIO_PARITY_REQUIRE=1` exit-0 requirement is
satisfied with the native extension genuinely loaded.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build and no
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`,
`git rev-parse`, `git hash-object`, `git log`, `git status`, `git grep`, `ls`, `grep`, `awk`, `od`,
`sed`, `diff`, `uname`, `cat /etc/os-release`, `.venv/bin/python -VV`, `pytest --version`,
`--collect-only`, one replay of each recorded pytest command (module-scoped, `PYTHONDONTWRITEBYTECODE=1`,
`-p no:cacheprovider`; stdout captured to `/tmp/opencode/`), plus `python3` / `.venv/bin/python` for
manifest parsing, block byte counts and timing arithmetic. Caveats: (a) the worktree is shared and
volatile, so HEAD, status and untracked counts are point-in-time; (b) both records are tracked and clean,
so any later edit would appear in `git status`; (c) `.pytest_cache` was left untouched (mtime
2026-12-16 18:17:44) and the three pre-existing tracked modifications were unchanged before and after.
