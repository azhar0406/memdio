# Phase 5 Evidence Header Audit — Corrected Final (s24)

**Purpose:** correct the four review findings in `plans/review-p5-evidence-header-audit-final-s24.md`
while preserving the audit's verified historical inventory and measurements. This remains a
read-only audit; it does not amend evidence or claim that a run failed because its record is
incomplete.

**Mode:** Read-only. No evidence, source, Git state, or other plan was changed; no tests, builds,
or benchmarks were run.

**Capture inherited from the audited inventory:** 2026-12-17T09:42–09:44Z, branch
`phase5-parity`, HEAD `a10cb34` (HEAD moved during that audit, `247412e` → `a10cb34`). Counts and
mtimes are point-in-time. The current deliverable is this file:
`plans/work-p5-evidence-header-audit-final-fix-s24.md`.

## 1. Audit scope and two different header checks

The inventory enumerated **30 top-level** files matching `phase5-results/*.txt` and
`phase5-results/*.json` at its capture. It deliberately included six top-level `c12-raw-*` logs
and one provenance-amendment JSON, classified separately below. It did **not** enumerate every
file under `phase5-results/`: nested `c12-raw-final-*` supporting records and frozen
`source-snapshot-*` trees were outside that file-level scan. The 30-file count must not be described
as a complete scan of all criterion evidence.

There are two distinct standards; report them separately:

1. **Evidence-plan leading-header conformance.** `plans/phase5-ci-evidence-plan.md:73–75` requires
   each evidence file to **begin with** four fields: exact command, tool version, host OS, and UTC
   timestamp. A field found only later in a file does not satisfy this leading-header requirement.
2. **Task-specific six-field presence audit.** This audit additionally checked exit code/result and
   snapshot id/hash. For that six-field inventory, the prior audit allowed exit to appear in a body
   or footer verification block and noted that location. This is a **presence** check, not proof
   that all six fields form a leading header, and the evidence plan does not mandate the extra exit
   and snapshot fields. A bare HEAD, file hash, or Cargo input hash does not count as a snapshot
   identity.

Therefore “six fields present” and “four required fields at the start” are not interchangeable
claims. The earlier matrix's ✅/missing counts below are retained as the audit's six-field
classification; where leading placement matters, state it explicitly rather than silently
upgrading a body/footer field to header conformance.

## 2. Corrected C16 and C13 scope statements

- **C16 artifact exists.** `phase5-results/c16-divergence-review.md` exists, is dated
  `2026-12-17`, and is a manual review in Markdown. It is **not** a scannable text/JSON run record
  in this audit's declared extension scope. The dated artifact exists but is truncated in
  its D5 section; its presence does not imply C16 is satisfied or PASS. Its content/status must be
  assessed by the separate manual-review process.
- **C13 artifact absent at the capture.** `phase5-results/c13-parity-ci-run.json` was absent from
  the top-level inventory, so there was no C13 run header to classify.

## 3. Six-field inventory summary (corrected classifications)

The following summary preserves the audited 30-file classification, correcting the C12 raw-version
arithmetic and explicitly distinguishing supporting files from criterion acceptance records.

| Six-field classification | Files | Clarification |
|---|---:|---|
| All six fields present | **9** | Historical presence count; the current criteria with a six-field record are C1, C2, C3, C5, C6, C7. Body/footer exit entries count for this six-field presence test but are identified as such in the file matrix. |
| Missing snapshot id/hash only; other five fields present | **12** | Includes eight current criterion evidence files missing only snapshot identity: both C4 legs, C8 red, C9, C10, C11, C12 loop, and C15. The other four are historical/superseded variants. This is **eight files across seven criteria**, not eight criteria. |
| Missing tool + host + snapshot; command/UTC/exit present | **1** | `c8-native-green-run.txt`, a supporting green control. |
| Five of six fields missing; invocation string only | **1** | `c14-phase4-schema-fixture.json`; its `invocation` is `python memdio-rs/bench/run_repeats.py --help`, not the command that executed the fixture comparisons. Keep it partial; do not count it as a complete criterion command. |
| Stale raw C12 supporting logs | **6** | Not acceptance evidence. Their field counts differ; specifically `c12-raw-versions.txt` has **3/6**, not a best-case 2/6: command, explicit tool versions, and exit results. |
| Snapshot provenance-amendment JSON | **1** | Support/metadata artifact, not run evidence; run-evidence fields are not applicable. |
| **Total enumerated** | **30** | Top-level `.txt`/`.json` files only, at the stated capture. |

