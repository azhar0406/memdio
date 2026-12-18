# P5-C7-EVIDENCE-FACTS-BX-S26 — c7-optout-leg-s24.txt identity + verdict, live

**Capture cutoff: 2026-12-17 19:14:32Z.** Read-only: only this file written; no source/plan/evidence edit, no
Git mutation, no benchmark, no re-run of the recorded pytest. Repo `phase5-parity` @ `e1b9066412d4…`.

## 1. Identity — verified

`phase5-results/c7-optout-leg-s24.txt` (the **only** c7-named file in the evidence dir — `ls | grep -i c7` → 1):

| Fact | Live at 19:14:32Z |
|---|---|
| Size | **1,256 B** |
| Lines | `wc -l` = `awk END{NR}` = **16**, fully newline-terminated |
| SHA-256 | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` |
| Git | tracked (1 path), `git status --porcelain` empty, `git show`-blob sha = same sha → **HEAD-identical** |
| mtime | 2026-12-17 06:51:55Z — s24 batch (with `c2-byte-parity-s24.txt` at 06:51:53) |

The task supplied no expected values, so the measured set above **is** the live identity.

## 2. Verdict — recorded green, header complete

Content (`cat -A`, 16/16): `:1` `Command: MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0
.venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` · `:2`
`Versions: Python 3.11.2, pytest 9.2.0` · `:3` host `Linux a7yr9xquq7 7.0.0-38-generic …` · `:4` **`UTC: Thu
Dec 17 06:51:07 UTC 2026`** · `:5` **`HEAD: 64fae9b`** (honest pre-freeze pin, as in C1/C2 originals) · `:6`
**`Snapshot Manifest SHA256: dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`** · `:7` blank ·
`:8` `---` · `:9–13` a pytest-asyncio `PytestDeprecationWarning` block (config noise, no failures) · `:14`
`................  [100%]` · `:15` **`16 passed in 14.72s`** · `:16` **`Exit Code: 0`**.

The opt-out leg (Rust extension disabled via `MEMDIO_USE_RUST=0` with parity required) ran green: 16/16 passed,
exit 0, full provenance header. Note the manifest sha `dbaf5a1d…` differs from the final-s24 manifest
`b3944c7e…` cited by the C1/C2 files — this is the earlier (s24 06:51Z) snapshot lineage, self-consistent with
its 06:51:55Z mtime and 06:51:07Z run time.

## 3. INDEX: two rows, both defective, one internal contradiction

* `INDEX:17` row 7: names **eight** planned artifacts `c7-optout-leg-USE_RUST0-py3{11,12,13,14}-{ubuntu,macos}.txt`
  (8) → **PENDING** with a c4/c5 cross-reference. Live: **1 of 8** exists (`py3.11-ubuntu`, under a different
  name — `-s24.txt` suffix); the other seven (py3.12–3.14, macOS legs) are absent, so "PENDING" is fair but the
  row doesn't acknowledge the leg that IS present and green — same "row ignores current artifact" family as
  `:11`/`:12`.
* `INDEX:50` claims **"Entirely missing (5): c5, c6, c7, c13, c16"** — false three ways over: c7 has a live
  tracked artifact (this file), `:17` says PRESENT-class "PENDING" not missing, and the bullet even lists c4
  as separately recorded. `:50` contradicts `:17` and the disk; only one row needs rewriting.

## 4. Review state

23 C7-scoped reviews: **9 APPROVED / 14 CHANGES_REQUESTED**, 0 BLOCKED. Tail: 17:46:21 CR optout-claims ·
17:52:50 CR optout-claims-check · 17:58:43 AP evidence-sha-check · 18:28:13 CR status-check · **18:58:34
APPROVED `c7-final-approval`** · **19:11:25 APPROVED `review-work-p5-index-c7-row-s26.md` (2,049 B) — newest C7
verdict, 3 minutes before capture.** Census 19:14:19→cutoff: quiet.

## 5. Verdict

**C7's single opt-out artifact verifies at 1,256 B / 16 terminated lines / `7cf06505…ca58`, tracked, clean,
HEAD-identical, with a complete header and a recorded green verdict (`16 passed in 14.72s`, `Exit Code: 0`) —
the Python-without-Rust leg genuinely passed on 2026-12-17 06:51:07Z.** What C7 lacks is *coverage*, not
quality: 7 of the 8 matrix legs named by `INDEX:17` were never run, and `INDEX:50`'s "Entirely missing" claim
is contradicted by both the disk and its own sibling row. Under a review field of 9 AP / 14 CR whose two newest
verdicts are approvals (18:58:34, 19:11:25Z), C7's open path is: run the missing legs (or scope-down the row by
decision), and reconcile `:17`/`:50`.
