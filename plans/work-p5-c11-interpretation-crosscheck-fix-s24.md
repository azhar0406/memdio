# P5 C11 — interpretation cross-check, FIX (session 24)

**Task:** resolve the two required changes of
`plans/review-work-p5-c11-interpretation-crosscheck-s24.md` (CHANGES_REQUESTED) against
`plans/work-p5-c11-interpretation-crosscheck-s24.md`: RC1 — the c8 green trigger and cited artifact
are wrong; RC2 — observed c8 failure is conflated with missing evidence and a marker-only failure is
invented.
**Mode:** READ-ONLY. This file is the only write. No test, pytest, venv, cargo, maturin, source,
evidence, decision or plan file was changed; no Git-mutating command; no benchmark; no network call.
**Capture:** 2026-12-17T09:59–10:02Z · branch `phase5-parity` · HEAD `4563094` at 09:59Z (the tree
drifts concurrently; every figure below cites a file and, where relevant, its own header timestamp).
**Supersedes:** §2 (trigger table) and the c8 statements in §3–§4 of the cross-check. §1 (criterion
text), §3's consistency verdicts and §5's status conclusion stand and are restated with the corrected
c8 treatment.

---

## 0. What the review required, and where it is fixed

| RC | Requirement | Fix |
|---|---|---|
| **RC1** | Correct the c8 green trigger and cited artifact: G5 requires a frozen-state green run of `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py`, **11 passed / exit 0**, retained with a nonzero scratch red run. `phase5-results/c8-native-green-run.txt` is an older five-file **81-passed** capture (03:34:42Z) that the approved inventory marks PENDING/pre-C12; do not present it or 81 as the final c8 green requirement; an old or different-count capture is an evidence/provenance gap, not automatically a test failure. | §2 (PASS and FAIL rows rewritten), §3 (artifact audit: the 03:34:42Z broad capture and the 11-pass control are both **pre-freeze**), §4 (status impact) |
| **RC2** | Separate observed c8 failure from missing evidence; do not invent a marker-only failure. A completed frozen-state green failing, or a completed red run exiting 0, is an observed gate failure. An absent/stale/unprovenanced/unconfirmed capture is **CONDITIONAL / UNVERIFIED**. Criterion 8 and G5 require the red command to be nonzero; the historical 53 `NativeExtensionRequired` occurrences verify, but absence of the string alone is not an independent FAIL trigger — cite an approved additional requirement or qualify the marker as supporting failure-signature evidence. | §2 (three distinct outcome classes), §3 (completed-run test), §5 (what would change the status) |

---

## 1. The two criteria, verbatim

Criterion 11 (`plans/phase5-exit-criteria.md:15`):

> 11. **No conditional ECC wire-format path remains.** Proof: `! grep -n 'except ImportError'
> memdio/core/encoder.py` exits 0; parity tests above pass. **Local-only.**

Criterion 8 (`plans/phase5-exit-criteria.md:12`):

> 8. **Native-required gate fails when native extension is absent.** Proof: run
> `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv
> without the built wheel; require nonzero exit and retain the result alongside the successful
> native run. **Local-only.**

Criterion 8 therefore has **two** requirements, and neither is "the output contains
`NativeExtensionRequired`": (i) nonzero exit in a scratch venv **without** the wheel, and (ii) the
result retained **alongside the successful native run**. The marker string is the observed failure
signature, not a separate gate condition.

## 2. Corrected pass / fail / conditional triggers (replaces §2 of the cross-check)

| Outcome | Exact trigger | Command / source |
|---|---|---|
| **PASS — 11(a)** | `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0 with an empty match set; `memdio/core/encoder.py` is byte-identical to the frozen snapshot (`sha256 d5532650…`), so the result is state-independent | criterion 11(a); `plans/work-p5-c11-test-evidence-s24.md:160–164` |
| **PASS — 11(b)** | frozen-state evidence for the criteria above it (1–8) with provenance: HEAD + snapshot manifest + live-hash checks, **including G5** — green `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` → **11 passed, exit 0**, plus the retained nonzero scratch-venv red run | criterion 11(b); G1–G6 at `plans/work-p5-c11-test-evidence-s24.md:169–181`, G5 at `:175` |
| **FAIL — 11(a)** | the inverted grep returns nonzero because `except ImportError` is present in `memdio/core/encoder.py` | criterion 11(a) |
| **FAIL — observed 11(b)** | a **completed** frozen-state required command exits nonzero where criterion 11(b)'s parity requirements demand success, **or** a **completed** c8 red run in the scratch venv exits 0 (the native-required gate did not fire) | criteria 1–8; criterion 8's "require nonzero exit"; G5's red leg |
| **CONDITIONAL / UNVERIFIED** | a required run or capture is **absent, stale (pre-freeze), unprovenanced, unconfirmed, or of a different scope/count**; missing evidence is not a failed test | G1–G6 outstanding; `plans/work-p5-c11-test-evidence-s24.md:154` (old c8 capture "does **not** cover the final bytes → **PENDING (G5)**") |