### C12 raw-log corrections

`c12-raw-versions.txt` contains commands (`$ rustc --version`, `$ cargo --version`, etc.), explicit
tool-version output (rustc 1.79.0, cargo 1.79.0, rustfmt 1.7.0-stable), and each probe's exit
result. It has **three of six** presence fields. It lacks host, UTC capture timestamp, and snapshot
id/hash. The six raw C12 files do not all have the same field count: the versions log is 3/6;
`c12-raw-clippy.txt` and `c12-raw-extra.txt` contain command/exit plus limited version information
(classify any component-name-only tool evidence cautiously); the fmt, machete/deny, and test logs
do not have the complete tool/host/UTC/snapshot context. None is a conforming six-field run record
or criterion-12 acceptance artifact. The authoritative consolidated evidence record remains
`c12-rust-verification-loop.txt`, which itself was classified as missing snapshot identity in the
prior audit.

`c14-phase4-schema-fixture.json` is a structured result, not a record of the execution command:
its `invocation` field is only the `--help` call. It may describe fixture/check results, but the
invocation does not establish that those comparisons were executed. The file remains partial and
cannot be counted as satisfying criterion 14's command evidence.

## 4. Per-file six-field classification and current-vs-historical status

The matrix is retained from the audited inventory; “six-field presence” permits the recorded
body/footer exit position noted below. This table does **not** by itself certify the four-field
leading-header rule.

| File | Criterion/class | Six-field status | Leading-header caveat / disposition |
|---|---|---|---|
| `c1-goldens-check-final-s24.txt` | Current C1 | 6/6 | Exit is in the body summary. Six-field presence does not establish that the four plan-required fields all begin the file. |
| `c1-goldens-check-s24.txt` | Historical C1 variant | 6/6 | Superseded by final; do not inherit its status or infer leading-header conformance. |
| `c1-goldens-check.txt` | Historical C1 | 5/6 | No snapshot identity; pre-freeze. |
| `c2-byte-parity-final-s24.txt` | Current C2 | 6/6 | Exit is in the body summary; leading-header placement is not implied by this count. |
| `c2-byte-parity-s24.txt` | Historical C2 variant | 6/6 | Superseded; leading-header placement is not implied. |
| `c2-byte_parity-ubuntu.txt` | Historical C2 | 5/6 | No snapshot identity. |
| `c3-native-python-byte-parity-final-s24.txt` | Current C3 | 6/6 | Exit is in body summary; leading-header placement is not implied by this count. |
| `c3-native-python-byte-parity-s24.txt` | Historical C3 variant | 6/6 | Superseded; leading-header placement is not implied. |
| `c3-native-python-byte-parity.txt` | Historical C3 | 5/6 | Missing snapshot identity; no current evidence status may be inherited. |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | Current C4 leg | 5/6 | Missing snapshot id/hash and HEAD; no source-state identity. |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | Current C4 leg | 5/6 | Missing snapshot id/hash and HEAD; no source-state identity. |
| `c5-codec-determinism-s24.txt` | Current C5 | 6/6 | Manifest identity is present; current C5 record. |
| `c6-loader-pipeline-parity-s24.txt` | Current C6 | 6/6 | Manifest identity is present; current C6 record. |
| `c7-optout-leg-s24.txt` | Current C7 | 6/6 | Manifest identity is present; current C7 record. |
| `c8-red-leg-scratch-venv.txt` | Current C8 red leg | 5/6 | Has HEAD/source hashes, not snapshot identity. |
| `c8-native-green-run.txt` | Supporting C8 green control | 3/6 | Command/UTC/exit only; lacks tool version, host, snapshot. |
| `c9-no-tolerance-grep.txt` | Current C9 | 5/6 | Missing snapshot identity. |
| `c10-no-pymc-grep.txt` | Current C10 | 5/6 | Missing snapshot identity. |
| `c11-no-conditional-ecc-grep.txt` | Current C11 | 5/6 | Missing snapshot identity. |
| `c12-rust-verification-loop.txt` | Current C12 | 5/6 | Has input hashes/HEAD, not snapshot identity. |
| `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` | Historical C12 | 5/6 | Superseded; do not promote. |
| `c14-phase4-schema-fixture.json` | Current C14 structured result | 1/6 partial | `invocation` is `--help`, not execution command; other five fields absent. |
| `c15-parity-doc-set-equality.txt` | Current C15 | 5/6 | Missing snapshot identity. |
| `c12-raw-clippy.txt` | Stale C12 raw support | 2/6 | Command/exit; toolchain mention is not explicit tool-version output; not acceptance evidence. |
| `c12-raw-extra.txt` | Stale C12 raw support | 2/6 + partial tool detail | Command/exit; component inventory is not an explicit tool version; not acceptance evidence. |
| `c12-raw-fmt.txt` | Stale C12 raw support | 2/6 + partial tool detail | Command/exit; toolchain names are not explicit tool-version output for this field classification. |
| `c12-raw-machete-deny.txt` | Stale C12 raw support | 2/6 | Command/exit; not acceptance evidence. |
| `c12-raw-test.txt` | Stale C12 raw support | 2/6 | Command/exit; not acceptance evidence. |
| `c12-raw-versions.txt` | Stale C12 raw support | **3/6** | Command + explicit tool versions + exit; no host, UTC, or snapshot. |
| `source-snapshot-s24-provenance-amendment-01.json` | Provenance support | N/A | Metadata only, not run evidence. |

