# P5-C8 Status Check (s26)

**Task:** Verify the C8 status claims in `plans/work-p5-c8-status-fix2-s25.md` live, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T14:2xZ UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`, branch `phase5-parity`).

## 1. Snapshot-of-record identity (fix2 §1)

Re-read live from `phase5-results/source-snapshot-final-s24/manifest.json`:

| Field | fix2 claim | Live | Match |
|---|---|---|:---:|
| `snapshot_id` | `p5-final-s24-20261217T075112Z-faa149c6` | same | YES |
| `identity_digest` | `faa149c6…2df802e88` | same | YES |
| `captured_at_utc` | 2026-12-17T07:51:12Z | same | YES |
| `repo.base_commit_HEAD` | `64fae9be…1062e` | same | YES |
| `repo.branch` | `phase5-parity` | same | YES |
| `contents` | 1542 / 527 / 1014 / 30,602,759 B | same | YES |
| `drift_check.live_drift_paths` | `[]` | `[]` | YES |
| `head_stable` / `branch_stable` | True / True | True / True | YES |

## 2. Per-entry hash check (fix2 §2.2)

Re-hashed all 1,542 `manifest.files` entries against the live worktree:

| Category | fix2 claim | Live |
|---|---:|---:|
| total entries | 1542 | 1542 |
| missing live | 0 | **0** |
| checksum match | 1539 | **1539** |
| checksum mismatch | 3 | **3** |

The 3 mismatches are exactly the claimed paths: `phase5-results/source-snapshot-s24-verify-v2.py`, `plans/phase5-ci-capture-recipe-fix-s24.md`, `status.md` — **no `memdio-rs/` path** among them (0 Rust mismatches). The C8-relevant conclusion (Rust/parity/test surface intact, drift is documentation-only) reproduces.

## 3. Native extension (fix2 §3)

Manifest `native.snapshot_path` = `native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so`, sha256 `d70bd1e9…bfd6a5`; live `.venv` `.so` sha256 = `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` → **MATCH**.

## 4. Script/test facts (fix2 §4)

- `run_criterion8_red` opens at `scripts/phase5_verify.sh:127` and its closing `}` is at **:155** (verified by line walk) → the corrected range **127–155** is right (the original "127–154" was wrong).
- `tests/test_native_python_byte_parity.py` has **11** `def test_` functions → claimed 11, correct.
- `scripts/check_relative_links.py`, `scripts/phase5_verify.sh`, `tests/test_native_python_byte_parity.py`, `tests/_parity_native.py`, `.github/workflows/parity.yml` and `memdio-rs/`: all unmodified (`git status --porcelain` empty for them).

## 5. Worktree drift (fix2 §2.1) — point-in-time, volatile

At this capture: `git status --porcelain` = **1 modified + 434 untracked**.
- Modified: `status.md` only (matches fix2).
- Untracked under `memdio-rs/`: **0** (matches fix2; the load-bearing invariant).
- One qualifier: 433 untracked paths are under `plans/`, but `verdict-tally-s26.txt` sits at the repo root, so the literal fix2 sentence "All untracked are `plans/`" no longer holds at this instant; the C8-relevant statement ("none is a `memdio-rs/` source file") does. The count itself was 397 at the fix2 run and is now 434 — as fix2 says, it is volatile in this shared worktree.

## 6. Verdict

**APPROVED with the documented qualifications:** every quantitative claim in fix2 reproduces live (snapshot identity, 1542/0/1539/3 with the same three doc-only mismatches, native sha, `run_criterion8_red` 127–155, 11 test functions, `memdio-rs/` clean). The status reading also holds: C8 is "ready/preserved, conditional", not certified; the volatile untracked count is the only moving figure.
