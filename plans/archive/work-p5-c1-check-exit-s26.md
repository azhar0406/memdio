# P5 C1 CHECK EXIT (s26, read-only)

**Date:** 2026-12-17 (UTC 13:53) · **Branch:** `phase5-parity` @ HEAD `e1b9066` (`wip(s24): final worker outputs and status before close`)
**Mode:** READ-ONLY. No source/evidence/plan edit, no git mutation, no benchmark.
**Task:** Run the C1 `--check` command read-only and record its exit code.

---

## 1. Criterion 1

From `plans/phase5-exit-criteria.md` line 5:

> **1. Golden vectors are stable.** Proof: `python memdio-rs/tests/gen_parity_goldens.py --check` exits 0. **Local-only.**

Canonical invocation (per `plans/work-p5-c1-c2-rerun-fix2-s24.md` §4.1 and the s24 final-package record):

```bash
cd /home/node/work/memdio
.venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check
```

The script's `--check` path is read-only: it regenerates in memory and compares stable JSON/Rust-token content and the `signals.bin` sidecar against the on-disk files (no write). It exits 1 on drift. Verified by reading the source (lines 578–613).

## 2. Verification (2026-12-17, read-only)

| Check | Result |
|---|---|
| Command run | `.venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check` |
| Output | `--check OK: no drift` |
| **Exit code** | **0** |
| Working directory | `/home/node/work/memdio` |
| Python | `Python 3.11.2` |
| zlib | `1.2.13` |
| HEAD | `e1b9066` |

Script under test (read-only, not modified): `memdio-rs/tests/gen_parity_goldens.py` — sha256 `7234676bb8cb10adec0875c40142ac63d9a2ad8537c7536cf47220143751f57a` (mtime 2026-12-16 12:49).

Stable files compared (read-only):

| File | Size | sha256 |
|---|---|---|
| `tests/parity_vectors/codec_vectors.json` | 2,272,381 B | `16a46764360f0229971e22d0fa2b9181fd0ac833e44489b04c461bc67e251ef1` |
| `tests/parity_vectors/signals.bin` | 829,440 B | `3c2ad100d35d050d209950c3bd38bcd8dd99535bc742a2a4529fb8218e82d1b1` |
| `memdio-rs/tests/parity_goldens.rs` | 324,897 B | `ada1c0a5e259b69e21d592005ac17c3524ee43f835c74bd9411cbcbb7823f962` |

Note: The prior s24 records cite HEAD `64fae9b` and a dirty worktree; the live tree at this check is `e1b9066` with a pre-existing modified `status.md` and untracked plan/report files (not produced by this run). The `--check` exit 0 is unaffected by this state and the command is read-only by construction.

## 3. Bottom line

`.venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check` — **exit 0**, output `--check OK: no drift`. Criterion 1 (golden vectors stable) is satisfied by the command's exit code in the live tree at `e1b9066`.

*Read-only: no edit, no git mutation, no benchmark. Single new file: `plans/work-p5-c1-check-exit-s26.md` (this file).*
