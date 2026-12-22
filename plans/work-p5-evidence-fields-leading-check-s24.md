# P5 evidence files — leading-fields check (s24)

**Task:** read the Phase 5 evidence-header requirement and scan the in-scope evidence files'
**first five lines** for the four leading fields (exact command, tool version, host OS, UTC
timestamp); produce a per-file pass/fail table with line references and exact commands.
**Mode:** READ-ONLY. This file is the only write. No evidence, source, plan, ledger,
`decisions.md` or Git change; no tests, builds or benchmarks.
**Capture:** 2026-12-17T10:07–10:10Z, branch `phase5-parity`, HEAD `e2e7ea6` then
`df57c10` (shared worktree; HEAD moved during the session). All times UTC.

---

## 1. The requirement, and where it actually lives

The four-field rule is **not** written in `plans/phase5-exit-criteria.md`. That file only
states the proof commands and, at `:3`, "A CI criterion requires recorded workflow results,
not merely a local pass."
The binding header text is in **`plans/phase5-ci-evidence-plan.md:72–75`**:

> Every evidence file must begin with: the exact command line, the tool version
> (`python --version` / `cargo --version` / `rustc --version`), the host OS, and
> the UTC timestamp — so a later reader can re-run it bit-for-bit.

`phase5-results/INDEX.md` cites that plan as the naming/header source ("Naming source:
`plans/phase5-ci-evidence-plan.md`"). So the task's "exit-criteria evidence header
requirement" resolves to the evidence plan's `:73–75` wording.

### 1.1 Operational rules used for this scan

| Field | Counts as present in lines 1–5 when… |
|---|---|
| **Command** | the exact runnable line (including env-assignment prefix) appears at or before L5; a label line plus its continuation inside L1–5 counts, a criterion quote or a placeholder does not |
| **Tool version** | at least one explicit version string (`Python 3.11.2`, `pytest 9.2.0`, `rustc 1.85.0`, `grep (GNU grep) 3.8`, …) at or before L5; a bare tool name does not count |
| **Host OS** | an OS/distro string or `uname` line at or before L5; a bare hostname does not count |
| **UTC** | an absolute UTC timestamp (`2026-12-17T…Z`) at or before L5; a kernel **build** timestamp (`… Fri Sep 4 09:10:14 UTC 2026`) and date-only values do **not** count |

Pass = all four present within L1–5. Fail = at least one absent from L1–5 (the table also
says where it does occur, or that it never does).

**Scope caveat:** this is deliberately stricter than "does the file contain the fields
somewhere" and different from the 09:42 header audit (`work-p5-evidence-header-audit-final-s24.md`),
which used a six-field anywhere-in-file standard. Both can be true of the same file: e.g. c5
had "all six fields present" there and still fails "must begin with" here. See §5.3.

---

## 2. Scope

**In-scope set = the current evidence file of record for each criterion 1–16**, i.e. the
latest on-disk file that a Phase 5 acceptance reader would open (the `*-final-s24` /
`*-s24` variants where they exist, not the superseded duplicates). 17 files, because c4 and
c8 each have two legs:

| Crit. | File | Bytes |
|---|---|---|
| 1 | `phase5-results/c1-goldens-check-final-s24.txt` | 5,093 |
| 2 | `phase5-results/c2-byte-parity-final-s24.txt` | 7,551 |
| 3 | `phase5-results/c3-native-python-byte-parity-final-s24.txt` | 5,516 |
| 4 | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | 2,818 |
| 4 | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | 2,817 |
| 5 | `phase5-results/c5-codec-determinism-s24.txt` | 858 |
| 6 | `phase5-results/c6-loader-pipeline-parity-s24.txt` | 1,895 |
| 7 | `phase5-results/c7-optout-leg-s24.txt` | 1,256 |
| 8 | `phase5-results/c8-native-green-run.txt` (green leg) | 1,212 |
| 8 | `phase5-results/c8-red-leg-scratch-venv.txt` (red leg) | 35,134 |
| 9 | `phase5-results/c9-no-tolerance-grep.txt` | 720 |
| 10 | `phase5-results/c10-no-pymc-grep.txt` | 447 |
| 11 | `phase5-results/c11-no-conditional-ecc-grep.txt` | 399 |
| 12 | `phase5-results/c12-rust-verification-loop.txt` | 6,875 |
| 13 | `phase5-results/c13-parity-ci-run.json` | **absent** |
| 14 | `phase5-results/c14-phase4-schema-fixture.json` | 9,403 |
| 15 | `phase5-results/c15-parity-doc-set-equality.txt` | 2,342 |
| 16 | `phase5-results/c16-divergence-review.md` | 15,496 |

**Excluded as superseded/stale (not evidence of record):** `c1-goldens-check.txt`,
`c1-goldens-check-s24.txt`, `c2-byte-parity-s24.txt`, `c2-byte_parity-ubuntu.txt`,
`c3-native-python-byte-parity.txt`, `c3-native-python-byte-parity-s24.txt`,
`c12-rust-verification-loop-pre-toolchain-fix-s24.txt`, the six `c12-raw-*.txt` logs
(INDEX "Stale / deprecated"), the `c12-raw-final-*` directories, the provenance-amendment
JSON/hash, and the `source-snapshot-*` trees. None is an acceptance evidence file.

**No c13 file exists** (`ls phase5-results/c13*` → no match; no `phase5-results/ci/`
directory). Criterion 13 is CI-only and has no local evidence file to scan.

---

## 3. Per-file result (first five lines)

| Crit. | File (short) | Fields in L1–5 (line) | Missing from L1–5 | Verdict |
|---|---|---|---|---|
| 1 | c1-goldens-check-final-s24 | **Host** L5 | command, tool, UTC | **FAIL 1/4** |
| 2 | c2-byte-parity-final-s24 | **Host** L5 | command, tool, UTC | **FAIL 1/4** |
| 3 | c3-native-python-byte-parity-final-s24 | **Host** L5 | command, tool, UTC | **FAIL 1/4** |
| 4 | c4-…-USE_RUST0 | **UTC** L5 | command, tool, host | **FAIL 1/4** |
| 4 | c4-…-USE_RUST1 | **UTC** L5 | command, tool, host | **FAIL 1/4** |
| 5 | c5-codec-determinism-s24 | **Command** L1; **UTC** L3 | tool, host (L9 uname / L10–11 versions) | **FAIL 2/4** |
| 6 | c6-loader-pipeline-parity-s24 | **Command** L4 | UTC (L6), tool (L10–11), host (L12) | **FAIL 1/4** |
| 7 | c7-optout-leg-s24 | **Command** L1; **Tool** L2; **Host** L3; **UTC** L4 | — | **PASS 4/4** |
| 8 | c8-native-green-run | **UTC** L1; **Command** L2 | tool and host **never appear** | **FAIL 2/4** |
| 8 | c8-red-leg-scratch-venv | **UTC** L1; **Command** L4–7 | tool (L26–31), host (L18) | **FAIL 2/4** |
| 9 | c9-no-tolerance-grep | **Command** L1–2; **Tool** L3; **Host** L4; **UTC** L5 | — | **PASS 4/4** |
| 10 | c10-no-pymc-grep | **Command** L1–2; **Tool** L3; **Host** L4; **UTC** L5 | — | **PASS 4/4** |
| 11 | c11-no-conditional-ecc-grep | **Command** L1–2; **Tool** L3; **Host** L4; **UTC** L5 | — | **PASS 4/4** |
| 12 | c12-rust-verification-loop | — (L1 title, L2 repo/HEAD, L4 workdir) | command (L53–60), tool (L39–46), host (L48–50), UTC (L62–69) | **FAIL 0/4** |
| 13 | c13-parity-ci-run.json | — | file absent | **N/A (no file)** |
| 14 | c14-phase4-schema-fixture.json | — (L5 is a nested `"invocation"` help string, not a header) | tool, host, UTC **never appear**; no recorded run command | **FAIL 0/4** |
| 15 | c15-parity-doc-set-equality.txt | **Command** L1–2 (multi-line `python -c`) | tool (L23), host (L24), UTC (L25) | **FAIL 1/4** |
| 16 | c16-divergence-review.md | — (L3 is `Date: 2026-12-17`, date only) | command, tool, host, UTC **never appear** | **FAIL 0/4** |

**Totals:** 17 files scanned — **4 PASS**, **13 FAIL**; criterion 13 has **no file**.
By criterion: PASS = 7, 9, 10, 11 (4); FAIL = 1, 2, 3, 4, 5, 6, 8, 12, 14, 15, 16 (11);
N/A = 13.

---

## 4. Where each field actually occurs (content vs position)

This separates "the file lacks the field" from "the field is there but not leading".

| Crit. | Command at | Tool version at | Host at | UTC at | All four present anywhere? |
|---|---|---|---|---|---|
| 1 | L50–57 (`Commands to run` L50, `command:` L56) | L42–49 (`Versions:` L42) | L5 | L7 | **yes** |
| 2 | L50–55 (`command:` L55) | L42–49 | L5 | L7 | **yes** |
| 3 | L50–57 | L42–49 | L5 | L7 | **yes** |
| 4 (both legs) | L7–8 | L9–10 | L11–12 | L5 | **yes** |
| 5 | L1 | L10–11 | L9 (uname) | L3–4 | **yes** |
| 6 | L4 | L10–11 | L12–13 | L6–7 | **yes** |
| 7 | L1 | L2 | L3 | L4 | **yes** |
| 8 green | L2 | **absent** | **absent** | L1 | **no** |
| 8 red | L4–7 | L26–31 | L18 | L1 | **yes** |
| 9 | L1–2 | L3 | L4 | L5 | **yes** |
| 10 | L1–2 | L3 | L4 | L5 | **yes** |
| 11 | L1–2 | L3 | L4 | L5 | **yes** |
| 12 | L53–60 | L39–46 | L48–50 | L62–69 | **yes** |
| 14 | L5 (help-string only) | **absent** | **absent** | **absent** | **no** |
| 15 | L1–2 (and L21) | L23 | L24 | L25 | **yes** |
| 16 | **absent** | **absent** | **absent** | **absent** | **no** |

So of the 13 failing files, **10 have all four fields somewhere** and fail only the
"begin with" ordering (c1, c2, c3, c4×2, c5, c6, c8-red, c12, c15); **3 have real content
gaps** (c8-green: no tool/host; c14: no tool/host/UTC/run command; c16: none of the four).

Notes on interpretation:
- c1/c2/c3 put the reproduction command in a mid-file "Commands to run" block (L50–57) and
  the executed `command:` echo at L55–56; a reader who opens the file sees a title, repo,
  branch, HEAD and uname first.
- c4's "Recorded (UTC)" is L5, but the command is L7–8, versions L9–10, host L11–12, so the
  opening 5 lines carry only the timestamp.
- c15's command spans L1–2 as the start of a multi-line `python -c` block; even granting the
  command, tool/host/UTC sit at L23–25.
- c14 is a JSON fixture, not a run log: its top-level keys are
  `criterion, plan, cli_subcommand_check, fixtures, overall`; it has no host/tool/UTC key at
  all, and L5's `"invocation": "python memdio-rs/bench/run_repeats.py --help"` is a
  subcommand probe, not the evidence-producing command.
- c16 is a manual review; `Date: 2026-12-17` is date-only and the review has no
  command/tool/host/UTC header. Whether the four-field rule should apply verbatim to a
  manual review is a policy question this check does not decide; against the literal
  `:73–75` text it fails.

---

## 5. Findings

**F1 — 11 of 16 criteria have no conforming evidence file.** Only c7, c9, c10, c11 begin
with all four fields. Twelve criteria's files exist but fail; c13 has no file.

**F2 — the dominant defect is ordering, not missing data.** 10 files contain all four
fields but not in the opening lines. A mechanical fix (lift the command/versions/host/UTC
block to L1–5) would move c1, c2, c3, c4×2, c5, c6, c8-red, c12, c15 to PASS without
rerunning anything — provided the values are copied unchanged and the move is recorded.

**F3 — three files have real content gaps.**
- c8 green leg: no tool version and no host OS anywhere (its companion red leg has both).
- c14: no host/tool/UTC at all and no recorded run command; the fixture checks are
  described, not logged.
- c16: no header fields; also the truncated artifact (see the C16 repair track).

**F4 — c13 has no evidence file.** No `c13-parity-ci-run.json`, no `phase5-results/ci/`;
criterion 13 remains CI-only and unrecorded on this host.

**F5 — the task premise needs one correction.** `plans/phase5-exit-criteria.md` does not
contain the four-field header requirement; it lives in `plans/phase5-ci-evidence-plan.md:73–75`
(the plan INDEX cites as its source). Reviews should quote the plan, not the criteria file,
when enforcing this.

**F6 — c9/c10/c11 pass this check on form only.** Their command, version, host and UTC lines
are correctly leading, but form does not establish that the recorded command/greps are the
right ones (c9's command was already flagged as wrong in `INDEX.md`). This check does not
assess command correctness, exit-code validity or output adequacy.

### 5.3 Reconciliation with the 09:42 header audit

`plans/work-p5-evidence-header-audit-final-s24.md` used a six-field, anywhere-in-file
standard over 30 files and reported 9 fully conforming, including c1/c2/c3 finals, c5 and
c6. This check is not a contradiction: those files do contain the fields (F2), they just do
not **begin** with them. The 09:42 audit's own standard table is explicitly about presence,
so both results stand under their respective definitions. If the "must begin with" wording
is meant to be literal, the 09:42 "conforming" count overstates conformance; if it is
meant as "header block anywhere near the top", then this check's 5-line window is the
stricter reading and the discrepancy is a definitional one that an acceptance owner must
settle.

---

## 6. Exact commands used

Environment at capture: Debian GNU/Linux 12 (bookworm); `Python 3.11.2`;
`sed (GNU sed) 4.9`; `grep (GNU grep) 3.8`; `git version 2.39.5`;
`date (GNU coreutils) 9.1`; HEAD `e2e7ea6`; `git status --short phase5-results` empty.

### 6.1 First-five-lines scan (the primary evidence)

```bash
cd /home/node/work/memdio
for f in \
  c1-goldens-check-final-s24.txt c2-byte-parity-final-s24.txt \
  c3-native-python-byte-parity-final-s24.txt \
  c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt \
  c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt \
  c5-codec-determinism-s24.txt c6-loader-pipeline-parity-s24.txt \
  c7-optout-leg-s24.txt c8-native-green-run.txt \
  c8-red-leg-scratch-venv.txt c9-no-tolerance-grep.txt \
  c10-no-pymc-grep.txt c11-no-conditional-ecc-grep.txt \
  c12-rust-verification-loop.txt c14-phase4-schema-fixture.json \
  c15-parity-doc-set-equality.txt c16-divergence-review.md ; do
  echo "########## $f"
  sed -n '1,5p' "phase5-results/$f" | cat -n
done
```

### 6.2 Field locator (where a missing field actually is)

```bash
cd /home/node/work/memdio
for f in phase5-results/c1-goldens-check-final-s24.txt \
         phase5-results/c5-codec-determinism-s24.txt \
         phase5-results/c12-rust-verification-loop.txt \
         phase5-results/c15-parity-doc-set-equality.txt ; do
  echo "## $f"
  grep -n -i 'exact command\|^# *command\|invocation\|versions\?:\|host os\|host:\|uname\|UTC\|python 3\.\|cargo \|rustc ' "$f" | head -12
done
```

### 6.3 c14 structure and c13 absence

```bash
python3 -c "import json;d=json.load(open('phase5-results/c14-phase4-schema-fixture.json'));print(list(d.keys()))"
# ['criterion','plan','cli_subcommand_check','fixtures','overall']
ls phase5-results/c13* 2>&1        # no match
ls -d phase5-results/ci 2>&1       # no such directory
```

### 6.4 Excluded-file spot check (why they are out of scope)

```bash
sed -n '1,5p' phase5-results/c1-goldens-check.txt | cat -n   # superseded c1
sed -n '1,5p' phase5-results/c2-byte-parity-s24.txt | cat -n # superseded c2
grep -n 'Stale / deprecated' -A 8 phase5-results/INDEX.md
```

---

## 7. What this check does **not** establish

- It does not show any criterion is green or that any test passed; a leading header is form,
  not evidence validity.
- It does not verify that the recorded commands were actually run, that outputs match, or
  that exit codes are correct.
- It does not audit the six-field or snapshot-identity requirements (that is the 09:42
  audit's scope); a file can pass here and still lack a snapshot id.
- It does not decide whether c16's manual-review format should be exempt from the
  four-field rule.
- It does not assess c9/c10/c11 command correctness, only their header layout.

---

## 8. Live facts at capture (recheck; do not copy forward)

- HEAD `e2e7ea6` at 10:07Z, then `df57c10` at the last check; branch `phase5-parity`;
  `phase5-results` tracked and clean.
- Requirement text: `plans/phase5-ci-evidence-plan.md:73–75`; exit-criteria only sets proof
  commands and the CI-recorded-results rule (`:3`).
- 17 in-scope files; **4 PASS** (c7, c9, c10, c11), **13 FAIL**; c13 absent.
- All four fields present somewhere in 14 files; genuine content gaps in c8 green (tool,
  host), c14 (tool, host, UTC, run command) and c16 (all four).
- c16 artifact still 15,496 B / `f8c77bdc…c1da` / 243 + unterminated L244 (unchanged by
  this check).

**Read-only confirmation:** only this check file was written; no other file, evidence path
or Git state changed; no test, build or benchmark was run.