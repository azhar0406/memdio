# P5-C8-APPROVAL-FACTS-BP-S26 — C8 evidence sizes and latest review verdicts, live at 18:31Z

**Capture cutoff: 2026-12-17 18:31:10Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run. Repo `phase5-parity` @ `e1b9066412d4…`.

## 1. Evidence sizes — re-measured this pass, and proven identical to their HEAD blobs

| Artifact | Size | Lines | SHA-256 | mtime | Git |
|---|---|---|---|---|---|
| `phase5-results/c8-red-leg-scratch-venv.txt` | **35,134 B** | **634** | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` | 03:45:28Z | tracked, porcelain-clean, mode 0644 |
| `phase5-results/c8-native-green-run.txt` | **1,212 B** | **11** | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` | 03:35:21Z | tracked, porcelain-clean |

`git show HEAD:<path> | sha256sum` at 18:30Z returns **the same two sha256 values** → the worktree copies are
byte-identical to what commit `dfdef82` froze; nothing has been touched since 03:45:28Z/03:35:21Z today.
One superseded size claim still stands live: `work-p5-c8-evidence-exist-s26.md` records **35,840 B** (706 B high) —
corrected by the 14:59:03Z CR and carried correctly by `-fix-s26.md`.

## 2. Latest review verdicts — the state moved 6 minutes before capture

C8-scoped reviews (`plans/review-*c8*`, first-marker rule): **8 APPROVED / 9 CHANGES_REQUESTED**, 17 files, 0 BLOCKED.
Chronology of the tail (UTC): 16:42:44 CR evidence-sha → **16:55:13 APPROVED** approval-status →
**17:43:03 APPROVED** latest-facts → **18:24:55 APPROVED** `review-work-p5-c8-status-facts-s26.md`.

The last one matters twice over:
* The status-facts **document** (`work-p5-c8-status-facts-s26.md`, 8,783 B / 105 L / sha `00603380…`, mtime 14:36:44Z,
  untracked) is **now APPROVED** — it was CR at 16:11:33Z when my AX report captured it (that report was accurate
  then; the reviewer replaced the file, not the document).
* **Governance observation:** the review *file* was **overwritten in place** (2,965 B CR/16:11:33Z → 1,941 B
  APPROVED/18:24:55Z) and is untracked, so the original CR record no longer exists anywhere. Review verdicts here
  are mutable until committed — worth a convention (append, or `-r2` filenames).
* The replacement review's "Required changes: **None**" and its independent re-verification all reproduce live:
  manifest `p5-final-s24-20261217T075112Z-faa149c6`, `.so` 9,188,200 B / `d70bd1e9…` (manifest = live `.venv`),
  `run_criterion8_red()` exactly at `scripts/phase5_verify.sh:127–155`, 25 + 11 tests, and all three of the
  document's self-reported defects confirmed (including `verdict-tally-s26.txt` as the untracked root file).
  It now re-hashes the snapshot to 0 missing / **1,538 match / 4 mismatch** — one more mismatch than the document's
  3, self-explained as post-capture doc edits; drift, not integrity loss.

## 3. Surrounding facts

* `INDEX.md:18` row 8: "**PRESENT** … Native-import failure AND exit ≠ 0; paired with c3 … proper evidence header" ✓ exact.
* Red-leg result block (`:617–633`): `red_full_rc=1 red_single_rc=1 neg_rc=0 green_rc=0` — C8's red leg still shows
  the required failure; green run still `81 passed`, `# exit: 0`.
* Criterion status unchanged: C8 evidence PRESENT and citations APPROVED, but §6 facts hold — **not certified**:
  `phase5_verify.sh` not approved as a gate, c8/c3 pairing partial, B2 concern open. Approvals bind reports, not criteria.

## 4. Verdict

**At 18:31:10Z: both C8 artifacts measure exactly as the approved chain records (35,134 B / 634 L / `c2c29cfb…`;
1,212 B / 11 L / `49e12730…`), byte-identical to their `dfdef82` HEAD blobs, and the three most recent C8-scoped
verdicts are APPROVED (16:55:13Z, 17:43:03Z, 18:24:55Z), lifting the tally to 8 APPROVED / 9 CR.** Two caveats:
the status-facts review verdict history was destroyed by in-place overwrite of an untracked file, and the 35,840 B
straggler in `work-p5-c8-evidence-exist-s26.md` still needs its one-line fix.
