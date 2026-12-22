# P5 C9 / C10 / C15 — Evidence status, FIX (session 24)

**Task:** resolve the three required changes in
`plans/review-work-p5-c9-c10-c15-status-s24.md` (CHANGES_REQUESTED) against
`plans/work-p5-c9-c10-c15-status-s24.md`, preserving the reproducible evidence facts.
This file supersedes the earlier status note where they differ.

**Mode:** READ-ONLY. Only this fix file was written. No source, test, evidence, plan, config or
decision file was edited; no Git mutation, benchmark or credential action; no network call.

**Capture:** 2026-12-17T09:47–09:49Z, branch `phase5-parity`, HEAD
`0bd188692aeb4c03c99bad0493457ae638bb4277`. The prior note captured at 09:41Z at HEAD
`a10cb34`; the target files, `PARITY.md`, `memdio-rs/tests/byte_parity.rs` and the three C9/C10/C15
evidence files have identical blobs between `a10cb34` and the current HEAD (no diff). The
review's drift comparison is specifically **`64fae9b` → `a10cb34`** and is re-derived below from
local Git objects.

---

## 0. Review required changes and resolution

| Review required change | Resolution in this fix |
|---|---|
| **RC1 — Correct the `64fae9b` → `a10cb34` drift descriptions.** `tests/test_codec_parity_matrix.py` did **not** change (contrary to C9); three of the four parity-glob test files changed (contrary to C15): `test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py`, `test_parity_native_locator.py`. `PARITY.md` and the matching-path set did not change. Distinguish filename-set stability from file-content stability; retain the independently reproducible current checks. | **§2–§4.** Per-file content drift is re-derived and tabled. C9 now states `test_codec_parity_matrix.py` is unchanged while `test_codec_determinism.py`, `byte_parity.rs` and the three parity-glob files changed. C10 distinguishes unchanged content (`test_codec_parity_matrix.py`, `PARITY.md`) from the changed-content parity files, while showing the `_PyMC` predicate result is unchanged at `64fae9b`, `a10cb34` and current HEAD. C15 explicitly separates unchanged filename set/`PARITY.md` from changed file contents (3 of 4 parity-glob files). Current recheck results are retained as current-file observations. |
| **RC2 — Remove or correct the unrelated C14 comparison.** At `a10cb34` criterion 14 requires checking four Phase 4 fixtures and seven accuracy assertions, not a nonexistent JSON path or an aggregate CLI exit 2. The cited `phase5-results/c14-phase4-schema-fixture.json` has `overall: PASS`, not a top-level `structural_check` field. Do not infer C14 acceptance from C9/C10/C15 checks. | **§6.** The prior note's entire §5 C14 contrast is withdrawn. Criterion 14's actual requirement (four fixtures + seven accuracy assertions) is restated from `plans/phase5-exit-criteria.md:18`; the corrected observed JSON top-level fields (`criterion`, `plan`, `cli_subcommand_check`, `fixtures`, `overall: PASS`; no top-level `structural_check`) are recorded; no C14 acceptance is assessed or inferred. |
| **RC3 — Qualify provenance and header conclusions.** Criteria do not explicitly demand a snapshot ID, but the three historic evidence headers omit source revision and the recorded runs predate changed inputs; absence of a snapshot ID does not establish historic worktree state. Distinguish header fields present and current predicate reproduction from proof of identical original inputs. State current rechecks are observations on verified target-matching files, not proof earlier evidence was generated from `a10cb34`. | **§2–§5.** Every criterion section and the summary now state the header fields actually present, that no source revision or snapshot ID is recorded, that criteria 9/10/15 do not explicitly require a snapshot ID, that recorded runs (2026-12-16T18:45Z) precede the commit that changed the inputs (`dfdef82`, 2026-12-17T08:28:07Z), and that current rechecks reproduce the predicate only on current target-matching files. No "still true at this HEAD" or "evidence complete, live re-run confirms" is used as proof of the original inputs. |

---

## 1. Scope and criteria (unchanged text basis)

From `plans/phase5-exit-criteria.md` (read-only):

