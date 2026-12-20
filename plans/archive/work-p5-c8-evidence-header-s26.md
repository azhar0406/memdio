# WORK — C8 evidence headers verification (s26)

**Task:** verify the C8 evidence headers and list missing header fields.

**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision or evidence file
was edited; no Git-mutating command; no benchmark.

**Capture:** 2026-12-17T13:39:00Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Requirement (authoritative)

`plans/phase5-ci-evidence-plan.md:73–75`: "Every evidence file must begin with: the exact command
line, the tool version (`python --version` / `cargo --version` / `rustc --version`), the host OS,
and the UTC timestamp — so a later reader can re-run it bit-for-bit."

Four **required leading** fields: **(1) exact command line, (2) tool version, (3) host OS,
(4) UTC timestamp**.

A separate task-specific **six-field presence** test (exit code/result and snapshot id/hash added;
"presence anywhere in file", exit allowed in body) is defined in
`plans/work-p5-evidence-header-audit-final-fix-s24.md:30–38`. That report explicitly says the two
tests "are not interchangeable claims" (`fix-s24.md:37–38`); a later reconciliation
(`plans/work-p5-evidence-fields-leading-check-s24.md`) retained both, noting the definitional
conflict needs an owner decision. This report verifies both, but the four-field leading header is
the governing requirement.

## Files verified

The two C8 evidence files (`plans/work-p5-c8-files-s26.md:11–12`), hashes/sizes confirmed in
`plans/work-p5-c8-snapshot-entry-s26.md`:

| File | Lines | Bytes |
|---|---:|---:|
| `phase5-results/c8-native-green-run.txt` | 11 | 1,212 |
| `phase5-results/c8-red-leg-scratch-venv.txt` | 634 | 35,134 |

## 1. `c8-native-green-run.txt` — NONCOMPLIANT (2 of 4 fields missing)

Full file read (11 lines). Field-by-field:

| Field | Status | Evidence |
|---|---|---|
| UTC timestamp | **present** | L1 `#UTC 2026-12-17T03:34:42Z` |
| Exact command line | **present** | L2 `# CMD: MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py tests/test_codec_determinism.py tests/test_codec_parity_matrix.py tests/test_loader_pipeline_parity.py tests/test_rust_dsp_cross_language.py` |
| Tool version | **MISSING** | No `python --version` / version declaration anywhere in the file. L4 contains `…/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning` — a path inside a pytest warning, **not** a version field. |
| Host OS | **MISSING** | No `Debian`/`Linux`/`macOS`/`Ubuntu`/host declaration anywhere in the file. |

Body (pytest output) starts at **L4**; only UTC and CMD lead. Exit `0` is at **L11** (`# exit: 0`,
footer). No snapshot id/hash reference.

**Missing header fields: tool version and host OS.** This matches
`plans/work-p5-evidence-header-audit-final-fix2-s24.md:75` ("Noncompliant … tool version and host
OS absent; exit L11 is footer (six-field only)") and
`plans/work-p5-evidence-fields-leading-check-s24.md:99` ("tool and host never appear — FAIL 2/4").
Six-field presence = 3/6 (command, UTC, exit present; tool, host, snapshot missing), consistent with
`fix2-s24.md:129`.

## 2. `c8-red-leg-scratch-venv.txt` — all four fields present in the leading block

Field-by-field (exact lines):

| Field | Status | Evidence |
|---|---|---|
| UTC timestamp | **present** | L1 `#UTC 2026-12-17T03:44:22Z (controlled run start 2026-12-17T03:39:13Z; setup+execution finished 03:44:23Z)` |
| Exact command line | **present** | L4–L7: four `# CMD` lines — red leg (single test), red leg (whole file, verbatim), negative control (flag unset), paired green control (c3) |
| Host OS | **present** | L18 `Host OS : Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC x86_64` |
| Tool version | **present** | L26–L30: `Python : 3.11.2 (main, Oct 7 2026, 12:35:07) [GCC 12.2.0]`, `Interpreter : …/p5-c8-rerun-venv/bin/python`, `pytest : 9.2.0`, `numpy : 2.4.6`, `reedsolo : 1.7.0` |

The first run output begins at **L32** (`====` then `ISOLATION / LOCATOR PROBE`); all four fields
appear in the leading metadata block (L1–L30) before it. No host OS or version declaration appears
earlier than L17.

**Missing header fields: none** under the "metadata before first run output" interpretation —
`plans/work-p5-evidence-header-audit-final-fix2-s24.md:74` marks it **Compliant** ("Setup L8–16
precedes host/tool fields; all four in header before body L32").

**Caveat — strict "begin with" reading:** host (L18) and tool version (L26–L30) come *after* the
command lines (L4–L7) and the setup block (L8–16). Under a literal first-lines reading,
`plans/work-p5-evidence-fields-leading-check-s24.md:100` marks it **FAIL 2/4** (ordering-only: all
four fields present, just later). Both results stand per that report's reconciliation; the
four-field-vs-six-field / ordering definitional conflict remains an owner decision. This report
does not resolve it.

Six-field extras: exit codes appear in the body (L107 `# exit: 1`, L421 `# exit: 1`, L449
`# exit: 0`, plus a summary at L456–460). No snapshot id/hash reference was found in the file.

## 3. Summary of missing fields

| File | Missing required header fields |
|---|---|
| `c8-native-green-run.txt` | **tool version**, **host OS** (command and UTC present) |
| `c8-red-leg-scratch-venv.txt` | **none** under the leading-metadata interpretation; ordering-only gap (host/tool after CMD) under the strict first-lines reading |

## 4. Files

| Path | Status |
|---|---|
| `plans/work-p5-c8-evidence-header-s26.md` | created (this report) |

No scratch file inside the repo was created; no Git state changed (the only tracked modification
observed is the pre-existing `M status.md`).
