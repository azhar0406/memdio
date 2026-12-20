# P5 criteria 9/10/11/15 recheck — FIX (session 25)

**Task:** apply the required changes in `plans/review-work-p5-c9-c10-c11-c15-recheck-s25.md`
(CHANGES_REQUESTED) to `plans/work-p5-c9-c10-c11-c15-recheck-s25.md`. This is the revised report;
it supersedes the original where they differ.

**Mode:** READ-ONLY. Only this report file was written. No source, test, `PARITY.md`, decision,
evidence or Git file was modified; no Git mutation; no test suite, build, benchmark or network
call. Commands were limited to file reads, `grep`, `ls`, `diff` over process substitution, input
readability checks, shell exit-code checks and `git rev-parse`.

**Capture:** 2026-12-17T13:11–13:18Z UTC · worktree `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Tracked-file state
was only pre-existing ` M status.md`. HEAD can drift under concurrent sessions.

**Provenance:** original report `plans/work-p5-c9-c10-c11-c15-recheck-s25.md` (112 lines / 5,110 B,
SHA-256 `066309d2acafa5892aa26f3e124d3df6e255f41203bc958eda20ddbc6fa90fc8`) — unchanged; review
`plans/review-work-p5-c9-c10-c11-c15-recheck-s25.md` (13 lines / 3,107 B, SHA-256
`c8d9753cb3309775efdb075437c50297dc4b12a2a62ebac8105edab5b2e9024b`) — read-only.
Criteria source: `plans/phase5-exit-criteria.md:13–15,19`.

**Review corrections applied:** (1) all commands are now in fenced Bash blocks without Markdown
table escaping, and the exit-code convention distinguishes raw grep exits, the last-pipeline
command, and both `PIPESTATUS` entries; (2) C15 shows the raw `line:filename` output and states the
parity-name filter scope; (3) C11 is recorded as **CONDITIONAL / UNVERIFIED** with its prior
inventory evidence and frozen-state gaps G1–G6, and the unsupported C13 “never run to a
conclusion” assertion is removed.

---

## 0. Exit-code convention and executable command form

Commands below are **fenced Bash blocks**, copied literally. Run them under Bash (for `PIPESTATUS`
and process substitution). Do not use backslash-escaped pipes:
`\|` was Markdown-table syntax in the original report and, passed to the shell, is a literal pipe
or breaks the pipeline/process substitution. Outside tables, pipes are written plainly.

### 0.1 Single-grep proof (`C9`, `C11`)

- Raw `grep`: **0** = matches found; **1** = no matches; **2** = error (missing/unreadable input,
  invalid pattern, etc.).
- Proof form `! grep …`: exit **0** whenever raw grep exits nonzero — including raw exit **2**.
  Therefore proof exit 0 alone does not establish “no matches”; record the **raw exit must be 1**
  and verify the input files exist and are readable.
- At capture, a nonexistent-path check confirmed this masking:

```bash
! grep -n 'except ImportError' /nonexistent_file_xyz 2>/dev/null; echo "negated_rc=$?"
grep -n 'except ImportError' /nonexistent_file_xyz 2>/dev/null; echo "raw_rc=$?"
```

Observed: `negated_rc=0`, `raw_rc=2`.

### 0.2 Pipeline proof (`C10`)

- `! grep … | grep -v 'DSP'` negates the exit of the **last** pipeline command under the default
  shell. The first grep's status is not visible from the pipeline or from the negated exit.
  A first-grep error can produce empty stdout, after which `grep -v` exits 1 and `!` returns 0.
- Record the **raw first-grep output/exit**, the **filter exit**, and both `${PIPESTATUS[@]}`
  entries, and check inputs are readable. At capture, a nonexistent-path demo gave
  first-grep status 2, filter status 1, and negated pipeline exit 0 — the same 0 even with
  `set -o pipefail` (rightmost nonzero status 1). Thus neither `!` nor `pipefail` is a substitute
  for checking the first raw exit and inputs.
- Because the pipeline's `PIPESTATUS` array and the C15 process substitution are Bash features,
  run the fenced blocks under Bash (for example `bash` or `bash -s`).

### 0.3 Set comparison (`C15`)

- `diff` is run directly; exit **0** = identical sets, **1** = differences, **2** = error.
- The approximate-wording `grep` is not negated; expected no-match raw exit is **1** (not 0 or 2).

---

## 1. Criterion 9 — parity acceptance has no numeric tolerance

**Criterion source:** `plans/phase5-exit-criteria.md:13`.

```bash
# input readability check: print UNREADABLE for any missing/unreadable input
for f in tests/test_*parity*.py tests/test_codec_parity_matrix.py \
         tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs; do
  [ -r "$f" ] || echo "UNREADABLE $f"
