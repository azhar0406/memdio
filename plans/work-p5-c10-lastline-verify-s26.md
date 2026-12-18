# P5-C10-LASTLINE-VERIFY-S26 — Verification of `plans/work-p5-c10-lastline-s26.md`

**Task:** verify the claims in `plans/work-p5-c10-lastline-s26.md` (284 lines, 7,956 B, mtime 13:20Z)
against live files.
**Mode:** READ-ONLY. No source, plan, decision or evidence file edited; no Git mutation; no benchmark;
no network. This report is the only write; scratch command output went to `/tmp` only in-memory.
**Capture:** 2026-12-17 (UTC) · branch `phase5-parity` · HEAD `e1b9066`
(`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`).

**Verdict: CHANGES REQUESTED** — 4 major (D1–D4), 8 minor (D5–D12) defects. The C10 evidence file itself is sound
(complete header, correct command, exit 0), but the s26 record's central conclusion — “incomplete
header”, “C10 PARTIAL” — is **false** and is contradicted by the record's own full-content dump.

---

## 0. Commands used (read-only)

```bash
stat -c '%s %y %n' phase5-results/c10-no-pymc-grep.txt ; wc -l -c …
sha256sum phase5-results/c10-no-pymc-grep.txt ; cat -A …
git ls-files / git status --porcelain / git log --oneline --follow -- <file>
sed -n '12,16p' plans/phase5-exit-criteria.md          # criterion 10 text
sed -n '19,21p' phase5-results/INDEX.md                # INDEX row 10
grep -n "Every evidence file must begin with" -A3 plans/phase5-ci-evidence-plan.md
grep -n "^## " plans/work-p5-rerun-checklist-s23.md    # section inventory
bash -c "! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'"
grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'
python3 -c "…manifest lookup…"                          # snapshot-of-record entry
```

---

## 1. Claims verified CORRECT

| # | Claim in the s26 document | Live result |
|---|---|---|
| 1 | Exactly one C10 evidence file: `c10-no-pymc-grep.txt` | `ls phase5-results/c10*` → one file ✅ |
| 2 | File size **447 bytes / 9 lines** | 447 B, 9 lines ✅ |
| 3 | Last line (line 9) is `(no output — empty match set)` | line 9 is `    (no output — empty match set)` (4-space indent; content matches) ✅ |
| 4 | Exit marker at lines 7–8: `Exit code: 0 (expected: inverted grep found no matches)` / `Output:` | exactly those lines ✅ |
| 5 | Recorded exit code is `0` | ✅ |
| 6 | Criterion 10 text quoted from `plans/phase5-exit-criteria.md:14` | line 14 is exactly “**10.** No `_PyMC` framing authority remains. Proof: `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'` exits 0. **Local-only.**” ✅ |
| 7 | The command in the file matches the criterion (inverted grep, same four parity files + `test_codec_parity_matrix.py` + `PARITY.md`, pattern `_PyMC`, filter `grep -v 'DSP'`) | command at file line 2 identical ✅; `tests/test_*parity*.py` expands to the expected four files ✅ |
| 8 | The criterion command exits 0 | ran `bash -c "! grep -rn '_PyMC' … \| grep -v 'DSP'"` → **exit 0, no output** ✅ |
| 9 | `INDEX.md` line 20 is the C10 row | line 20 is `\| 10 \| No `_PyMC` authority \| c10-no-pymc-grep.txt \| …` ✅ (but see D4 for what the row says) |

---

## 2. Defects

### MAJOR

**D1 — The “incomplete header” conclusion is false, and the document contradicts itself.**
The s26 record states (Summary, Overall Statistics, §“Evidence Header Analysis”, §“Comparison with
Plan S3”, §“Criterion 10 Status”) that tool version, host OS, UTC timestamp and working directory are
**missing**. The live file has all of them:

```
1: Exact command (run from /home/node/work/memdio):          ← working directory
2:     ! grep -rn '_PyMC' … | grep -v 'DSP'
3: Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)
4: Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
5: UTC timestamp: 2026-12-16T18:45:09Z
```

The record's own §“File Contents (Full)” (its lines 179–189) reproduces lines 3–5 verbatim, and its
own observations then say “Line 3 has tool version (but missing per plan S3)” — an internal
contradiction. Consequences: the “Evidence header complete ❌ NO”, “2 out of 7 fields (28.6%)” and
“C10 criterion met ⚠️ PARTIAL” statements are all wrong; the correct status is **header complete,
criterion PASS** (command + exit 0 + empty filtered output), as the corrected index row and the s25
review already state (see D4).

**D2 — “Plan S3” is misattributed and the 7-field schema is invented.**
The record cites “`plans/work-p5-rerun-checklist-s23.md` (Plan S3 — Evidence Headers)”. That file has
sections §0–§10 (`## 1. Safe evidence capture (all local criteria)` at line 40, §2 … §10), **no “S3”
section**. The “every evidence file must begin with …” rule it paraphrases is
`plans/phase5-ci-evidence-plan.md` **§3 (L73–75)**: exact command line, tool version, host OS and UTC
timestamp — **four** fields, not seven. The record adds “Working directory”, “Exit code” and “Output”
as if they were S3 header fields (they are capture-content fields from the rerun checklist §1), then
scores “2 out of 7 (28.6%)” against that invented schema. Correct score against the real §3 rule:
**4/4 present**.

