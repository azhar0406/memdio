# P5-C1-APPROVAL-FACTS-BP-S26 — C1 latest review verdicts + INDEX row, live

**Capture cutoff: 2026-12-17 18:33:43Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run. Repo `phase5-parity` @ `e1b9066412d4…`.

## 1. C1 evidence on disk (all three tracked, porcelain-clean at cutoff)

| File | Size | Lines | SHA-256 | mtime |
|---|---|---|---|---|
| `c1-goldens-check.txt` (original, cited by the INDEX) | 3,003 B | 51 | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` | 03:27:59Z |
| `c1-goldens-check-s24.txt` | 1,264 B | 22 | `17d6f8244275c4c85101901940d52e2abc624187a1add01657ccfbe6bec4ecbe` | 07:45:18Z |
| `c1-goldens-check-final-s24.txt` (**current**, frozen with the s24 snapshot) | 5,093 B | 80 | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` | 07:52:11Z |

Current file's exit/diff markers: `:14` snapshot self-verification `RESULT: PASS`; two run blocks `:61`/`:72`
`exit code: 0`; `:78–79` `run 1/run 2: exit code 0; output_bytes=21`; `:80` **`C1-VERDICT=PASS`**; and (per the
18:26:40Z reviewer's independent pass) both blocks record the `--check` command with `--check OK: no drift`. The
current review chain's identity claims (5,093 B / 80 L / `0b8f76d4…`) reproduce exactly.
Original-file header (INDEX's "proper evidence header" requirement): Host OS ✓ (`Debian 12 … x86_64`), UTC
window ✓ (`03:23:47Z–03:23:59Z`), full HEAD `64fae9be…` ✓, and it **discloses `WORKTREE DIRTY at run time`** —
honest provenance, though the run predates the s24 freeze.

## 2. INDEX row (live at cutoff)

`INDEX.md:11`: `| 1 | Golden vectors stable | c1-goldens-check.txt | **PRESENT** | Command echo + exit 0 + empty
diff required. Proper evidence header (Host OS, UTC timestamp, tool versions). |` — the named file exists, so
"PRESENT" holds, **but the row cites only the 03:27:59Z original**: it does not point at the current
`-final-s24` freeze (same stale-INDEX family as `:22` c12, `:25` c15, `:26`-vs-`:50` c16 — now a fourth row).
Also note the row's "empty diff" phrasing vs the current file's mechanism (`--check … OK: no drift`), which the
review chain has already accepted as the equivalent green signal.

## 3. Review verdicts (segment-exact `review-(p5|work-p5)-c1-` + the adjacent `ev-c1` review)

17 C1-scoped reviews: **8 APPROVED / 9 CHANGES_REQUESTED**, no BLOCKED. Tail chronology (UTC):
16:01:33 **AP** inputs-verify · 16:29:03 **AP** golden-sizes · 17:33:26 **AP** latest-facts ·
**18:10:44 APPROVED** check-facts · **18:26:40 CHANGES_REQUESTED** check-snapshot-check.
So the **newest strictly-C1 verdict is CHANGES_REQUESTED** (2,021 B): its single required change is real and
familiar — the checker compared tracked-file status against *its own* observation time; the source report's
capture (mtime 14:02:29Z) legitimately recorded only ` M status.md`, while the live tree now also shows
` M memdio-issues.md` (changed 16:03:02Z, **post-capture drift**). The review's Verified block independently
re-confirms the s24 manifest identity (`p5-final-s24-…-faa149c6`), all four golden artifacts as
`origin=tracked` with byte-exact sha/size (`codec_vectors.json` 2,272,381 B, `signals.bin` 829,440 B,
`parity_goldens.rs` 324,897 B, generator 24,047 B), the 5,093 B/80 L/07:52:11Z evidence identity, and the
capture HEAD `e1b9066`.
One further review landed 36 s before cutoff — `review-work-p5-ev-c1-identity-s26.md`, **APPROVED** 18:33:07Z —
verifying exactly the current evidence's size/lines/sha; flagged separately because its filename breaks the
`c1-` segment pattern.

## 4. Verdict

**C1's live position at 18:33:43Z: evidence tracked, clean and byte-exact against its approvals (`C1-VERDICT=PASS`,
both runs exit 0, "--check OK: no drift"); verdict tally 8 AP / 9 CR with the newest strictly-C1 review
CHANGES_REQUESTED on a point-in-time wording defect (post-capture `memdio-issues.md` drift presented as an
inconsistency) and an adjacent APPROVED identity review.** No defect was found in the evidence itself; the two
fixes in flight are documentary: the reviewer's one required change on the snapshot-check report, and refreshing
`INDEX:11` to cite the `-final-s24` freeze. Approvals again bind reports, not the criterion — though unlike C8/C16,
C1's criterion text ("command echo + exit 0 + empty/no-drift diff + header") is fully evidenced by the artifacts.
