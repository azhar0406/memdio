# Phase 5 Evidence Header Audit — Corrected Final fix 2 (s24)

**Purpose:** repair the two required changes in
`plans/review-work-p5-evidence-header-audit-final-fix-s24.md` (CHANGES_REQUESTED) while preserving
the verified inventory and measurements: (1) a separate per-file leading-header conformance audit
against the evidence plan's four leading fields, and (2) the C13/C16 scope correction.

**Mode:** Read-only. No evidence, source, Git state, or other plan was changed; no tests, builds,
or benchmarks were run.

**Capture:** 2026-12-17T10:05:53Z · **Branch:** `phase5-parity` · **HEAD:**
`348427a7ab5fbfee4c9e9632b9863a9574783015` (HEAD moves in this shared worktree; the audited
inventory capture was 09:42–09:44Z at `a10cb34`). Counts/lines below were re-checked live at this
capture; the 30 top-level `.txt`/`.json` files, absent C13 JSON, and existing 15,496 B C16
Markdown all reproduce. Delivered artifact:
`plans/work-p5-evidence-header-audit-final-fix2-s24.md`.

## 1. Audit scope, two standards, and the leading-header boundary

The inventory enumerated **30 top-level** files matching `phase5-results/*.txt` and
`phase5-results/*.json` at capture. It included six top-level `c12-raw-*` logs and one
provenance-amendment JSON, classified separately below. It did not enumerate every file under
`phase5-results/`: nested `c12-raw-final-*` supporting records and frozen `source-snapshot-*`
trees are outside this 30-file scan. The 30-file count is not a complete scan of all criterion
evidence.

There are two distinct standards; this report keeps them separate:

1. **Evidence-plan leading-header conformance.** `plans/phase5-ci-evidence-plan.md:73–75` requires
   every evidence file to **begin with**: the exact command line, the tool version, the host OS,
   and the UTC timestamp. A field found only later in the file (in a body, footer, or summary
   after the run output) does not satisfy the leading-header requirement.
2. **Task-specific six-field presence audit.** The earlier audit additionally checked exit
   code/result and snapshot id/hash. For that six-field **presence** test, exit may appear in a
   body/footer verification block (location noted); the evidence plan does not mandate the extra
   exit and snapshot fields. A bare HEAD, file hash, or Cargo input hash does not count as a
   snapshot identity.

**Leading-header boundary defined for this audit.** For a text record, the leading-header block
is line 1 through the last metadata line **before the first run-output/body line**. The boundary
is the first body marker or actual output line, e.g. `--- BEGIN FULL OUTPUT ---`, `COMMAND
OUTPUT`, `FULL TEST OUTPUT`, `Full test output`, `Full output:`, `RUN 1`, the first captured
pytest/compiler/error output, or the first result line after a metadata preamble. For a
metadata-only summary with no raw output (the C12 loop summary), the whole pre-results metadata
block is the leading block; for JSON there is no leading header unless the top-level structure
begins with the four fields. Banner/title lines and metadata sub-blocks (repo/HEAD, provenance,
versions, commands) may precede the fields; the plan does not prescribe an order. A field is
**compliant** only if it occurs in the leading block; **noncompliant** if one or more of the four
fields is missing or appears only in the body/footer; **N/A** for a non-run support artifact.
Snapshot/exit remain the separate six-field presence test and do not affect this verdict.

**Summary of leading-header results (29 run/log/result files + 1 provenance support):**
**21 compliant, 8 noncompliant, 1 N/A**. Noncompliant files are `c8-native-green-run.txt`,
`c14-phase4-schema-fixture.json`, and the six stale `c12-raw-*` logs.

## 2. Per-file leading-header audit (actual bytes and exact lines)

