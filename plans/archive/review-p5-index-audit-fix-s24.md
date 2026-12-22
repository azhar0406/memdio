# Review — P5 index-audit fix (s24)

**Verdict: CHANGES_REQUESTED.** The fix moves in the right direction — it embeds a concrete
discrepancy list (§2), attributes it to top-level `phase5-results/` entries, and addresses the
c5/c6/c7 matrix-name mismatch — but only one of the three required changes is fully met, and the
new report carries its own internal defects (a 13-vs-15 count mismatch, listed files inside the
"not listed" bucket, and wrong "created" timestamps).

## Required change 1 — embed the discrepancy list and reconcile the script artifacts: NOT MET

- The fix embeds **its own** 13-file list (§2), not the script's. It never mentions
  `audit_index.py` / `audit_index_fix.py`, and never reconciles the two artifacts the review named:
  the `c12-raw-*.txt` glob entry (reported missing although all six files exist) and the
  brace-pattern/cross-reference strings treated as expected files.
- Live script run now reports **9 missing / 26 unlisted / 6 stale-still-present**; the fix's §1
  reports **18 listed / 31 on disk / 0 missing / 13 unlisted / 6 stale**. The two number sets are
  never bridged, so the review's "reconcile before quoting counts" requirement is unmet. (The
  26-vs-25 drift is itself time-bound: `source-snapshot-final-s24/` landed at 07:51Z, after the
  review's 07:55Z write.)

## Required change 2 — re-attribute Present-Unlisted and state the tree/ finding: PARTIAL

- **Direction right:** §2 is top-level-oriented and §6.8 adds a Supporting Files section —
  consistent with the review's re-attribution.
- **Under-counted:** the fix's 13 (or 15 table rows) misses the script's top-level unlisted set:
  `source-snapshot-final-s24/`, `audit_index.py`, `audit_index_fix.py`, `INDEX.md` itself, the
  six `c12-raw-final-s24*` dirs, and the two `c12-raw-final-s23*` dirs (~11 more entries; the
  review's count was 25). None of these appear anywhere in the fix.
- **The real finding is never stated:** the fix nowhere says INDEX.md does not index the snapshot
  `tree/` contents at all — the review's "that is the real finding" sentence has no counterpart.

## Required change 3 — concrete stale-statuses bucket: PARTIAL

- **c5/c6/c7 matrix-name mismatch — ADDRESSED.** §2.2 and §6.4–6.6 both attribute the outdated
  16/16/8-cell rows to the supervisor's s24 local-only Debian decision and propose the real
  canonical names (`c5-codec-determinism-s24.txt` etc.). Matches the review.
- **c12 BLOCKED vs C12-VERDICT=PASS — only implicit.** §6.7 proposes rewriting the row's
  "clippy/machete/deny BLOCKED" text, but never states the row is stale or that the canonical file
  records all five steps with `# C12-VERDICT=PASS` (clippy 0.1.85, cargo-machete 0.10.1,
  cargo-deny 0.22.3 — all verified live). The review wanted the stale status *listed*, not just a
  proposed rewrite.
- **c9/c10/c11/c15 header claims — MISSING.** The review verified all four now carry Tool version /
  Host OS / command headers (and c9's inverted `!`); the fix never mentions them (they appear only
  in the §8.1 existence-check list).
- **c16 PENDING vs the existing review — MISSING.** The 243-line `c16-divergence-review.md` with
  D1–D5 verdicts at HEAD `c1ec536` (older than current `64fae9b`) is never discussed; §6 has no
  c16 update and the Supporting Files section does not include it.

## Internal defects in the new report (fix-forward)

1. **§1 vs §2 count mismatch:** §1 says "13 files present but not listed", but §2's tables contain
   15 file rows.
2. **Listed files inside the "not listed" bucket:** §2.3 (`c8-red-leg-scratch-venv.txt`) and §2.4's
   canonical row (`c12-rust-verification-loop.txt`) are marked "Correct (canonical file)" /
   "✅ listed" — yet they sit in the section headed "Present But Not Listed". They are listed in
   INDEX.md (rows 8 and 12); they belong out of §2 (or §2 should say "all top-level evidence
   files, listed and unlisted").
3. **§5 "created" timestamps wrong:** `c1-goldens-check-final-s24.txt` and
   `c2-byte-parity-final-s24.txt` are claimed at 07:45 but have mtime 07:52:11/13Z;
   `c8-native-green-run.txt` is claimed at 07:16 but has mtime 03:35Z — which **predates INDEX.md
   itself (04:36Z)**, so it is not "new since the audit" at all (it is untracked but older than
   the index). The remaining five rows' times match.
4. **§9 expected final state is internally inconsistent:** "Total files on disk: 30 (24 criterion
   + 3 supporting + 3 directories)" — the arithmetic and the categorisation do not add up against
   the §2/§6 plans (30 = 24 + 3 + 3 works only if "3 directories" are counted as files, and the
   c12-raw dirs are unaddressed).

## Verified against live INDEX.md and disk (the fix's factual base is sound)

- The six stale `c12-raw-*.txt` files exist with exactly the sizes INDEX.md records (299/740/3601/
  442/25155/835 B) — §3 is accurate.
- c9/c10/c11/c15 all carry `Exact command` + `Tool version: grep 3.8` + `Host OS: Debian 12`
  headers; c9's command has the inverted `!` (line 2) — the review's finding stands, and the fix
  should adopt it.
- `c16-divergence-review.md`: 243 lines, D1–D5 analysis with verdicts, recorded at HEAD `c1ec536`
  vs current `64fae9b` — the review's staleness finding stands.
- `c12-rust-verification-loop.txt` records clippy 0.1.85, cargo-machete 0.10.1, cargo-deny 0.22.3
  and the five-step loop — the c12 row's "BLOCKED (tools not installed)" is stale.
- INDEX.md mtime 04:36Z, unmodified by git — consistent with "no edits".

## Required changes (for the next revision)

1. Quote the script's reconciled counts (fix the `c12-raw-*.txt` glob artifact and the
   brace-pattern/cross-reference artifacts, or state why they are excluded) and bridge them to the
   report's own counts; include the missing top-level unlisted entries
   (`source-snapshot-final-s24/`, `audit_index*.py`, `INDEX.md`, the eight `c12-raw-final-s23*`/
   `-s24*` dirs) or state the inclusion rule that drops them.
