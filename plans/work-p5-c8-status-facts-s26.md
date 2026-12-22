# P5 C8 — live check of the status claims in `work-p5-c8-status-fix2-s25.md`

**Task:** verify the C8 status claims in `plans/work-p5-c8-status-fix2-s25.md` against live files,
read-only.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, test, evidence,
plan, decision, review or fixture file was edited, created, moved or deleted; no Git mutation; no
network call; no test, build or benchmark. The per-entry re-hash below only reads files.
**Capture:** 2026-12-17T14:34–14:36Z. **Repo:** `/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); tracked tree differs from HEAD only by
` M status.md`.

**Citations.** `tgt :N` = `plans/work-p5-c8-status-fix2-s25.md`; `man` =
`phase5-results/source-snapshot-final-s24/manifest.json`; `revc` =
`plans/review-work-p5-c8-status-s25.md`.

---

## 0. Bottom line

**The quantitative core reproduces exactly.** All eleven manifest fields match, the full 1,542-entry
re-hash gives 0 missing / 1,539 match / 3 mismatches and the three paths are exactly the ones the
report names, and the native `.so` SHA-256 is identical in the manifest, the snapshot and the live
`.venv`. `run_criterion8_red` is at `:127–:155` and the supporting test counts are right. Three
defects were found: §0 says the review "required **two** changes" when the review lists one required
change and one *minor* line-range note; §2.1's "all untracked are `plans/`" is false (an untracked
root file exists); and the 397-untracked figure is point-in-time (589 now), which the report itself
flags as volatile.

| Claim (`tgt`) | Live check | Result |
|---|---|---|
| Snapshot id / identity digest / capture time / base HEAD / branch / entry 1,542 / tracked 527 / snapshot-untracked 1,014 / total 30,602,759 / drift empty / head+branch stable | JSON parse of `man` | **VERIFIED** — `p5-final-s24-20261217T075112Z-faa149c6`, `faa149c6a9bf…2e88`, `2026-12-17T07:51:12Z`, `64fae9be…062e`, `phase5-parity`, 1542 / 527 / 1014, 30,602,759, `live_drift_paths: []`, both stability flags `true` |
| Recorded column equals the approved fix4 + final note | `revc :10–12`; `plans/work-p5-c8-ready-final-note-s24.md:10–11` | **VERIFIED** (same id and digest) |
| Live `git status --porcelain`: 1 modified + 397 untracked at the fix2 run; only modified path `status.md`; 0 `memdio-rs/` entries | live `git status` | **PARTIAL** — 1 modified (`M status.md`) and **0** `memdio-rs/` entries verified; the count is now **589** (volatile, as stated); 397 itself cannot be reconstructed |
| "All untracked are `plans/work-*.md` or `plans/review-*.md`" | `git status` path prefixes | **FALSE** — one untracked file outside `plans/`: `verdict-tally-s26.txt` (18,726 B, mtime 13:29:00Z, a reviewer scratch tally) |
| 1,542 entries; 0 missing; 1,539 checksum match; 3 mismatch = `phase5-results/source-snapshot-s24-verify-v2.py`, `plans/phase5-ci-capture-recipe-fix-s24.md`, `status.md` | full re-hash of every `files[].sha256` against the live worktree | **VERIFIED** — exactly 1542 / 0 / 1539 / 3, same three paths, all tracked, none under `memdio-rs/` |
| 3 mismatches are post-capture edits, docs/spec only | file mtimes vs capture 07:51:12Z; `git status` | **VERIFIED** — `status.md` is the only live-modified one; the other two are docs/verify-script committed after `64fae9b` |
| Native: snapshot_path `native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so`, sha `d70bd1e9…b8bfd6a5`, live `.venv` copy same sha | manifest `native` block; `sha256sum` of the `.venv` `.so` | **VERIFIED** — sha `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5`, 9,188,200 B, mode 0755, mtime 07:47:33Z |
| `scripts/check_relative_links.py` present, 25 tests; `scripts/phase5_verify.sh` present, `run_criterion8_red` at `:127–:155`; `tests/test_native_python_byte_parity.py` 11 tests; `tests/_parity_native.py` present | `grep -c "def test_"`; `nl -ba scripts/phase5_verify.sh` | **VERIFIED** — 25 and 11 test defs; function opens `:127`, closing `}` `:155`; gate module present |
| "C8-critical Rust/parser change since fix4 approval: none" | re-hash (no `memdio-rs/` mismatch or untracked) | **VERIFIED** |
| §6: criterion 8 not certified; `phase5_verify.sh` not approved as a gate; c8/c3 pairing partial; B2 open concern | `plans/review-p5-c8-ready-check-fix4-s24.md:3` (APPROVED, but of the fix doc); prior C8 work | **VERIFIED** — line 3 approves the readiness doc's fixes, not a criterion-8 certification |
| §0 "The review required **two** changes" | `revc :18–24` | **FALSE** — one required change (untracked count) and one **Minor** (§5 line range 127–154 → 127–155) |
| §9 file list | `stat` each of the five | **VERIFIED** — all five exist (`work-p5-c8-status-s25.md` 9,152 B, `-verify-s26.md` 15,907 B, `ready-check-fix4-s24.md` 6,420 B, its APPROVED review 3,875 B, `ready-final-note-s24.md` 1,393 B) |

---

## 1. Manifest identity (§1 table)

Parsing `man` reproduces every value in the report's table on both sides, including details it does
not quote but implies: `repo.root_at_capture` = `/home/node/work/memdio`, `repo.tracked_count` =
527, `repo.modified_tracked_count` = 24, `repo.untracked_count_total` = `untracked_in_snapshot` =
1,014, and `drift_check.checked_at_utc` = `2026-12-17T07:51:15Z` with `membership_drift: []`.
The report's careful distinction between the snapshot's 1,014 untracked count and the live
worktree's untracked count is correct and is the point the earlier review missed.

## 2. Per-entry re-hash (§2.2) — reproduced bit-for-bit

A single read-only pass over all `man["files"]` entries:

- 1,542 entries;
- 0 missing;
- 1,539 SHA-256 matches;
- 3 mismatches: `phase5-results/source-snapshot-s24-verify-v2.py`,
  `plans/phase5-ci-capture-recipe-fix-s24.md`, `status.md` — exactly the report's list.

All three are documentation/verify-script paths, `memdio-rs/` has zero drift, and `status.md` is the
only one currently showing as a live modification. The conclusion "tests/parity surfaces are
byte-identical to the acceptance snapshot" is supported.

## 3. Native binary and scripts (§3–§5)

- Manifest `native.sha256` = live `.venv/lib/python3.11/site-packages/memdio_rs_native/`
  `memdio_rs_native.cpython-311-x86_64-linux-gnu.so` = `d70bd1e9…b8bfd6a5` (9,188,200 B).
- `scripts/phase5_verify.sh`: `run_criterion8_red() {` at line 127, closing `}` at line 155 —
  the fix2 correction is right, and the earlier "127–154" was off by one.
- `tests/test_check_relative_links.py` has 25 `def test_` functions; `tests/test_native_python_byte_parity.py`
  has 11 — both counts as stated.

## 4. Defects and gaps

1. **§0 overstates the review.** It says "The review required **two** changes; both are applied
   below." `revc` has a "## Required changes" section with a single numbered item (the untracked
   count, `:20`) and a separate "## Minor" section (`:22–24`) for the `127–154` → `127–155` line
   range. Both corrections are indeed applied; the classification is wrong.
2. **§2.1 "All untracked are `plans/`" is false.** Live `git status --porcelain` has one untracked
   path outside `plans/`: `verdict-tally-s26.txt` at the repo root (18,726 B, mtime 13:29:00Z, a
   reviewer tally of `VERDICT|path` rows). Its mtime predates the fix2 run (14:00:21Z file mtime),
   so the claim was already wrong when written. The load-bearing half — zero untracked or modified
   paths under `memdio-rs/` — remains true (`git status --porcelain memdio-rs` = 0 lines).
3. **The 397 figure is a point-in-time snapshot.** It cannot be reproduced now (live: 589
   untracked, 1 modified); the report explicitly labels it volatile and gives the 50 → ~116–118 →
   159 → 397 progression, which is the honest way to state it. No action needed beyond reading it
   as a timestamped count.
4. **No independent review of the fix2 itself** exists at capture (`ls plans/review-work-p5-c8-status*`
   shows only `review-work-p5-c8-status-s25.md`, which reviews the original). The fix2's two
   corrections are therefore verified here, not accepted by a reviewer.

## 5. Read-only statement and caveats

No file other than this report was written; no Git mutation, no network call, no test, build or
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `sed`, `grep`, `nl`, `git status`,
`git rev-parse`, `git ls-files` and a read-only Python JSON/hashlib pass. Caveats: (a) the untracked
count and the identity of the extra root file are capture-bound in a shared worktree; (b) the
"397 at the fix2 run" and "159 at the review re-check" figures are accepted as recorded, not
reconstructed; (c) this check does not re-adjudicate criterion 8 readiness, only the status
report's claims.