| File | Class | Leading result | Command line(s) | Tool version | Host OS | UTC timestamp | Missing / body-only / notes |
|---|---|---|---|---|---|---|---|
| `c1-goldens-check-final-s24.txt` | Current C1 | **Compliant** | L50–52 (also run L56) | L42–49 (Python L43, rustc L45, cargo L46, pytest L49) | L5–6 | L7 | All four before body `RUN 1` L54; fields follow provenance/version sub-blocks in same leading block. |
| `c1-goldens-check-s24.txt` | Historical C1 | **Compliant** | L5–6 | L11 (Python 3.11.2) | L12–13 | L7–8 | Body `FULL OUTPUT` L15. |
| `c1-goldens-check.txt` | Historical C1 | **Compliant** | L31 | L27–29 | L4–5 | L5 | Body `COMMAND OUTPUT` L35; dirty-state disclosure precedes fields in header. |
| `c2-byte-parity-final-s24.txt` | Current C2 | **Compliant** | L50–51 (also run L55) | L42–49 | L5–6 | L7 | Body `RUN 1` L54 (banner/separator L53). |
| `c2-byte-parity-s24.txt` | Historical C2 | **Compliant** | L3 | L7–8 (cargo/rustc) | L9–10 | L5–6 | Body output L17. |
| `c2-byte_parity-ubuntu.txt` | Historical C2 | **Compliant** | L29 | L27–28 | L4–5 | L6 | Body `COMMAND OUTPUT` L36. |
| `c3-native-python-byte-parity-final-s24.txt` | Current C3 | **Compliant** | L50–52 (also run L56 + env L58) | L42–49 | L5–6 | L7 | Body `RUN 1` L54; leading command L51 includes env/test command. |
| `c3-native-python-byte-parity-s24.txt` | Historical C3 | **Compliant** | L4 | L9–10 (Python, pytest) | L6 | L7 | Body `COMMAND OUTPUT` L18. |
| `c3-native-python-byte-parity.txt` | Historical C3 | **Compliant** | L7–8 | L12–13 | L14 | L15 | Blank L6 inside preamble; body `Full output:` L57. |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | Current C4 leg | **Compliant** | L7–8 | L9–10 (Python, pytest) | L11–12 | L5 | Body `--- BEGIN FULL OUTPUT ---` L15. |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | Current C4 leg | **Compliant** | L7–8 | L9–10 | L11–12 | L5 | Body L15. |
| `c5-codec-determinism-s24.txt` | Current C5 | **Compliant** | L1 | L10–11 | L8–9 | L3–4 | Body L14. |
| `c6-loader-pipeline-parity-s24.txt` | Current C6 | **Compliant** | L4 | L10–11 | L12–13 | L6–7 | Body `FULL TEST OUTPUT` L15. |
| `c7-optout-leg-s24.txt` | Current C7 | **Compliant** | L1 | L2 | L3 | L4 | Body L8. |
| `c8-red-leg-scratch-venv.txt` | Current C8 red leg | **Compliant** | L4–7 | L26–30 | L18 | L1 | Setup L8–16 precedes host/tool fields; all four in header before body L32. |
| `c8-native-green-run.txt` | Supporting C8 green | **Noncompliant** | L2 | **missing** | **missing** | L1 | Body L4; only command/UTC leading; tool version and host OS absent; exit L11 is footer (six-field only). |
| `c9-no-tolerance-grep.txt` | Current C9 | **Compliant** | L1–2 | L3 | L4 | L5 | Body L7. |
| `c10-no-pymc-grep.txt` | Current C10 | **Compliant** | L1–2 | L3 | L4 | L5 | Body L7. |
| `c11-no-conditional-ecc-grep.txt` | Current C11 | **Compliant** | L1–2 | L3 | L4 | L5 | Body L7. |
| `c12-rust-verification-loop.txt` | Current C12 | **Compliant** | L53–60 (five sequential commands) | L39–46 | L48–51 | L62–69 (per-step UTC windows) | Metadata-only summary, no raw output body; UTC appears in RESULTS block L62–69 and is not a single leading timestamp line. |
| `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` | Historical C12 | **Compliant** | L4–5, L15 | L7–8 and explicit versions L35–41 | L6, L30–34 | L9–15 | Raw output/steps begin L43; blank L28 separates header sub-blocks, fields remain leading. |
| `c14-phase4-schema-fixture.json` | Current C14 structured result | **Noncompliant** | L5 `cli_subcommand_check.invocation` is only `--help` (partial; not the execution command) | **missing** | **missing** | **missing** | JSON keys start L1–5; no leading header; tool/host/UTC absent (1/6 presence partial). |
| `c15-parity-doc-set-equality.txt` | Current C15 | **Compliant** | L1–20 (command 1), L21–22 (command 2) | L23 | L24 | L25 | Body `Set-equality output:` L27. |
| `c12-raw-clippy.txt` | Stale C12 raw support | **Noncompliant** | L1–2 | **missing** (only toolchain mention in error L3; no explicit tool-version output) | **missing** | **missing** | Output/error L3–4; exit L5. |
| `c12-raw-extra.txt` | Stale C12 raw support | **Noncompliant** | L1–2, further commands L12+ | **missing** (component names L3–10, not versions) | **missing** | **missing** | Component inventory L3–10; exit L11. |
| `c12-raw-fmt.txt` | Stale C12 raw support | **Noncompliant** | L64–65 | **missing** (toolchain/component names L6–13; no explicit version output) | **missing** | **missing** | Environment/command list L1–63; command L65; exit L66. |
| `c12-raw-machete-deny.txt` | Stale C12 raw support | **Noncompliant** | L1–2, L9–10 | **missing** (error only) | **missing** | **missing** | Error output L3–7, L11–16; exits L7/L16. |
| `c12-raw-test.txt` | Stale C12 raw support | **Noncompliant** | L1–2 | **missing** | **missing** | **missing** | Compiler/test output L3 onward. |
| `c12-raw-versions.txt` | Stale C12 raw support | **Noncompliant** | L2, L5, L8, L11, L15, L21, etc. | L3 (rustc 1.79.0), L6 (cargo 1.79.0), L9 (rustfmt 1.7.0); errors L12/L16/L22 | **missing** | **missing** | Commands + tool versions + exit results; host and UTC absent. |
| `source-snapshot-s24-provenance-amendment-01.json` | Provenance support | **N/A** | N/A | N/A | N/A | Metadata `created_at_utc` L3 only | Not a run record; run-evidence leading fields are not applicable. |

