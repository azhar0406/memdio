# P5-C5-L1-19-SA-S26 — lines 1–19 (verbatim) of `c5-codec-determinism-s24.txt`

**Task:** quote lines 1–19 of `phase5-results/c5-codec-determinism-s24.txt` verbatim.
**Mode:** READ-ONLY. Only this report file was created. No source, test, evidence, plan, decision,
INDEX, config or fixture file was edited, created or moved; no Git mutation; no test, build, probe,
benchmark or network call. The recorded `pytest -q tests/test_codec_determinism.py` run was **not**
re-executed.
**Capture:** 2026-12-18T04:50Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

**Citations.** `c5 :N` = `phase5-results/c5-codec-determinism-s24.txt`; `criteria :N` =
`plans/phase5-exit-criteria.md`; `INDEX :N` = `phase5-results/INDEX.md`; `manifest` =
`phase5-results/source-snapshot-final-s24/manifest.json`.

## 1. Verdict

`phase5-results/c5-codec-determinism-s24.txt` is **19 lines / 858 bytes** (every line
newline-terminated), tracked and clean (blob `45398588c2b640dcca17b6580545776a5cc0b0b8`), SHA-256
`9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`. It is a short criterion-5 determinism record, and **lines 1–19 are the entire file**: a
twelve-line `key=value` header (command, cwd, UTC start/end, HEAD, snapshot manifest and its digest,
host, uname, python and pytest versions, platform), one empty line, the fenced pytest output
(`....` progress, `4 passed in 2.42s`) between two `---` delimiters, `exit_code=0` and a
skip-or-failure check line.

Because the window is the whole file the block **is** the file's content, but it omits the single final
newline (byte offset 857), so the block is **857 bytes** at offsets **0–856** and the file is one
byte larger.

Block arithmetic: **839 content bytes = 839 characters** (pure ASCII) plus **18** newlines between the
19 lines = **857**.

Traps preserved: **one empty line (L13)** whose end offset sits one below its start, **all other lines
start at column 0**, **no indents, no tabs, no CR, no trailing whitespace**, and the only "long" line is
L9 (the 116-byte uname line).

## 2. File identity (live)

| Property | Value |
|---|---|
| Path | `phase5-results/c5-codec-determinism-s24.txt` |
| Size | 858 B |
| Lines | 19 (`wc -l` = 19; final newline present; no CR) |
| SHA-256 | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` |
| Git blob at `HEAD` | `45398588c2b640dcca17b6580545776a5cc0b0b8` |
| Git state | tracked, clean (`git status --porcelain` empty for this path) |
| mtime | `2026-12-17 06:50:58.906020837Z` |
| Own window | `utc_start=2026-12-17T06:50:49Z`, `utc_end=2026-12-17T06:50:52Z` (L3–L4); the mtime is 7 s after the recorded end, i.e. when the file was written |
| Snapshot | `manifest` entry: 858 B, same digest, origin `untracked` |
| Copies on disk | **two**, byte-identical (`9e2b13531429…`, 858 B): worktree and `source-snapshot-final-s24/tree/phase5-results/` |

## 3. Window arithmetic

| Measure | Value |
|---|---|
| Window | L1–L19 (**whole file**) |
| Byte offsets in file | 0–856 inclusive |
| Block bytes | **857** |
| Content bytes | 839 |
| Characters | 857 (839 content + 18 newlines) |
| Multi-byte excess | 0 (pure ASCII) |
| Newlines inside block | 18 (the file's 19th newline, at 857, is outside) |
| Check | 839 + 0 + 18 = 857 ✅ |
| File bytes | 858 = block 857 + 1 final newline |

## 4. Per-line account (19 rows)

| Line | Chars | Bytes | Byte offsets | Note |
|---:|---:|---:|---|---|
| L1 | 93 | 93 | 0–92 | key=value header |
| L2 | 26 | 26 | 94–119 | key=value header |
| L3 | 30 | 30 | 121–150 | key=value header |
| L4 | 28 | 28 | 152–179 | key=value header |
| L5 | 45 | 45 | 181–225 | — |
| L6 | 66 | 66 | 227–292 | key=value header |
| L7 | 89 | 89 | 294–382 | — |
| L8 | 15 | 15 | 384–398 | key=value header |
| L9 | 116 | 116 | 400–515 | key=value header |
| L10 | 28 | 28 | 517–544 | key=value header |
| L11 | 27 | 27 | 546–572 | key=value header |
| L12 | 60 | 60 | 574–633 | key=value header |
| L13 | 0 | 0 | 635–634 | empty |
| L14 | 26 | 26 | 636–661 | output delimiter |
| L15 | 79 | 79 | 663–741 | result |
| L16 | 17 | 17 | 743–759 | result |
| L17 | 25 | 25 | 761–785 | output delimiter |
| L18 | 11 | 11 | 787–797 | key=value header |
| L19 | 58 | 58 | 799–856 | key=value header |

Offsets tile the block exactly; L13 is empty, so its end offset (634) is one below its start (635).

## 5. Verbatim block (L1–L19, no prefixes)

```text
command=MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py
cwd=/home/node/work/memdio
utc_start=2026-12-17T06:50:49Z
utc_end=2026-12-17T06:50:52Z
HEAD=64fae9be3e4e729893fcbe87dc66d3e42e71062e
snapshot_manifest=phase5-results/source-snapshot-s24/manifest.json
snapshot_manifest_sha256=dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91
host=a7yr9xquq7
uname=Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux
python_version=Python 3.11.2
pytest_version=pytest 9.2.0
python_platform=Linux-7.0.0-38-generic-x86_64-with-glibc2.36

