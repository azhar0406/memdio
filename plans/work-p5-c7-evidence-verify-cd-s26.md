# P5-C7-EVIDENCE-VERIFY-CD-S26 — c7-optout-leg-s24.txt identity, live (re-verification)

**Capture cutoff: 2026-12-17 19:32:00Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest. Repo `phase5-parity` @ `e1b9066412d4…`. **Second full
live pass** (first: BX at 19:14:32Z, reported 19:15:36Z) — byte-identical.

## 1. Identity — VERIFIED, unchanged from the BX pass

`phase5-results/c7-optout-leg-s24.txt` (still the only c7-named artifact in the evidence dir):

| Fact | Live at 19:32:00Z |
|---|---|
| Size | **1,256 B** (`stat -c %s`) |
| Lines | `wc -l` = `awk END{NR}` = `tr -cd '\n' \| wc -c` = **16**, fully terminated (last byte LF) |
| SHA-256 | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` |
| Git | tracked (1 path), `git status --porcelain` empty, `git show HEAD:<path>` blob sha = same sha → **HEAD-identical** |
| mtime | 2026-12-17 06:51:55Z — unchanged, s24 batch, frozen |

## 2. Verdict record (markers re-read at identical line numbers)

`:1` `Command: MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q
tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` · `:2` `Versions: Python 3.11.2, pytest
9.2.0` · `:3` host `Linux a7yr9xquq7 …` · `:4` `UTC: Thu Dec 17 06:51:07 UTC 2026` · `:5` `HEAD: 64fae9b`
(honest pre-freeze pin) · `:6` `Snapshot Manifest SHA256: dbaf5a1d…` (earlier s24 06:51Z lineage, as in C6) ·
`:14` **`16 passed in 14.72s`** · `:16` **`Exit Code: 0`**. The recorded green opt-out verdict stands.

## 3. INDEX state (unchanged since the BX pass)

`:17` still names the 8-leg matrix (py3.11–3.14 × ubuntu/macos) as PENDING without acknowledging the present
green 1-of-8 leg; `:50` still claims "Entirely missing (5): c5, c6, c7, c13, c16", contradicted by this tracked,
HEAD-identical file (and by C6's artifact, verified 19:25Z) as well as by its own sibling row at `:17`.

## 4. Review state — one new verdict, but it is P6-scoped

Broad `.*c7` net now counts **9 APPROVED / 15 CHANGES_REQUESTED**; the strict **P5**-C7 tally is **unchanged at
9 AP / 14 CR**: the new entry at 19:28:24Z, `review-work-p6-c7-approval-status-s26.md` (2,099 B,
CHANGES_REQUESTED), is a **Phase 6** criterion-7 review caught by the filename pattern (`grep -c` finds zero
mentions of `c7-optout` in it) — pattern-match noise, not a P5 C9/C7-verdict change. P5-C7's two newest verdicts
remain **18:58:34 APPROVED c7-final-approval** and **19:11:25 APPROVED index-c7-row**. Census 19:31:50→cutoff:
quiet. (Caveat: my C9-CB count "23 C7 reviews" at 19:15Z used the same broad net at an earlier time; the correct
strict-scope reading has been 9/14 throughout.)

## 5. Verdict

**The artifact re-verifies exactly — 1,256 B, 16 fully-terminated lines, `7cf06505…f63ca58`, tracked, clean,
HEAD-blob-identical, frozen since 06:51:55Z — with the complete header and green record (`16 passed in 14.72s`,
`Exit Code: 0`) intact.** The C7 position is unchanged from the BX pass: quality is fine, coverage is not (7 of
8 named legs unrun), and the INDEX pair `:17`/`:50` contradicts both the disk and each other.