**D3 — The “Integrity Check” runs a different command and reports the wrong exit code.**
§“Integrity Check” (record lines 203–212) shows
`$ grep -rn '_PyMC' … | grep -v 'DSP'` — **without** the leading `!` — and claims “(no output, exit
code 0)”. Live, that pipeline exits **1** (the first grep finds two `_PyMC` lines, `grep -v 'DSP'`
filters both out and therefore selects nothing). Only the criterion form with `!` exits 0. As
written, the section “verifies” a command that is not the criterion and reports a false exit code.

**D4 — It endorses the stale `INDEX.md` row as correct.**
§“INDEX.md Row 10 Analysis” concludes “**Confirmed:** ✅ The INDEX.md correctly identifies that the
file has an incomplete header.” `phase5-results/INDEX.md:20` says “**PRESENT, INCOMPLETE HEADER** …
**Untracked**; has command, empty output, exit 0. Missing tool version/host/UTC header per plan S3.”
Every one of those claims is stale: the file **is tracked** (`git ls-files` lists it; clean; committed
in `dfdef82`), and the tool/host/UTC header **is present** at lines 3–5. The corrected row already
exists at `plans/work-p5-index-update-proposal-fix-s24.md:252` — “**PRESENT** | Tool/host/UTC header
present; exit 0, empty output” — and `plans/review-work-p5-evidence-tree-s25.md` RC-3 records the same
(“C10 already records its exact command, grep/bash versions, host OS, UTC timestamp, exit 0, and
output in `c10-no-pymc-grep.txt:1-9`”). The s26 record should cite the corrected row, not resurrect
the stale INDEX line.

### MINOR

**D5 — mtime is wrong.** The record gives “Created / Last Modified 2026-12-16 18:45:09”. Live mtime is
**2026-12-16T18:45:20Z**; `18:45:09` is the UTC timestamp *recorded inside* the file (line 5), not
the filesystem time.

**D6 — “No matches found (empty match set)” is imprecise.** The raw first grep **does** match two
lines, both in `PARITY.md` (`:20` and `:46`), each containing `DSP` (“DSP-signal cross-check”, “DSP
sub-reference”). They are removed by `grep -v 'DSP'`, so the *filtered* output is empty. Correct
phrasing: “no `_PyMC` framing-authority line remains after the DSP filter”.

**D7 — Title says “Phase 10 C10”.** This is **Phase 5** criterion 10; “Phase 10” appears nowhere in
the plan set.

**D8 — The INDEX quote is not the actual line.** The record renders the C10 row as a four-line block
(“Criterion 10: … / Expected: … / Status: … / Notes: …”); `INDEX.md:20` is a single table row. The
line number is right; the quotation is a reformat, not verbatim.

**D9 — “2 out of 7 fields (28.6%)”** is arithmetically consistent with its own wrong numerator; see
D2 (real rule: 4/4 required fields present; 7/7 if command/exit/output/working-directory are counted).

**D10 — Last-line code block drops the 4-space indent** (`    (no output — empty match set)`). Cosmetic.

**D11 — The “Regenerate File (Required/Recommended)” advice is risky and unnecessary.** The file is
tracked, clean, and its 447 B / SHA-256 `311b2b00…` copy is bound into the final snapshot manifest.
Rewriting it would change that hash and overwrite evidence; nothing requires it (read-only task; the
header is already complete).

**D12 — No file identity hash recorded.** Unlike the C15 record, the s26 document gives no SHA-256.
Live: `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`; the final manifest entry is
`size: 447`, same hash (`origin: untracked` at the 07:51Z capture, since superseded by `dfdef82`).

---

## 3. Effect on the C10 status claim

The C10 evidence file is **acceptable as-is**: it exists, is tracked and clean, carries the exact
criterion command plus grep/bash versions, host OS, UTC timestamp and working directory (line 1), and
records `Exit code: 0` with empty filtered output — and the criterion command reproduces exit 0 live.
The s26 record's “incomplete header / PARTIAL” verdict and its “required header update / regenerate”
recommendations are unsupported and should be replaced by **PASS (evidence complete)**.

## 4. Minimum fix set

1. Replace the header-missing conclusion with “header complete (tool version L3, host OS L4, UTC L5,
   working directory L1)”; set “Evidence header complete” to YES and “C10 criterion met” to PASS.
2. Cite the requirement correctly: `plans/phase5-ci-evidence-plan.md` §3 (L73–75, four fields), not
   “`work-p5-rerun-checklist-s23.md` Plan S3”; drop the invented 7-field score.
3. Fix §“Integrity Check” to use the criterion command **with** `!` (exit 0) or label the pipeline
   without `!` as exiting 1 and explain why.
4. Replace the INDEX endorsement with the corrected row
   (`plans/work-p5-index-update-proposal-fix-s24.md:252`, PRESENT) and note `INDEX.md:20` is stale.
5. Correct the mtime (18:45:20Z vs the content’s 18:45:09Z), reword “no matches” (two DSP-filtered
   `PARITY.md` lines), fix the title to Phase 5, and withdraw the regeneration recommendation; add the
   SHA-256 for traceability.

---

*Read-only verification. Only this file was written. `phase5-results/`, `plans/`, `tests/`,
`memdio-rs/`, `PARITY.md` and `status.md` were not modified; no Git-mutating command was run; no
build, test or benchmark was executed.*