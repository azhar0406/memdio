# WORK — C6 evidence header fields and exit marker verification (s26)

**Task:** verify the C6 evidence header fields and exit marker live.

**Mode:** READ-ONLY. Only this report file was written. No source, test, plan, decision or evidence
file was edited; no Git-mutating command; no benchmark or test run.

**Capture:** 2026-12-17T13:46:00Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Scope and requirement

Evidence file of record: `phase5-results/c6-loader-pipeline-parity-s24.txt` (confirmed in
`plans/work-p5-c6-files-s26.md:22`). Live metadata: **24 lines, 1,895 B**, sha256
`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`, git-tracked and clean
(`git status --porcelain -- <path>` empty); its copy at
`phase5-results/source-snapshot-final-s24/tree/phase5-results/c6-loader-pipeline-parity-s24.txt`
is byte-identical.

Header requirement: `plans/phase5-ci-evidence-plan.md:73–75` — every evidence file must begin with
the exact command line, the tool version, the host OS and the UTC timestamp. Two prior readings of
"begin with" are kept separate below: the leading-metadata boundary (before the first run-output
line) used in `plans/work-p5-evidence-header-audit-final-fix2-s24.md:39–49`, and the strict first
five lines used in `plans/work-p5-evidence-fields-leading-check-s24.md:28–38`.

## 1. Header fields — exact live lines

| Field | Status | Exact line(s) |
|---|---|---|
| Exact command line | **present** | **L4** `Command                  : MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py` |
| UTC timestamp | **present** | **L6** `UTC start                : 2026-12-17T07:14:38Z`; **L7** `UTC end                  : 2026-12-17T07:14:50Z` |
| Tool version | **present** | **L10** `Python                   : Python 3.11.2`; **L11** `Pytest                   : pytest 9.2.0` |
| Host OS | **present** | **L12** `Host OS                  : Debian GNU/Linux 12 (bookworm)`; **L13** `Host/uname               : Linux a7yr9xquq7 7.0.0-38-generic … x86_64 GNU/Linux` |

Additional leading metadata: L5 working directory `/home/node/work/memdio`, L8 HEAD `64fae9b…`,
L9 `Snapshot manifest sha256 : dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`
(the s24 manifest hash, not the final snapshot's `b3944c7e…`).

The run-output body begins at **L15** (`===== FULL TEST OUTPUT =====`) and ends at **L21**
(`===== END FULL TEST OUTPUT =====`). All four required fields are in the leading metadata block
L1–L13, before any run output.

**Verdict:** **compliant** under the leading-header boundary interpretation, matching
`plans/work-p5-evidence-header-audit-final-fix2-s24.md:72` ("Compliant … L4 / L10–11 / L12–13 /
L6–7; Body `FULL TEST OUTPUT` L15").

**Caveat (strict L1–5 reading):** only the command falls within the first five lines; UTC (L6–7),
tool version (L10–11) and host OS (L12–13) occur later. The stricter scan therefore records
**FAIL 1/4** (`plans/work-p5-evidence-fields-leading-check-s24.md:97`). Both results stand under
their respective operational definitions; the definitional conflict is not resolved here.

## 2. Exit marker — exact live lines

| Marker | Status | Exact line |
|---|---|---|
| Exit code | **present, 0** | **L23** `Exit code: 0` |
| Result corroboration | **present** | **L20** `12 passed in 11.59s`; **L19** twelve dots `[100%]` |
| Skip/failure check | **present** | **L24** `Skip/failure check       : 0 skipped, 0 failed` |

The exit marker sits in the footer after the body's END marker (L21), which is permitted for the
task-specific six-field presence test but would not satisfy the strict leading-header reading.
With the snapshot identity at L9 and the four header fields, this is a **6/6 six-field presence**
record, consistent with `plans/work-p5-evidence-header-audit-final-fix-s24.md:105` ("6/6 …
Manifest identity is present; current C6 record").

## 3. Cross-checks and limits

- File size/hash, tracked-clean state, and byte-identical snapshot copy were re-measured live;
  they match `plans/work-p5-c6-files-s26.md:22–23,33`.
- No pytest or collection was run; "verified" means the header/exit text was read from the live
  file and compared with its recorded classifications. The test result reported in the file
  (`12 passed`) was not regenerated here.
- This file covers criterion 6's local evidence only; criterion acceptance and the absent
  16 planned `c6-loader-contract-*` matrices are outside this task (see `work-p5-c6-files-s26.md`).

## 4. Verdict

All four required header fields and the `Exit code: 0` marker are **present and exact** in the C6
evidence file, with result corroboration (`12 passed`, `0 skipped, 0 failed`). No defect found;
the only qualification is the prior strict-first-five-lines FAIL, which stems from a differing
operational definition, not from missing content.

## 5. Files

| Path | Status |
|---|---|
| `plans/work-p5-c6-loader-header-s26.md` | created (this report) |

No other file was created or changed; the only tracked modification observed is the pre-existing
`M status.md`.
