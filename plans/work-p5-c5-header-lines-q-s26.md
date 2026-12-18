# P5-C5-HEADER-LINES-Q-S26 — C5 evidence header: lines 1–12, fields, size and sha256

**Task:** print lines 1–12 of `phase5-results/c5-codec-determinism-s24.txt` verbatim, verify the
tool / host / UTC / exit fields live, and record the file size and SHA-256.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan or INDEX file was
edited; no Git-mutating command; no benchmark, build or test. The recorded pytest command was **not**
re-executed, so the recorded exit code below is verified as *recorded and internally consistent*, not
re-derived.
**Capture:** 2026-12-17T15:35:18Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Lines 1–12 verbatim

```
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
```

Transcription check: lines are `key=value`, one per line, **no tabs, no trailing spaces, LF-only**
(`cat -A` shows a single `$` at each line end and no `^I`). Line 13 is the first blank line, so the
header block is exactly **lines 1–12**.

## 2. File identity (live)

| Property | Value |
|---|---|
| Path | `phase5-results/c5-codec-determinism-s24.txt` |
| **Bytes** | **858** |
| **Lines** | **19** (`wc -l`; the file ends with a newline, so 19 terminated lines) |
| **SHA-256** | **`9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`** |
| MD5 | `4b1b60b2f0515390b8c22dfe2790d6cd` |
| Git | **tracked**, clean (`git status --porcelain` = 0 lines); last commit `dfdef82` 2026-12-17T08:28:07Z `wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans` |
| mtime / birth | `2026-12-17 06:50:58.906020837Z` / `2026-12-17 06:50:58.905020837Z` (birth 1 ms before mtime — single write) |
| Mode | 644 |

## 3. Field verification (live)

Requirement (`plans/phase5-ci-evidence-plan.md:73–75`): "Every evidence file must begin with: the
exact command line, the tool version …, the host OS, and the UTC timestamp — so a later reader can
re-run it bit-for-bit." Criterion 5 (`plans/phase5-exit-criteria.md:9`) is the determinism proof
command, local-only.

