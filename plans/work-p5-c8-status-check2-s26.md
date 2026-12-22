# P5 C8 — second-order check of `work-p5-c8-status-facts-s26.md`

**Task:** verify the claims in `plans/work-p5-c8-status-facts-s26.md` (the s26 C8 status facts
report) against live files, read-only.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, test, evidence,
plan, decision, review or fixture file was edited, created, moved or deleted; no Git mutation; no
network call; no test, build or benchmark. The manifest re-hash only reads files.
**Capture:** 2026-12-17T14:36–14:38Z. **Repo:** `/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); tracked tree differs from HEAD only by
` M status.md`.

**Citations.** `facts :N` = `plans/work-p5-c8-status-facts-s26.md`; `tgt` =
`plans/work-p5-c8-status-fix2-s25.md`; `revc` = `plans/review-work-p5-c8-status-s25.md`; `man` =
`phase5-results/source-snapshot-final-s24/manifest.json`.

---

## 0. Bottom line

**The facts report is accurate.** Every quantitative claim it makes about `tgt` reproduces on a
fresh pass: the eleven manifest fields, the 1,542 / 0 / 1,539 / 3 re-hash with the same three
mismatch paths, the native SHA-256 in all three places, `run_criterion8_red` at `:127–:155`, the
25/11 test counts, the five §9 files with their sizes, and the three defects it reports (the
"two changes" mischaracterisation, the untracked root file, the point-in-time 397). The only value
that differs is the live untracked count — 595 now versus the 589 the facts report recorded — which
is the volatility the report itself documents, not an error. The facts report's own review-line
citations, corrected during its authoring, now match the review layout.

| Claim (`facts`) | Live re-check | Result |
|---|---|---|
| Target identity: `tgt` 198 lines / 11,252 B / mtime 14:00:21Z | `wc`, `stat` | **VERIFIED** (198 lines, 11,252 B) |
| Manifest: `p5-final-s24-20261217T075112Z-faa149c6`, `faa149c6a9bf…2e88`, capture `2026-12-17T07:51:12Z`, base `64fae9be…062e`, branch `phase5-parity`, 1542 / 527 / 1014, 30,602,759, `live_drift_paths: []`, head/branch stable | JSON parse of `man` | **VERIFIED** — all values exact; also `root_at_capture` = repo path, `modified_tracked_count` = 24, `membership_drift: []`, `checked_at_utc` 07:51:15Z |
| Re-hash: 1,542 entries, 0 missing, 1,539 match, 3 mismatches = `source-snapshot-s24-verify-v2.py`, `phase5-ci-capture-recipe-fix-s24.md`, `status.md` | fresh read-only hashlib pass over every `files[]` entry | **VERIFIED** — identical counts and identical three paths |
| Native: sha `d70bd1e9…b8bfd6a5`, 9,188,200 B, mode 0755, mtime 07:47:33Z; live `.venv` copy same hash | `sha256sum` + manifest `native` block | **VERIFIED** (hash identical; size/mode/mtime as stated) |
| `run_criterion8_red` opens `:127`, closing `}` `:155`; earlier "127–154" off by one | `nl -ba scripts/phase5_verify.sh` | **VERIFIED** (127 and 155) |
| 25 `def test_` in `tests/test_check_relative_links.py`; 11 in `tests/test_native_python_byte_parity.py` | `grep -c` | **VERIFIED** (25, 11) |
| Live `git status`: 1 modified (`status.md`), 589 untracked at facts capture, 0 under `memdio-rs/` | `git status --porcelain` now | **VERIFIED AS OF CAPTURE** — now 1 modified / **595** untracked / 0 `memdio-rs/`; the 589 is a capture-bound count, as the report's caveat says |
| "All untracked are `plans/`" claim is false: `verdict-tally-s26.txt` at root, 18,726 B, mtime 13:29:00.298Z, predates the 14:00:21Z fix2 file | `stat`, `git status` | **VERIFIED** — file exists with exactly that size and mtime; still the only untracked path outside `plans/` |
| §0 of `tgt` says the review "required two changes"; review actually has one required change plus a **Minor** line-range note | `revc :18–24` layout: `## Required changes` at 18, item 1 at 20, `## Minor` at 22, bullet at 24 | **VERIFIED** (`facts` cites `:20` and `:22–24`, both correct) |
| §9 five files exist with sizes 9,152 / 15,907 / 6,420 / 3,875 / 1,393 B | `stat` each | **VERIFIED** (all five, sizes exact) |
| No review of the fix2 exists; only `review-work-p5-c8-status-s25.md` reviews the original | `ls plans/review-work-p5-c8-status*` | **VERIFIED** (single file) |
| `review-p5-c8-ready-check-fix4-s24.md:3` is APPROVED but approves the fix doc, not a criterion-8 certification | `sed -n '3p'` | **VERIFIED** ("addresses both required changes", not a criterion PASS) |
| "C8-critical Rust/parser change since fix4: none" | re-hash (no `memdio-rs/` mismatch) | **VERIFIED** — zero `memdio-rs/` drift among the 1,542 entries |

