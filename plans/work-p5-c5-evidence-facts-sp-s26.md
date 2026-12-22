# P5 C5 — determinism evidence facts (sp, s26)

**Task:** verify live that `phase5-results/c5-codec-determinism-s24.txt` is 858 B / 19 lines with SHA-256
prefix `9e2b1353`; write `plans/work-p5-c5-evidence-facts-sp-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build and no benchmark. The recorded pytest run
was replayed read-only with `PYTHONDONTWRITEBYTECODE=1 -p no:cacheprovider`, stdout and stderr captured
separately under `/tmp/opencode/`; cargo and maturin were not invoked.
**Capture:** 2026-12-18T05:56–06:04Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Tracked modifications present:
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — all from concurrent agents, none mine.

**Citations.** `c5f :N` = `phase5-results/c5-codec-determinism-s24.txt`; criterion 5 =
`plans/phase5-exit-criteria.md:9`; s24 manifest = `phase5-results/source-snapshot-s24/manifest.json`;
final manifest = `phase5-results/source-snapshot-final-s24/manifest.json`; native gate =
`tests/_parity_native.py:224–243`; module = `tests/test_codec_determinism.py`.

---

## 0. Verdict

**The record is exactly as stated — 858 bytes, 19 lines, SHA-256 `9e2b1353…` — and its run reproduces: the
recorded command exits 0 with 4 passed, and its two-line stdout block is 98 bytes recorded and 98 bytes
live, differing only in the duration.** The file is a compact `key=value` record: command, cwd, UTC
window, full HEAD, manifest path and digest, host, `uname`, Python and pytest versions, platform, the
output block, exit code and a skip/failure verdict. Every field is live-accurate, including the kernel's
double space after `Sep`. The one substantive inaccuracy is the label `--- full pytest output ---`: the
block is **stdout only** — pytest wrote 694 bytes of `pytest_asyncio` deprecation text to stderr, which the
record omits, so the combined run output is 792 bytes. Secondary gaps: the cited manifest is the **s24**
one, captured 2 h 16 m 49 s before the run and holding no c5 entry, and the index row is still PENDING and
names sixteen files that do not exist.**

| Property | Value |
|---|---|
| Path | `phase5-results/c5-codec-determinism-s24.txt` |
| Bytes | **858** (`stat -c %s`, `wc -c`, `git cat-file -s` agree) |
| Lines | **19** (`wc -l`, `awk END{NR}`; last byte `\n`; longest line 116 chars, `:9`) |
| SHA-256 | **`9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`** (prefix `9e2b1353`) |
| Git blob | `45398588c2b640dcca17b6580545776a5cc0b0b8`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z (the path's only commit) |
| mtime (UTC) | 2026-12-17 **06:50:58.906020837** (6.906 s after the recorded `utc_end` `06:50:52Z`) |
| Snapshot copies | final tree **present**, `cmp`-identical, **1** manifest entry; s24 tree **absent**, s24 manifest **0** entries |
| Shape | 12 metadata lines, blank, `--- full pytest output ---`, 2 output lines, closing marker, `exit_code=0`, `skip_or_failure_check` |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 858 B | **VERIFIED** | `stat`, `wc -c` and `git cat-file -s HEAD:` all return 858 |
| K2 19 lines | **VERIFIED** | `wc -l` 19, `awk END{NR}` 19; LF-terminated |
| K3 SHA-256 starts `9e2b1353` | **VERIFIED** | Full digest `9e2b1353…82c17a41`; `git hash-object` reproduces blob `45398588…` |
| K4 Tracked, committed, clean | **VERIFIED** | Sole commit `dfdef82`; porcelain empty; mtime 06:50:58.906Z |
| K5 It is the only c5 record | **VERIFIED** | `phase5-results/c5-*` matches exactly one file, this one; no second generation exists |
| K6 Criterion 5's command (`c5f :1`) | **VERIFIED equivalent** | Criterion: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0. Record: `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py`, `cwd=/home/node/work/memdio` — same env, same module, explicit launcher |
| K7 `HEAD=64fae9be…` (`c5f :5`) | **VERIFIED** | Full 40-char SHA; `dfdef82` (the only later commit) is **1 h 37 m 8.1 s** after the file's mtime, so `64fae9b` was HEAD at 06:50:49 |
| K8 UTC window (`c5f :3–4`) | **VERIFIED plausible to the second** | `utc_start=06:50:49Z`, `utc_end=06:50:52Z` is a 3.0 s window that contains the reported 2.42 s run; the file was written 6.906 s after the end |
| K9 4 tests, exit 0, 0 skipped (`c5f :16,:18–19`) | **VERIFIED (re-execution)** | `--collect-only` returns **4** node ids: `test_ecc_reedsolo_equals_handrolled`, `test_codec_fresh_processes_have_identical_sha256`, `test_bench_ordering_matches_h1_goldens`, `test_native_ecc_matches_both_python_implementations`. Replay with the recorded env: **rc 0**, `4 passed`, 0 skipped, so `exit_code=0` and `skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)` are both accurate |
| K10 The stdout block (`c5f :15–16`) | **VERIFIED to the byte** | Two lines, 79 and 17 chars (`....` with `[100%]`, then `4 passed in 2.42s`); bytes `:15–:16` = **98**, and the replay's stdout is **98** B, identical on line 1 and differing only in the duration (`2.42s` → `3.62s`, both 17 chars) |
| K11 Host and platform (`c5f :8–12`) | **VERIFIED exactly** | `host=a7yr9xquq7`; `uname` matches live `uname -a` character-for-character **including** `Sep  4` (two spaces); `python_version=Python 3.11.2`, `pytest_version=pytest 9.2.0`, and `python_platform` matches `platform.platform()` = `Linux-7.0.0-38-generic-x86_64-with-glibc2.36` |
| K12 The manifest digest (`c5f :6–7`) | **VERIFIED as a real digest, wrong generation** | `sha256sum phase5-results/source-snapshot-s24/manifest.json` = `dbaf5a1d4f64…db1a5cd91`, exactly the printed value; but that manifest is `p5-stable-s24-20261217T043400Z-07a76158`, captured 2 h 16 m 49 s **before** the run and holding **0** c5-determinism entries (D2) |
| K13 `MEMDIO_PARITY_REQUIRE=1` is meaningful here | **VERIFIED in code** | The module imports `require_native` (`:17`) and calls it in its native fixture (`:36`); under a truthy flag `tests/_parity_native.py:224–243` re-raises on every absence path and never skips, so the flag turns an absent extension into a hard failure |
| K14 Snapshot placement | **VERIFIED** | Final tree copy is `cmp`-identical and the final manifest carries one entry (858 B, `9e2b1353`); the s24 tree and manifest predate the file, so the record's own citation cannot locate it there |

**Count:** 14 of 14 claims verified, 0 wrong (K9/K10 by replaying the recorded command with separated
streams, K11 by comparing `platform.platform()` and `uname`, K12 by hashing both manifests, K13 by source
reading). Six notes (D1–D6): four Minor, two informational.

## 1. Structure of the record (19 lines)

| Lines | Content |
|---|---|
| 1–2 | `command=` (env prefix, launcher, module) and `cwd=` |
| 3–4 | `utc_start=` / `utc_end=` (06:50:49Z–06:50:52Z) |
| 5 | Full 40-character `HEAD=` |
| 6–7 | `snapshot_manifest=` path and its `snapshot_manifest_sha256=` (the s24 digest, D2) |
| 8–9 | `host=` and `uname=` (two spaces after `Sep`, exact) |
| 10–12 | `python_version=`, `pytest_version=`, `python_platform=` |
| 14–17 | `--- full pytest output ---`, the two stdout lines, `--- end pytest output ---` |
| 18–19 | `exit_code=0` and `skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)` |

There is no rustc, cargo, maturin, pyo3 or native-provenance data, and no snapshot id (D4).

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Minor (the "full pytest output" label is false: stderr is missing)** | The block between the markers is pytest's **stdout** only — 98 bytes. pytest also wrote **694 bytes** to stderr (the `pytest_asyncio` deprecation warning: the plugin path line, the 429-character explanation, a blank line and the `warnings.warn(...)` call site), which the c3, c4 and c7 records all include in their merged blocks. The complete combined output would be **792** bytes. Nothing contradicts the result — the run did pass — but "full" overstates what was captured |
| D2 | Minor (the cited manifest predates the run and cannot contain the file) | `snapshot_manifest` names the **s24** manifest (`dbaf5a1d…`, captured 04:34:00Z), i.e. 2 h 16 m 49 s before `utc_start` and holding **0** c5-determinism entries; the file is actually recorded in the **final** manifest (`b3944c7e…`, captured 07:51:12Z, 1 entry, `cmp`-identical). The printed digest is genuine but points at the wrong generation, so it cannot be used to find the file |
| D3 | Minor (the index row is still PENDING and names files that never existed) | `phase5-results/INDEX.md:15` lists `c5-determinism-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` (16) with marker **PENDING** and an empty notes cell. No path matches `phase5-results/c5-determinism-USE_RUST*` (0 hits); the actual evidence is this single 858 B record, present and green |
| D4 | Minor (lighter template than its siblings) | Unlike the c2/c3/c12 records, this file carries no rustc, cargo, maturin or pyo3 versions, no native `.so` provenance and no snapshot id; identity rests on the filename, the UTC window, the full HEAD and the mtime. For criterion 5 that is arguably sufficient (it is a pure-Python-side determinism run), but it makes cross-generation comparison harder |
| D5 | Informational (runtime variance, no raw capture) | The recorded `4 passed in 2.42s` is credible, but my replay took `3.62s` and earlier replays during this session varied more widely. There is no c5 raw capture directory, so the historical wall-clock figure cannot be re-derived; only the shape (rc 0, 4 passed, 98 B stdout) is independently confirmed |
| D6 | **Informational (positive: the format is the most machine-readable in the family)** | Twelve explicit `key=value` lines, the full HEAD, the exact output block and a boolean-style skip/failure verdict make this record trivially re-checkable; the uname line even preserves the kernel's double space, and `python_platform` matches `platform.platform()` exactly. The one label that needs correcting is "full pytest output" (D1) |

None of the notes changes the fact set: the file is byte-exact on size, line count and hash; the recorded
command exits 0 with 4 passed and 0 skipped; its stdout block reproduces at 98 bytes with only the duration
differing; every metadata field is live-accurate; and the record is present in the final snapshot tree and
manifest.

## 3. Read-only statement

Only this report file was written inside the repo; no Git mutation, no network call, no build and no
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`,
`git hash-object`, `git log`, `git rev-list`, `git show`, `git rev-parse`, `git status`, `cmp`, `ls`,
`grep`, `awk`, `sed`, `head`, `tail`, `uname`, `cat -A`, one read-only replay of the recorded command with
separated streams plus one `--collect-only` run (both with `PYTHONDONTWRITEBYTECODE=1 -p no:cacheprovider`),
`platform.platform()`, and `.venv/bin/python` for manifest parsing, byte arithmetic and block comparison.
Caveats: (a) the worktree is shared and volatile, so HEAD, status and the untracked count (4,661 at
capture) are point-in-time; (b) the record is tracked and clean in `dfdef82`, so a later edit would appear
in `git status`; (c) the three pre-existing tracked modifications were unchanged before and after and
`.pytest_cache` was not touched (mtime still 2026-12-16 18:17:44).