Notes that fix the two c8 defects:

- **No marker-only FAIL.** The 53 `NativeExtensionRequired` occurrences in
  `phase5-results/c8-red-leg-scratch-venv.txt` are **supporting failure-signature evidence**: they
  show the gate fired for the native-dependent tests and that the failure was not a collection or
  import error. Neither criterion 8 nor G5 makes the presence of that string a standalone condition.
  A red run that exits nonzero without the marker is an evidence-quality question for the reviewer,
  not an automatic FAIL; a red run that exits nonzero for a different documented reason is likewise
  judged on its captured output, not on the string alone.
- **No green FAIL by count or age.** An 81-passed five-file capture (03:34:42Z) or an 11-passed
  control at 03:39–03:44Z cannot be a *failure*: G5 asks for a **frozen-state** run, and a pre-freeze
  capture is a **provenance gap** → CONDITIONAL. Only a run made on the frozen state whose exit is
  wrong can be recorded as an observed failure; here **no c8-labelled frozen-state run exists**, and
  the one post-build native-parity log (§3, c12, 07:47:48Z) carries no provenance header and no
  frozen red leg, so it cannot be scored as G5 evidence at all.

## 3. c8 evidence audit (what exists, what it proves, what it does not)

| Artifact | Size / mtime | Header UTC | Scope and result | Verdict for G5 |
|---|---|---|---|---|
| `phase5-results/c8-native-green-run.txt` | 1,212 B · 03:35:21Z | `2026-12-17T03:34:42Z` | **five** test files (`test_native_python_byte_parity.py`, `test_codec_determinism.py`, `test_codec_parity_matrix.py`, `test_loader_pipeline_parity.py`, `test_rust_dsp_cross_language.py`): `81 passed in 38.12s`, `# exit: 0` | **Not G5.** Pre-freeze, broad scope, count 81. The approved inventory already marks this capture PENDING/pre-C12 for the final bytes (`plans/work-p5-c11-test-evidence-s24.md:154`); the 11-passed subset is not broken out |
| `phase5-results/c8-red-leg-scratch-venv.txt` (paired green control, `:7,:440–449`) | 35,134 B · 03:45:28Z | run start `2026-12-17T03:39:13Z`, finished `03:44:22Z` | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` → `11 passed in 3.59s`, `# exit: 0 (green_rc=0; 11 passed)` | **Right command, right count, wrong state**: pre-freeze → CONDITIONAL, not PASS |
| `phase5-results/c8-red-leg-scratch-venv.txt` (red leg, `:1–6,:100–110`) | as above | as above | scratch venv without the wheel: full file `3 passed … 8 errors`, `# exit: 1 (red_full_rc=1; nonzero as required)`; 53 `NativeExtensionRequired` occurrences; single-test red also exit 1; unset-flag negative control exit 0 with 1 skipped | **Right command, nonzero exit, pre-freeze** → CONDITIONAL; the 53 occurrences are the failure signature, not the gate |
| `phase5-results/c12-raw-final-s24-toolchain-fix/pytest_native.log` (c12 loop, not c8) | 793 B · 07:47:48Z | none (no HEAD/manifest header) | `11 passed in 1.32s` after the native rebuild (build window 07:47:29–33Z); the only post-build native-parity log found | **Supports, does not satisfy, G5**: no provenance header, not part of a retained red/green pair, and its red leg (`c8-red-leg-scratch-venv.txt`, 03:39–03:44Z) is pre-freeze → remains CONDITIONAL |

Consequence, stated without ambiguity: **G5 is unmet, and the reason is missing (or unprovenanced)
frozen-state evidence — not a failed run.** No c8-labelled capture carries the frozen HEAD `64fae9b`
and manifest `b3944c7e…`; the closest post-build native-parity log is an unprovenanced c12 artefact
(07:47:48Z, 11 passed) with no retained frozen red leg. The only defensible c8 label is
**CONDITIONAL / UNVERIFIED**, exactly as the cross-check's §2 conditional row and §5 already said.

## 4. Status impact: unchanged

The corrected triggers do **not** promote criterion 11. It remains **CONDITIONAL / UNVERIFIED — NOT
PASS**:

- **11(a): PASS** in content (inverted grep rc 0, `encoder.py` byte-identical to the frozen
  snapshot). G6's dated frozen-state capture of that grep is still outstanding, as the cross-check
  §4.1 said.
