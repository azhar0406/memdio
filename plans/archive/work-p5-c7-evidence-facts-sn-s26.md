# P5 C7 — opt-out leg evidence facts (sn, s26)

**Task:** verify live that `phase5-results/c7-optout-leg-s24.txt` is 1,256 B / 16 lines with SHA-256
prefix `7cf06505`; write `plans/work-p5-c7-evidence-facts-sn-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build and no benchmark. The recorded pytest run
was replayed read-only in three flag variants with `PYTHONDONTWRITEBYTECODE=1 -p no:cacheprovider`, output
kept under `/tmp/opencode/`; cargo and maturin were not invoked.
**Capture:** 2026-12-18T05:50–05:58Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Tracked modifications present:
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — all from concurrent agents, none mine.

**Citations.** `c7f :N` = `phase5-results/c7-optout-leg-s24.txt`; criterion 7 =
`plans/phase5-exit-criteria.md:11`; s24 manifest = `phase5-results/source-snapshot-s24/manifest.json`;
final manifest = `phase5-results/source-snapshot-final-s24/manifest.json`; native gate =
`tests/_parity_native.py:224–243`; loader = `memdio_rs/_loader.py`.

---

## 0. Verdict

**The record is exactly as stated — 1,256 bytes, 16 lines, SHA-256 `7cf06505…` — and its run reproduces:
the same command exits 0 with 16 passed, and the six-line output block is 794 bytes on both sides, matching
line-for-line except the duration string.** The metadata it carries is honest where it can be checked: the
short HEAD really was HEAD at 06:51, Python and pytest versions match, and the manifest digest on line 6
is genuinely the s24 stable manifest's digest. Its weakness is conceptual and is what criterion 7 is
about: **`MEMDIO_USE_RUST=0` changes nothing for the two modules the record runs.** Neither module reads
the variable, `MEMDIO_PARITY_REQUIRE=1` keeps native mandatory through `require_native()`, and the three
flag variants (0, 1, unset) produce identical results, so the record shows the native-required suite
passing with an inert flag rather than an opt-out or fallback path being exercised. Secondary gaps: the
cited manifest predates the run by 2 h 17 m and cannot contain the file, the index row still says PENDING
and names eight files that do not exist, and the host line loses the kernel's double space after `Sep`.**

| Property | Value |
|---|---|
| Path | `phase5-results/c7-optout-leg-s24.txt` |
| Bytes | **1,256** (`stat -c %s`, `wc -c`, `git cat-file -s` agree) |
| Lines | **16** (`wc -l`, `awk END{NR}`; last byte `\n`; longest line 429 chars, `:10`) |
| SHA-256 | **`7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`** (prefix `7cf06505`) |
| Git blob | `55287bf8dd8214417537a61932ecf391abeb00d3`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z (the path's only commit) |
| mtime (UTC) | 2026-12-17 **06:51:55.298023526** (48.298 s after the record's own `06:51:07Z` stamp) |
| Snapshot copies | final tree **present**, `cmp`-identical, **1** manifest entry; s24 tree **absent**, s24 manifest **0** entries |
| Shape | 6 metadata lines, blank, separator, 6-line output block (`:9–:14`), separator, `Exit Code: 0` |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 1,256 B | **VERIFIED** | `stat`, `wc -c` and `git cat-file -s HEAD:` all return 1,256 |
| K2 16 lines | **VERIFIED** | `wc -l` 16, `awk END{NR}` 16; LF-terminated |
| K3 SHA-256 starts `7cf06505` | **VERIFIED** | Full digest `7cf06505…f63ca58`; `git hash-object` reproduces blob `55287bf8…` |
| K4 Tracked, committed, clean | **VERIFIED** | Sole commit `dfdef82`; porcelain empty |
| K5 It is the only c7 record | **VERIFIED** | `phase5-results/c7-*` matches exactly one file, this one; there is no second c7 generation to confuse it with |
| K6 Criterion 7's command (`c7f :1`) | **VERIFIED equivalent** | Criterion: `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` exits 0. Record: the same two env assignments, the same two modules, with `.venv/bin/python -m pytest -q` instead of the bare `pytest` launcher |
| K7 `HEAD: 64fae9b` (`c7f :5`) | **VERIFIED** | `64fae9b` (2026-12-16 13:25:25Z) is followed by exactly one commit (`dfdef82`, 08:28:07Z, i.e. 1 h 36 m 11.7 s after the file's mtime), so `64fae9b` was HEAD at 06:51 on 12-17 |
| K8 16 tests, all passing, exit 0 (`c7f :13–14,:16`) | **VERIFIED (re-execution)** | `--collect-only` returns **16** node ids (12 in `test_codec_parity_matrix.py` plus 4 in `test_codec_determinism.py`: `test_ecc_reedsolo_equals_handrolled`, `test_codec_fresh_processes_have_identical_sha256`, `test_bench_ordering_matches_h1_goldens`, `test_native_ecc_matches_both_python_implementations`). Replay with the recorded env: **rc 0**, `16 passed`, 0 skipped |
| K9 The output block is complete and reproduces (`c7f :9–14`) | **VERIFIED to the byte** | Six lines, 185 / 429 / 0 / 76 / 79 / duration. The 429-character line is the full `pytest_asyncio` deprecation paragraph, not a cut. The replay matches lines 1–5 exactly and differs only in the duration (`14.72s` → `20.69s` in my run, both 19 chars), so the block is **794 B** recorded and **794 B** live |
| K10 The manifest digest on line 6 is real (`c7f :6`) | **VERIFIED as an s24 digest** | `sha256sum phase5-results/source-snapshot-s24/manifest.json` = `dbaf5a1d4f64…db1a5cd91`, exactly the value printed; that manifest's id is `p5-stable-s24-20261217T043400Z-07a76158`, captured `04:34:00Z`, 691 entries. It contains **no** c7-optout path (D2) |
| K11 Versions and host (`c7f :2–4`) | **VERIFIED, with one whitespace loss** | Live `Python 3.11.2` and `pytest 9.2.0` match; `Thu Dec 17 06:51:07 UTC 2026` is the correct weekday for that date; the host tokens and order match `uname -a` except `Sep  4` → `Sep 4` (D4) |
| K12 Snapshot placement | **VERIFIED** | `cmp` against the final-tree copy is clean; final manifest carries one entry (1,256 B, `7cf06505`); the s24 tree and s24 manifest (0 c7-optout entries) predate the file by 2 h 17 m |
| K13 `MEMDIO_USE_RUST=0` does not alter this suite | **VERIFIED empirically** | Three replays (flag `0`, `1`, unset, all with `MEMDIO_PARITY_REQUIRE=1`): all rc 0, all `16 passed`, all 794 B, and their outputs are identical after normalising the duration. Neither named module contains the string `MEMDIO_USE_RUST` (0 occurrences in both) |
| K14 The loader does honour the flag elsewhere | **VERIFIED, and it is not what this record runs** | `from memdio_rs import _loader`: `MEMDIO_USE_RUST=0` → `backend=python-fallback` / `using_rust()=False`; `=1` → `rust` / `True`; unset → `python-fallback`. The fallback contract lives in `memdio_rs/_loader.py:24` and is covered by `tests/test_rust_loader_optin.py` (7 tests) and `tests/test_loader_pipeline_parity.py` (12), which criterion 7 does not name (D1) |

**Count:** 14 of 14 claims verified, 0 wrong (K8 by independent collection plus three replays, K9 by a
byte comparison against the replay, K10 by hashing the manifest, K13/K14 by executing the loader directly).
Six notes (D1–D6): one Moderate, three Minor, two informational.

## 1. Structure of the record (16 lines)

| Lines | Content |
|---|---|
| 1 | The exact command: `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q` on the two modules |
| 2–3 | Versions (Python 3.11.2, pytest 9.2.0) and host `uname -a` |
| 4–5 | UTC stamp `Thu Dec 17 06:51:07 UTC 2026` and the short HEAD `64fae9b` |
| 6 | `Snapshot Manifest SHA256: dbaf5a1d…` (the s24 stable manifest) |
| 8–15 | Separator, the six-line merged output, separator |
| 16 | `Exit Code: 0` |

There is no `output_bytes`, no full 40-character HEAD, no snapshot id and no branch line (D5).

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Moderate (the flag under test is inert for the modules run)** | Criterion 7 asks for an "opt-out/fallback leg", and the record runs the two named modules with `MEMDIO_USE_RUST=0`. But neither module reads that variable (0 occurrences in each), the matrix module calls `require_native()` (`tests/test_codec_parity_matrix.py:49,:63`) so `MEMDIO_PARITY_REQUIRE=1` keeps the native extension mandatory, and the three flag variants produce identical results. The suite therefore cannot distinguish opt-out from opt-in: what is proven is that the native-required matrix and determinism tests pass, not that a fallback path works. The real opt-out contract — `_loader` returning `python-fallback` under `0`/unset — is exercised by `test_rust_loader_optin.py` (7 tests) and `test_loader_pipeline_parity.py` (12 tests), and by `test_rust_extension.py`, none of which criterion 7 names |
| D2 | Minor (the cited manifest predates the run and cannot contain the file) | Line 6 prints the **s24 stable** manifest digest (`dbaf5a1d…`, captured 04:34:00Z), which is 2 h 17 m 7 s before the run stamp and holds **0** c7-optout entries; the file is actually recorded in the **final** manifest (`b3944c7e…`, captured 07:51:12Z, 1 entry, `cmp`-identical). The printed digest is genuine but points at the wrong generation, so a reader cannot use it to locate the file |
| D3 | Minor (the index row is still PENDING and names files that never existed) | `phase5-results/INDEX.md:17` lists `c7-optout-leg-USE_RUST0-py3{11,12,13,14}-{ubuntu,macos}.txt` (8) with marker **PENDING**. No file matches `phase5-results/c7-optout-leg-USE_RUST0-*` (0 hits); the actual evidence is this single 16-line file, present and green |
| D4 | Minor (one space lost in the host line) | Live `uname -v` is `… PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026` with two spaces, while `c7f :3` has `Fri Sep 4` with one. All tokens and the order are right, so the distortion is cosmetic, but the line is not byte-exact and would fail a character-for-character comparison (the c2/c3 records reproduce it exactly) |
| D5 | Informational (weak identity fields) | The record gives only the short `HEAD: 64fae9b`, no branch, no snapshot id, no `output_bytes` and no run start/end split; identity rests on the filename, the single UTC stamp and the mtime. The 48.298 s gap between the stamp and the write comfortably contains the reported 14.72 s run, so the stamp reads as pre-run, but nothing in the file fixes the end time |
| D6 | **Informational (positive: the block is complete and reproducible)** | The 429-character warning line is intact, the dot line carries exactly 16 dots, and the replay regenerates 794 bytes with only the duration differing between two 19-character strings. On the substance the record is honest about what ran: the exact command, the exact environment prefix, the exit code and the full merged output |

None of the notes changes the fact set: the file is byte-exact on size, line count and hash; the recorded
command exits 0 with 16 passed and a complete, reproducible output block; the short HEAD was HEAD at the
recorded time; and the versions, host and manifest digest it prints are real values of real objects. The
substantive criticism is scope, not accuracy: the record evidences the native-required suite, not an
opt-out or fallback leg.

## 3. Read-only statement

Only this report file was written inside the repo; no Git mutation, no network call, no build and no
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`,
`git hash-object`, `git log`, `git rev-list`, `git show`, `git rev-parse`, `git status`, `cmp`, `ls`,
`grep`, `awk`, `sed`, `head`, `uname`, `cat -A`, three read-only pytest replays of the recorded command
plus two `--collect-only` runs (all with `PYTHONDONTWRITEBYTECODE=1 -p no:cacheprovider`), two read-only
`_loader.backend()` probes, and `.venv/bin/python` for manifest parsing, hashing and the byte comparison.
Caveats: (a) the worktree is shared and volatile, so HEAD, status and the untracked count (4,630 at
capture) are point-in-time; (b) the record is tracked and clean in `dfdef82`, so a later edit would appear
in `git status`; (c) the three pre-existing tracked modifications were unchanged before and after and
`.pytest_cache` was not touched (mtime still 2026-12-16 18:17:44).