--- full pytest output ---
....                                                                     [100%]
4 passed in 2.42s
--- end pytest output ---
exit_code=0
skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)
```

## 6. Content walkthrough

- **L1** — `command=MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q
  tests/test_codec_determinism.py`, the criterion-5 command in its `python -m pytest` spelling.
- **L2** — `cwd=/home/node/work/memdio`.
- **L3–L4** — the UTC window `2026-12-17T06:50:49Z` .. `2026-12-17T06:50:52Z`.
- **L5** — `HEAD=64fae9be…`, the branch tip at capture.
- **L6–L7** — `snapshot_manifest=phase5-results/source-snapshot-s24/manifest.json` and its
  digest `dbaf5a1d4f64…cd91` — the **earlier** s24 snapshot manifest, not the final s24 one.
- **L8–L9** — host `a7yr9xquq7` and the 116-byte uname line.
- **L10–L12** — `Python 3.11.2`, `pytest 9.2.0`, and the glibc2.36 platform string.
- **L13** — empty separator before the captured output.
- **L14–L17** — `--- full pytest output ---`, `....` progress to `[100%]`, `4 passed in
  2.42s`, `--- end pytest output ---`.
- **L18** — `exit_code=0`.
- **L19** — `skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)`.

## 7. Cross-checks (read-only)

| Cited record | Claim | Live check |
|---|---|---|
| `criteria :9` (criterion 5) | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0, including fresh-process hashes and seed/order goldens; local-only | ✅ L1 names exactly that test file and env var (as `python -m pytest`), L16 records `4 passed` and L18 `exit_code=0`. The window does not contain the hash and golden details the criterion names, so that part is not asserted here |
| L6–L7 snapshot manifest digest | `dbaf5a1d4f64…cd91` for `source-snapshot-s24/manifest.json` | ✅ the live `phase5-results/source-snapshot-s24/manifest.json` is 211,935 B with SHA-256 `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` — an exact match |
| L5 `HEAD=64fae9be…` | branch tip at capture | ✅ `git rev-list -1 --before=2026-12-17T06:50:58Z HEAD` = `64fae9be…` |
| `INDEX :15` (row 5) | determinism artifacts `c5-determinism-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` (16), **PENDING** | ⚠️ the row is still **PENDING** and names a different artifact family (16 CI-shaped files), **not** this short local record; the row was not re-scored here (read-only). Reported as a register/artifact-name mismatch |
| `manifest` | snapshot membership | ✅ entry present: 858 B, same digest, origin `untracked` (untracked at the 2026-12-17T07:51:12Z capture, tracked now at `HEAD`, commit `e1b9066`) |
| copies on disk | which trees hold the file | ✅ exactly two: the worktree and `source-snapshot-final-s24/tree/phase5-results/`. It is **not** in the earlier `source-snapshot-s24` tree, unlike the larger c14/c15/c16 records that appear four times |
| `decisions.md` | any C5 ruling | ✅ case-insensitive scans for `criterion 5` and for the word `c5` both return 0 hits; no C5 decision is recorded under those terms (bounded keyword claim) |

## 8. Earlier reproductions of this window

A scan of every fenced block in `plans/work-p5-c5-l1-19-*.md` (20 files excluding this one) finds
**13 exact byte-identical reproductions** of the 857-byte block, **3 display-prefixed** reproductions at
905 B = 857 B + 48 B of `N|` labels over 19 lines (`1|`–`9|` are 2 B and `10|`–`19|` are 3 B:
9×2 + 10×3 = 48), and **4** files with no whole-window fenced block.

| Record | Live check |
|---|---|
| `work-p5-c5-l1-19-cu-s26.md` | ⚠️ `N|` labels; 905 B = 857 + 48 |
| `work-p5-c5-l1-19-cv-s26.md` | ⚠️ `N|` labels; 905 B = 857 + 48 |
| `work-p5-c5-l1-19-db-s26.md` | ⚠️ `N|` labels; 905 B = 857 + 48 |

The 4 files without a whole-window fenced block are `bj`, `bq`, `dh`, `em` (all
`work-p5-c5-l1-19-<suffix>-s26.md`). All 13 exact and 3 prefixed copies agree with the live bytes.

## 9. Read-only statement

This report is `plans/work-p5-c5-l1-19-sa-s26.md`. No file other than this report was created, edited or
deleted. `git` was used only for read-only queries (`ls-files`, `rev-parse`, `rev-list`, `status`). No
pytest, cargo, maturin or benchmark command was executed; the recorded run was quoted, not repeated. The
only side effect is a best-effort `memdio encode` attempt for session memory (reported in the task
summary, not treated as evidence).
