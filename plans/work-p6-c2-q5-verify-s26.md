# P6-C2-Q5-VERIFY-S26 — Verification of `plans/phase6-c2-q5-execution-plan-draft-s25.md`

**Task:** verify the Q5 execution-plan draft (s25) against live files and list defects.
**Mode:** READ-ONLY. No source, plan, decision or evidence file edited; no git mutation; no benchmark;
no network. This file is the only write.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`, HEAD `e1b9066` (working tree shared/dirty:
`M status.md` +67 appended lines, plus untracked drafts from concurrent sessions).
**Document under review:** `plans/phase6-c2-q5-execution-plan-draft-s25.md` (14,163 B, 247 lines).

**Verdict: CHANGES REQUESTED** — 5 critical, 4 major, 7 minor defects. The draft's live-fact
*numbers* are correct, but its *placement, banner text, line arithmetic and verification
expectations* contradict the approved Q5 documents it claims to implement.

---

## 0. Methods and commands used (read-only)

```bash
git log -1 --format='%H %h %ci %s'
wc -l README.md; wc -c README.md; sha256sum README.md
cat -n README.md | sed -n '1,32p'
grep -n UNVERIFIED README.md            # rc=1, no match
grep -c memdio-issues README.md          # 0
wc -l decisions.md; grep -ni 'q5\|unverified\|perf' decisions.md      # no match
wc -l status.md; cat -n status.md | sed -n '840,844p;905,909p'
grep -c Q5 status.md; grep -n Q5 status.md | cut -d: -f1
cat -n plans/phase6-execution-plan.md | sed -n '150,165p;195,210p'
sed -n '1,60p;217,325p' plans/phase6-c2-q5-perf-table-options-fix-s24.md
sed -n '1,40p' plans/work-p6-c2-q5-final-note-s24.md
grep -n 'in-window\|L19\|L27\|358\|four-line' plans/review-p6-c2-q5-perf-table-fix-s24.md
sed -n '1,58p' plans/work-p6-c2-disposition-final-table-s24.md
ls -la phase4-results/mac2/results/ phase4-results/composed2/ scripts/check_relative_links.py
ls plans/work-p6-c2-q5-execution-plan-draft-s25.md   # absent (wrong path, see D10)
python3 -  # simulated the draft's §2.3 diff: 353 -> 359
```

---

## 1. Live facts that the draft gets RIGHT (verified)

| Draft claim | Live evidence | Result |
|---|---|---|
| Current HEAD `e1b9066` | `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` | ✅ |
| README 353 lines | `wc -l README.md` → 353 (trailing newline present) | ✅ |
| README 13,663 bytes | `wc -c README.md` → 13663 | ✅ |
| README sha256 `0ecf3e35…742` | `sha256sum` → `0ecf3e357ab8c4f75a147a53e2720b2e6b48027bfbe9312fa32a444978037742` | ✅ |
| L18 `## Performance`, L20 header, L21 separator, L22–26 five rows, L27 blank, L28 footnote | `cat -n README.md` L18–28 | ✅ (footnote text identical; only table-cell backtick escaping differs in the draft's rendering) |
| `plans/phase6-execution-plan.md:155–158` C2 window "L18–26 only" | L157 verbatim | ✅ |
| `plans/phase6-execution-plan.md:201` Q5 is a user decision | L201 item 5 ("verify each number … **or** mark the table \"UNVERIFIED — needs Phase 4 benchmark data.\"") | ✅ |
| `decisions.md` 206 lines, no Q5 / UNVERIFIED / perf entry | `wc -l` → 206; case-insensitive grep → 0 matches | ✅ → B4 genuinely open |
| `status.md:842`, `:907` are developer lines, not user rulings | Dated `developer … done:` lines | ✅ (sub-claim only — see D7) |
| `phase4-results/mac2/results/` lists `short/`, `long/` | `ls` → both present | ✅ |
| `phase4-results/composed2/` lists `results/` | `ls` → `results/` present | ✅ |
| `scripts/check_relative_links.py` exists | 9,593 B, present | ✅ |
| `review-p6-c2-q5-perf-table-fix-s24.md` is APPROVED | L3 "**Verdict: APPROVED.**" | ✅ |
| `work-p6-c2-q5-perf-live-check-s24.md` captured at HEAD `348427a` with the same README hash | L11–12; `git cat-file -t 348427a` → commit | ✅ → README "zero drift" is supported |
| `phase6-c2-rulings-brief.md` logs no Q5 *ruling* (only the user-gated question) | L119–137 | ✅ |
| `phase6-c2-q2-execution-plan-draft-s24.md` exists as the pattern cited | present | ✅ (content claim is wrong — D8) |

---

## 2. Defects

### CRITICAL