2. State explicitly that INDEX.md does not index the snapshot `tree/` contents (the real finding).
3. Make the stale-statuses bucket concrete: list the stale rows — c12 (BLOCKED vs
   C12-VERDICT=PASS), c9/c10/c11/c15 (headers now present; c9 inverted `!`), c16 (PENDING vs the
   existing 243-line review at an older HEAD), and keep the c5/c6/c7 attribution already done.
4. Fix the internal defects: the 13-vs-15 count, the two listed files inside §2, the §5 timestamps
   (07:45→07:52, 07:16→03:35 with the "predates INDEX.md" note), and the §9 arithmetic.

*Read-only review; no edits, no Git mutations, no benchmarks; script and file checks re-run once
each.*

---

## Re-review (second pass, same session)

**Verdict unchanged: CHANGES_REQUESTED.** The fix file is byte-identical to the version reviewed
above (mtime 08:02Z predates this review's first pass at 08:08Z; 458 lines, no new content). All
four required changes remain open:

1. **RC1** — still no mention of `audit_index.py` / `audit_index_fix.py` (grep = 0); the script's
   live counts (9 missing / 26 unlisted / 6 stale) are still unreconciled with the report's
   18/31/0/13/6.
2. **RC2** — still no `tree/` statement (grep = 0); the ~11 missing top-level unlisted entries
   (`source-snapshot-final-s24/`, `audit_index*.py`, `INDEX.md`, eight `c12-raw-final-*` dirs) are
   still absent from §2; §1 still says 13.
3. **RC3** — c9/c10/c11/c15 and c16 appear only in the §8.1 existence-check list (grep = 2 hits,
   both in that list); the stale-row bucket is still not made concrete.
4. **RC4** — §5 timestamps still 07:45/07:45/07:16 (actual 07:52/07:52/03:35); the 13-vs-15 count
   mismatch and the §9 arithmetic are untouched.

Live anchors re-confirmed: INDEX.md unmodified (mtime 04:36Z), 37 top-level files + 8 dirs on
disk, `audit_index.py` still reports 9/26/6, `C12-VERDICT=PASS` present in the canonical c12
file, `c16-divergence-review.md` still 243 lines.