- **Criterion 9 (L13):** `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` must exit 0. Local-only. Scope note (supervisor decision 2026-12-13 in `decisions.md`): the grep runs on exactly this file set; `tests/test_rust_dsp_cross_language.py` is out of scope.
- **Criterion 10 (L14):** `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` must exit 0. Local-only.
- **Criterion 15 (L19):** set-equality check confirms filenames listed in `PARITY.md` equal the existing `tests/test_*parity*.py` files; confirm no "approximate parity" wording. Local-only.

None of the three criterion texts states a snapshot-ID or source-revision requirement.

---

## 2. Criterion 9 — No numeric tolerance / divergence record

**Evidence file:** `phase5-results/c9-no-tolerance-grep.txt` (present, 13 lines / 720 B).

**Header fields present:** command (L2), tool version (L3: GNU grep 3.8; GNU bash 5.2.15(1)-release, x86_64-pc-linux-gnu), host OS (L4: Debian GNU/Linux 12 bookworm, Linux 7.0.0-38-generic x86_64), UTC (L5: `2026-12-16T18:45:09Z`), scope note (L7–9: `tests/test_rust_dsp_cross_language.py` out of scope per 2026-12-13 `decisions.md`, not scanned), exit code (L11: `0`), output (L13: no output — empty match set).

**Recorded result:** inverted grep exit 0 (raw grep no matches).

**Header / provenance qualification:** the header records no source revision/commit and no
snapshot ID. The criteria do not explicitly demand a snapshot ID; its absence does not establish
the historic worktree state. The recorded run (`2026-12-16T18:45:09Z`) precedes the commit
`dfdef82` (`2026-12-17T08:28:07Z`) that changed several scoped inputs.

**Content drift, `64fae9b` (2026-12-16T13:25:25Z) → `a10cb34` (2026-12-17T09:39:43Z):**

| Scoped file | File content in interval |
|---|---|
| `tests/test_codec_parity_matrix.py` | **unchanged** (identical blob) |
| `tests/test_loader_pipeline_parity.py` | changed (`M`) |
| `tests/test_native_python_byte_parity.py` | changed (`M`) |
| `tests/test_parity_native_locator.py` | changed (`M`) |
| `tests/test_codec_determinism.py` | changed (`M`) |
| `memdio-rs/tests/byte_parity.rs` | changed (`M`) |

The matching filename set (`tests/test_*parity*.py` → four files) is unchanged; that is distinct
from file-content stability, which does not hold for five scoped files (including three of the
four parity-glob files). All listed scoped files are unchanged between `a10cb34` and current
HEAD `0bd1886`.

**Current recheck (09:47–09:49Z, at current HEAD target files):** raw grep rc=1 (empty output);
the criterion's inverted `! grep …` command therefore exits 0 — predicate met on the current
target-matching files. This is an observation on the current files, **not** proof that the
2026-12-16 evidence was generated from `a10cb34` or from the same input contents.

**Snapshot ID:** none recorded; criterion does not explicitly require one; absence does not
establish historic worktree state.

---

## 3. Criterion 10 — No `_PyMC` framing authority

**Evidence file:** `phase5-results/c10-no-pymc-grep.txt` (present, 9 lines / 447 B).

**Header fields present:** command (L2), tool version (L3: GNU grep 3.8; GNU bash 5.2.15(1)-release), host OS (L4: Debian GNU/Linux 12 bookworm, Linux 7.0.0-38-generic x86_64), UTC (L5: `2026-12-16T18:45:09Z`), exit code (L7: `0`), output (L9: no output — empty match set).

**Recorded result:** inverted pipeline exit 0 (raw pipeline rc=1, no match).

**Header / provenance qualification:** no source revision/commit or snapshot ID is recorded;
criteria 10 does not explicitly demand one; absence does not establish historic worktree state;
the recorded run precedes the input-changing commit `dfdef82` (2026-12-17T08:28:07Z).

**Content drift, `64fae9b` → `a10cb34`:**

