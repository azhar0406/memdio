# Phase 5 criteria 1–16 → final evidence file → latest review verdict (map, s26)

**Task:** P5-EVIDENCE-MAP-S26 — map each Phase 5 exit criterion (1–16) to its final evidence file
and the latest review verdict that adjudicates it.
**Mode:** READ-ONLY. Only this report file was written. No source, test, evidence, plan, decision,
ledger, `PARITY.md` or Git state was modified; no test, build, benchmark, probe or network call.
**Capture:** 2026-12-17T13:22–13:30Z. **Worktree:** `/home/node/work/memdio`, branch
`phase5-parity`, `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**Criteria source:** `plans/phase5-exit-criteria.md`, SHA-256
`3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df` (read in full).
**Evidence index:** `phase5-results/INDEX.md`, SHA-256
`d4801f33c4d9f9b9d68f9483da72fc932c35bf5e12d96908befcf6f40f9555cb` — several rows are stale and
are **not** used as authority here; every path, size, hash and verdict below was read directly.

---

## 0. What the three columns mean

- **Final evidence file** — the artifact under `phase5-results/` that carries the criterion's own
  proof output. "Final" = latest generation present on disk and the one the approved evidence work
  report names; where an earlier generation also exists, §2 records it.
- **Evidence verdict** — verdict of the review that adjudicated that evidence (the "review of
  record"), read literally from its verdict line, plus its timestamp. `APPROVED (narrow)` and
  `APPROVED (conditional)` mean the review's own text limits what it approves.
- **Binding** — whether that review actually *names the final file version*:
  `bound` = names this exact path; `version-mismatch` = names an earlier file of the same criterion;
  `unbound` = names no file of this criterion; `n/a` = no evidence to bind.
- **Newest criterion-scoped review** — the most recent `plans/review-*p5-c<N>-*.md` file on disk.
  These s25/s26 reviews almost always review a later *recheck/status report*, not the evidence
  bytes, so their verdict does not re-open or withdraw the evidence verdict. It is listed because
  the task asks for the *latest* verdict; the two columns are deliberately separate.

Verdict lines are quoted with the file and line number so they can be re-read; all are at line 3 or
line 6 of the review file (heading form `## Verdict: …`).

---

## 1. The map

