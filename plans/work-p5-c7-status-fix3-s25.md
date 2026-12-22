# P5-C7 Status Fix3 (s25) — provenance, native-required semantics and rerun claims

**Task:** fix `plans/work-p5-c7-status-fix-s25.md` per `plans/review-work-p5-c7-status-fix-s25.md`
(verdict **CHANGES_REQUESTED**, three required changes), writing the revised report here.

**Mode:** READ-ONLY. Only this report file was written in the workspace. No source, test, plan,
decision or evidence file was edited; no Git mutation; no benchmark; no criterion-command rerun.

**Capture:** 2026-12-17T14:04:15Z UTC · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Status (corrected)

**Criterion 7 stands as a carried-forward local PASS of the exact recorded run** — 16 passed,
exit 0 at HEAD `64fae9b` — **not** as a fresh validation at `e1b9066`, **not** as proof of general
"pure-Python without Rust" fallback correctness, and **not** as a criterion-level approval. The
two follow-up questions (an exact-name review of the evidence, and whether a fresh stamp is
wanted via rerun) are recorded as **open questions**, not as an established mandatory route.

## 1. Evidence facts (unchanged, re-read)

- `phase5-results/c7-optout-leg-s24.txt`: **16 lines, 1,256 B**, sha256
  `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`, git-tracked and clean.
- L1 command: `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py`
- L4 UTC `2026-12-17T06:51:07Z`; L5 `HEAD: 64fae9b`; L6 snapshot manifest
  `dbaf5a1d…5cd91`; L14 `16 passed in 14.72s`; L16 `Exit Code: 0`.
- `64fae9b` is an ancestor of `e1b9066`, 30 commits behind. These are the facts the verdict is
  carried forward from; none were regenerated here.

## 2. Change 1 — source provenance (source :22–26) — **WITHDRAWN / CORRECTED**

The source asserted "no Rust/source change relevant to the opt-out leg is known" and presented the
historical difference as a single determinism import removal. **That assertion is withdrawn.**

- `git diff --name-status 64fae9b e1b9066` lists **3,047 changed paths** (predominantly added
  evidence/plan files), including modified Rust sources `memdio-rs/src/dsp.rs`,
  `memdio-rs/src/lib.rs`, `memdio-rs/src/multichannel.rs`, modified `tests/_parity_native.py`, and
  the `dfdef82` one-line `import hashlib` removal from `tests/test_codec_determinism.py`. The
  difference is reported **as a commit-level difference**, not as an exhaustive clean-room
  inventory of the run's inputs.
- The evidence's `HEAD: 64fae9b` label **does not prove the run consumed clean commit blobs**.
  Read-only snapshot comparison (earlier `phase5-results/source-snapshot-s24/` vs final
  `phase5-results/source-snapshot-final-s24/`):

  | Item | Earlier snapshot | Final snapshot | Comparison |
  |---|---|---|---|
  | `tests/_parity_native.py` (12,626 B) | `01aacb2c…5bc9baaa` | `01aacb2c…5bc9baaa` | **identical** — earlier already holds the current helper |
  | `tests/test_codec_determinism.py` (7,668 B) | `e572c857…a80653e` | `e572c857…a80653e` | **identical** — earlier already holds the current file |
  | `memdio-rs/src/lib.rs` | 40,551 B, `9c63da14…cd200ca` | 40,567 B, `d6708630…4b12461` | **differs** |
  | `memdio-rs/src/multichannel.rs` | 46,469 B, `766263ba…62188c1` | 46,457 B, `bfa3b2f1…fa5f987a` | **differs** |
  | native `.so` (`cpython-311-x86_64-linux-gnu`) | 8,983,984 B, `9db3e059…7d73b78ce3` | 9,188,200 B, `d70bd1e9…8b8bfd6a5` | **differs** |

- These are **snapshot-to-snapshot observations**, not a reconstruction of the 06:51Z run-time
  inputs: the evidence records only a HEAD label and the s24 manifest hash (`dbaf5a1d…`), not
  per-input hashes. The exact blobs loaded during the captured run are therefore **unproven**;
  this report does not claim them.

