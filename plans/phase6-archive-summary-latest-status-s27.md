# P6-ARCHIVE-SUMMARY-LATEST-STATUS-S27 — latest verdict and state of the archive-summary prep

**Task:** inspect `plans/phase6-archive-summary-prep-fix-s27.md` and `plans/review-*archive-summary*`,
determine the latest verdict, and report status (or fix remaining required changes).
**Mode:** PLANNING ONLY / READ-ONLY — no doc/source/evidence edit, no file move/rename/delete, no Git
mutation, no build/test/benchmark. The one read-only checker run wrote output only under
`/home/node/tmp/opencode/`. Only this report was created.
**Capture:** 2026-12-18T09:16:38Z · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`) · root `/home/node/work/memdio`.

## 0. Verdict determination

There are exactly **two** reviews matching `plans/review-*archive-summary*`; they target different
artifacts, so both verdicts are stated and scoped:

| Review (mtime) | Target | Verdict |
|---|---|---|
| `review-work-p6-archive-summary-prep-s23-lines-au-s26.md` (2026-12-18 02:08Z) | `work-p6-archive-summary-prep-s23-lines-au-s26.md` — byte/line identity audit of the live 40-line prep | **APPROVED** — "No required changes." |
| `review-phase6-archive-summary-prep-s23.md` (2026-12-17 03:53Z) | `phase6-archive-summary-prep-s23.md` — the substantive prep | **CHANGES_REQUESTED** — six required changes (RC1–RC6) |

**Latest verdict by time: APPROVED** (02:08Z, 2026-12-18), but it is a line-identity verification of
the prep file, **not** a review of the fix's substance. **The governing substantive verdict remains
CHANGES_REQUESTED**, and `plans/phase6-archive-summary-prep-fix-s27.md` (written 08:58Z, 2026-12-18,
25,260 B / 379 lines, sha `e59db82a…`) is the response to it. **No review of the s27 fix exists**
(`grep -rl 'archive-summary-prep-fix-s27' plans/review-*` → none; no `review-*prep-fix-s27*` file),
so the fix is currently **unreviewed**.

## 1. Are required changes still outstanding?

No. The s27 fix maps every review item to a resolution section (its §9 change log):

| Review item | Where resolved in the s27 fix |
|---|---|
| RC1 stale `~203+` total / "all artifacts consolidated" | §1 — executed-only counts; completion = approved move set executed, LIVE set retained |
| RC2 aggregate-only appendix | §2 — per-file row schema, 11 stub dispositions, C1–C5 coverage, actual dates, zero placeholders |
| RC3 count-only manifest/tree checks | §3 — `(chunk, source, destination)` tuple identity, per-chunk roots, exact archive set, durable logs |
| RC4 incomplete rewrite inventory / "Confirmed" | §4 — 69 rows (57/10/1/1), authorization states, occurrence-aware checks, text-only audit |
| RC5 `FAIL delta = 0` accepted | §5 — requires both absolute gate `FAIL=0 WARN=0` and no-new-broken-identity |
| RC6 conflicting summary paths | §6 — live line table, tracked-stub correction, mandatory recorded-path decision, both branches |

The fix also documents a source-artifact gap (§0): the review cites ≥64-line text that is not on disk
(Git has a single 40-line blob `5ea43715…` at `dfdef82`), so it reconstructs the RCs from the review's
own text and live sources. Accordingly, no new fix report is needed for review content; what remains
is the fix's **review** and the fail-closed prerequisites below.

## 2. Live facts re-verified at this capture

| Fact | Live result | Consistent with the s27 fix? |
|---|---|---|
| `plans/phase6-archive-summary-prep-s23.md` | 40 LF lines / 2,285 B, sha `152012a3…c99ee`, tracked, clean | Yes (§0) |
| `plans/archive/CONSOLIDATION-SUMMARY.md` | 42 lines / 2,453 B, git blob `70ac472b99d2…`, tracked, last commit `dfdef82`, sha256 `10cb8d4b…`; only regular file in `plans/archive/` | Yes — "untracked" descriptions are stale; stub is tracked |
| `decisions.md` summary-path decision | `grep -n 'CONSOLIDATION-SUMMARY\|archive/phase0'` → **no matches** | Yes (P1 still open) |
| `plans/reference-manifest.txt`, `plans/README.md`, `docs/README.md` | all **absent** | Yes (no execution yet) |
| Top-level `plans/*.md` | **5,823** at 09:16Z vs **5,786** at the fix's 08:58Z capture | Drift confirms §1/§3 rule: candidate counts are never executed totals |
| Strict link gate `python3 scripts/check_relative_links.py --root . --strict` | `Scanned 7,310 Markdown files, 891 relative link(s).` / `OK=531 WARN=0 FAIL=360`, exit **2** | Still red; matches §5's live gate context (then 7,264 files, same FAIL=360) |

## 3. Current status and blockers

**C5 and the archive summary remain BLOCKED.** The s27 fix is a planning-text correction only; it
does not execute C5, move files, edit sources/docs, or write the summary. Its §8 lists ten
prerequisites that must be satisfied and recorded before C5 writes: P1 recorded governing-path
decision; P2 fail-closed validator + log reconciliation; P3 durable execution logs (not `/tmp` only);
P4 rewrite authorization for R1–R4; P5 absolute gate green or named scoped waiver; P6 C2 decisions;
P7 re-freeze after drift; P8 stub disposition fixed by P1; P9 corrected C5 writable/verification
lines; P10 a new APPROVED review of the C5 prep revision (still CHANGES_REQUESTED).

**Next action:** obtain a review of `plans/phase6-archive-summary-prep-fix-s27.md` against RC1–RC6
(it is the only unreviewed artifact in this lineage), then resolve P1–P10 by their recorded owners.
No additional required-change content is outstanding at this capture.
