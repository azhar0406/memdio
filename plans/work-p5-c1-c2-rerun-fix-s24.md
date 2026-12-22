# Work report (fix): Phase 5 C1–C2 rerun — session 24

**Date:** 2026-12-17 UTC · **Branch:** `phase5-parity` @ `64fae9b` · **Mode:** READ-ONLY document preparation
**Inputs:** `plans/review-p5-c1-c2-rerun-s23.md` (CHANGES_REQUESTED), `plans/work-p5-c1-c2-rerun-s23.md`, `plans/review-p5-evidence-c123-s23.md` (referenced requirement), the two evidence files, and the stable snapshot `phase5-results/source-snapshot-s24/`.
**Status:** `READY TO RERUN ON STABLE SNAPSHOT` — the stable, content-addressed snapshot already exists, so no part of this report is `PENDING SNAPSHOT`. The C1/C2 evidence currently on disk is still the s23 historical dirty-worktree observation; it has **not** yet been re-executed against the snapshot. Re-execution is the remaining action (exact commands in §4).

---

## 1. Review blockers → resolution

| # | Review blocker (s23) | Resolution in this report |
|---|---|---|
| 1 | No recoverable, stable source identity; only a filename list + HEAD SHA | **Resolved by the snapshot**: `phase5-results/source-snapshot-s24/` is a content-addressed copy (identity digest `07a76158…15a55`) of the full working tree with per-file sha256. See §2. |
| 2 | Output elided; host mislabeled Ubuntu; misquoted summary; wrong report date | Full-output capture procedure in §4; host is **Debian 12**, not Ubuntu; correct summary is `0 measured; 0 filtered out`; s23 report date corrected. See §3. |
| 3 | Local criterion 2 conflated with missing macOS/CI evidence | Separated in §5: criterion 2 is local-only; hosted macOS CI evidence remains open and is not supplied by this Debian run. |

---

## 2. Source identity (stable snapshot)

`phase5-results/source-snapshot-s24/` exists and is the intended stable snapshot (created 2026-12-17T04:34Z, untracked).

| Field | Value (verified 2026-12-17) |
|---|---|
| Snapshot ID | `p5-stable-s24-20261217T043400Z-07a76158` |
| Identity digest | `07a761583aa39d6cdc0e06b89557b7a8f6b97242bb36e16f115bbb68f2015a55` |
| `manifest.json` sha256 | `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` |
| Branch / base HEAD | `phase5-parity` / `64fae9be3e4e729893fcbe87dc66d3e42e71062e` |
| Entries | 691 (527 tracked incl. 19 with uncommitted edits, 163 untracked, 1 native `.so`) |
| Native extension sha256 | `9db3e0596a52c9b1815061acbc41d8a2c94c009f9d2bb25c8a46bb7d73b78ce3` (8,983,984 B, built 2026-12-17T03:38:16Z) |
| Live drift at capture | none (`drift_check.live_drift_paths = []`) |

**Identity verification (read-only):**
```bash
python3 phase5-results/source-snapshot-s24/verify_snapshot.py
python3 phase5-results/source-snapshot-s24/verify_snapshot.py --repo /home/node/work/memdio   # drift report expected, see below
```

**Staleness caveat (must be stated with any rerun result):**
- The snapshot was captured at 04:34Z; the s23 C1/C2 runs were at 03:23Z and 03:27Z, i.e. **before** the snapshot. They cannot be attributed to the snapshot identity.
- `memdio-rs/build.rs` was clean at capture and has been edited afterwards (per snapshot README); the live tree now shows **20** modified tracked files vs the snapshot's **19**. A `--repo` drift report is therefore expected and does not invalidate the preserved snapshot copies.
- A rerun must run against the snapshot's preserved `tree/` (or an isolated clean checkout of it), not the live shared worktree, and must record `verify_snapshot.py` output before and after.