**D1 — Placement contradicts every governing approved document.**
Draft §2.1 (L64–68, L79–81), §5 (L152), §7 (L176) place the banner **after L26 / around L27, before
L28**. The approved source says the opposite:
- `phase6-c2-q5-perf-table-options-fix-s24.md` §3.1 "Exact **in-window** insertion (corrected
  placement)", L222–226: insert "after original L19 (the blank line under the heading) and before
  original L20"; L256–259: "**Not the after-table placement:** inserting between original L26 and
  L28 (around original L27) would be **outside L18–26** and is **blocked** unless the supervisor
  authorizes a written scope expansion."
- `review-p6-c2-q5-perf-table-fix-s24.md:13–15` (APPROVED): "The corrected in-window insertion
  (between original L19 and L20, inside L18–26) is the right placement; the after-table L27
  placement is correctly blocked pending scope expansion".
- `work-p6-c2-q5-final-note-s24.md:28–40, 78–81`: same; "do not silently edit L27/L28".
- `work-p6-c2-disposition-final-table-s24.md` §1 Q5 row: "four-line UNVERIFIED banner **inside
  L18–26** … footnote L28 outside C2".

The draft cites "§3.1 of the approved … doc" **for the placement that §3.1 blocks**. Worse, §4 P6
(L142) makes "the C2 window is still L18–26 only" a precondition while its own parenthetical admits
"the banner is **outside this window** — it is additive on L27/L28": the plan requires a gate it
deliberately violates.

**D2 — Banner text is invented and misattributed.**
Draft §2.1 L71–77 claims the 5-line block ("⚠ Unverified performance figures." + blank quote line +
3 lines) is "verbatim; from the approved document §3.1 / §3.2". The approved §3.1 text (L229–233) is
four lines and different:

```
> UNVERIFIED — these are single-run development figures; no qualifying
> provenance (host, n, date, IQR or raw artifact) was identified in the repo
> for any row. Phase 4 results report median+n measurements for different
> operations (codec/semantic micro-benchmarks) and do not source these figures.
```

Approved §3.2 is titled "Risks of Option B" (L266) and contains **no** banner text. `review-p6-c2-q5-perf-table-fix-s24.md:15` and the disposition final table §1 both pin the four-line banner. The
draft's block also adds two directory pointers ("see `phase4-results/…`") that the approved banner
deliberately does not contain, and §2.3 writes the wording differently again (`(n)` vs `(*n*)`).

**D3 — Line arithmetic contradicts the draft's own diff, and the diff breaks the pure-insertion rule.**
- §2.1/§2.2/§5/§7 state "+5 lines → 353 → 358".
- §2.3's "verbatim diff" removes the cold-start row, the blank line **and** the footnote line, then
  re-adds them plus a blank **before** the banner and a blank **after** it: net **+6 → 359**
  (simulated programmatically: 353 → 359). 358 is only correct for the approved 4-line block + 1
  blank, or for an insertion after L26 with no extra separator blank.
- The approved §3.3 (L282–289) requires `git diff --numstat -- README.md` → `5  0  README.md`
  (0 deletions, "pure insertion … every pre-existing line … byte-preserved"). The draft's diff shows
  deletions and re-writes the footnote line, so it cannot satisfy the approved acceptance check.

**D4 — The draft cannot state one insertion point (self-contradiction).**
Same section, adjacent rows: "Insert … **at end of line 27** (after … L26, **before the blank line
L27**)" (§2.1 L64) vs "**Insert the banner after L27** … it starts at the line that becomes the new
L28" (§2.2 row 2, L88). If inserted after L27, the footnote becomes L33, contradicting §2.1's
"before the footnote (**now line 28**)". The banner is called "four-line" (§2.1) and "five lines
(heading + warning + 3 info lines)" (§2.2) and is rendered as 5 lines (§2.3).

**D5 — §8 verification checklist is partly unsatisfiable and partly wrong.**
1. `grep -c UNVERIFIED README.md # expect exactly 1` — the draft's banner says "**Unverified**", so
   this returns **0**. Live `grep -n UNVERIFIED README.md` → no match (rc=1). Only the approved
   "UNVERIFIED —" text makes this check pass.