| # | Final evidence file (size; SHA-256 prefix) | Evidence verdict (review, UTC) | Binding | Newest criterion-scoped review (UTC) |
|---|---|---|---|---|
| 1 | `phase5-results/c1-goldens-check-final-s24.txt` (5,093 B; `0b8f76d477c1`) | **APPROVED** — `review-p5-c1-snapshot-evidence-fix-s24.md:3` (08:22), also `review-p5-c1-c2-rerun-fix2-s24.md:3` (07:50) | **version-mismatch**: both name `c1-goldens-check-s24.txt` (1,264 B, 07:45); the final 5,093 B file is named only by an inventory audit, `review-p5-c11-evidence-inventory-s24.md:14` (APPROVED 08:20) | `review-work-p5-c1-golden-check-s25.md:6` — **CHANGES_REQUESTED** (13:02) |
| 2 | `phase5-results/c2-byte-parity-final-s24.txt` (7,551 B; `b3edf050087c`) | **APPROVED** — `review-p5-c2-snapshot-evidence-s24.md:3` (06:53) | **version-mismatch**: names `c2-byte-parity-s24.txt` (4,249 B, 06:51); the final 7,551 B file is named only by `review-p5-index-audit-fix-s24.md` (CHANGES_REQUESTED) | `review-work-p5-c2-byte-parity-s25.md:3` — **APPROVED** (13:04), then `review-work-p5-c2-inventory-s25.md:6` — **CHANGES_REQUESTED** (13:05) |
| 3 | `phase5-results/c3-native-python-byte-parity-final-s24.txt` (5,516 B; `7dbc44e7dc1d`) | **APPROVED** — `review-p5-c3-final-evidence-s24.md:3` (08:06), second `review-work-p5-c3-pairing-recheck-fix-s24.md:3` (09:02) | **bound** (names path, size, hash) | `review-work-p5-c3-pairing-recheck-fix-s24.md:3` — **APPROVED** (09:02) |
| 4 | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` (2,818 B; `8787971e9884`) and `…USE_RUST1.txt` (2,817 B; `8d94c63ba0a6`) | **APPROVED** — `review-p5-c4-evidence-s24.md:3` (06:51) | **bound for RUST0 only**; `…USE_RUST1.txt` is named by no review | `review-work-p5-c4-recheck-s25.md:3` — **CHANGES_REQUESTED** (13:05) |
| 5 | `phase5-results/c5-codec-determinism-s24.txt` (858 B; `9e2b13531429`) | **APPROVED** — `review-p5-c5-evidence-s24.md:3` (06:53) | **bound** | `review-work-p5-c5-determinism-s25.md:3` — **CHANGES_REQUESTED** (13:06) |
| 6 | `phase5-results/c6-loader-pipeline-parity-s24.txt` (1,895 B; `f157e6541ede`) | **APPROVED** — `review-p5-c6-evidence-s24.md:3` (07:44) | **bound** | `review-work-p5-c6-loader-parity-s25.md:3` — **APPROVED** (13:07) |
| 7 | `phase5-results/c7-optout-leg-s24.txt` (1,256 B; `7cf065056d82`) | **APPROVED (narrow)** — `review-p5-c7-mapping-verify-s23.md:3` (04:27): collection, selector, naming, provenance only | **unbound**: the review names `phase5-results/c4-*`, not this file, and predates it (file 06:51) | `review-work-p5-c7-status-s25.md:6` — **CHANGES_REQUESTED** (13:07) |
| 8 | `phase5-results/c8-red-leg-scratch-venv.txt` (35,134 B; `c2c29cfbe7b8`) + `phase5-results/c8-native-green-run.txt` (1,212 B; `49e12730d1c8`) | **APPROVED** — `review-p5-c8-ready-check-fix4-s24.md:3` (07:52) | **bound for the red-leg file**; the green-run file is named only by a header audit, `review-p5-evidence-header-audit-fix-s24.md` (APPROVED 07:45) | `review-work-p5-c8-status-s25.md:3` — **CHANGES_REQUESTED** (13:08) |
| 9 | `phase5-results/c9-no-tolerance-grep.txt` (720 B; `a3e5cb748619`) | **APPROVED** — `review-p5-c9101115-audit-s23.md:3` (04:00), restated `review-work-p5-c9-c10-c15-status-fix-s24.md:3` (APPROVED 09:53) | **bound** | `review-work-p5-c9-c10-c11-c15-recheck-s25.md:3` — **CHANGES_REQUESTED** (13:09) |
| 10 | `phase5-results/c10-no-pymc-grep.txt` (447 B; `311b2b005cb5`) | **APPROVED** — `review-p5-c9101115-audit-s23.md:3` (04:00; names the file at `:5`) | **bound** | same combined review — **CHANGES_REQUESTED** (13:09); also `review-work-p5-c10-c15-status-s25.md:3` (12:54) |
| 11 | `phase5-results/c11-no-conditional-ecc-grep.txt` (399 B; `8c002f6e9789`) | **APPROVED (conditional)** — `review-p5-c9101115-audit-s23.md:3` (04:00) binds the grep file; `review-p5-c10-c11-c15-verify-fix-s24.md:3` (APPROVED 07:44) leaves **C11 itself CONDITIONAL/UNVERIFIED** pending parity evidence; `review-p5-c10-c11-status-recheck-fix-s24.md:3` (CHANGES_REQUESTED 09:06) repeats the condition | **bound** (grep file), criterion not signed off | `review-work-p5-c11-conditional-check-s25.md:3` — **CHANGES_REQUESTED** (12:56); combined 13:09 review also **CHANGES_REQUESTED** |
| 12 | `phase5-results/c12-rust-verification-loop.txt` (6,875 B; `743c2444edc7`) + `phase5-results/c12-raw-final-s24-fix2/` (7 steps) | **APPROVED (narrow, header only)** — `review-p5-c12-evidence-header-check-fix2-s24.md:3` (09:16) names the file; `review-work-p5-c12-replayability-check-fix-s24.md:3` (APPROVED 09:38) reviews replayability, not the run. **No criterion-level approval**; of the 15 criterion-scoped C12 reviews, 13 are CHANGES_REQUESTED and only these 2 are APPROVED | **bound** (header scope) | `review-work-p5-c12-versions-s25.md:3` — **CHANGES_REQUESTED** (12:55) |
| 13 | **none** — required `phase5-results/c13-parity-ci-run.json` and `phase5-results/ci/<run-id>/matrix-jobs.json` do not exist (no `phase5-results/ci/` directory) | **n/a** — only contract approvals: `review-p5-c13-evidence-presence-audit-s24.md:3` (APPROVED 08:45), `review-work-p5-c13-jobid-raw-facts-s24.md:3` (APPROVED 10:21), `review-work-p5-c13-capture-acceptance-fix3-verify-prep-s24.md:3` (APPROVED 11:40); none approves a green run | **n/a** | `review-work-p5-c13-artifact-names-s25.md:6` — **CHANGES_REQUESTED** (13:02); `review-work-p5-c13-workflow-audit-s25.md:3` (12:56) |
| 14 | `phase5-results/c14-phase4-schema-fixture.json` (9,403 B; `8828a0f0326a`) | **APPROVED** — `review-p5-c14-repro-recheck-fix-s24.md:3` (08:28) names the file; also `review-p5-c14-command-check-s24.md:3` (06:47) | **bound** | `review-work-p5-c14-round-consistency-s25.md:3` — **CHANGES_REQUESTED** (13:03) |
| 15 | `phase5-results/c15-parity-doc-set-equality.txt` (2,342 B; `5d62a9689d47`) | **APPROVED** — `review-p5-c9101115-audit-s23.md:3` (04:00; names the file at `:5–6`), restated `review-work-p5-c9-c10-c15-status-fix-s24.md:3` (APPROVED 09:53) | **bound** | `review-work-p5-c10-c15-status-s25.md:3` (12:54) and combined `…recheck-s25.md:3` (13:09) — **CHANGES_REQUESTED** |
| 16 | `phase5-results/c16-divergence-review.md` (15,496 B; `f8c77bdc7f50`) — **truncated** (243 newlines + unterminated L244, last byte `[`, no D5 section, no overall verdict) | **NOT APPROVED** — no review approves this file as complete. Plan-only approvals: `review-p5-c16-completion-plan-s24.md:3` (09:14), `review-work-p5-c16-d3ecc-decision-scope-fix-s24.md:3` (10:28). Companion draft: `review-phase5-c16-truncation-companion-draft-s24.md:3` — **CHANGES_REQUESTED** (10:37) | **n/a** (nothing to bind) | `review-work-p5-c16-preservation-check-s25.md:3` — **CHANGES_REQUESTED** (13:02); `review-work-p5-c16-ecc-probe-s25.md:6` (13:02) |

---

## 2. Per-criterion detail (full hashes, superseded generations, notes)

1. **C1 golden vectors.** `c1-goldens-check-final-s24.txt` 5,093 B,
   `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea`, ends
   `C1-VERDICT=PASS` (two `--check` runs, exit 0, 21 output bytes each). Earlier generations on disk:
   `c1-goldens-check.txt` (3,003 B, 03:27) and `c1-goldens-check-s24.txt` (1,264 B, 07:45). The
   criterion-level approvals name the 1,264 B file, so the final freeze's bytes are not itself
   approved; only `review-p5-c11-evidence-inventory-s24.md:14` re-verified its hash.
2. **C2 Rust byte parity.** `c2-byte-parity-final-s24.txt` 7,551 B,
   `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`, header pinned at
   `64fae9b`, contains `C2-VERDICT=PASS` (72 passed). Earlier: `c2-byte_parity-ubuntu.txt`
   (4,538 B), `c2-byte-parity-s24.txt` (4,249 B, the one the APPROVED review names). **This is the
   largest binding gap:** no approving review names the final file.
3. **C3 native/Python parity + guards.** `c3-native-python-byte-parity-final-s24.txt` 5,516 B,
   `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`, `C3-VERDICT=PASS`
   (11 passed). The 08:06 review names this path with its hash — the cleanest binding in the set.
4. **C4 codec matrix.** `…USE_RUST0.txt` 2,818 B,
   `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b`; `…USE_RUST1.txt` 2,817 B,
   `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246`; both end "this evidence
   file stands as PASS" with 0 skips. The review names only the USE_RUST0 file.
5. **C5 determinism.** `c5-codec-determinism-s24.txt` 858 B,
   `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`,
   `skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)`.
6. **C6 loader contract.** `c6-loader-pipeline-parity-s24.txt` 1,895 B,
   `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`, `12 passed`; the s25 rerun
   report on the same evidence is the only criterion-scoped s25 review that is APPROVED (13:07).
7. **C7 opt-out/fallback.** `c7-optout-leg-s24.txt` 1,256 B,
   `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`, `16 passed`. The s23 review
   approves the mapping work only and never names this file; treat C7's evidence as approved-in-
   substance (same tests were re-read in s25) but **not byte-bound**.
8. **C8 native-required gate.** Red leg `c8-red-leg-scratch-venv.txt` 35,134 B,
   `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` (import failure, nonzero
   exit, `forbidden_ABSENT` lines); green run `c8-native-green-run.txt` 1,212 B,
   `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` (81 passed). Black-box
   pairing of the two legs is what the criterion requires and is present.
9. **C9 no numeric tolerance.** `c9-no-tolerance-grep.txt` 720 B,
   `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`; file records the correct
   inverted grep with empty match set.
10. **C10 no `_PyMC` framing authority.** `c10-no-pymc-grep.txt` 447 B,
    `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`; empty after the `DSP`
    filter.
11. **C11 no conditional ECC path.** `c11-no-conditional-ecc-grep.txt` 399 B,
    `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`; `Exit code: 0
    (expected: inverted grep found no matches)`. The grep component is bound and PASS; the
    criterion as a whole is CONDITIONAL in the approving review's own text, and the stated condition
    (valid parity evidence for C4–C8) is now met on disk but **no review has re-issued C11**.
12. **C12 Rust verification loop.** `c12-rust-verification-loop.txt` 6,875 B,
    `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`, `C12-VERDICT=PASS`
    (115 tests, 7 steps exit 0 in `c12-raw-final-s24-fix2/`); superseded
    `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` (23,812 B) remains on disk. Approvals are
    header/replayability-scoped; the criterion outcome itself is unapproved.
13. **C13 CI matrix.** No evidence exists. Workflow matrix is correct, but the criterion requires a
    recorded green run; the tip run was queued and the only completed run failed (see
    `plans/work-p5-c13-ci-status-s25.md`). Contract documents are approved; the criterion is BLOCKED.
14. **C14 Phase 4 schema.** `c14-phase4-schema-fixture.json` 9,403 B,
    `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`; 4 fixtures × 7 checks,
    `has_aggregate_subcommand: false`. The 08:28 review names the file.
15. **C15 docs ↔ tests.** `c15-parity-doc-set-equality.txt` 2,342 B,
    `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`; "Verdict: PASS —
    filenames listed in PARITY.md equal the existing tests/test_*parity*.py".
16. **C16 no divergent shipped path.** `c16-divergence-review.md` 15,496 B,
    `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`; byte-identical to its HEAD
    blob, but the document is truncated mid-sentence (D5 missing, no overall verdict). Only the
    completion *plan* and the D3-ECC *scope* are approved; the evidence cannot be mapped to an
    approving verdict.

---

## 3. Cross-cutting findings

1. **Coverage:** 16/16 criteria are mapped; 15 have an evidence file on disk and C13 has none.
   Two files are unusable as-is: C13 (absent) and C16 (truncated).
2. **Binding:** 11 criteria have at least one approval that names the exact final file
   (C3–C6, C8 red leg, C9–C12, C14, C15 — C12 header-scope only). Five do not: C1 and C2
   (approvals name earlier generations), C7 (never named), C13 and C16 (no evidence approval).
3. **Latest-verdict asymmetry:** of the 16 newest criterion-scoped reviews, 2 are APPROVED
   (C3, C6) and 14 are CHANGES_REQUESTED — but those 14 review s25/s26 *recheck reports*, not the
   evidence files, so they do not withdraw the evidence verdicts. They do mean **no s25/s26 recheck
   report is itself approved except C6's**, and C2's 13:05 CR follows a 13:04 APPROVED rerun review.
4. **C11 condition met, unsigned:** the CONDITIONAL text required C4–C8 parity evidence; C4, C5, C6,
   C8 are approved and C7 is approved-in-substance, yet no review has converted C11 to APPROVED.
5. **C12 unapproved:** two narrow approvals (header, replayability only) against 13 CHANGES_REQUESTED
   reviews among 15 criterion-scoped C12 reviews; the canonical PASS transcript exists but no
   criterion-level sign-off does.
6. **INDEX not authoritative:** `phase5-results/INDEX.md` rows for C2/C5/C6/C7/C9/C10/C11/C12/C15/C16
   are stale or wrong (e.g. it calls C9's command wrong and C10/C15 headers incomplete; direct
   reading shows otherwise). This map uses the files, not the index.
7. **Review naming variants exist** (`review-p5-…` vs `review-work-p5-…`); both forms were checked,
   and a criterion-scoped review can appear under either.

---

## 4. Read-only reproduction

Each row was produced by reading the named files; no command mutates state. To re-check any row:

```bash
cd /home/node/work/memdio
f=phase5-results/c3-native-python-byte-parity-final-s24.txt
stat -c '%s %n' "$f"; sha256sum "$f"; tail -3 "$f"
r=plans/review-p5-c3-final-evidence-s24.md
sed -n '1,4p' "$r"                      # literal verdict line
stat -c '%y %n' "$r"                    # review timestamp
grep -c "c3-native-python-byte-parity-final-s24.txt" "$r"   # >0 => binding
```

Expected for the example: `5516`, `7dbc44e7dc1db1c0…`, `C3-VERDICT=PASS`, verdict line
`**Verdict: APPROVED.** …`, and a non-zero mention count. For C13,
`ls phase5-results/c13-parity-ci-run.json` must fail; for C16, `tail -c 1` yields `[`.

---

## 5. Read-only statement

Only `plans/work-p5-evidence-map-s26.md` was created. No other file was written or modified; no Git
mutation, no test/build/benchmark/probe, no network call. All sizes, hashes and verdict lines were
read directly from the files at the capture above and are time-scoped to it.