## 3. Change 2 — opt-out and native-required semantics (source :3–4, :27–29, :43–46) — **CORRECTED**

The source described the run as "the pure-Python implementation (without Rust extensions)" and as
demonstrating "the pure-Python fallback stays all-green". **Both statements are narrowed.**

- `MEMDIO_USE_RUST=0` selects the **fallback/Python leg** of the codec; the same command also sets
  `MEMDIO_PARITY_REQUIRE=1`, which makes the compiled native extension **mandatory** for the run.
- The two selected test modules explicitly load and compare the native extension:
  `tests/test_codec_parity_matrix.py:49,63` imports and calls `require_native()` and compares native
  MC3M/zlib/RS/CRC outputs (`:240–281`, `:484–485`); `tests/test_codec_determinism.py:17,30–39`
  imports/calls `require_native()` and checks native ECC (`:205–222`). `tests/_parity_native.py:15–18`
  documents that with `MEMDIO_PARITY_REQUIRE` set, missing native raises
  `NativeExtensionRequired` rather than skipping.
- `plans/phase5-ci-evidence-plan.md:30` calls this the "`USE_RUST=0` half of the matrix", and
  `plans/phase5-exit-criteria.md:11` records the proof command as exit 0 / Local-only. The accurate
  statement is: **the recorded run exercised the Python codec leg while requiring and comparing
  the native extension**, verified 16 tests / exit 0 in that captured environment. It does **not**
  establish that the fallback works generally without a native extension, nor that the criterion
  would hold at `e1b9066`.

## 4. Change 3 — approval and rerun conclusions (source :33–49) — **CORRECTED**

- **Bounded provenance search.** A filename search of `plans/` for C7-named reviews at
  14:04:15Z found `review-p5-c7-mapping-verify-s23.md`, `review-p5-c4-c7-mapping-s23.md`, the
  three status-report reviews (`review-work-p5-c7-status-s25.md`, `-fix-s25.md`, `-fix2-s25.md`)
  and this review. Of these, only `review-p5-c7-mapping-verify-s23.md` is **APPROVED**, and its
  verdict is explicitly narrow — "APPROVED for the narrow collection, selector, naming, and
  provenance verification. This is not approval of Phase 5 criterion 7 as satisfied"
  (`:3`); review time `2026-12-17T04:26:37Z` (`:6`), predating the `06:51:07Z` evidence.
  `review-p5-c4-c7-mapping-s23.md:3` is **CHANGES_REQUESTED**. The status-report reviews review
  status reports, not the evidence or criterion itself. Consequently: **among the cited/bounded
  C7 review set, none approves criterion 7 itself** — the source's unqualified "the only review on
  record" is narrowed to this bounded set and no global uniqueness is claimed.
- **Rerun is conditional, not mandatory.** `plans/work-p5-exit-table-s26.md:231–240` (G8) records
  that C7 was an evidence re-read with no HEAD re-execution, lists residual risk (rustup /
  advisory-DB / runner drift), and states the closing condition as "**if a fresh stamp is wanted**:
  re-execute each criterion command at `e1b9066` and attach outputs" (`:239–240`). Line 73 records
  C7 as `PASS (local)` with the narrow review and "no rerun". This is a conditional option, **not**
  an unconditional requirement for criterion closure and **not** a requirement for a review of a
  rerun; no separate authority imposing either was found in the bounded search.
- **Open questions** (not closed here): (a) whether an exact-name review of
  `phase5-results/c7-optout-leg-s24.txt` is desired; (b) whether a fresh stamp is wanted, in which
  case a rerun at `e1b9066` with attached outputs is the described route. Neither is presented as
  an established mandatory path.

## 5. Verdict

The evidence facts are intact. The three review findings are addressed: the source comparison is
reported as commit/snapshot differences with run-time inputs marked unproven; the run is described
as a native-required parity/fallback-leg comparison rather than "without Rust extensions" or
general fallback proof; and the approval/rerun statements are bounded to cited reviews and framed
as open questions with a conditional rerun option.

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p5-c7-status-fix3-s25.md` | created (this revised report) |

No other workspace file was created or changed; the only tracked modification observed is the
pre-existing `M status.md`.
