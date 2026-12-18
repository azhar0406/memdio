# P5 C1 — live check of `plans/work-p5-c1-review-status-s26.md` (s26)

**Task:** verify the claims in `plans/work-p5-c1-review-status-s26.md` against live files.
**Mode:** READ-ONLY; only this report written; no source/plan/decision/evidence/review edit, no
Git mutation, no test/build/benchmark, no network.
**Cutoff:** 2026-12-17 **14:30:09–14:31:47Z** · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Verified doc: 15,311 B, mtime
**14:20:54Z** (its declared capture 14:19–14:21Z — consistent). Snapshot copies excluded.

## 1. Header/environment claims — hold

HEAD `e1b9066` ✓; the only tracked working-tree change is ` M status.md` ✓ (`git status
--porcelain | grep -v '^??'` → exactly that line); doc file mtime inside its own capture window ✓.

## 2. Census (§1: 8 C1-scoped reviews, 2 APPROVED / 6 CHANGES_REQUESTED) — exact match

All 8 table rows re-stat at 14:30:09Z: mtimes **03:54:28 / 07:15:28 / 07:50:56A / 07:51:10 /
08:22:05A / 12:53:24 / 13:02:05 / 14:03:16** with verdicts as tabulated (markers at the cited
lines). Tally **2A/6CR confirmed**. `review-p5-c11-evidence-inventory-s24` APPROVED 08:20:52Z
✓ — its `:10–14` do reference the final-file anchors (HEAD `64fae9b`, snapshot
`p5-final-s24-…-faa149c6`, manifest `b3944c7e…`, identity digest) exactly as §1 states, and it is
not a criterion-1 approval ✓. The "1,264 B C1 evidence named at `:45-48`" cite in
`review-p5-c1-c2-rerun-fix2-s24.md` matches live lines 45–48 (historical-label bullets naming
`c1-goldens-check.txt` and `c1-goldens-check-s24.txt` 07:45Z) ✓. No other review file matches the
C1 name pattern beyond the 8 + the C11 one ✓ (Phase-6 C1 files are a separate namespace).

## 3. Latest review (#8) and its required changes — hold, one cite-path defect

- The review is **12 lines**, CHANGES_REQUESTED ✓; `:7` = RC1 (write claim), `:8` = RC2
  (comparison/determinism bounds), `:10-12` = Verified (03:23:47–03:23:59Z window, golden sizes +
  SHA-256, two 21-byte scratch outputs) ✓ — matching the doc's §2 reproduction.
- **Premises re-checked live:** `check()` at `memdio-rs/tests/gen_parity_goldens.py:578` calls
  `rustfmt_text()` at `:582` ✓; `rustfmt_text` `:352` writes a temp `.rs` via
  `tempfile.NamedTemporaryFile(..., delete=False)` at `:363–364` ✓ (so "calls no writer / in
  memory" is indeed imprecise); `stable_document()` `:457–468` retains exactly `generator`,
  `signal_sidecar`, `signals_sha256` ✓ (RC2 premise correct).
- Target-report phrases still uncorrected (fix applied? §5 list): `:25` "in memory … calls no
  writer" ✓, `:44` "the check performed no write" ✓, `:34` "…demonstrate the determinism the
  criterion asks for." ✓, `:48` "host-provenance `metadata` (python/zlib/platform) is deliberately
  excluded" ✓; `:68` carries `C1-VERDICT=PASS`. **No `work-p5-c1-golden-check-fix2-s25.md`
  exists** ✓.
- **Defect in the doc:** §2 cites RC1 lines as
  ``plans/review-work-p5-c1-golden-check-fix-s25.md:23-25,44,68`` — but those lines are in the
  **77-line target report** (`work-p5-c1-golden-check-fix-s25.md`, exactly where quoted); the
  12-line review cannot contain :23–25/:44/:68. The review itself (`:7`) cites the target path
  correctly; the doc's §2 heading-path attribution is wrong for RC1 (RC2's `:34,48-51` cite uses
  the correct target path).

## 4. Earlier reviews §3–§4 — hold, with the two items below

- #7: 38 L, CR; its single RC (time-range) is grounded: the evidence header reads verbatim
  `UTC timestamp : 2026-12-17T03:23:47Z (start) – 2026-12-17T03:23:59Z (end)` ✓.
- #6: 17 L, CR ✓. Its RC1 platform-literal claim is itself slightly off — the **live** golden
  `tests/parity_vectors/codec_vectors.json` says `"platform":
  "macOS-27.2.1-arm64-arm-64bit-Mach-O"`, not the review-quoted `macOS-27.2.1-arm-64bit-Mach-O`;
  `work-p5-c1-inputs-fix-s25.md:25` records exactly that discrepancy and the doc relays it
  correctly ✓. RC2's venv-command point is uncontradicted.
