# WORK — P5 C7 status claims, live verification (s26)

**Task:** verify the claims in `plans/work-p5-c7-status-fix2-s25.md` against live files.

**Mode:** READ-ONLY. Only this report file was written. No source, test, plan, decision or evidence
file was edited; no Git-mutating command; no benchmark and no rerun of the criterion command.

**Capture:** 2026-12-17T13:53:02Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`) — matches the source report's header.

## Verdict

**Every checkable claim in `work-p5-c7-status-fix2-s25.md` reproduces. No defect found.** The
carry-forward status, artifact metadata, command/metrics, source-change rationale and review
limitations are all supported by live files.

## 1. Primary artifact and metrics (source report L15–L20)

`phase5-results/c7-optout-leg-s24.txt` measured live:

| Claim (source) | Live |
|---|---|
| 1,256 B; sha256 `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` | **exact match**; git-tracked, `git status --porcelain -- <path>` empty |
| Command = evidence L1 | L1: `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` — exact |
| 16 tests passed (L14 `16 passed in 14.72s`; 16 dots, no skips/failures) | L13 sixteen dots `[100%]`; L14 `16 passed in 14.72s`; no skip/failure text — exact |
| Exit code 0 (L16) | L16 `Exit Code: 0` — exact |
| Captured at HEAD `64fae9b`, UTC `2026-12-17T06:51:07Z` | L4 `UTC: Thu Dec 17 06:51:07 UTC 2026`; L5 `HEAD: 64fae9b` — exact |

## 2. Carry-forward rationale (source L11, L21)

- `64fae9b` **is an ancestor** of current HEAD (`git merge-base --is-ancestor` = yes), **30 commits behind** (`git rev-list --count 64fae9b..HEAD` = 30).
- `git diff --name-status 64fae9b HEAD` confirms all five named sources are modified: `memdio-rs/src/dsp.rs`, `memdio-rs/src/lib.rs`, `memdio-rs/src/multichannel.rs`, `tests/_parity_native.py`, `tests/test_codec_determinism.py`.
- The `dfdef82` detail holds: that commit (2026-12-17 08:28:07Z) changed `tests/test_codec_determinism.py` by removing a single line `import hashlib` — consistent with the report's "non-behavioral import removal".
- A search of `phase5-results/` for `*c7*` finds **only** `c7-optout-leg-s24.txt`; there is no criterion-7 rerun artifact at `e1b9066`. The "no rerun at current HEAD" statement is therefore correct as of this capture.
- The gap pointers resolve: `plans/work-p5-exit-table-s26.md:231` `### G8 — no HEAD re-execution for C4, C7, C8 (and C12)`, with `:235` naming C7's re-read without rerun; `plans/work-p5-evidence-tree-s25.md:15,39,46,55` list C7 among PENDING reruns.

## 3. Mapping, requirement and review claims (source L26–L28)

- `plans/phase5-ci-evidence-plan.md:30` reads "…this is exactly the `USE_RUST=0` half of the matrix" — the report's mapping quote is exact.
- `plans/phase5-exit-criteria.md:11` states "**Opt-out/fallback leg preserves parity.** Proof: `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` exits 0. **Local-only.**" — matches the recorded command and exit 0.
- `plans/review-p5-c7-mapping-verify-s23.md:3–4` says "**Verdict: APPROVED for the narrow collection, selector, naming, and provenance verification.** This is not approval of Phase 5 criterion 7 as satisfied…" — exact. The review predates the s24 evidence file (s23 vs. the 2026-12-17 s24 artifact).
- `plans/work-p5-exit-table-s26.md:73` labels C7 "PASS (local)" with the narrow-review caveat, and `:96` records "APPROVED (narrow)" for criterion 7 — both consistent with "no criterion-level approval".
- The gap (exact-name review of the artifact or a rerun at current HEAD) is still open: no such review file was found that changes this status.

## 4. Scope / limits

- Verification covered identity, content, line-level metrics, Git ancestry/diffs and cited plan text. It did **not** re-run pytest, regenerate evidence, or assess whether the s24 PASS would still hold after the source changes — the source report makes no such claim.
- Cited files used for corroboration (`plans/review-work-p5-c7-status-s25.md`, `plans/work-p5-c7-status-verify-s26.md`, `plans/work-p5-c7-status-s25.md`) all exist.
- One related memdio note (`b0b5e772…`, P5-C7-STATUS-FIX2) failed to decode with a CRC mismatch; the remaining lookups succeeded and the task did not depend on it.

## 5. Files

| Path | Status |
|---|---|
| `plans/work-p5-c7-status-live-s26.md` | created (this report) |

No other file was created or changed; the only tracked modification observed is the pre-existing
`M status.md`.
