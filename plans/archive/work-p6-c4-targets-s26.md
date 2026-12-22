# WORK — P6 C4 addendum targets verification (session 26, read-only)

**Task:** verify the addendum target block text and hashes against live files.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no benchmark, test or build. Only this report was written.
**Capture:** 2026-12-17T13:19Z, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**Documents checked:** the target block claims in `plans/work-p6-c4-addendum-target-s25.md`, as re-verified and corrected by `plans/work-p6-c4-addendum-targets-fix-s26.md`.
**Date caveat:** today is 2026-12-17; the documents' section numbers (s24, s25, s26) are session labels, not dates.

## 1. `plans/phase-plan.md` target lines

Live: 185 lines / 13,200 B, sha256 `6249014830a5dffac698d153086df0893c4d08bf65ddd16417631119f3ebee8b`, mtime 2026-12-16 12:27Z.

| Claim | Live | Verdict |
|---|---|---|
| Size/line count/hash, unchanged from s24 | matches exactly; the s24 verify records the same hash at `:121–122` | ✅ |
| L55 D5 duplicates row ("READY, NOT DELETED", 3 root files byte-identical and unreferenced, `rm` prepared, review APPROVED, `d5-deletion-readiness-20261211.md`) | text matches verbatim | ✅ |
| L63 D5 delete-3-duplicates row (names `e4-auth-runbook-path-consistency-review.md`, `e6-gate-run-checklist-draft.md`, `manifest-pending-recheck.md`; destructive/local; user-only) | matches | ✅ |
| L75 "E5 GREEN on both hosts, E6 four runs PASS, D5/D4/C resolved … **Not met today.**" | matches | ✅ |
| L86 "1. D5 deletion (user-authorized) and D4 commit." | matches | ✅ |
| Whole-word `D5` count = 4 (lines 55, 63, 75, 86) | `grep -ow D5` → 4; the 6 substring lines add 64 and 87, which are `MD5` only | ✅ |
| L1 is the `SUPERSEDED (frozen history, R1)` banner → `plans/phase-plan-r5.md` | matches | ✅ |

## 2. `plans/phase6-ops-docs.md` policy lines

Live: 252 lines, 32,963 B, sha256 `21a122e47453a1048b5605ffafa9965d90207382e35e93fc19e4bd21dd004630`, mtime 2026-12-16 12:27Z (same hash the s24 verify records at `:101–102`).

| Claim | Live | Verdict |
|---|---|---|
| L101 "Historical docs are never rewritten. Append dated addenda or supersession banners …" | matches | ✅ |
| L126 "Phase-plan Phase 0 table superseded … needs a dated supersession addendum, not a rewrite …" | matches (quoted with an ellipsis) | ✅ |

## 3. The "D5 supersession grep = 0" claim

| Scope | Command | Live at 13:19Z | Verdict |
|---|---|---|---|
| Target file | `grep -n 'D5 supersession' plans/phase-plan.md` | no output, exit 1 | ✅ zero |
| `plans/` recursive | `grep -rn 'D5 supersession' plans/ \| wc -l` | **67 lines** | non-zero |
| `plans/` recursive, files | `grep -rl 'D5 supersession' plans/ \| wc -l` | **29 files** | non-zero |
| Markdown across the worktree (excl. `.git`, `.venv`) | `grep -rn --include='*.md' …` | **93 lines** | non-zero |

The s25 statement "returns 0 results" is correct only for the target file. The s26 correction
("52 lines at 12:57Z; 56 lines in 27 files at 13:05Z") is itself now stale: the count has grown to
67 lines / 29 files because concurrent sessions keep writing notes that quote the marker. The
load-bearing fact is the scope distinction (zero in `plans/phase-plan.md`, non-zero elsewhere under
`plans/`), not any exact total.

Quoted examples verified: `plans/work-p6-c4-d5-line-recheck-fix2-s24.md:22,72` and
`plans/phase6-c4-execution-checklist-fix-s24.md:79,88` all contain the marker string.

## 4. Defects and notes

1. **s25 §3 marker claim is unscoped** (`work-p6-c4-addendum-target-s25.md:27`) — already identified by the s26 fix; still the only real defect. It should read "no D5-specific supersession marker in the target file `plans/phase-plan.md`".
2. **The s26 fix's grep total is already stale** (56 → 67 lines). Any exact count must be recaptured with the recorded command at the reviewer's own time.
3. **A1-style attribution check:** the s25 note labels L55 "Phase 0 Status", L63 "Blocked Action", L75 "Exit Criterion", L86 "Work-order Step"; these are reasonable readings of the lines but are the note's own labels, not text from the file.
4. Everything else (target lines, policy lines, whole-word count, banner, both hashes) matches live.

## 5. Verdict

The addendum target block text and both file hashes verify against the live files. The single outstanding issue is the scope wording of the "0 results" D5-supersession claim, and any quoted repository-wide grep total should be treated as a time-scoped observation.

## 6. Commands used (read-only)

```bash
wc -l -c plans/phase-plan.md plans/phase6-ops-docs.md
sha256sum plans/phase-plan.md plans/phase6-ops-docs.md
sed -n '1p;55p;63p;75p;86p' plans/phase-plan.md
grep -ow D5 plans/phase-plan.md | wc -l
sed -n '101p;126p' plans/phase6-ops-docs.md
grep -n 'D5 supersession' plans/phase-plan.md            # exit 1
grep -rn 'D5 supersession' plans/ | wc -l                # 67
grep -rl 'D5 supersession' plans/ | wc -l                # 29
grep -rn --include='*.md' 'D5 supersession' . --exclude-dir=.git --exclude-dir=.venv | wc -l   # 93
```

## 7. Files

| Path | Status |
|---|---|
| `plans/work-p6-c4-targets-s26.md` | created (this report) |
