# WORK — L1–19 verbatim of c8-red-leg-scratch-venv.txt (s26-BU)

**Task:** quote lines 1–19 verbatim of `phase5-results/c8-red-leg-scratch-venv.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python
(`splitlines`, UTF-8 byte counts/code points). No source, test, evidence, plan, decision or review
file was edited; no Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T18:35:43Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c8-red-leg-scratch-venv.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **35,134 B** |
| Lines | **634 lines** (`wc -l` = 634 = `splitlines()`; newline-terminated) — L1–19 is the header block |
| SHA-256 | **`c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`** |
| MD5 | `ad1792b568e52cf576ad74636e9439a5` |
| Git blob / commit / mtime / mode | `5e45c44f2c664b5afca1fd8f844e19792a9e8a16` / `dfdef82` / 2026-12-17T03:45:28Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; 25 non-ASCII bytes in the file; in this slice: U+2014 em dash (L2) and U+00B7 middle dot (L19) |

## L1–19 — verbatim (line number + `|` prefix added only for display)

```
1|#UTC 2026-12-17T03:44:22Z (controlled run start 2026-12-17T03:39:13Z; setup+execution finished 03:44:23Z)
2|# CRITERION 8 RED-LEG EVIDENCE — P5-C8-RERUN (current source/locator)
3|# Evidence file: phase5-results/c8-red-leg-scratch-venv.txt
4|# CMD (red leg, identified native-dependent test): MEMDIO_PARITY_REQUIRE=1 /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5
5|# CMD (red leg, whole file, verbatim criterion-8 test file): MEMDIO_PARITY_REQUIRE=1 /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
6|# CMD (negative control, flag unset): /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5
7|# CMD (paired green control / c3): MEMDIO_PARITY_REQUIRE=1 /home/node/work/memdio/.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
8|# --- scratch venv setup ---
9|scratch repo            : /tmp/opencode/p5-c8-rerun-repo
10|scratch repo contents   : memdio memdio_rs pyproject.toml tests (no .venv, no memdio-rs/target, no *.so, no memdio_rs_native package)
11|scratch venv            : /tmp/opencode/p5-c8-rerun-venv
12|scratch HOME            : /tmp/opencode/p5-c8-rerun-home
13|setup command           : python3 -m venv --clear /tmp/opencode/p5-c8-rerun-venv && /tmp/opencode/p5-c8-rerun-venv/bin/pip install -q pytest numpy reedsolo
14|setup exit              : 0 (venv rc=0, pip rc=0)
15|isolation environment   : env -u PYTHONPATH -u VIRTUAL_ENV -u CONDA_PREFIX -u PYTHONHOME -u MEMDIO_PARITY_REQUIRE HOME=/tmp/opencode/p5-c8-rerun-home PYTHONNOUSERSITE=1 (MEMDIO_PARITY_REQUIRE=1 added for red/green legs; unset for negative control)
16|working directory       : /tmp/opencode/p5-c8-rerun-repo (copy; repository .venv and memdio-rs/target/wheels are not in this tree and are not on sys.path)
17|# --- host / source / tool versions ---
18|Host OS                 : Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC x86_64
19|Repository              : /home/node/work/memdio · branch phase5-parity · HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e
```

L1–19 content bytes (UTF-8, excluding LF) sum to **2,126 B**. All 19 lines are at column 0 (no
leading indent). L2 carries one U+2014 em dash (`EVIDENCE — P5-C8-RERUN`); L19 carries two U+00B7
middle dots separating repo / branch / HEAD. L1 uses a `#UTC` marker without a following space,
while L2–L8 and L17 use `# ` comment markers; L9–L16 and L18–L19 are space-aligned `field : value`
lines (labels padded to a fixed column).

The slice is the evidence header for the C8 red leg: L1 UTC run window; L2–L3 the criterion-8
red-leg title and evidence-file path; L4–L7 the four recorded commands (red-leg single test, red-leg
whole file, negative control with the flag unset, paired green control/c3); L8–L16 the scratch-venv
setup metadata (scratch repo/venv/HOME, setup command and exit, the `env -u …` isolation environment,
working directory); L17–L19 the host/source/tool-versions header (host OS, repository `/home/node/work/memdio`
· branch `phase5-parity` · HEAD `64fae9be…`).

## Byte-exact verification

A programmatic diff of the 19 quoted lines against the source `splitlines()` confirms **L1–L19 are
byte-exact**, including the `#UTC` marker on L1, the U+2014 em dash on L2, the middle dots on L19,
the long command lines (L4–L7), the fixed-column label padding, and the full isolation-environment
line (L15). Line count confirmed two ways: `wc -l` = 634 and `splitlines()` = 634. L1–19 content =
2,126 B.

## Consistency with existing reports

- Identity (35,134 B / 634 lines / SHA `c2c29cfb…97a46` / blob `5e45c44f` / `dfdef82` / mtime
  03:45:28Z) matches `review-work-p5-c8-approval-status-s26.md:10`,
  `review-work-p5-c8-evidence-header-s26.md:16`, `review-work-p5-c8-evidence-sha-s26.md:12`,
  `review-work-p5-c8-files-s26.md:10`, `review-work-p5-c8-header-order-s26.md:9`,
  `work-p5-c8-approval-facts-bp-s26.md:10`, and the red-leg line reports (L1–19, L40–80, L61–120,
  L120–160, L200–250).
- Quoted content matches prior line-level quotes: L2 title (`work-p5-c8-evidence-heads-r-s26.md:37`,
  `work-p5-c8-red-header-e-s26.md:40`, `work-p5-c8-red-header-identity-w-s26.md:30`), the L3 evidence
  path, L8 `# --- scratch venv setup ---` and L9–L16 setup metadata
  (`work-p5-c8-evidence-header-b-s26.md:40`, `work-p5-c8-header-order-s26.md:25,27`,
  `work-p5-c8-red-header-identity-w-s26.md:36`), and the L17–L19 host/source header. The exact-range
  companions `work-p5-c8-red-l1-19-bh-s26.md`, `-bl-s26.md` and the earlier capture `-bq-s26.md` quote
  the same L1–19; the overlapping `work-p5-c8-red-l1-20-bk-s26.md` also covers it. No conflicting
  quote found.
- Context note: this is the C8 **red leg** evidence (native wheel absent, `MEMDIO_PARITY_REQUIRE=1`
  → setup errors, exit 1 as criterion 8 requires; criterion 8 at `phase5-exit-criteria.md:12`). This
  report merely quotes lines; it makes no criterion-status claim.

No discrepancy found.

## Verdict

L1–19 of `phase5-results/c8-red-leg-scratch-venv.txt` are quoted verbatim above and verified
byte-exact. Source file: 634 lines / 35,134 B / SHA-256 `c2c29cfb…97a46` (MD5 `ad1792b5…39a5`) /
blob `5e45c44f…8a16`, tracked-clean at `dfdef82`, mtime 2026-12-17T03:45:28Z. This was a read-only
quote and identity check — no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c8-red-l1-19-bu-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