2. `python3 scripts/check_relative_links.py # expect exit 0, missing=0` — contradicts approved §3.3
   (baseline at 07:02Z: `OK=264 WARN=0 FAIL=172, exit 2`; "The repo-wide expected missing=0 is
   currently unmet for unrelated pre-existing reasons") and the draft's own §6 B5 row ("**Open**").
   The correct acceptance is **delta = 0 new failures**, unchanged exit/FAIL count.
3. Missing the approved §3.3 checks: `git diff --numstat -- README.md` (= `5 0`),
   `uv pip install -e . --dry-run` (C2's verification command, `phase6-execution-plan.md:158`), and
   `python3 -m pytest tests/test_check_relative_links.py -q`.

### MAJOR

**D6 — §1 table misreports the UNVERIFIED grep.** L46–47: "Grep for `UNVERIFIED` in `README.md`
returns only the L28 footnote text". Live: **0 matches** in `README.md` (`grep` rc=1); the L28
footnote contains no "UNVERIFIED". The neighbouring row ("No banner present") is correct, so this
row is both wrong and redundant.

**D7 — §1 table misreports `status.md`.** L51: "`status.md` lines mentioning Q5 — **unchanged in
count**: L842 / L907". Live: **14** lines mention Q5 — 842, 847, 850, 869, 904, 907, 935, 938, 974,
1011, 1013, 1033, 1068, 1077. The draft omits `status.md:1013` ("Final table: rulings Q1=A …, Q2=A
…, **Q5=B (banner)**"), i.e. the one line a reader could mistake for a recorded ruling. The
conclusion ("no user ruling") still holds (no Q5 entry in `decisions.md`), but the evidence given is
false, and `status.md` is dirty in the working tree (+67 appended lines), so these anchors are
capture-dependent.

**D8 — §9 "Q2 also touches README.md" is false in three ways.** (a) `README.md` contains **0**
occurrences of `memdio-issues` (`grep -c` → 0), so there is no "`README.md:7` line
(`memdio-issues.md`)". (b) `README.md:7` is `## Architecture`. (c) Q2's options are "keep at root
**or** move to `docs/history/`" (`phase6-execution-plan.md:198`) — there is no "in-place banner"
option; Q2's approved draft is **Option A = no edit at all** (`phase6-c2-q2-execution-plan-draft-s24.md` §2–§3, "No byte edit"), and `phase6-c2-q2-memdio-issues-options-fix3-s24.md:158` records
`LINK_TARGET=README.md` → 0. The entire §9 ordering analysis (including "apply Q5 first (smaller,
in-window-ish)") therefore rests on a non-existent edit; "in-window-ish" is also wrong for the
draft's own placement (D1).

**D9 — §1 calls README:27 "the in-window end of the table".** L27 is the blank line; the approved
doc states original L27 is **outside** L18–26 (`phase6-c2-q5-perf-table-options-fix-s24.md:48, 58,
256–258`; final note `:35`). The in-window end is L26.

### MINOR

**D10 — Wrong self-referential path.** §7 row 2 (L177) and the footer (L245) name
`plans/work-p6-c2-q5-execution-plan-draft-s25.md` as "This document". The file is
`plans/phase6-c2-q5-execution-plan-draft-s25.md`; the `work-…` path does not exist
(`ls` → No such file or directory).

**D11 — §6 "unchanged from the approved s24 chain" drops B6.** `work-p6-c2-disposition-final-table-s24.md` §2 defines B1–**B6** (B6 = publication). The draft lists only B1–B5 and assigns B5 to
"Docs-archivist owner (C1)", while the disposition table assigns B5 to plans librarian (C3) /
merge-map owner / supervisor.

**D12 — "Supersedes" paragraph contradicts itself.** L8–12: "**Supersedes:** nothing yet … It
supersedes no baseline" immediately followed by "the baseline it replaces is … the s24 final-note,
which this draft supersedes". It also fails to record that it *reverses* the placement rule of that
final note (D1).

**D13 — "two relative Markdown links" is wrong.** §3 (L123–125) and §2.2 call the two directory
references "relative Markdown links"; they are inline-code paths in backticks. The approved doc says
"The banner adds no relative links" (L263). This matters because the link checker counts Markdown
links only — the draft's premise "a link-check over the banner would pass" is untested, and its §8
grep of `missing=0` (D5b) is the wrong gate.

**D14 — Banner wording drifts between sections.** §2.1 "Host, repeat count (**`*n*`**)" vs §2.3
"repeat count (n)"; §2.1 has a bold heading line + a bare `>` line that the approved text does not
have.

**D15 — Malformed Markdown table in §1.** The "UNVERIFIED banner present?" row is split across
physical lines 46–47, breaking the table as written.

**D16 — "Exact-string `UNVERIFIED` now appears once (in the banner)" (§2.2).** False for the banner
text actually specified (D5a). It is true only for the approved "UNVERIFIED —" opening.

---

## 3. What this means for the decision chain

- **B4 (Q5 user ruling) is genuinely still open**: `decisions.md` has no Q5/UNVERIFIED/perf entry.
  The draft's *status* conclusion is right; its *evidence lines* are partly wrong (D7).
- **The draft is not executable as written**: it prescribes an out-of-window edit (D1), a banner
  whose text is not the approved one (D2), an arithmetic/diff pair that disagrees with each other
  and with the approved pure-insertion requirement (D3, D4), and a verification block whose
  expected values cannot occur (D5).
- **Minimum fix set for a re-draft:** adopt approved §3.1 verbatim (4-line block + 1 trailing blank,
  inserted after original L19 / before L20); banner text quoted from §3.1 only; 353 → 358 derived
  from 4+1; `git diff --numstat` = `5 0`; link gate stated as delta = 0 new failures; add
  `uv pip install -e . --dry-run` and the pytest checker regression; fix D6–D16 wording.

---

*Read-only verification. Only this file was written. Nothing in `README.md`, `decisions.md`,
`status.md`, the reviewed draft, or any evidence file was modified; no git-mutating command was run;
no benchmark was executed.*