- **#6's fix doc:** `work-p5-c1-inputs-fix-s25.md` exists, **unreviewed** ✓ (`grep -rl
  'inputs-fix-s25' plans/review-*.md` → no match, rc=1). **Minor drift:** live mtime
  **13:04:32Z**, not the doc's "13:04:17Z" (§3 `:124`, §5 `:177`) — 15 s early-cite.
- `review-p5-c1-c2-rerun-fix2-s24.md:42-44` independent-rerun lines ✓; `dbaf5a1d` appears once
  in `review-p5-c1-snapshot-evidence-fix-s24.md` ✓.
- §5 `work-p5-c1-inputs-facts-s26.md:14-16` reads "All 11 manifest hashes … reproduce exactly.
  No defect found." ✓ and the doc flags it unreviewed ✓.

## 5. Evidence-file facts — all exact

| File | Doc claim | Live |
|---|---|---|
| `c1-goldens-check.txt` | 3,003 B / 51 L, 03:27:59Z, `68f5344e…`, tracked, `dfdef82` | **match on all five** |
| `c1-goldens-check-s24.txt` | 1,264 B / 22 L, 07:45:18Z, `17d6f824…` | **match** |
| `c1-goldens-check-final-s24.txt` | 5,093 B / 80 L, 07:52:11Z, `0b8f76d4…`, header `64fae9b` / `p5-final-s24-20261217T075112Z-faa149c6` / manifest `b3944c7e…` / identity `faa149c6…` | **match, all four header anchors present** |

`git log -1 --format=%h` per file → `dfdef82` for all three ✓.

## 6. §5 timing/unreviewed claims — hold, one gap

- "No C1-scoped review exists after 14:03:16Z": `find plans -name 'review-*' -newer
  plans/review-work-p5-c1-golden-check-fix-s25.md` → **zero C1-scoped hits** ✓ (newest reviews
  since are C16/C9–C15/C12/…, none C1).
- Nine s26 C1 reports present, mtimes 13:31:13 → 14:04:57Z (doc: "13:31–14:05Z" ✓), all with
  **no `review-<name>.md`** ✓; `work-p5-c1-approval-status-s26.md` 14:13:53Z unreviewed ✓.
- **Gap in the "binding nuance" wording (§4/:159-166 and §0 row):** "the final 5,093 B … file is
  not bound with size/hash by **any** C1-scoped review." `plans/review-work-p5-c123-recheck-s26.md`
  (**APPROVED, 13:32:25Z** — before the doc's own capture) records "c1-goldens-check-final-s24.txt
  **5,093 B `0b8f76d4…a6aea`**" plus C1 golden input hashes (`parity_goldens.rs` `ada1c0a5…`
  324,897 B; `codec_vectors.json` `16a46764…` 2,272,381 B), and its `:19` notes the scope split
  (bytes verified; only C1 `--check` re-executed). A **C1/C2/C3 batch review** therefore does name
  and hash the final file; the doc's claim survives only under an unstated narrow definition of
  "C1-scoped" (single-criterion reviews). Likewise §5's "a grep of recent reviews for C1 golden/input
  names finds none beyond the three s25 C1 reviews" misses that same 13:32:25Z file (plus s24 batch
  reviews already conceded for C11). No review in the tree **approves criterion 1 itself**, so the
  doc's conclusion (chain open; approval gap) still stands — only the "any/no" absolutes need
  qualifying.

## 7. Bottom line

`work-p5-c1-review-status-s26.md` is accurate on every load-bearing fact: the 8-review census and
tally, all row mtimes/verdicts, both §2 RCs and their correct premises in
`gen_parity_goldens.py`, the un-applied-fix inventory (lines 25/34/44/48/68 live), all three
evidence files' size/line/mtime/hash/commit/header anchors, the post-14:03:16Z silence, and the
unreviewed follow-up list. Corrections needed, none changing the conclusion: (a) 15-second mtime
error on `inputs-fix-s25` (13:04:32Z); (b) RC1 line-range cite mis-pathed to the 12-line review
instead of the 77-line target report; (c) "not bound by any C1-scoped review" must be qualified —
the APPROVED C1/C2/C3 recheck review (13:32:25Z) names the final file with size and hash, binding
the artifact, not the criterion. No approvals created or inferred here.

## 8. Read-only compliance

Commands: `date`, `git rev-parse`, `git status --porcelain`, `git ls-files --error-unmatch`,
`git log`, `find`, `ls`, `stat`, `sed`, `awk`, `grep`, `wc`, `sha256sum`. Only this file written;
no Git mutation, no test run, no benchmark, no network.