---

## 1. What was re-run

1. **Full manifest re-hash.** A single read-only Python pass loaded `man`, walked all 1,542
   `files[]` entries, hashed each live file and compared to the recorded `sha256`. Result:
   `1542 0 1539 3`, mismatch list
   `['phase5-results/source-snapshot-s24-verify-v2.py', 'plans/phase5-ci-capture-recipe-fix-s24.md', 'status.md']`
   — the exact list in `facts :36` and `tgt §2.2`.
2. **Manifest field parse.** `snapshot_id`, `identity_digest`, `captured_at_utc`, `repo.*`,
   `contents.*`, `drift_check.*` all equal the `facts :31` row.
3. **Script/test inventory.** `nl -ba scripts/phase5_verify.sh` confirms `run_criterion8_red() {`
   at 127 and `}` at 155; test-def counts are 25 and 11.
4. **Worktree state.** `git status --porcelain`: one non-`??` line (` M status.md`), 595 `??`
   lines, zero under `memdio-rs/`, one `??` path outside `plans/` (`verdict-tally-s26.txt`).

## 2. Notes on the three defects the facts report raises

All three hold, and one is worth restating precisely:

1. **"Two changes" mischaracterisation.** `revc` has exactly one numbered item under
   "## Required changes" (untracked count) and a separate "## Minor" bullet for the
   `127–154` → `127–155` range. `facts` states this correctly and quotes the right lines
   (`:20`, `:22–24`) after its own authoring correction.
2. **Untracked root file.** `verdict-tally-s26.txt` (18,726 B) sits at the repo root with mtime
   13:29:00Z, which is before the fix2 report's 14:00:21Z mtime, so `tgt`'s "all untracked are
   `plans/`" sentence was inaccurate when written. The `memdio-rs`-clean half remains true.
3. **Point-in-time untracked count.** `tgt` recorded 397; the facts report recorded 589; this check
   sees 595. The progression is consistent with the report's own caveat and the review's 159, and
   none of these figures should be read as a stable invariant.

## 3. Minor observations about the facts report (not defects)

- Its size is now 8,783 B / 105 lines (it was 8,795 B before its own authoring fixes); nothing in
  the report claims a fixed size for itself.
- Its `Capture:` window (14:34–14:36Z) brackets the file's own mtime (14:35:34Z). Fine.
- It cites `revc :10–12` for the identity block; the block actually spans `:10–12` (manifest
  identity, hash check, native binary) — the citation lands on the right lines.

## 4. Read-only statement and caveats

No file other than this report was written; no Git mutation, no network call, no test, build or
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `sed`, `grep`, `nl`, `ls`, `git status`,
`git rev-parse` and a read-only Python JSON/hashlib pass. Caveats: (a) the untracked count moves
under concurrent authoring (589 at the facts capture, 595 here); (b) the 397 figure in `tgt` is
accepted as recorded, not reconstructed; (c) this check verifies the facts report, not criterion 8
itself.