| C10-scope file | File content in interval | `_PyMC` raw predicate |
|---|---|---|
| `tests/test_codec_parity_matrix.py` | unchanged | no non-DSP match (rc=1) |
| `tests/test_loader_pipeline_parity.py` | **changed** | no non-DSP match (rc=1) |
| `tests/test_native_python_byte_parity.py` | **changed** | no non-DSP match (rc=1) |
| `tests/test_parity_native_locator.py` | **changed** | no non-DSP match (rc=1) |
| `PARITY.md` | unchanged | no non-DSP match (rc=1) |

The matching filename set is unchanged. File contents changed for three parity-glob files, so
this is not "all files unchanged"; the string-level predicate result is unchanged: local
`git grep` for `_PyMC` over the same five paths (excluding `DSP`) returns rc=1 with empty output
at `64fae9b`, `a10cb34`, and current HEAD. All listed scope files are unchanged between
`a10cb34` and current HEAD.

**Current recheck:** raw `grep -rn '_PyMC' … | grep -v 'DSP'` rc=1 (empty output); inverted command
exits 0 — predicate met on current target-matching files. Again, this is a current-file
observation, not proof that the earlier evidence came from `a10cb34`/the same contents.

**Snapshot ID:** none recorded; criterion does not explicitly require one.

---

## 4. Criterion 15 — Shipped parity documentation matches the test suite

**Evidence file:** `phase5-results/c15-parity-doc-set-equality.txt` (present, 41 lines / 2,342 B).

**Header fields present:** exact command 1 (set-equality Python script, L2–20), exact command 2 (forbidden-wording grep, L22), tool versions (L23: Python 3.11.2 `.venv/bin/python`; GNU grep 3.8; GNU bash 5.2.15(1)-release), host OS (L24), UTC (L25: `2026-12-16T18:45:12Z`), set-equality output/verdict (L33: `SET EQUALITY: PASS`; L29–30: four parity-glob paths), exit code 1 (`0`, L34), forbidden-wording output (L37: empty), exit code 2 (`1`, L38), verdict (L40–41: PASS).

**Recorded result:** set equality PASS (listed ∩ parity-glob = actual = four paths; missing/extra empty) and forbidden-wording grep rc=1 (no match, expected).

**Header / provenance qualification:** the header has command/tool/host/UTC/exit/verdict fields
but records no source revision/commit and no snapshot ID; the criteria do not explicitly demand
a snapshot ID; absence does not establish the historic worktree state; the recorded run
predates the input-changing commit `dfdef82` (2026-12-17T08:28:07Z).

**Filename-set vs content drift, `64fae9b` → `a10cb34`:**

- **Filename set unchanged:** at both commits the `tests/test_*parity*.py` glob matches the same
  four paths: `tests/test_codec_parity_matrix.py`, `tests/test_loader_pipeline_parity.py`,
  `tests/test_native_python_byte_parity.py`, `tests/test_parity_native_locator.py`; none added
  or removed. `PARITY.md` is **unchanged** (identical blob); it lists six `tests/test_*.py`
  paths, whose parity-glob intersection is those four.
- **File-content stability does not hold for three of four parity-glob files:** in
  `64fae9b..a10cb34`, `test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py` and
  `test_parity_native_locator.py` changed (`M`); `test_codec_parity_matrix.py` is unchanged.
- All listed scope/evidence files are unchanged between `a10cb34` and current HEAD `0bd1886`.

**Current recheck (09:47–09:49Z, current target files):** set-equality script rc 0 —
listed 6, listed ∩ parity-glob 4, actual 4, missing `[]`, extra `[]`, `SET EQUALITY: PASS`;
forbidden-wording grep rc=1 (empty). Current predicate reproduced on the current files; this
does not prove the 2026-12-16 evidence was generated from `a10cb34`/identical contents.

**Snapshot ID:** none recorded; criterion does not explicitly require one.

---

## 5. Summary — state vs criterion (qualified)

