# P5 C7 — opt-out leg evidence facts (sh, s26)

**Task:** verify live that `phase5-results/c7-optout-leg-s24.txt` is 1,256 B / 16 lines with SHA-256 prefix
`7cf06505`; write `plans/work-p5-c7-evidence-facts-sh-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence, decision
or fixture file was edited; no Git mutation; no build and no benchmark. The recorded command and two control
runs were replayed read-only with bytecode and pytest caching disabled, so `.pytest_cache` and the three
pre-existing tracked modifications were unchanged before and after.
**Capture:** 2026-12-18T05:24–05:33Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citations.** `c7o :N` = `phase5-results/c7-optout-leg-s24.txt`; criterion 7 =
`plans/phase5-exit-criteria.md:11`; native gate = `tests/_parity_native.py:224–243`; loader contract =
`memdio_rs/_loader.py:1–30`, `:70–80`.

---

## 0. Verdict

**The record is exactly as stated — 1,256 bytes, 16 lines, SHA-256 `7cf06505…` — and its run reproduces:
exit 0, `16 passed`, 0 skipped, and a 794-byte merged stdout+stderr block that matches line-for-line apart
from the duration string. Its header is unusually complete for this family (command, versions, host, UTC,
`HEAD`, snapshot-manifest sha) and every header field is true: `64fae9b` really was HEAD at 06:51:07Z, the
manifest digest is the s24 stable manifest's, the versions and the `uname` fields match live, and the quoted
block is the *complete* merged output (100 B stdout + 694 B stderr), not a stdout-only excerpt. Two caveats
matter. First, `MEMDIO_USE_RUST=0` is **inert** for both recorded modules, which contain zero occurrences of
the variable and still require the native extension through `MEMDIO_PARITY_REQUIRE=1`, so the file does not
evidence a fallback leg at all. Second, the manifest it cites was captured 2 h 18 m *before* the run, so it
cannot attest the run's own bytes, and the record itself appears only in the later final snapshot tree.**

| Property | Value |
|---|---|
| Path | `phase5-results/c7-optout-leg-s24.txt` |
| Bytes | **1,256** (`stat -c %s`, `wc -c`, `git cat-file -s HEAD:…` and the snapshot copy all agree) |
| Lines | **16** (`wc -l`, `awk END{NR}`; last byte `\n`; per-line lengths 146/37/115/33/13/90/0/3/185/429/0/76/79/19/3/12) |
| SHA-256 | **`7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`** (prefix `7cf06505`) |
| Git blob | `55287bf8dd8214417537a61932ecf391abeb00d3`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z (the path's only commit) |
| mtime (UTC) | 2026-12-17 **06:51:55.298023526** |
| Snapshot copies | **final tree only**: 1 entry in the final manifest (1,256 B, `7cf06505`), **0** entries in the s24 manifest; the final-tree copy is `cmp`-identical to the worktree file |
| Siblings | the only `phase5-results/c7-*` file; the earlier batch siblings are c5 (06:50:58), c2 (06:51:53) and c3 (06:52:39, the lighter 30-line variant) |
| Format | Six header lines, a rule, four stderr warning lines, the dots line, the result line, a rule, and `Exit Code: 0` |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 1,256 B | **VERIFIED** | `stat`, `wc -c`, `git cat-file -s HEAD:…` and the snapshot manifest entry all return 1,256 |
| K2 16 lines | **VERIFIED** | `wc -l` 16 and `awk END{NR}` 16; LF-terminated; 2 rules + 2 blanks + 12 content lines |
| K3 SHA-256 starts `7cf06505` | **VERIFIED** | Full digest `7cf06505…f63ca58`, and the same digest in the final manifest |
| K4 Tracked, committed, clean, mtime | **VERIFIED** | Blob `55287bf8…` from `dfdef82`; `git hash-object` reproduces it; porcelain empty; `git log -- <path>` shows `dfdef82` only; mtime 2026-12-17 06:51:55.298023526 |
| K5 Snapshot placement | **VERIFIED** | Final tree present with 1 manifest entry (1,256 B, `7cf06505`) and `cmp`-identical bytes; s24 tree absent with **0** manifest entries — consistent with its 06:51:55 mtime, which is 2 h 17 m after the 04:34:00Z s24 capture (D2) |
| K6 Command (`c7o :1`) vs criterion 7 | **VERIFIED equivalent** | Criterion: `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py`; the record prefixes only the explicit launcher `.venv/bin/python -m` (replacing that launcher with `pytest` makes the two strings identical, 117 chars) |
| K7 `HEAD: 64fae9b` (`c7o :5`) | **VERIFIED** | `64fae9b` was committed 2026-12-16 13:25:25Z and no commit after it predates 2026-12-17 06:51:07Z — the earliest later commit is `dfdef82` at 08:28:07Z — so it was HEAD at capture (30 commits separate it from today's HEAD) |
| K8 Manifest digest (`c7o :6`) | **VERIFIED, but captured before the run** | `sha256sum phase5-results/source-snapshot-s24/manifest.json` = `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`, exactly line 6; that manifest is `p5-stable-s24-20261217T043400Z-07a76158`, captured 04:34:00Z with 691 entries — 2 h 18 m before the run (D2) |
| K9 Versions (`c7o :2`) | **VERIFIED** | Live `.venv/bin/python` is Python 3.11.2 and `pytest --version` is 9.2.0 |
| K10 Host (`c7o :3`) | **VERIFIED with one whitespace squeeze** | `uname -s`/`-r`/`-n`/`-m` match exactly (Linux, 7.0.0-38-generic, the recorded hostname, x86_64) and `uname -v` differs only by collapsing the header's double space after `Sep`; the trailing `GNU/Linux` is the `uname -o` token, also correct (D6) |
| K11 UTC stamp (`c7o :4`) | **VERIFIED** | `Thu Dec 17 06:51:07 UTC 2026` is a real Thursday; the file was written **48.298 s** later at 06:51:55.298, of which 14.72 s is the recorded run (D5) |
| K12 The block is the complete merged output | **VERIFIED** | Recorded block (lines 9–14) = **794 B**; a live run yields stdout 100 B (2 lines: dots + result) and stderr 694 B (4 lines: the `pytest_asyncio` deprecation warning), total **794 B** — so nothing is omitted and nothing is doubled |
| K13 Block reproduces (`c7o :9–14`) | **VERIFIED apart from the duration** | Lines 1–5 are character-identical (185 / 429 / 0 / 76 / 79); line 6 is `16 passed in 14.72s` recorded vs `16 passed in 17.66s` live — both 19 characters, so 794 B is stable either way |
| K14 `16 passed`, exit 0, 0 skipped (`c7o :14`, `:16`) | **VERIFIED (re-execution)** | Replay rc **0**, `16 passed`, 16 dots, zero skips; `--collect-only -q` returns **16** node ids |
| K15 16 = 12 + 4 | **VERIFIED** | `tests/test_codec_parity_matrix.py` has 12 `def test_` functions (P-C01…P-C08, MC3M framing, MEM3 normalization, no-tolerance guard) and `tests/test_codec_determinism.py` has 4 (reedsolo/hand-rolled equality, fresh-process sha, bench ordering, native ECC three-way) |
| K16 `MEMDIO_USE_RUST=0` is inert here | **VERIFIED, and it matters** | Both modules contain **zero** `MEMDIO_USE_RUST` occurrences; the only reader in the package is `memdio_rs/_loader.py:24`, and `_loader` is imported solely by `memdio_rs/benchmark.py`. Read-only control runs with the variable unset, `0` and `1` all give rc 0 / 16 passed with output identical apart from the duration (D1) |
| K17 The run is still native-required | **VERIFIED** | `MEMDIO_PARITY_REQUIRE=1` makes `require_native()` raise on any failure instead of skipping, and both modules call it (module fixture `rust` at `test_codec_parity_matrix.py:63`, `_native_module()` at `test_codec_determinism.py:36`); the modules then assert native attributes, so the "opt-out" run cannot pass without the compiled extension (D1) |
| K18 INDEX row 7 | **VERIFIED stale** | `phase5-results/INDEX.md:17` still says **PENDING** and names eight files `c7-optout-leg-USE_RUST0-py3{11,12,13,14}-{ubuntu,macos}.txt`, none of which exists; the real record is not named (D4) |

**Count:** 18 of 18 claims verified, 0 wrong (K13/K14/K16 by read-only re-execution, K12 by byte-splitting
stdout and stderr, K5 by manifest inspection and `cmp`, K7 by commit-date ordering, K17 by source reading).
Six notes (D1–D6); one Moderate (D1), three Minor, two informational. None touches size, line count, hash,
exit code, test count or the quoted block.

## 1. Shape of the record (16 lines)

| Lines | Content |
|---|---|
| 1 | `Command: MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` |
| 2 | `Versions: Python 3.11.2, pytest 9.2.0` |
| 3 | `Host: Linux <host> 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep 4 09:10:14 UTC 2026 x86_64 GNU/Linux` |
| 4 | `UTC: Thu Dec 17 06:51:07 UTC 2026` |
| 5 | `HEAD: 64fae9b` (7-character short form, no branch line) |
| 6 | `Snapshot Manifest SHA256: dbaf5a1d…b1a5cd91` — the **s24 stable** manifest, not the final one |
| 7 | blank |
| 8 | `---` (block-quote rule) |
| 9–12 | stderr: the `pytest_asyncio` deprecation warning (185 + 429 + 0 + 76 chars) |
| 13–14 | stdout: the 16-dot progress line (79) and `16 passed in 14.72s` (19) |
| 15 | `---` |
| 16 | `Exit Code: 0` |

There is no `output_bytes` field, no `snapshot_id`, no manifest self-check line and no explicit dirty-worktree
disclosure; the 794-byte block is delimited by rules rather than accounted for (D3).

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Moderate (the "opt-out leg" does not exercise the fallback)** | The file's name and criterion 7's wording imply this run proves the pure-Python fallback. It does not. Both recorded modules have **zero** occurrences of `MEMDIO_USE_RUST`; the variable is read only in `memdio_rs/_loader.py:24`, which these tests never import (`_loader` is imported by `memdio_rs/benchmark.py` alone). Meanwhile `MEMDIO_PARITY_REQUIRE=1` forces `require_native()` to raise rather than skip, so the run is *native-required*: with the extension absent it fails regardless of `MEMDIO_USE_RUST`. I confirmed the variable is inert by running the same two files with it unset, `0` and `1`: rc 0, `16 passed`, byte-identical output apart from the duration in all three. The real fallback contract lives in `tests/test_loader_pipeline_parity.py` (12 tests, heavy `MEMDIO_USE_RUST` control) and `tests/test_rust_loader_optin.py` (7 tests) — neither is in this command. The evidence is therefore true and reproducible but proves parity under the *default* backend, not the opt-out path |
| D2 | Minor (the cited manifest predates the run, and the record lands in the later tree) | Line 6 pins the **s24 stable** manifest (`dbaf5a1d…`, captured 04:34:00Z), which is 2 h 18 m older than the 06:51:07Z run, so it cannot attest the run's own bytes; the final manifest (`b3944c7e…`, 07:51:12Z) does contain the file. The record's presence in the final tree only, and absence from the s24 tree, is exactly the mtime boundary this implies, and the final copy is `cmp`-identical |
| D3 | Minor (no byte accounting, no identity digest) | 16 lines, a 7-character `HEAD`, no `output_bytes`, no `snapshot_id`, no manifest self-check line. The quoted block is 794 B and completes exactly, so nothing is lost — a reader simply has to measure it. Compensation: the header is otherwise the richest in this family (command, versions, host, UTC, HEAD, manifest sha) |
| D4 | Minor (index row points at eight non-existent files) | `INDEX.md:17` marks criterion 7 **PENDING** and lists `c7-optout-leg-USE_RUST0-py3{11,12,13,14}-{ubuntu,macos}.txt` (8 files); `ls` finds none, the only c7 artefact is this 1,256 B file, and the row's "Cross-reference to c4/c5 USE_RUST=0 cells" is a pointer, not a verdict |
| D5 | Informational (stamp, mtime and duration do not chain exactly) | The stamp is 06:51:07Z and the mtime 06:51:55.298 — 48.298 s, of which the recorded run accounts for 14.72 s. The neighbours fit one batch (c5 at 06:50:58, c2 at 06:51:53, c3 at 06:52:39), so the gap is batch ordering plus write delay, not a defect. The duration itself is not reproducible (14.72 s recorded, 12.24–17.66 s across four live runs) but is always 19 characters, leaving the byte count stable |
| D6 | Informational (one cosmetic host normalization) | `uname -v` prints two spaces after `Sep` (`Sep  4`), while the record has one; every other field of the host line is character-exact (hostname, 7.0.0-38-generic, x86_64, the `GNU/Linux` token). Worth recording only so a future reader does not read the squeeze as a different kernel build |

None of the notes changes the fact set: the file is byte-exact against the stated size, line count and hash;
the command is criterion 7's invocation with an explicit launcher; the run reproduces `16 passed`, 0 skipped,
exit 0; the 794-byte block is the complete merged output and reproduces to the character apart from the
duration; and all six header fields are true of the live repo.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build and no benchmark.
Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`, `git hash-object`,
`git log`, `git rev-list`, `git rev-parse`, `git branch`, `git status`, `ls`, `grep`, `awk`, `od`, `cmp`,
`sed`, `uname`, `cat /etc/os-release`, `python --version` and `pytest --version`, four read-only pytest runs
of the recorded two files — one replay of the recorded command and three controls with `MEMDIO_USE_RUST`
unset/`0`/`1`, plus one `--collect-only` run (`PYTHONDONTWRITEBYTECODE=1`, `-p no:cacheprovider`, output
under `/tmp/opencode/`) — and `python3` / `.venv/bin/python` for manifest parsing, byte-length arithmetic and
time arithmetic. Caveats: (a) the worktree is shared and volatile, so HEAD, status and untracked counts are
point-in-time; (b) the record is tracked and clean in `dfdef82`, so any later edit would appear in
`git status`; (c) `.pytest_cache` was not touched (mtime 2026-12-16 18:17:44) and the three pre-existing
tracked modifications were unchanged before and after.