done

# raw grep (expected: no output, raw exit 1)
grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' \
  tests/test_*parity*.py tests/test_codec_parity_matrix.py \
  tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs
echo "C9_raw_rc=$?"

# criterion proof form (expected: proof exit 0, backed by raw exit 1 above)
! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' \
  tests/test_*parity*.py tests/test_codec_parity_matrix.py \
  tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs
echo "C9_proof_rc=$?"
```

**Observed at capture:**

- Inputs: all readable — the glob expands to four files
  (`tests/test_codec_parity_matrix.py`, `tests/test_loader_pipeline_parity.py`,
  `tests/test_native_python_byte_parity.py`, `tests/test_parity_native_locator.py`), and
  `tests/test_codec_parity_matrix.py` is also named explicitly (read twice by the criterion
  command; harmless), plus `tests/test_codec_determinism.py` and
  `memdio-rs/tests/byte_parity.rs`; no `UNREADABLE` output.
- Raw grep: no output, `C9_raw_rc=1`.
- Proof: `C9_proof_rc=0`.

**Result: PASS (local predicate).** Raw grep exited **1** with all inputs readable, not 2, and the
scoped file set contains no tolerance pattern. Scope is unchanged (supervisor decision 2026-12-13:
`tests/test_rust_dsp_cross_language.py` is out of scope). This is a grep predicate only; no test
suite was run.

---

## 2. Criterion 10 — no `_PyMC` framing authority remains

**Criterion source:** `plans/phase5-exit-criteria.md:14`.

```bash
# input readability check
for f in tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md; do
  [ -r "$f" ] || echo "UNREADABLE $f"
done

# raw first grep: print matches and its exit
grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md
echo "C10_first_grep_rc=$?"

# pipeline with both PIPESTATUS entries captured immediately after it
grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'
ps=("${PIPESTATUS[@]}")
echo "C10_first_rc=${ps[0]} C10_filter_rc=${ps[1]}"

# criterion proof form (negated pipeline)
! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'
echo "C10_proof_rc=$?"
```

**Observed at capture:**

- Inputs: all readable — four glob files, explicit `tests/test_codec_parity_matrix.py`, and
  `PARITY.md`; no `UNREADABLE` output.
- Raw first grep: exit **0**, with two matches, both DSP-labelled:

```text
PARITY.md:20:`_PyMC` (`tests/test_rust_dsp_cross_language.py` **L163–171**) appears only as a DSP-signal cross-check; it must not be the source of any framing/header/ECC assertion.
PARITY.md:46:| N5 | `_PyMC` DSP sub-reference | `tests/test_rust_dsp_cross_language.py` L163–171 | `dsp.rs` | byte-exact recovery only; never framing | Its `_prepare_data` raises `NotImplementedError`; it defines no framing bytes |
```

- Filtered pipeline: no output; `C10_first_rc=0 C10_filter_rc=1`; `C10_proof_rc=0`.

**Result: PASS for the local observation “no non-DSP `_PyMC` line remains”.** This rests on the
raw first grep exit 0 (matches found), the filter exit 1 (both matches removed by `grep -v 'DSP'`),
readable inputs, and `PIPESTATUS=0 1` — not on the negated pipeline exit alone. It is not a
single-grep equivalence claim.

---

## 3. Criterion 11 — no conditional ECC wire-format path remains

**Criterion source:** `plans/phase5-exit-criteria.md:15`: `! grep -n 'except ImportError'
memdio/core/encoder.py` exits 0; parity tests above pass.

```bash
[ -r memdio/core/encoder.py ] && echo "READABLE memdio/core/encoder.py"

grep -n 'except ImportError' memdio/core/encoder.py
echo "C11_raw_rc=$?"