| Criterion | Evidence file | Header fields present | Snapshot ID / source revision | Recorded exits / predicate | Current recheck on target-matching files | Provenance qualification |
|---|---|---|---|---|---|---|
| 9 | `c9-no-tolerance-grep.txt` | command, tool, host, UTC, scope note, exit, output | none recorded; criterion does not explicitly demand snapshot ID | inverted 0 (raw rc=1 no matches) = MET | raw grep rc=1; inverted command exit 0 = MET | headers omit source revision; recorded `2026-12-16T18:45:09Z` precedes `dfdef82` (2026-12-17T08:28:07Z) input changes; current recheck does not prove historic inputs |
| 10 | `c10-no-pymc-grep.txt` | command, tool, host, UTC, exit, output | none recorded; criterion does not explicitly demand snapshot ID | inverted pipeline 0 (raw rc=1 no match) = MET | raw pipeline rc=1; inverted exit 0 = MET | same; `_PyMC` string result also rc=1 at `64fae9b`/`a10cb34`/HEAD despite content changes to 3 scope files |
| 15 | `c15-parity-doc-set-equality.txt` | command×2, tool, host, UTC, exit×2, set-equality output, verdict | none recorded; criterion does not explicitly demand snapshot ID | set equality PASS; forbidden grep rc=1 = MET | set equality PASS (listed 6 / intersect 4 / actual 4 / missing [] / extra []); forbidden grep rc=1 = MET | headers omit source revision; filename set and `PARITY.md` unchanged but 3 of 4 parity-glob files changed in content; current recheck does not prove historic inputs |

**Summary conclusion (qualified):** all three evidence files are present with their recorded
header fields and recorded exits; the criteria's predicate results reproduce on the current
target-matching files (C9/C10 raw rc=1 / inverted exit 0; C15 set equality PASS and forbidden
grep rc=1). The criteria do not explicitly require a snapshot ID, but the headers record no
source revision and the recorded runs (`2026-12-16T18:45Z`) precede the input-changing commit
`dfdef82` (`2026-12-17T08:28:07Z`); therefore the earlier evidence's original worktree/input
state is not proven by these headers, and the current rechecks are observations on the current
files, not proof that the earlier evidence was generated from `a10cb34`. No criterion-required
evidence is missing; provenance limitation is recorded rather than treated as absent or as
established.

---

## 6. C14 comparison withdrawn (out of scope)

The prior note's §5 ("Contrast with c14") is **withdrawn**: it described criterion 14 with a
nonexistent JSON path / an `aggregate` CLI exit-2 claim and a top-level `structural_check`
field. At `a10cb34` (and current criterion text), `plans/phase5-exit-criteria.md:18` (criterion
14) instead requires checking **four committed Phase 4 fixtures**
(`phase4-results/mac2/results/short/postfix-parity-mac.json`,
`phase4-results/mac2/results/long/postfix-parity-mac.json`,
`phase4-results/a37/results/short/postfix-parity-a37.json`,
`phase4-results/a37/results/long/postfix-parity-a37.json`) and **seven accuracy assertions**
(including Python/Rust status PASS, `wrong_fraction_max == 0.0`, `known_divergences == []`,
Python/Rust `decode_errors_total == 0`, no flat `decode_errors_total` field, and re-aggregation
accuracy-block equality for the re-aggregation path). The cited
`phase5-results/c14-phase4-schema-fixture.json` has top-level keys `criterion`, `plan`,
`cli_subcommand_check`, `fixtures`, `overall` with `overall: PASS` and **no** top-level
`structural_check` field. Criterion 14 is not assessed in this note; C14 acceptance is **not**
inferred from the C9/C10/C15 checks, which test different criteria.

---

## 7. Files and read-only statement

| Path | Status |
|---|---|
| `plans/work-p5-c9-c10-c15-status-fix-s24.md` | This fix (new; only file written) |
| `plans/work-p5-c9-c10-c15-status-s24.md` | Prior note superseded where differing (read only) |
| `plans/review-work-p5-c9-c10-c15-status-s24.md` | Governing review (read only) |
| `plans/phase5-exit-criteria.md` | Criteria text (read only) |
| `phase5-results/c9-no-tolerance-grep.txt`, `c10-no-pymc-grep.txt`, `c15-parity-doc-set-equality.txt`, `c14-phase4-schema-fixture.json` | Read only |
| `PARITY.md`, scoped test files, `memdio-rs/tests/byte_parity.rs` | Read only; local Git blob/diff checks only |

Read-only; no source/test/evidence/plan/config edit, no Git mutation, no benchmark, no network
or credential action.
