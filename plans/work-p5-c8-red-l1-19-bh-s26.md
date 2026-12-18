# P5-C8-RED-L1-19-BH-S26 — Lines 1–19 (verbatim) of `c8-red-leg-scratch-venv.txt`

**Task:** Quote lines 1–19 of `phase5-results/c8-red-leg-scratch-venv.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `sed`/`nl` (line numbers), a UTF-8 scan for non-ASCII code points,
and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **634 lines / 35,134 bytes**, SHA-256 `c2c29cfb…97a46`, tracked and clean (HEAD blob
`5e45c44f…`). Lines 1–19 are the file's header block: a UTC timestamp line, the "CRITERION 8 RED-LEG EVIDENCE"
title, the evidence-file path, four CMD lines (red leg single-test, red leg whole file, negative control,
paired green control), a scratch-venv setup section (repo/venv/HOME paths, setup command, setup exit,
isolation environment, working directory), and a host/source/version section (Host OS, Repository). This
window **contains non-ASCII**: em dash (—, U+2014) on line 2 and middle dot (·, U+00B7) on line 19.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c8-red-leg-scratch-venv.txt` |
| Size (bytes) | 35,134 |
| Lines (`wc -l`) | 634 |
| SHA-256 | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` |
| Git blob | `5e45c44f2c664b5afca1fd8f844e19792a9e8a16` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---:|
| Lines | `wc -l c8-red-leg-scratch-venv.txt` | 634 |
| Bytes | `wc -c c8-red-leg-scratch-venv.txt` | 35,134 |
| SHA-256 | `sha256sum c8-red-leg-scratch-venv.txt` | `c2c29cfb…97a46` |

## Lines 1–19 (verbatim, with line numbers)

```
1:	#UTC 2026-12-17T03:44:22Z (controlled run start 2026-12-17T03:39:13Z; setup+execution finished 03:44:23Z)
2:	# CRITERION 8 RED-LEG EVIDENCE — P5-C8-RERUN (current source/locator)
3:	# Evidence file: phase5-results/c8-red-leg-scratch-venv.txt
4:	# CMD (red leg, identified native-dependent test): MEMDIO_PARITY_REQUIRE=1 /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5
5:	# CMD (red leg, whole file, verbatim criterion-8 test file): MEMDIO_PARITY_REQUIRE=1 /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
6:	# CMD (negative control, flag unset): /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5
7:	# CMD (paired green control / c3): MEMDIO_PARITY_REQUIRE=1 /home/node/work/memdio/.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
8:	# --- scratch venv setup ---
9:	scratch repo            : /tmp/opencode/p5-c8-rerun-repo
10:	scratch repo contents   : memdio memdio_rs pyproject.toml tests (no .venv, no memdio-rs/target, no *.so, no memdio_rs_native package)
11:	scratch venv            : /tmp/opencode/p5-c8-rerun-venv
12:	scratch HOME            : /tmp/opencode/p5-c8-rerun-home
13:	setup command           : python3 -m venv --clear /tmp/opencode/p5-c8-rerun-venv && /tmp/opencode/p5-c8-rerun-venv/bin/pip install -q pytest numpy reedsolo
14:	setup exit              : 0 (venv rc=0, pip rc=0)
15:	isolation environment   : env -u PYTHONPATH -u VIRTUAL_ENV -u CONDA_PREFIX -u PYTHONHOME -u MEMDIO_PARITY_REQUIRE HOME=/tmp/opencode/p5-c8-rerun-home PYTHONNOUSERSITE=1 (MEMDIO_PARITY_REQUIRE=1 added for red/green legs; unset for negative control)
16:	working directory       : /tmp/opencode/p5-c8-rerun-repo (copy; repository .venv and memdio-rs/target/wheels are not in this tree and are not on sys.path)
17:	# --- host / source / tool versions ---
18:	Host OS                 : Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC x86_64
19:	Repository              : /home/node/work/memdio · branch phase5-parity · HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e
```

Notes:

- **Line 1** — UTC timestamp plus controlled-run/start/finish times.
- **Line 2** — title; contains an em dash (—, U+2014).
- **Lines 4–7** — the four CMD lines (red leg single-test / red leg whole file / negative control / paired
  green control).
- **Lines 8–16** — the scratch-venv setup block (paths, setup command, `setup exit : 0`, isolation environment,
  working directory).
- **Lines 17–19** — the host/source/version block; line 19 contains two middle dots (·, U+00B7) separating
  the repository path, branch, and HEAD.

## Non-ASCII inventory (window L1–19)

| Code point | Name | Line |
|---|---|---|
| U+2014 | EM DASH | 2 |
| U+00B7 | MIDDLE DOT | 19 (×2) |

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

Lines 1–19 of `c8-red-leg-scratch-venv.txt` (35,134 B / 634 L, SHA-256 `c2c29cfb…97a46`, tracked and clean,
blob `5e45c44f…`) are quoted verbatim above. This window is the file's header block: the UTC timestamp, the
"CRITERION 8 RED-LEG EVIDENCE" title, the evidence path, the four CMD lines, the scratch-venv setup block
(`setup exit : 0`, isolation environment, working directory), and the host/source/version block. The window
is non-pure-ASCII: em dash (U+2014) on line 2 and middle dot (U+00B7) on line 19.
