# P5 C16 original-evidence invariant check (s27) — read-only

**Subject:** `phase5-results/c16-divergence-review.md`
**Mode:** read-only. No file was edited; this report is the only write.
**Check time:** 2026-12-18 08:57 UTC (session 27, after the s27 C16 work items).

## 1. Identity invariants

| Invariant | Expected | Measured |
|---|---|---|
| Size | 15,496 B | **15,496 B** |
| SHA-256 | `f8c77bdc…c1da` | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |
| Line terminators | 243 LF + unterminated final line | **243 LF, does not end with LF** (244 records; final line unterminated) |
| Git blob | `5c941869a5bed11544ccabb68090d2b9f5bef388` | `5c941869a5bed11544ccabb68090d2b9f5bef388` (index entry `100644`, `git hash-object` identical) |

Final bytes: `)**\n\n`memdia-rs/src/lib.rs:641-735` (`#[` — ends mid-D5, consistent with the truncated record.

## 2. No tool touched it in session 27

- **Modify/Change times:** `2026-12-17 04:28:24 UTC` for both mtime and ctime. Session 27 ran 2026-12-18 (08:21–08:57 UTC for the s27 C16 files); the mtime predates it by a full day.
- **Access time:** `2026-12-18 04:30:57 UTC` (read, not written).
- **Birth:** `2026-12-17 04:24:03 UTC`.
- **git status:** no entry for the file (`git status --porcelain -- phase5-results/c16-divergence-review.md` empty); `git diff --stat` empty → tracked and clean.
- **phase5-results modified since 2026-12-18 00:00:** none (`find phase5-results -newermt '2026-12-18 00:00' -type f` → empty). The newest file under `phase5-results/` is `audit_index_fix.py` at 2026-12-17 08:00.

Conclusion: nothing wrote to the original during session 27. Reads (atime 04:30) do not alter content.

## 3. Companion file and new s27 evidence

- The companion draft `plans/phase5-c16-truncation-companion-draft-fix-s24.md` (45,572 B, mtime 2026-12-17 11:38) and its report `plans/phase5-c16-truncation-companion-draft-fix-s24-report.md` (2,966 B, same mtime) are untracked (`??`) and unchanged since session 24. They live under `plans/`, not `phase5-results/`.
- No companion file exists under `phase5-results/`; the only `c16-divergence-review.md` copies there are inside the read-only source snapshots (`phase5-results/source-snapshot-s24/tree/...`, `source-snapshot-final-s24/tree/...`).
- The s27 C16 files (e.g. `plans/work-p5-c16-d4-history-ground-s27.md`, `plans/work-p5-c16-companion-destination-s27.md`, the `ecc-fix-s27` reports, the reviews) were all created 2026-12-18 under `plans/` and none touches the original.

Conclusion: the companion file and all new s27 evidence leave `phase5-results/c16-divergence-review.md` byte-identical.

## 4. Verdict

**Invariant holds.** The original C16 evidence is unchanged: 15,496 B, SHA-256 `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`, 243 LF with an unterminated final line, Git blob `5c941869a5bed11544ccabb68090d2b9f5bef388`, tracked and clean, last written 2026-12-17 04:28 UTC.