| Required field | Where | Recorded value | Live check | Result |
|---|---|---|---|:---:|
| Exact command line | `L1` | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py` | char-identical to criterion 5's proof command at `plans/phase5-exit-criteria.md:9` (only the leading `pytest` is spelled `.venv/bin/python -m pytest`); `cwd=/home/node/work/memdio` at `L2` is the live repo root | ✅ present, runnable |
| Tool version | `L10–L11` (`L12` platform) | `Python 3.11.2`, `pytest 9.2.0` | **live match**: `.venv/bin/python --version` → `Python 3.11.2`; `.venv/bin/python -m pytest --version` → `pytest 9.2.0` | ✅ present, matches live |
| Host OS | `L8` (hostname) + `L9` (uname) | `host=a7yr9xquq7`; `uname=Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep 4 09:10:14 UTC 2026 x86_64 GNU/Linux` | `L9` is a full `uname -a` string; **live `uname -a` is byte-identical** to it and `hostname` → `a7yr9xquq7` | ✅ present, matches live |
| UTC timestamp | `L3–L4` | `utc_start=2026-12-17T06:50:49Z`, `utc_end=2026-12-17T06:50:52Z` | both ISO-8601 with `Z`; `utc_end` 06:50:52Z precedes the file mtime 06:50:58.906Z by ~7 s, as expected for "write after the run" | ✅ present |
| Exit status (six-field test) | `L18` (+`L19`) | `exit_code=0`; `skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)` | agrees with the captured output `4 passed in 2.42s` at `L16`; **not re-executed** by this task | ✅ present, internally consistent |
| Snapshot id/hash | `L6–L7` | `phase5-results/source-snapshot-s24/manifest.json`, sha256 `dbaf5a1d…a5cd91` | **live file hash is exactly `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`** (211,935 B, present) | ✅ exact match |

**Leading-block verdict: 4/4 required leading fields present** (command, tool version, host OS, UTC),
all inside lines 1–12 and before the first run output at `L14`.

**Ordering caveat (no unqualified claim):** the plan lists the four fields in the order
command → tool → host → UTC; this file's physical order is command (`L1`) → UTC (`L3–L4`) →
HEAD/snapshot (`L5–L7`) → host (`L8–L9`) → tool (`L10–L11`). A literal "first four lines" reading
therefore sees command, cwd, utc_start, utc_end and would count only **2 of 4** (command + UTC) before
host/tool appear. Both readings are stated here; which one the plan means is an owner decision, and no
certification is implied either way.

## 4. Content of the remaining lines (context, not part of the requested range)

| Line | Content |
|---:|---|
| 13 | blank |
| 14 | `--- full pytest output ---` |
| 15 | `....                                                                     [100%]` |
| 16 | `4 passed in 2.42s` |
| 17 | `--- end pytest output ---` |
| 18 | `exit_code=0` |
| 19 | `skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)` |

Internal consistency: 4 dots at `L15` = 4 collected tests; `4 passed in 2.42s` (`L16`) matches
`tests/test_codec_determinism.py`'s live 4 test functions; `0 skipped, 0 failed` (`L19`) matches
`exit_code=0` (`L18`). The `utc_start`→`utc_end` interval is 3 s and contains the 2.42 s run.

## 5. Corroboration (recorded, not re-executed here)

- `plans/review-p5-c5-evidence-s24.md` — **verdict APPROVED**: it records that this file carries the
  exact requested command and repo root, the UTC interval, HEAD, host/uname, Python and pytest
  versions, exit status, full pytest output and zero skips/failures; that the snapshot manifest sha
  matches (`dbaf5a1d…a5cd91`); and that an independent rerun with `-p no:cacheprovider` gave exit 0,
  4 passed. Everything in that verdict matches this live read.
- `plans/work-p5-c5-determinism-s25.md:73` tabulates this file as `06:50:49–52Z`, HEAD `64fae9b`,
  "4 passed in 2.42 s, exit 0, PASS" — identical to `L3–L5`/`L16`/`L18` here. That report's own
  read-only rerun (11:43:12–15Z at HEAD `e1b9066`, 4 passed, exit 0) is a **separate, corroborating
  run**, not this file's provenance.
- Source provenance distinction: this file's `HEAD=64fae9be…` (`L5`) is the **capture-time** HEAD; the
  live HEAD today is `e1b9066`. That is expected and is not drift in the evidence.
- The s24 snapshot reference `L6–L7` resolves live and hashes identically (§3), so the evidence's
  snapshot anchor is still intact.

## 6. INDEX observation (no edit made)

Literal row (`phase5-results/INDEX.md:15`):

```
| 5 | Determinism | `c5-determinism-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` (16) | **PENDING** | |
```

That row names a different artifact family (16 matrix files). `c5-codec-determinism-s24.txt` —
the file this report examines — is **not** one of the 16 names in that row, even though it is the
single-file local determinism proof that the approved s24 review accepted. This is recorded as an
INDEX-coverage observation only; no INDEX edit was made.

## 7. Scope and method

- Read-only commands: `nl -ba … | sed -n '1,12p'`, `sed -n '1,12p' | cat -A`, `wc -l -c`, `sha256sum`,
  `md5sum`, `stat`, `ls -l`, `grep`, `git ls-files --error-unmatch -- …`, `git status --porcelain`,
  `git log`, plus `--version` queries of the existing `.venv` interpreter/pytest and `uname -a` /
  `hostname` for the tool and host field checks. No `pytest` run, no build, no benchmark, no network
  call.
- `git status --porcelain` on this path returns 0 lines (tracked, clean), so the size/hash above are
  the committed bytes, not a dirty working copy.

## 8. Read-only statement

Only this report was written. No source, evidence, plan or INDEX file was edited; no Git-mutating
command. The host name appearing in §1 and §3 is quoted evidence content; no live access to that host
was made by this task.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T15:35:18Z; file values are the committed s24 bytes.*