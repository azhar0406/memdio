# P5-C4-HEADER-LINES-FIX2-S26 — corrected line inventory (per AH verification)

**Task:** P5-C4-HEADER-LINES-FIX2-S26
**Basis:** independent verification `plans/work-p5-c4-verify-fix-ah-s26.md` (CHANGES_REQUESTED). Its
file-identity claims reproduce exactly; its line-map corrections (items 17-19, 21-23) are adopted.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision or evidence file
edited; no Git mutation; no benchmark.
**Capture:** 2026-12-18, `/home/node/work/memdio`, branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Verdict

`work-p5-c4-header-lines-fix-s26.md` (the prior FIX report) is **correct on file identity** (sizes,
lines, combined size, sha256, tracking, cleanliness) but **wrong on several line-map claims** in its
output section. This FIX2 report re-measured both evidence files byte-for-byte against the live tree
and adopts the corrected line map. Two additional fixes are applied: (a) the skip-policy block is two
lines (L33-34) and **L34 is not blank**, and (b) criterion 4 is quoted verbatim from
`phase5-exit-criteria.md:8` (the prior FIX report dropped the `**` bold markers around the criterion
text — a reflow).

## 1. File identity (byte-exact; independently reproduced)

Independent re-measure (wc/sha256sum/git) confirms the AH verification exactly.

| File | Bytes | Lines | SHA-256 | Tracked / clean |
|---|---|---|---|---|
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | 2,818 | 34 | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | yes / 0 |
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | 2,817 | 34 | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` | yes / 0 |

Combined size **5,635 B** (2,818 + 2,817); combined line count 68. Both files end with a single LF.
`git ls-files --error-unmatch` succeeds for both; `git status --porcelain` over both is empty.

## 2. Lines that differ between the two files (byte-exact)

`diff` confirms **exactly four** differing lines: L1, L2, L8, L21. Every other line (13-34 except
L21) is byte-identical between the legs.

| Line | USE_RUST=0 | USE_RUST=1 |
|---|---|---|
| 1 | `…LOCAL evidence (USE_RUST=0)` | `…LOCAL evidence (USE_RUST=1)` |
| 2 | `# Evidence file: …py3.11-USE_RUST0.txt` | `# Evidence file: …py3.11-USE_RUST1.txt` |
| 8 | `#   MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 …` | `#   MEMDIO_USE_RUST=1 MEMDIO_PARITY_REQUIRE=1 …` |
| 21 | `12 passed in 14.66s` | `12 passed in 9.34s` |

The durations genuinely differ between legs (14.66s vs 9.34s). This is a "structurally consistent"
pair: identical layout, four differing values by design.

## 3. Corrected header / output line map (both files; identical positions)

Positions below are byte-identical across both legs except where the RUST value or the duration
appears (see §2).