! grep -n 'except ImportError' memdio/core/encoder.py
echo "C11_proof_rc=$?"
```

**Observed at capture:**

- Input: `READABLE memdio/core/encoder.py`.
- Raw grep: no output, `C11_raw_rc=1`.
- Proof: `C11_proof_rc=0`.

**Result: grep half PASS; full criterion 11 = CONDITIONAL / UNVERIFIED.**

The grep predicate is clean at HEAD (raw exit 1 with readable input). The second half (“parity
tests above pass”) was **not run** in this recheck, and non-execution here does not mean there is
no prior test evidence. The approved inventory provides the prior record and the exact remaining
proof/provenance gaps:

- `plans/review-p5-c11-evidence-inventory-s24.md:3,39–42` approves
  `plans/work-p5-c11-test-evidence-s24.md` as an accurate, honestly-scoped inventory; its summary
  says the PARTIAL status is correct: 11(a) PASS (state-independent), criteria 1–3 PROVEN on the
  frozen state, criteria 4–8 plus supporting greps 9–10 PENDING with per-file/line gaps G1–G6.
- `plans/work-p5-c11-test-evidence-s24.md:7–10,82–89,164–176` records:
  - **11(a) ECC grep — PASS** (state-independent; persisted capture older but content-equivalent
    to the frozen snapshot).
  - **11(b) parity tests 1–3 — PROVEN** on the frozen final state (`-final-s24`, manifest
    `b3944c7e…`).
  - **11(b) parity tests 4–8 — PENDING**: captures predate the freeze; gaps G1–G5 cover c4
    (both `MEMDIO_USE_RUST=1/0` legs), c5 determinism, c6 loader, c7 opt-out leg, and c8
    red/green pair on the frozen state, with exact commands listed.
  - **Supporting greps 9–10 — PENDING**: captures predate `byte_parity.rs`/test edits; gap G6
    requires the c9/c10/c11 grep captures to be re-dated to the frozen state (the exact commands
    are in the inventory). The minimum set to move criterion 11 to PASS is G1–G6.

Therefore full C11 is **CONDITIONAL / UNVERIFIED**, with those specific outstanding
proof/provenance gaps — not simply “PARTIAL until the test half is evidenced.” This recheck adds
only a current-HEAD grep observation and closes none of G1–G6.

**Removed unsupported assertion:** the original claim that the “local 16-job matrix has never run
to a conclusion” is not supported. Criterion 13 is a **CI** matrix, and
`plans/work-p5-c13-ci-status-s25.md:85–103` (capture 2026-12-17 ~11:32–11:35Z) records, on
`phase5-parity`, 30 Parity runs: **29 queued with no conclusion** and **1 completed failure**
(`49016910869` at `8a16bade…`, all 16 matrix jobs failed); the current-tip run is queued with the
8 macOS jobs never started, and no successful Parity run was found. That concerns C13, not C11's
local proof; C13 and C16 are separate from C11 and do not establish the removed assertion.

---

## 4. Criterion 15 — shipped parity documentation matches the test suite

**Criterion source:** `plans/phase5-exit-criteria.md:19`: a set-equality check confirms filenames
listed in `PARITY.md` equal the existing `tests/test_*parity*.py` files; confirm no “approximate
parity” wording.

```bash
# Set A: basenames of existing tests/test_*parity*.py
ls tests/test_*parity*.py | xargs -n1 basename | sort

# Set B: raw line:filename records for references whose name contains "parity"
grep -noE 'test_[A-Za-z0-9_]*parity[A-Za-z0-9_]*\.py' PARITY.md | sort -u

# Set equality (raw diff; exit 0 means identical, no output)
diff <(ls tests/test_*parity*.py | xargs -n1 basename | sort) \
     <(grep -oE 'test_[A-Za-z0-9_]*parity[A-Za-z0-9_]*\.py' PARITY.md | sort -u)
echo "C15_diff_rc=$?"

# Approximate-wording check (raw grep; expected no matches -> exit 1)
grep -niE 'approximate|approx' PARITY.md
echo "C15_approx_rc=$?"