**Classification consistency note:** the 30-file count and category totals are retained from the
audited inventory. The current six-field set remains nine files: C1/C2/C3 final plus their S24
pre-final variants, and C5/C6/C7. The two C4 legs have the other five fields and remain in the
12-file “missing snapshot only” category. Partial tool-component/toolchain indicators in raw
records are shown as partial, not counted as an explicit tool version.

## 5. Corrected criterion and file arithmetic

- **Six current criteria** have a current record counted as six-field complete in the audited
  inventory: C1, C2, C3, C5, C6, C7. The audit did not establish overall criterion pass/fail; it
  reports metadata completeness only.
- **Eight current evidence files across seven criteria** are missing snapshot identity while their
  other five fields are present: two C4 legs plus one each for C8 red, C9, C10, C11, C12, and C15.
  That is **eight files / seven criteria**, not eight criteria. C8's supporting green run and C14
  are separate categories with additional missing fields.
- C14 is one current structured file missing five of the six fields; do not group it with the
  snapshot-only set.
- C13's JSON was absent from the top-level scan at capture. C16's dated Markdown manual-review
  artifact exists but is outside the `.txt`/`.json` enumeration. Neither should be described as a
  missing artifact based on this audit.
- Historical/superseded variants are inventory entries, not substitutes for current criterion
  evidence.

## 6. Interpretation and limitations

The audit measures **record presence and attribution**, not whether a reported test actually
passed. A missing or weak header is a reproducibility/provenance gap; it does not prove that the
run failed.
Likewise, a complete six-field record does not by itself prove the criterion passed.

The audit's task-specific six-field check is additional to the evidence-plan's four required
leading-header fields. For any future statement of conformance, identify which rule is being
evaluated (four fields at file start vs six fields present anywhere, with exit location noted).
Nested raw C12 support files and snapshot trees were outside this 30-file scan; do not say every
criterion evidence file was enumerated.

**Read-only closing:** the source inventory, evidence files, and repository state were not changed;
no tests, builds, or benchmarks were run. The delivered audit-fix artifact is
`plans/work-p5-evidence-header-audit-final-fix-s24.md`.