**Compliance notes:** The eight noncompliant entries are the two files missing at least one plan
field in their leading blocks (`c8-native-green-run.txt`, `c14-phase4-schema-fixture.json`) plus
all six raw C12 logs, which lack host OS and UTC (and most lack explicit tool version). No file
was classified "unknown": actual bytes were available for all 29 run/log/result records. A
compliant leading header does **not** imply six-field presence, snapshot presence, or criterion
acceptance (for example, `c4` legs have all four leading fields but no snapshot identity; raw
logs are noncompliant and are not acceptance evidence).

## 3. C13 and C16 scope (corrected; no contradiction)

- **C16 artifact exists but is outside this extension scope.**
  `phase5-results/c16-divergence-review.md` exists (15,496 B at capture), is dated
  `2026-12-17`, and is a Markdown manual review. Because `.md` is not in this audit's declared
  `.txt`/`.json` enumeration, it is **not** one of the 30 scanned files. It exists but is
  **truncated** in its D5 section (244 lines; final line 244 unterminated) and its presence does
  not imply C16 is satisfied or PASS; content/status belongs to the separate manual-review
  process.
- **C13 primary JSON is genuinely missing from the capture.**
  `phase5-results/c13-parity-ci-run.json` was **absent** from the top-level inventory at capture
  and remains absent at this check (no `*c13*` file; no `phase5-results/ci/` root directory).
  Therefore C13 is a **missing expected primary evidence artifact** and there is no C13 run
  header to classify; the CI-only hold remains.
- **Distinction:** a missing C13 primary JSON (absent expected artifact), an existing
  out-of-extension C16 Markdown (present `.md`, truncated, manually reviewed), and broader
  criterion acceptance are three different statements. The earlier fix's later sentence that
  "neither [C13 nor C16] should be described as a missing artifact" is removed because it
  contradicted the C13 absence finding. Neither file's presence/absence alone establishes a
  criterion pass or fail.

## 4. Six-field inventory summary (task-specific presence test, retained)

This is the separate six-field presence classification; exit may be in a body/footer only for
this count, and snapshot/exit do not change the §2 leading-header results.

