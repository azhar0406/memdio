# P5-C12-CURRENT-STATE-AX-S26 — C12 canonical record + raw-dir state, re-verified live

**Capture cutoff: 2026-12-17 18:04:51Z** (canonical identity re-taken 18:03:38Z; identical to the 17:29/17:55 reads).
Read-only: only this file written; no source/plan/evidence edit, no Git mutation, no benchmark, no loop re-run.
Repo `phase5-parity` @ `e1b9066412d4…`.

## 1. Canonical record (live at cutoff)

`phase5-results/c12-rust-verification-loop.txt` = **6,875 B, 107 lines** (`wc -l` = `awk NR` = 107, fully
newline-terminated), SHA-256 **`743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`**, final line
`# C12-VERDICT=PASS` (L107), **0** FAIL markers, tracked (`git ls-files`→1), `git status --porcelain` empty, mtime
07:46:33Z. Predecessor preserved: `…-pre-toolchain-fix-s24.txt` = 23,812 B / 531 L / `d32760b8…` — exactly the
"23,812 B … preserved" claim at loop L101–102 and `work-p5-c12-latest-state-s26.md:18–19`. **VERIFIED.**

## 2. All six raw directories, present vs tracked (18:04:39Z)

| Dir | files present | tracked | porcelain |
|---|---|---|---|
| `c12-raw-final-s23/` | 6 | 1 | clean |
| `c12-raw-final-s23-retry2/` | 6 | 1 | clean |
| `c12-raw-final-s24/` | 11 | 5 | clean |
| `c12-raw-final-s24-fix/` | 12 | 6 | clean |
| `c12-raw-final-s24-fix2/` | **13** | **6** | clean |
| `c12-raw-final-s24-toolchain-fix/` | 19 | 11 | clean |

Every untracked remainder is explained by `.gitignore:66` (`*.log`): e.g. fix2 tracks exactly
`results.tsv, start_utc.txt, end_utc.txt, versions.txt, input-hashes.txt, native-provenance.txt` and leaves its
seven `*.log` files intentionally untracked. Nothing is dirty anywhere. "Present" and "tracked" are stated
separately because several C12 documents conflate them (manifest `"origin": "untracked"` for the tracked canonical
included).

## 3. fix2 per-file claims (`work-p5-c12-rawlog-facts-fix-s26.md:17–25`) vs live — 13/13

| File | claimed | live | | File | claimed | live |
|---|---|---|---|---|---|---|
| `fmt.log` | 0 B | 0 B ✓ | | `pytest-native-parity.log` | 793 B | 793 B ✓ |
| `clippy.log` | 137 B | 137 B ✓ | | `results.tsv` | 352 B | 352 B ✓ |
| `test.log` | 6,549 B | 6,549 B ✓ | | + 5 metadata files | present | all present ✓ (21/21/195/1,090/377 B) |
| `machete.log` | 139 B | 139 B ✓ | | | | |
| `deny.log` | 638 B | 638 B ✓ | | | | |
| `maturin-develop.log` | 459 B | 459 B ✓ | | | | |

`results.tsv` re-read: 7 rows `fmt, clippy, test, machete, deny, maturin, pytest`, **all exit 0**, windows
07:46:04Z→07:46:11Z — matching the doc's :29–37 table row-for-row. 13 files present matches the doc's "13".

## 4. Index and review state

- `INDEX.md:22` row 12 **still stale**: "**PRESENT (fmt/test PASS, clippy/machete/deny BLOCKED)**" — the canonical
  file records seven methods exit 0 and PASS. `INDEX:50` ("Entirely missing (5): c5, c6, c7, c13, c16") correctly
  excludes c12.
- Review landscape (first-marker rule, all C12-scoped): the rawlog reports themselves carry **CHANGES_REQUESTED**
  (14:08:55Z, 1,536 B) and **CHANGES_REQUESTED** on the fix (17:07:18Z, 2,118 B), and `work-p5-c12-rawlog-facts-fix-s26.md`
  self-marks its criterion status **BLOCKED** locally ("local PASS … is **not** criterion-level approval") — that
  distinction is accurate. The three claim-doc approvals stand (17:01:48 / 17:21:49 / 17:37:10Z), and the two most
  recent C12 reviews are **APPROVED**: `review-work-p5-c12-evidence-sha-s26.md` 17:55:30Z and
  `review-work-p5-c12-loop-count-s26.md` 17:56:33Z (a CR at 17:51:10Z sits between the approvals).

## 5. Verdict

**C12's on-disk state at 18:04:51Z is exactly what its approved documents claim**: canonical 6,875 B / 107 L /
`743c2444…` / PASS, six raw dirs present-and-clean (13 files in fix2, every one byte-matching the doc's table, 7 of
them intentionally gitignored), raw `results.tsv` 7×exit-0. Remaining defects are documentary: stale `INDEX:22`,
manifest `origin` mislabel, the 10,917 B snapshot copy mislabelled "pre-toolchain". Criterion-level caveat: the
documents themselves keep C12's status honest — a recorded local PASS is not an approval; approvals at 17:55–17:56Z
bind the reports, not the criterion.