| # | Field | Line(s) | Content (verbatim, RUST0) |
|---|---|---|---|
| 1 | File Header | 1 | `# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=0)` |
| 2 | Evidence File Path | 2 | `# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` |
| 3 | Criterion Reference | 3–4 | `# Criterion: plans/phase5-exit-criteria.md criterion 4 ("Codec matrix, including exact signal normalization and MC3M framing, passes." — Local-only). Session s24.` |
| 4 | Recorded Timestamp | 5 | `# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)` |
| 5 | Working Directory | 6 | `# Working directory: /home/node/work/memdio` |
| 6 | Exact Command Header | 7 | `# Exact command (env-assignment prefix included, verbatim as run):` |
| 7 | Exact Command | 8 | `#   MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` |
| 8 | Python Interpreter | 9 | `# Interpreter: Python 3.11.2 (/home/node/work/memdio/.venv/bin/python)` |
| 9 | pytest Version | 10 | `# pytest: pytest 9.2.0` |
| 10 | Host OS | 11 | `# Host OS (true distro): Debian GNU/Linux 12 (bookworm) — /etc/os-release PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"` |
| 11 | uname -a | 12 | `# uname -a: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP …` (full line in the evidence file) |
| 12 | Kernel-note line | 13 | `#   (note: "Ubuntu SMP" appears only in the kernel build string; the host distro is Debian — never "ubuntu" for this evidence)` |
| 13 | Gate line | 14 | `# Gate: MEMDIO_PARITY_REQUIRE=1 makes the native extension mandatory (hard fail, no skip path)` |
| 14 | Output-frame open | 15 | `--- BEGIN FULL OUTPUT ---` |
| 15 | pytest-asyncio deprecation warning | 16–19 | `plugin.py:306: PytestDeprecationWarning: … "asyncio_default_fixture_loop_scope" is unset.` (16), continuation (17), blank (18), `warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` (19) |
| 16 | Dots line | 20 | `............  [100%]` |
| 17 | Test-count summary | 21 | `12 passed in 14.66s` (no `#` prefix; RUST1: `12 passed in 9.34s`) |
| 18 | Output-frame close | 22 | `--- END FULL OUTPUT ---` |
| 19 | Exit code | 23 | `Exit code: 0` |
| 20 | Result / Verdict | 25 | `# Result: PASS. 12 passed / 0 failed / 0 skipped / 0 errored — see the summary line above;` |
| 21 | Required-test set header | 27 | `# Required-test set (12 collected via --collect-only -q, all executed and passed):` |
| 22 | Required-test set list | 28–32 | 5 lines, 12 names; final name `test_no_numeric_tolerance_predicates` on L32 |
| 23 | Skip-policy verdict | 33–34 | two lines; ends `# skipped" rule does not trigger; this evidence file stands as PASS.` on L34 (L34 is **not** blank) |

Note: line 24 is blank (between L23 and the L25 result line). The original FIX report mislabeled the
output frame as L13-15 and the summary as `# 12 passed` on L20-21.

## 4. Corrected output-section line map (the core fix vs. prior FIX report)

| Prior FIX claim (incorrect) | Corrected live value |
|---|---|
| L13-15 "Test Result Header" (`# --- output ---` / blank / dots) | **L13** kernel-note line; **L14** gate line; **L15** `--- BEGIN FULL OUTPUT ---`; dots line is **L20** |
| L16-19 "12 passed" test count | **L16-19** = the pytest-asyncio `PytestDeprecationWarning` text (L16 warning banner, L17 continuation, L18 blank, L19 `warnings.warn(...)`); the `12 passed` summary is **L21** |
| L20-21 result summary `# 12 passed` | **L20** = dots line; **L21** = `12 passed in 14.66s` (RUST0) / `12 passed in 9.34s` (RUST1), **no `#` prefix**, durations differ |
| L25 `# CRITERION 4 RESULT: PASS (local: Debian bookworm)` | **L25** = `# Result: PASS. 12 passed / 0 failed / 0 skipped / 0 errored — see the summary line above;` (that string does not appear in either file) |
| L27 `# --- required test set (criterion 4) ---` | **L27** = `# Required-test set (12 collected via --collect-only -q, all executed and passed):` |
| L28-32 "six" required-test lines; L33 single-line skip policy; L34 blank | **L28-32** = five test-name lines (12 names), `test_no_numeric_tolerance_predicates` on L32; **L33-34** = the two-line skip-policy paragraph; **L34 is not blank** (`# skipped" rule does not trigger; this evidence file stands as PASS.`) |

## 5. Criterion 4 quote (verbatim, `phase5-exit-criteria.md:8`)

```
4. **Codec matrix, including exact signal normalization and MC3M framing, passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` exits 0. **Local-only.**
```

The prior FIX report (its "Criterion 4 Requirement" block) reflowed this into
`**4.** Codec matrix, including exact signal normalization and MC3M framing, passes. Proof: …exits 0.
**Local-only.**`, dropping the `**` bold markers around the criterion text and bolding the number
instead. The verbatim above reproduces line 8 exactly.

## 6. Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M
memdio-issues.md` and ` M status.md` (present before this task, untouched by it). No evidence, plan,
decision or source file was edited; no Git-mutating command was run; no benchmark executed. The only
new artifact is this report.