| Six-field classification | Files | Clarification |
|---|---:|---|
| All six fields present | **9** | C1/C2/C3 final and s24 variants, plus C5/C6/C7. Body/footer exit entries count for this presence test only. |
| Missing snapshot id/hash only; other five fields present | **12** | Eight current criterion files: both C4 legs, C8 red, C9, C10, C11, C12 loop, C15 (eight files across seven criteria); plus four historical/superseded variants (c1 old, c2 ubuntu, c3 old, c12 pre-toolchain). |
| Missing tool + host + snapshot; command/UTC/exit present | **1** | `c8-native-green-run.txt`, supporting green control (3/6 presence). |
| Five of six fields missing; invocation string only | **1** | `c14-phase4-schema-fixture.json`; `invocation` L5 is `python memdio-rs/bench/run_repeats.py --help`, not the execution command (1/6 partial). |
| Stale raw C12 supporting logs | **6** | Not acceptance evidence; `c12-raw-versions.txt` is **3/6** (command + explicit versions + exit), not 2/6. |
| Snapshot provenance-amendment JSON | **1** | Support/metadata artifact; run-evidence fields N/A. |
| **Total enumerated** | **30** | Top-level `.txt`/`.json` files only at capture. |

### C12 raw-log corrections

`c12-raw-versions.txt` contains commands (`$ rustc --version`, `$ cargo --version`, etc.),
explicit tool-version output (rustc 1.79.0, cargo 1.79.0, rustfmt 1.7.0-stable), and each probe's
exit result: **3/6**. It lacks host, UTC capture timestamp, and snapshot id/hash. The six raw C12
files differ in field count: `c12-raw-clippy.txt` and `c12-raw-extra.txt` have command/exit plus
limited component/toolchain information (not explicit tool-version output); fmt,
machete/deny, and test logs lack complete tool/host/UTC/snapshot context. None is a six-field
conforming run record or criterion-12 acceptance artifact and none passes the four-field leading
header test (§2). The authoritative consolidated evidence remains
`c12-rust-verification-loop.txt` (leading-header compliant; six-field status 5/6 due to snapshot
identity).

`c14-phase4-schema-fixture.json` is a structured result, not a record of the execution command:
`cli_subcommand_check.invocation` L5 is only the `--help` call. It may describe fixture/check
results, but the invocation does not establish that those comparisons were executed; it remains
partial for criterion 14's command evidence and noncompliant on leading fields.

## 5. Corrected criterion and file arithmetic

- **Six current criteria** have a current record counted as six-field complete in the audited
  inventory: C1, C2, C3, C5, C6, C7. Metadata completeness is not overall criterion pass/fail.
- **Eight current evidence files across seven criteria** are missing snapshot identity while
  their other five fields are present: two C4 legs plus one each for C8 red, C9, C10, C11, C12,
  and C15. That is **eight files / seven criteria**, not eight criteria. C8's supporting green
  run and C14 are separate categories with additional missing fields.
- C14 is one current structured file missing five of the six fields; do not group it with the
  snapshot-only set.
- **C13 primary JSON is absent at capture** (`phase5-results/c13-parity-ci-run.json`; CI-only
  hold). C16's Markdown manual-review artifact exists but is outside the `.txt`/`.json`
  enumeration (and truncated); it is not a missing file, but neither its existence nor C13's
  absence alone decides criterion acceptance (see §3).
- **Leading-header results (§2, separate from this six-field arithmetic):** 21 compliant, 8
  noncompliant, 1 N/A among the 30 top-level `.txt`/`.json` files.
- Historical/superseded variants are inventory entries, not substitutes for current criterion
  evidence.

## 6. Interpretation and limitations

The audit measures **record presence and attribution**, not whether a reported test actually
passed. A missing or weak header is a reproducibility/provenance gap; it does not prove the run
failed. Likewise, a complete six-field record or a compliant four-field leading header does not
by itself prove the criterion passed.

The task-specific six-field check is additional to the evidence plan's four required
leading-header fields; this report gives both separately (§2 leading fields; §4–§5 six-field
presence). Nested raw C12 support files and snapshot trees were outside this 30-file scan; do not
say every criterion evidence file was enumerated.

**Read-only closing:** the source inventory, evidence files, and repository state were not
changed; no tests, builds, or benchmarks were run. The delivered audit-fix artifact is
`plans/work-p5-evidence-header-audit-final-fix2-s24.md`.
