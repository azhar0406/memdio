# P5 C15 — final approval bindings and latest review verdicts (s26)

**Task:** summarize C15's final approval bindings and latest review verdicts with citations.
**Mode:** READ-ONLY; only this report written; no source/plan/decision/evidence edit, no Git
mutation, no benchmark, no network. The criterion's set-equality check is read-only and was
re-run here.
**Cutoff:** 2026-12-17 **14:44:14–14:44:50Z** · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). First
`CHANGES_REQUESTED|APPROVED|BLOCKED` marker per file, mtimes via `stat`; snapshot-tree copies
excluded. Point-in-time; tree shifts under concurrent authoring.

## 1. Criterion and live re-check

`plans/phase5-exit-criteria.md:19` — criterion **15**: "**Shipped parity documentation matches
the test suite.** Proof: a set-equality check confirms filenames listed in `PARITY.md` equal the
existing `tests/test_*parity*.py` files; confirm no "approximate parity" wording.
**Local-only.**"

**Live re-check at 14:44:33Z:** `PARITY.md` lists six `tests/test_*.py` filenames overall, of
which four match `tests/test_*parity*.py`; the live glob `tests/test_*parity*.py` also has four
files; `in_doc_not_live` / `in_live_not_doc` both **empty**; **zero**
"approximate parity" occurrences in `PARITY.md` → **green at this capture** (sets equal,
wording gate clean).

## 2. Evidence artifact of record and its bindings

| Item | State |
|---|---|
| `phase5-results/c15-parity-doc-set-equality.txt` | **TRACKED, clean** (sole `c15*` artifact), 2,342 B / 41 L, mtime 2026-12-16 18:45:20Z, sha256 `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` (measured here); records exact commands (Python set-equality one-liner + forbidden-wording grep), `Exit code 1: 0` (`:34`), "(no output — empty match set)" (`:37`), `Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)` (`:38`) |
| **Approval-level binding** | The newest APPROVED review (`review-work-p5-c15-lastline-s26.md`, **14:23:15Z, "## Required changes: None"**) states the file is "the only `phase5-results/c15*` file currently present… **2,342 b**[ytes]" and that "The capture HEAD, mtime, and file **size/hash** claims match live metadata" — an APPROVED review **does** verify the artifact's size/hash against live values (hash string appears in the review) — a stronger position than C9/C5/C1, whose artifacts have no approved size/hash binding. Caveat: it verifies *the report's* claims, i.e. binds the identity transitively via `work-p5-c15-lastline-s26.md` (13:23:02Z), and approves the report, not the criterion |
| Supervisor-logged confirmations | `status.md:1424` (14:14Z): "Verified C15 evidence exit markers at L34 (0) and L38 (1); matches expected values"; `status.md:1496` (14:41Z, P5-EV-C15-IDENTITY-S26): identity re-verified live — 2,342 B, 41 L, sha256 `5d62a968…` — independent concurrence |
| `phase5-results/INDEX.md:25` (row 15) | **Stale**: "PRESENT, INCOMPLETE HEADER | Untracked; verify it includes both-direction comm output…" — the file is **tracked**, and the lastline review itself flags this row as inconsistent. Row refresh is an open edit task |
| `decisions.md` | **No C15 entries** — no supervisor decision or exception recorded for criterion 15 |

## 3. Review census (11 C15-scoped reviews at cutoff; 4 APPROVED / 7 CHANGES_REQUESTED)

| Review | mtime (UTC) | Verdict |
|---|---|---|
| `review-p5-c9101115-audit-s23.md` | **04:00:57** | **APPROVED** |
| `review-p5-c10-c11-c15-verify-s23.md` | 04:11:50 | CHANGES_REQUESTED |
| `review-p5-c10-c11-c15-verify-fix-s24.md` | 07:44:44 | **APPROVED** |
| `review-work-p5-c9-c10-c15-status-s24.md` | 09:45:45 | CHANGES_REQUESTED |
| `review-work-p5-c9-c10-c15-status-fix-s24.md` | 09:53:59 | **APPROVED** |
| `review-work-p5-c10-c15-status-s25.md` | 12:54:59 | CHANGES_REQUESTED |
| `review-work-p5-c9-c10-c11-c15-recheck-s25.md` | 13:09:18 | CHANGES_REQUESTED |
| `review-work-p5-c15-files-s26.md` | 13:40:58 | CHANGES_REQUESTED |
| `review-work-p5-c10-c15-verify-s26.md` | 13:53:17 | CHANGES_REQUESTED |
| `review-work-p5-c9-c10-c11-c15-recheck-fix-s25.md` | 14:06:43 | CHANGES_REQUESTED |
| `review-work-p5-c15-lastline-s26.md` | **14:23:15** | **APPROVED — latest** |