# Scope check: all test-filename mentions, not just the parity-filtered ones
grep -noE 'test_[A-Za-z0-9_]*\.py' PARITY.md | sort -u
```

**Actual output for Set A** (`ls … | xargs -n1 basename | sort`):

```text
test_codec_parity_matrix.py
test_loader_pipeline_parity.py
test_native_python_byte_parity.py
test_parity_native_locator.py
```

**Actual output for Set B** (`grep -noE … | sort -u`) — separate `line:filename` records, not
grouped filenames:

```text
137:test_native_python_byte_parity.py
149:test_native_python_byte_parity.py
151:test_codec_parity_matrix.py
152:test_loader_pipeline_parity.py
153:test_parity_native_locator.py
182:test_native_python_byte_parity.py
183:test_codec_parity_matrix.py
185:test_loader_pipeline_parity.py
186:test_codec_parity_matrix.py
```

A **separately derived summary** of those raw records (not the raw output) is:

| Basename | Citation lines from the records above |
|---|---|
| `test_codec_parity_matrix.py` | L151, L183, L186 |
| `test_loader_pipeline_parity.py` | **L152, L185** |
| `test_native_python_byte_parity.py` | L137, L149, L182 |
| `test_parity_native_locator.py` | L153 |

The original report’s grouped display showed `test_loader_pipeline_parity.py` only at L152; the
live command shows it at **L152 and L185**.

**Observed results:**

- Set equality `diff`: exit **0**, no output — the filtered four-name set equals the four
  existing `tests/test_*parity*.py` basenames.
- Approximate-wording grep: exit **1**, no output — no `approximate`/`approx` wording in
  `PARITY.md`.
- Inputs: four test files and `PARITY.md` all readable.

**Scope qualification:** Set B is **documentation references filtered to names containing
`parity`** (the regex requires the substring `parity`). `PARITY.md` also mentions other test files,
which that filter intentionally excludes: the all-test-filename command shows
`test_codec_determinism.py` at L62, L150, L184, L186 and
`test_rust_dsp_cross_language.py` at L20, L46. Therefore the filtered four-name set matches the
glob, but the unqualified statement “all filenames cited in `PARITY.md` equal the four parity
test files” does **not** hold and is not claimed here.

**Result: PASS for the parity-name-filtered set equality and the no-approximate-wording check**,
with the filter scope stated above.

---

## 5. Summary (local observations at `e1b9066`)

| Criterion | Raw evidence | Criterion result | Status this recheck |
|---|---|---|---|
| 9 | raw grep exit 1 (no output); all inputs readable; proof exit 0 | `! grep` exit 0 backed by raw 1 | **PASS (local predicate)** |
| 10 | raw first grep exit 0 (2 DSP-labelled matches); filter exit 1; `PIPESTATUS=0 1`; proof exit 0; inputs readable | negated pipeline exit 0 backed by first=0, filter=1 | **PASS (local no-non-DSP-match observation)** |
| 11 | raw grep exit 1 (no output); encoder readable; proof exit 0; tests not run | grep half clean; prior inventory tests 1–3 proven, 4–8 + greps 9–10 gaps G1–G6 | **CONDITIONAL / UNVERIFIED** (grep half PASS) |
| 15 | filtered set `diff` exit 0; approx grep exit 1 (no output); raw records shown; all-test-filenames scope noted | four **parity-filtered** names equal glob; other test files also cited in `PARITY.md` | **PASS (parity-name-filtered set + wording)** |

These are local-only predicate observations at HEAD `e1b9066`. They do not evidence C13 (CI matrix)
or C16 (divergence/exception dispositions), and no gate is waived by this recheck. No test suite,
build, benchmark or network call was run.

---

## 6. Files and read-only statement

| Path | Action |
|---|---|
| `plans/work-p5-c9-c10-c11-c15-recheck-fix-s25.md` | created — this revised report |
| `plans/work-p5-c9-c10-c11-c15-recheck-s25.md` | read-only original; superseded where it differs |
| `plans/review-work-p5-c9-c10-c11-c15-recheck-s25.md` | read-only review (CHANGES_REQUESTED) |

Only this report file was written. No source, test, `PARITY.md`, decision, evidence or Git file was
modified; no Git mutation; no test, build, benchmark or network call. The shell error-masking
checks used a nonexistent path and read nothing; all criterion commands were read-only.