- **11(b): CONDITIONAL** — criteria 1–3 are proven on the frozen state; 4–8 and greps 9–10 are
  PENDING (`plans/work-p5-c11-test-evidence-s24.md:165–167`); G5 (c8 red/green pair) is PENDING with
  the pre-freeze artifacts in §3.
- An approved review of the inventory (`plans/review-p5-c11-evidence-inventory-s24.md`, APPROVED) endorses
  exactly that split: "criteria 1–3 PROVEN on the frozen state, criteria 4–8 + greps 9–10 PENDING".

## 5. What would change the status (falsifiable triggers)

| Event | Resulting label | Why |
|---|---|---|
| Frozen-state G5 green (single file, 11 passed, exit 0, header carries HEAD `64fae9b` + manifest `b3944c7e…`) **and** frozen-state red (scratch venv, no wheel, nonzero exit) | G5 closes; 11(b) remains open only for G1–G4/G6 | the two criterion-8 requirements are met on the frozen bytes |
| Frozen-state G5 green completed and exits nonzero | **Observed FAIL** (criterion 3/8 evidence) | a completed required command returned the wrong exit |
| Frozen-state red completed and exits 0 | **Observed FAIL** (criterion 8) | the native-required gate did not fire |
| A red run that exits nonzero but lacks the `NativeExtensionRequired` string | **Reviewer question**, not an automatic FAIL | the marker is supporting evidence; criterion 8 requires the nonzero exit, not the string |
| No frozen-state run, or a run with a different scope/count | **CONDITIONAL** | provenance/scope gap (§3) |

## 6. Corrections to the cross-check, line by line

| Cross-check location | Defect | Correction |
|---|---|---|
| §2 FAIL row (`:32`) | made the c8 green leg "`81 passed` / exit 0" — wrong artifact and wrong count | replaced by §2: frozen-state green = **11 passed / exit 0** on the single c8 file; an old 81-passed capture is CONDITIONAL evidence, not a requirement and not a failure |
| §2 "FAIL (c8 control)" row (`:33`) | a red leg that "does not show `NativeExtensionRequired`" was declared a FAIL → marker-only condition invented | replaced: FAIL only when a **completed** red run exits 0; the marker is supporting failure-signature evidence |
| §2 CONDITIONAL row (`:34`) | was correct, but sat beside the contradictions above | kept and extended: absent, stale, unprovenanced, unconfirmed **or different-scope/count** |
| §3 c8 consistency rows (`:42–47`) | unaffected; the G5 mismatch is a provenance fact, not a note contradiction | unchanged |
| §4.4 (`:59–60`) | "c8 `81 passed` at `:10` not `:11`" | the cosmetic cite is retained as cosmetic; the substantive change is that 81 is **not** the G5 count at all |

## 7. Evidence for this fix (read-only commands)

```bash
cd /home/node/work/memdio
# 1. the approved G5 requirement
sed -n '175p' plans/work-p5-c11-test-evidence-s24.md
# 2. the old capture's header, scope and count
sed -n '1,3p' phase5-results/c8-native-green-run.txt; tail -3 phase5-results/c8-native-green-run.txt
# 3. the paired 11-pass control and the red leg inside the c8 evidence file
sed -n '7p;440,449p' phase5-results/c8-red-leg-scratch-venv.txt
grep -c 'NativeExtensionRequired' phase5-results/c8-red-leg-scratch-venv.txt
# 4. the approved inventory's PENDING label for the old capture
sed -n '154p' plans/work-p5-c11-test-evidence-s24.md
# 5. criterion text
sed -n '12p;15p' plans/phase5-exit-criteria.md
```

Measured at capture: `c8-native-green-run.txt` 1,212 B / header `03:34:42Z` / `81 passed in 38.12s` /
`# exit: 0`, five-file command line; `c8-red-leg-scratch-venv.txt` 35,134 B / `11 passed in 3.59s`
with `green_rc=0` at `:448–449` / red full-file `# exit: 1` at `:107` / 53 `NativeExtensionRequired`
occurrences; `c11-no-conditional-ecc-grep.txt` 399 B / `2026-12-16T18:45:09Z` / exit 0.

## 8. Limits

- All c8 and c11 values quoted above are the **files' own recorded values**; this fix re-ran no
  pytest, venv, cargo or maturin command, and cannot re-run the frozen state without those assets.
- The tree drifts concurrently; file bytes and mtimes were read once at capture, and a later read may
  differ. The frozen-state question is about **provenance matching** (HEAD + manifest + live hashes),
  not about the plausibility of older results.
- No status is promoted, no gate is closed, and no review verdict is rewritten: the cross-check's
  conclusion (CONDITIONAL / UNVERIFIED — NOT PASS) stands.

*Read-only; only this file was written. No test, benchmark, source or evidence edit, and no Git
mutation.*
