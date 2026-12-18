# work-p5-c16-companion-citation-check-s27 — read-only citation verification of the C16 companion

**Date:** 2026-12-18 ~09:35Z · **Tree:** `phase5-parity` @ `e1b9066` + uncommitted set.
**Subject:** `phase5-results/c16-divergence-review-completion-s24.md`
(sha256 `7695b39716a156d43d91ca829e8d7e42e3e6950b4639116c4488621f311116a4`,
8 sections §A–§H). Every cited path, sha256, byte size, line number and verdict
was re-checked against live files. **Result: 50+ citations verify; 4 findings —
one off-by-one line cite, one counting nuance, one incomplete dirty-set
enumerate, and documented concurrent-evidence churn affecting two §F/§C items.
No claim of the companion is contradicted on the substance; the pinned original
is untouched.**

## 1. Pinned original — UNTOUCHED

| Check | Claim | Live | Result |
|---|---|---|---|
| SHA-256 | `f8c77bdc…c1da` | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` | ✅ |
| Size | 15,496 B | 15,496 B | ✅ |
| Truncation | "ends mid-§D5 (`(`#[`")" | last bytes `-735` (`#[` | ✅ |
| Heading anchors L38/76/80/110/178/242 | D1/D1′/D2/D3/D4/D5 | all six lines are exactly those `### D…` headings | ✅ |

## 2. Verified OK (grouped)

- **Plan pair:** `plans/work-p5-c16-completion-plan-s24.md` exists;
  `plans/review-p5-c16-completion-plan-s24.md` = APPROVED. §5 order and §6 PENDING
  disposition quoted by the companion match the plan text (compared verbatim).
- **§A (D5):** `multichannel.rs:582` = `pub fn mc3m_bytes_to_slots`,
  `:600` = `pub fn mc3m_slots_to_bytes`; **0** `pyfunction` tokens in
  `multichannel.rs`; `lib.rs:712-713` = the two `wrap_pyfunction!(mc3m…)` lines;
  `memdio_rs/_loader.py:56-70` contract block present; README working tree sha
  `2f99c7adf722d2f0…` (wheel comment restored at `README:41`);
  `review-work-p5-c16-d5-readme-fix-s27.md` = CHANGES_REQUESTED;
  `.venv/.../memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so`
  sha `d70bd1e9227e1c05…`; export-scope + env-probe reports exist.
- **§B:** evidence files exist — `c2-byte-parity-s24.txt`,
  `c3-native-python-byte-parity-*`, `c4-…-USE_RUST0/1`, `c11-no-conditional-ecc-grep.txt`;
  `lib.rs:519` = `pub fn encode`; `dsp.rs:204-222` pad logic present;
  **D2 numbers arithmetically correct** —
  `numpy.fft.rfftfreq(960, 1/48000)` → 481 bins @ 50 Hz; Rust 4096-point pad →
  2049 bins @ 11.71875 Hz (both recomputed).
- **§C:** `memdio_rs/__init__.py` sha `79db5302d717…`; probe files ×3 exist;
  fuzz **400/400** recorded in `work-p5-c16-ecc-fix-s27.md`;
  `tests/test_ecc_decode_contract.py` sha `2c1127cc…` (293 lines);
  `multichannel.rs:165` = `pub fn decode_block`, `:402` closes `div`;
  CRC-before-ECC: `lib.rs:549-551` payload/CRC/return and Python
  `__init__.py:543-544` crc-guard + `:550-553` raw-payload fallback — contents match;
  d3 experiment / fix (F0/F1 present) / controlflow files exist.
- **§D:** `decisions.md:127` = v1797096405; `:144` = v1797096661 entry
  (entry ends before the next `##` at **L158**, so the cited range 144–156 is
  right); `:223` = v1797581928 vote and the file ends at **L232** (vote block
  223–232 correct); `PARITY.md:163-169` carries the Ruling A/B definitions with
  the labels the companion uses; `PARITY.md:31` = S4 row, `:43` = N2 row;
  ledger `:10` CLOSED / `:18` closed-under-Ruling-A wording / `:19` D3+D5
  "remain **PENDING**"; `plans/phase5-exit-criteria.md:20` is criterion 16
  ("No divergent shipped path or unapproved exception remains").
- **§E:** all 19 cited evidence paths exist on disk.
- **§G:** `git diff --name-only c1ec536..HEAD` = **3,047** (matches);
  `c1ec536..387ac31` = **2,710** (matches the plan-era claim);
  `c1ec536`, `387ac31`, `c53a224` all ancestors of HEAD `e1b9066`; the
  name-status shows `M` for `decisions.md`, `memdio-rs/src/{dsp,lib,multichannel}.rs`,
  `memdio-rs/tests/{byte_parity,dsp_parity_and_ecc}.rs`.
- **§H:** exactly the two claimed output files exist (companion +
  `plans/work-p5-c16-companion-draft-s27.md`, receipt sha `03e753ec…` and its
  internal ls/sha values match live re-hashes).

## 3. Findings (mismatches / caveats)

| # | Severity | Finding | Detail |
|---|---|---|---|
| **M1** | Minor (line cite) | §C cites the Rust ECC fallback at `lib.rs:552-553`; `unwrap_or_else` is actually at **`lib.rs:554`** (`553` = `let ecc = ReedSolomonECC::new().decode(payload);`). Content exists one line lower; substance unaffected. Earlier companion-era note in the ECC-fix report itself uses the correct `553-554`. | fix: change to `lib.rs:553-554` |
| **M2** | Caveat (counting) | §D says `sincos_poly` "×5 refs in `memdio_rs/__init__.py`": true for `grep -c 'sincos_poly'` (=5), but one of the five is a bare comment reference at `:364` (`memdio-rs/src/dsp.rs::sincos_poly`); the `_sincos_poly` token itself occurs 4×. State the pattern used. | reword or quote the pattern |
| **M3** | Minor (completeness) | §G's "uncommitted working-tree changes relevant to C16" enumerates 6 files but the tracked dirty set at check time also includes **`PARITY.md`** (1 insertion — §4 registration of `tests/test_ecc_decode_contract.py`). Same omission the fresh `review-work-p5-c16-ecc-tests-s27.md` flags against `work-p5-c16-ecc-tests-s27.md:4-7`. | add PARITY.md to §G list |
| **M4** | Freshness (concurrent churn; verified, not an error at write time) | (a) `plans/work-p5-postfix-parity-run-s27.txt` was **replaced at 09:09:03Z** (now 2,938 B summary-style capture, header re-stamped; the earlier 50,064 B file with my RE-RUN A/B/C + ROOT-CAUSE + c15 sections is gone). The companion's "cargo 115/0 (…txt)" still holds — new file line 14: `all targets ok: 29+72+5+8+1 = 115 passed, 0 failed` — but the citations in `work-p5-c16-ecc-tests-s27.md:45-47,56-58` to "RE-RUN A"/"ROOT CAUSE" sections are now dangling (true at capture, false against the current file) — consistent with that review's CHANGES item 2. (b) `review-work-p5-c16-ecc-tests-s27.md` **landed after the companion** with **CHANGES_REQUESTED** (test-file hash, 42-case inventory, +42 delta all verified; required changes: PARITY.md dirty-set omission + dangling txt citations). Companion §F therefore mislabels that item as a still-absent review — it is reviewed-and-open. (c) Companion §E's "none yet reviewed" is likewise stale for that one item. | §F/§E refresh at next revision: move `work-p5-c16-ecc-tests-s27` from "PENDING review" to "reviewed CHANGES_REQUESTED — fix owed" |

## 4. Verdict

The companion's citations **verify** against the live tree except M1 (one-line
offset) and M3 (incomplete dirty-set), with M2/M4 as documented nuances caused
by concurrent evidence churn. **No finding contradicts the companion's
substance: C16 remains PENDING, the register corrections hold, and the pinned
primary is byte-identical after the companion write** (re-hashed both before
and after; `f8c7bd…`/15,496 B unchanged — re-verified again in this check).
No file modified by this verification; no git mutation; no benchmark.