`find plans -name 'review-*c15*' -newer …lastline…` at 14:44:33Z → **nothing newer**. The
lastline approval is therefore the operative latest verdict: it verified only the evidence file's
last-line/exit-marker transcription and metadata ("set-equality exit 0; forbidden-wording grep
exit 1 with no output"), explicitly noting the manifest `origin: untracked` field is a snapshot-era
value, and "The report correctly identifies the inconsistent C15 row in `phase5-results/INDEX.md`".

**Open follow-ups still on disk, unreviewed at cutoff:**
`work-p5-c10-c15-verify-fix-s26.md` (14:00:48Z — `status.md:1399`, 14:01Z: "all four
CHANGES_REQUESTED items applied" from the 13:53:17Z CR — no `review-work-p5-c10-c15-verify-fix-s26.md`
exists yet); `work-p5-c9-c10-c11-c15-recheck-fix2-s25.md` (14:10:24Z, still unreviewed — same
chain as the C9 report); `work-p5-c15-approval-status-s26.md` (14:19:06Z); and fact docs
`work-p5-c15-{doc-set,file-ls,set-facts,cmd-exit,lines,set-check}-s26` (13:43–14:39Z)
all unreviewed (`set-check-s26` arrived 14:39:01Z).

## 4. Bottom line — what is actually approved

**Criterion 15 is locally green (live set-equality equal + wording gate clean at 14:44:33Z) and
holds a clean APPROVED latest verdict (14:23:15Z, required changes: none) whose verified scope
includes the artifact's size/hash identity — the strongest binding position among the grep/set
criteria.** But it is **not closed**: no review carries a criterion-15 closure verdict; the
approvals bind the s23 evidence audit (C9/C10/C11/C15, 04:00:57Z), last-line verification,
s24 status/verify fixes, and the s23-verify fix, each scope-limited; the INDEX row-15 mislabel
("Untracked") is still unrefreshed; two CR-response fix documents (verify-fix-s26,
recheck-fix2-s25) await re-review; and `decisions.md` records no C15 ruling either way.
Nothing was inferred as a verdict; none was created here.

## 5. Read-only compliance

Commands: `date`, `git rev-parse`/`diff`/`ls-files`, `stat`, `grep`, `find`, `sed`, `awk`,
`ls`, `wc`, `sha256sum` (`sha256sum`), one read-only `python3` set-equality re-run (no writes).
Only this file written; no Git mutation, no test/build, no benchmark, no network.

---

## What changed (fix annotations, quoting the review's original wrong phrasing)

**Fix 1 — live-check description (report :19–20):**
- Original (wrong): `PARITY.md lists 4 test filenames; tests/test_*parity*.py finds 4 files; in_doc_not_doc / in_live_not_doc both empty`
- Fixed: `PARITY.md lists six tests/test_*.py filenames overall, of which four match tests/test_*parity*.py; the live glob tests/test_*parity*.py also has four files; in_doc_not_live / in_live_not_doc both empty`
- Rationale (review :11–15): PARITY.md lists **six** distinct `tests/test_*.py` filenames overall (test_rust_dsp_cross_language.py, test_codec_determinism.py, test_native_python_byte_parity.py, test_codec_parity_matrix.py, test_loader_pipeline_parity.py, test_parity_native_locator.py), of which **four** match the `tests/test_*parity*.py` glob; the live glob has four files. "Four parity-glob filenames," not simply "4 test filenames." Also renamed `in_doc_not_doc` → `in_doc_not_live` (the set difference is "in doc but not in live," not "in doc but not in doc"). Both actual directional differences are empty, so the green set-equality and wording conclusions remain correct.

**Fix 2 — restore omitted s23 audit (report :34–47, :69–70):**
- Original (omitted): census listed 10 reviews (3 APPROVED / 7 CHANGES_REQUESTED); the s23 audit was not in the census table nor in the bottom-line approval-scope summary.
- Fixed: census now lists **11 reviews (4 APPROVED / 7 CHANGES_REQUESTED)**; the s23 audit (`review-p5-c9101115-audit-s23.md`, 04:00:57Z, **APPROVED**) is added as the first row of the census table and mentioned in the bottom-line approval-scope summary.
- Rationale (review :17–22): `plans/review-p5-c9101115-audit-s23.md` (04:00:57Z) is explicitly a C9/C10/C11/**C15** evidence audit (title: "P5 c9/c10/c11/c15 evidence audit (session 23)"), has **Verdict: APPROVED** at `:3`, reviews `c15-parity-doc-set-equality.txt` at `:5–9`, and verifies its C15 commands/results at `:22–26` (Python set-equality block, `grep -niE 'approximate[[:space:]]+parity' PARITY.md`, Python 3.11.2/grep 3.8, host OS, UTC 2026-12-16T18:45:12Z, re-run `missing=[] extra=[] SET EQUALITY: PASS`, forbidden-wording grep exits 1). The 14:23:15Z last-line review remains the newest C15-scoped review and newest approval.

**Fix 3 — remove nonexistent follow-up filename (report :60):**
- Original (wrong): listed `work-p5-c15-{files-fix?,doc-set,file-ls,set-facts,cmd-exit,lines,set-check}-s26` (the `files-fix?` entry was a nonexistent hypothetical).
- Fixed: `work-p5-c15-{doc-set,file-ls,set-facts,cmd-exit,lines,set-check}-s26` — `files-fix?` removed.
- Rationale (review :24–27): No `work-p5-c15-files-fix?-s26.md` (or `files-fix` variant) exists on disk. The actual `work-p5-c15-files-s26.md` was already reviewed by `review-work-p5-c15-files-s26.md` at 13:40:58Z. A hypothetical `files-fix?` should not be listed among fact documents "still on disk, unreviewed."

**Fix 4 — criterion quotation exact (report :14–17):**
- Original (inexact): quoted `confirm no 'approximate parity' wording.` with straight single quotes.
- Fixed: quoted `confirm no "approximate parity" wording.` with curly double quotation marks (U+201C `"` / U+201D `"`) matching the source `plans/phase5-exit-criteria.md:19` byte-exactly.
- Rationale (review :29–32): The source file uses curly double quotation marks around "approximate parity" (`M-bM-^@M-^\` = U+201C `"` and `M-bM-^@M-^]` = U+201D `"` in `cat -A`); the report substituted straight single quotes. Preserving the source punctuation when presenting the text as a quotation.

All other content in the original report is preserved unchanged. Verified facts are unchanged; the green set-equality/wording conclusions, the artifact-binding position, the 14:23:15Z latest-APPROVED verdict, the INDEX stale-row finding, and the decisions.md absence all stand as in the original.

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no benchmark. Only this fix report was written.*