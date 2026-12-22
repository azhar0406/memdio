# P5-C7-EVIDENCE-HEADER-B-S26 — C7 opt-out-leg header + exit line, live verification

**Task:** Verify the header command / tool / host / UTC fields and the exit line in
`phase5-results/c7-optout-leg-s24.txt` live, read-only.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network; no benchmark. The c7 command was
**not** re-executed (this report re-reads the static record and cross-checks test counts only).
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (re-measured live)

| Field | Value |
|---|---|
| Path | `phase5-results/c7-optout-leg-s24.txt` |
| Size | **1,256 B** |
| Lines | **16** (ends with `\n`) |
| SHA-256 | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` |
| mtime | 2026-12-17 06:51:55Z |
| mode | 0644 |
| Git | tracked, `git status --porcelain` empty (clean) |

## 2. Header fields (L1–L6) — all present and exact

| # | Header field | Line | Live value (byte-exact, `cat -A`) |
|---|---|---|---|
| 1 | **Command** | L1 | `Command: MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` |
| 2 | **Tool / Versions** | L2 | `Versions: Python 3.11.2, pytest 9.2.0` |
| 3 | **Host** | L3 | `Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep 4 09:10:14 UTC 2026 x86_64 GNU/Linux` |
| 4 | **UTC** | L4 | `UTC: Thu Dec 17 06:51:07 UTC 2026` |
| 5 | HEAD | L5 | `HEAD: 64fae9b` |
| 6 | Snapshot Manifest SHA256 | L6 | `Snapshot Manifest SHA256: dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` |

- **Command (L1):** env prefix `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0` (the opt-out: Rust
  disabled), runner `.venv/bin/python -m pytest -q`, two test files
  `tests/test_codec_parity_matrix.py` + `tests/test_codec_determinism.py`.
- **Tool (L2):** interpreter `Python 3.11.2` and `pytest 9.2.0` — both versions recorded.
- **Host (L3):** full `uname -a` string recorded.
- **UTC (L4):** `Thu Dec 17 06:51:07 UTC 2026` (the run's recorded timestamp).
- **HEAD (L5):** `64fae9b` — live check confirms `64fae9be3e4e…` **is an ancestor of HEAD** `e1b9066`.
- **Snapshot Manifest (L6):** `dbaf5a1d4f64…` — live `sha256sum` of
  `phase5-results/source-snapshot-s24/manifest.json` returns the **same digest** (the canonical
  04:34Z snapshot manifest), so the header pin resolves to a real on-disk manifest.

## 3. Exit line and result (L13–L16)

| Line | Content (byte-exact) | Check |
|---|---|---|
| L13 | `................  [100%]` | **16** progress dots + `[100%]` (dot count `tr -cd '.' \| wc -c` = **16**) |
| L14 | `16 passed in 14.72s` | pass count **16** |
| L15 | `---` | section separator |
| L16 | `Exit Code: 0` | exit code **0** |

- **L16 `Exit Code: 0`** — present and byte-exact. ✓
- **L14 `16 passed in 14.72s`** — pass count **16**.
- **16 == 12 + 4:** live `grep -c 'def test_'` → `tests/test_codec_parity_matrix.py` = **12**,
  `tests/test_codec_determinism.py` = **4**; **12 + 4 = 16**, matching both the 16 progress dots
  (L13) and `16 passed` (L14). ✓

## 4. Cross-checks (read-only)

- 16 dots (L13) = 16 passed (L14) = 12 matrix + 4 determinism test functions (live count). ✓
- Exit `0` (L16) consistent with the all-pass result (L13/L14). ✓
- HEAD `64fae9b` (L5) is a live ancestor of HEAD `e1b9066`. ✓
- Snapshot manifest `dbaf5a1d…` (L6) matches `source-snapshot-s24/manifest.json` byte-for-byte. ✓

## 5. Conclusion

All four required header fields are present and byte-exact in `c7-optout-leg-s24.txt`:
**Command** (L1, opt-out `MEMDIO_USE_RUST=0` + `MEMDIO_PARITY_REQUIRE=1`, two test files),
**Tool** (L2, `Python 3.11.2` + `pytest 9.2.0`), **Host** (L3, full `uname -a`), **UTC**
(L4, `Thu Dec 17 06:51:07 UTC 2026`). The supporting HEAD (L5) and snapshot-manifest (L6) pins both
resolve live. The **exit line is `Exit Code: 0` (L16)**; the run reports **16 passed in 14.72s**
(L14) with **16 progress dots** (L13), which equals the live test-function count 12 + 4. The file is
tracked, clean, 1,256 B / 16 lines, sha `7cf06505…`. **Header + exit line fully verified; no
defect.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no benchmark; the c7 command was not re-executed.*