# P5 criterion 10 — approval status and latest review verdicts (s26)

**Task:** record criterion 10's approval status and its latest review verdicts, with citations.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, test, evidence,
plan, decision, review or fixture file was edited, created, moved or deleted; no Git mutation; no
network call; no test, build or benchmark.
**Capture:** 2026-12-17T14:24–14:34Z. **Repo:** `/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); tracked tree differs from HEAD only by
` M status.md`; the untracked plan/review set is ~480 files and grows continuously.

**Citations.** `exit :N` = `plans/phase5-exit-criteria.md`; `plan :N` =
`plans/phase5-ci-evidence-plan.md`; `INDEX :N` = `phase5-results/INDEX.md`; `map :N` =
`plans/work-p5-evidence-map-s26.md`; `path :N` = `plans/work-p5-exit-path-s26.md`. Verdicts are quoted
from line 3 of each review.

---

## 0. Bottom line

**Criterion 10 is APPROVED and bound by path: one APPROVED review names the evidence file and re-runs
its command to exit 0 with empty output at 04:00:57Z, and two later APPROVED reviews restate the C10
PASS on reproduced results. The file's header is complete (4/4 required fields), contrary to the
INDEX row.** The identity binding (size + SHA-256) exists only in *unreviewed* s26 reports, and the
newest C10-scoped verdict is CHANGES_REQUESTED on a last-line report whose header/pipeline claims are
wrong.

| Question | Answer | Source |
|---|---|---|
| Criterion | "No `_PyMC` framing authority remains. Proof: `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md &#124; grep -v 'DSP'` exits 0. **Local-only.**" | `exit :14` |
| Evidence of record | `phase5-results/c10-no-pymc-grep.txt` — 447 B, 9 lines, sha256 `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`, tracked (blob `d86eb47`), committed at `dfdef82` (2026-12-17 08:28:07Z), mtime 2026-12-16 18:45:20Z | live `stat`/`sha256sum`/`git ls-files`/`git log`; `map :51`, `:99–101` |
| Recorded result | exact command, tool versions (grep 3.8 / bash 5.2.15), host Debian 12, UTC 2026-12-16T18:45:09Z, `Exit code: 0`, output "(no output — empty match set)" | evidence file `:1–9` |
| Binding approval | **APPROVED**, `review-p5-c9101115-audit-s23.md:3` (04:00:57Z): names the file at `:5`; "c10: same header quality; `! grep -rn '_PyMC' … &#124; grep -v 'DSP'` re-runs to exit 0 with empty output" (`:16–20`) | §3 |
| Restated approvals | `review-p5-c10-c11-c15-verify-fix-s24.md:3` (07:44:44Z, "C10/C15 stand as PASS on reproduced results"; exit semantics at `:19`); `review-work-p5-c9-c10-c15-status-fix-s24.md:3` (09:53:59Z, "C9 and C10 inverted commands exit 0") | §3 |
| Latest C10-scoped verdict | **CHANGES_REQUESTED**, `review-work-p5-c10-lastline-s26.md:3` (14:14:46Z) — corrects a report that wrongly said the header was incomplete | §4–§5 |
| Open items | INDEX `:20/:41/:51/:67/:80` stale (says untracked + incomplete header); no approved review carries size/hash; last-line report's fix (13:30Z) unreviewed; C9/C10/C11/C15 recheck line CR at both s25 generations | §5–§6 |

---

## 1. The criterion and its proof form

- **Text:** the inverted `_PyMC` grep over `tests/test_*parity*.py`,
  `tests/test_codec_parity_matrix.py` and `PARITY.md`, filtered to exclude `DSP` lines, must exit 0;
  **Local-only** (`exit :14`).
- **Plan row:** "No `_PyMC` framing authority (inverted grep) | same as 9 | **Local-only** |
  `c10-no-pymc-grep.txt`" (`plan :33`, with the naming summary at `plan :63`).
- **Evidence header requirement:** the plan's S3 header set — exact command, tool versions, host OS,
  UTC timestamp, working directory, exit code (`plan :73–75`; `INDEX :41`).
- **Index row:** `INDEX :20` — "No `_PyMC` authority | `c10-no-pymc-grep.txt` | **PRESENT,
  INCOMPLETE HEADER** | Untracked; has command, empty output, exit 0. Missing tool version/host/UTC
  header per plan S3." **This row is stale on all three points**: the file is tracked (blob
  `d86eb47`, committed `dfdef82`), and lines 3–5 carry tool versions, host OS and UTC.
- **No CI obligation:** criterion 10 is local-only; the plan notes the grep could be added to
  `parity.yml` as a cheap lint step but is not CI-provable as a green check (`plan :32–33`).

---

## 2. The evidence file (447 B, 9 lines, tracked, unmodified)

Exact content shape, read live with `cat -A` (all nine lines newline-terminated):

| Line | Content |
|---:|---|
| 1 | `Exact command (run from /home/node/work/memdio):` |
| 2 | `    ! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md &#124; grep -v 'DSP'` |
| 3 | `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| 4 | `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| 5 | `UTC timestamp: 2026-12-16T18:45:09Z` |
| 6 | *(blank)* |
| 7 | `Exit code: 0 (expected: inverted grep found no matches)` |
| 8 | `Output:` |
| 9 | `    (no output — empty match set)` |

The working directory is stated on line 1, so **all four leading fields the plan requires are
present** (command+cwd, tool versions, host OS, UTC), plus exit code and output. That is the point
the newest review makes against the last-line report (§5).

**Live re-check (context, unreviewed):** `work-p5-c10-header-facts-s26.md` (13:47:22Z) reports that
re-running the recorded command today gives inverted-grep exit 0 and zero remaining lines — two raw
`_PyMC` matches are filtered by the `DSP` exclusion — matching the file's "empty match set"
(`:28–31`). This is a current-HEAD observation, not a new capture of record.

**Exit semantics worth stating precisely** (both APPROVED reviews do): the *unnegated* displayed
pipeline exits 1 (first grep 0 matches, filter finds nothing), while the **negated criterion
pipeline exits 0**; `!` negates the whole pipeline, not one grep (`review-p5-c10-c11-c15-verify-fix-s24.md:19`;
`review-work-p5-c10-lastline-s26.md` required-change 2). Any report that says "exit code 1 is the
expected PASS" has the right conclusion on the wrong basis (see §6).

---

## 3. Approval status in detail

**Binding review (path, execution).**

- `plans/review-p5-c9101115-audit-s23.md` — "**Verdict: APPROVED**" (`:3`, 04:00:57Z, 35 lines).
  Scope (`:5–8`): "Reviewed `phase5-results/c9-no-tolerance-grep.txt`, `c10-no-pymc-grep.txt`,
  `c11-no-conditional-grep.txt`, `c15-parity-doc-set-equality.txt`, and
  `plans/work-p5-c9101115-audit-s23.md` … All commands re-run read-only."
  C10 finding (`:16–20`): "same header quality; `! grep -rn '_PyMC' … | grep -v 'DSP'` re-runs to
  exit 0 with empty output." It also records that "INDEX.md's earlier complaints (c9 wrong command;
  c10/c15 missing headers) are resolved by the 2026-12-16T18:45 rebuilds" (`:27–29`) and closes with
  "No gaps found" (`:31`).
- This is a **path binding only** — the review names the file and re-runs the proof, but states no
  size or hash. `map :51` records C10 as "**APPROVED** … **bound**" on this review; that is accurate
  for path + execution.

**Restated approvals (later, separate targets).**

- `plans/review-p5-c10-c11-c15-verify-fix-s24.md` — "**Verdict: APPROVED.**" (`:3`, 07:44:44Z). It
  approves the C11-conditional fix and states "Summary table and verdict line carry the qualifier for
  C11; C10 and C15 PASS" (`:15`), with the exit analysis at `:19`: "C10: `grep -rn '_PyMC' … |
  grep -v 'DSP'` → empty, raw exit 1 → negated exit 0. PASS." It also notes the s23 report "still
  carries the blanket" overstatement for C11 (`:34`) — a C11 issue, not C10.
- `plans/review-work-p5-c9-c10-c15-status-fix-s24.md` — "**Verdict: APPROVED.** All three required
  corrections are addressed." (`:3`, 09:53:59Z). Verified: "Scoped live input and evidence bytes
  match `a10cb34`. C9 and C10 inverted commands exit 0; C15 yields four matching paths and no
  forbidden wording." This is the second APPROVED review that re-verifies C10's command exit.

**Nothing withdraws the evidence approval.** Every other C10-scoped verdict targets status/recheck
reports, not the 447 B evidence file (§4).

**Identity binding gap.** The only statements of the file's size and SHA-256 (447 B;
`311b2b00…a7a4c`) with "tracked, unmodified" come from **unreviewed** s26 reports
(`work-p5-c10-header-check-s26.md` §6, 14:07:17Z; `work-p5-c10-files-s26.md`, 13:02:46Z;
`work-p5-c10-evidence-size-s26.md`, 13:45:23Z). `review-work-p5-c10-files-s26.md` does **not exist**
(unlike C8's equivalent), so no APPROVED review binds C10 by size/hash today.

---

## 4. Review census (C10-scoped reviews, chronological)

| # | Review | Time (UTC) | Verdict | Target |
|---:|---|---|---|---|
| 1 | `review-p5-c9101115-audit-s23.md` | 04:00:57 | **APPROVED** | C9/C10/C11/C15 evidence audit; binds the 447 B file by path and re-run |
| 2 | `review-p5-c10-c11-c15-verify-s23.md` | 04:11:50 | **CHANGES_REQUESTED** | `work-p5-c10-c11-c15-verify-s23.md`; C11 proof overstated |
| 3 | `review-p5-c10-c11-c15-verify-fix-s24.md` | 07:44:44 | **APPROVED** | `work-p5-c10-c11-c15-verify-fix-s24.md`; C10/C15 PASS, C11 conditional |
| 4 | `review-p5-c10-c11-status-recheck-s24.md` | 08:26:54 | **CHANGES_REQUESTED** | `work-p5-c10-c11-status-recheck-s24.md` (recheck errors; C10 verdict reproduced) |
| 5 | `review-p5-c10-c11-status-recheck-fix-s24.md` | 09:06:42 | **CHANGES_REQUESTED** | `…status-recheck-fix-s24.md`; one remaining C11 overstatement |
| 6 | `review-work-p5-c9-c10-c15-status-s24.md` | 09:45:45 | **CHANGES_REQUESTED** | `work-p5-c9-c10-c15-status-s24.md`; incorrect drift and C14 claims |
| 7 | `review-work-p5-c9-c10-c15-status-fix-s24.md` | 09:53:59 | **APPROVED** | `…status-fix-s24.md`; C10 command exit 0 re-verified |
| 8 | `review-work-p5-c10-c15-status-s25.md` | 12:54:59 | **CHANGES_REQUESTED** | `work-p5-c10-c15-status-s25.md` |
| 9 | `review-work-p5-c9-c10-c11-c15-recheck-s25.md` | 13:09:18 | **CHANGES_REQUESTED** | `work-p5-c9-c10-c11-c15-recheck-s25.md` |
| 10 | `review-work-p5-c10-c15-verify-s26.md` | 13:53:17 | **CHANGES_REQUESTED** | `work-p5-c10-c15-verify-s26.md` |
| 11 | `review-work-p5-c9-c10-c11-c15-recheck-fix-s25.md` | 14:06:43 | **CHANGES_REQUESTED** | `work-p5-c9-c10-c11-c15-recheck-fix-s25.md` |
| 12 | `review-work-p5-c10-lastline-s26.md` | 14:14:46 | **CHANGES_REQUESTED** | `work-p5-c10-lastline-s26.md` (header/pipeline/date claims) |

Tally: **3 APPROVED, 9 CHANGES_REQUESTED**. Newest verdict: #12 (CHANGES_REQUESTED). Newest
APPROVED: #7 (09:53:59Z). The CR verdicts are almost all about *status/recheck prose*, not the
evidence: #2, #4, #5 and #10 reproduce the C10 PASS and reject other claims in their targets; #12
rejects a report that contradicts the evidence file (it claims the header is incomplete when it is
not).

---

## 5. Latest verdicts and what remains open

**#12 (14:14:46Z) — three required corrections to `work-p5-c10-lastline-s26.md`:**

1. **Header/conclusion claims are wrong.** The evidence records the working directory on line 1,
   grep/bash versions on line 3, host OS on line 4 and UTC on line 5; all four leading fields required
   by `plan :73–75` are present, as are exit and output. The review requires withdrawing the
   "missing fields / 2 of 7 / mandatory regeneration / PARTIAL" claims and distinguishing the stale
   INDEX row 10 from the live file. It adds: "Header completeness alone does not establish criterion
   acceptance."
2. **Pipeline exit analysis is wrong.** The unnegated displayed pipeline exits 1 (first grep 0,
   filter 1), not 0; the negated criterion pipeline exits 0; `!` negates the pipeline and can mask
   upstream errors, so a filtered grep alone does not prove absence of *all* authority.
3. **File dates and labeling are wrong.** `2026-12-16T18:45:09Z` is the recorded run timestamp, not
   filesystem creation/mtime; live `stat` reports birth 18:20:02Z and mtime 18:45:20Z on Dec 16; the
   title should say Phase 5, not Phase 10.
   Verified in the same review: the evidence "exists, is 447 bytes and nine lines, and its last line
   is `(no output — empty match set)` with indentation; line 7 records exit 0. The command matches
   criterion 10."

**The report #12 rejects is itself unreviewed material (13:20Z);** its "fix" pair
`work-p5-c10-lastline-verify-s26.md` (13:25Z) and `work-p5-c10-lastline-verify-fix-s26.md` (13:30Z)
are **unreviewed**, so the last-line thread has no approved successor.

**Still open on the C10 line:**

1. **INDEX rows stale.** `INDEX :20` (PRESENT, INCOMPLETE HEADER, untracked), `:41` (needs header),
   `:51`, `:67`, `:80` all describe the pre-18:45 state. The APPROVED s23 review already recorded
   these complaints as "resolved by the 2026-12-16T18:45 rebuilds" (`:27–29`), and `path :86` records
   "INDEX row 10 stale (says header incomplete; header is complete) — fix INDEX row; no evidence
   step". The file is tracked at `dfdef82`.
2. **No size/hash binding by a review.** `map :51` calls C10 bound on path; the size/hash identity
   check is unreviewed s26 work (§3).
3. **Combined recheck line still CR.** The C9/C10/C11/C15 recheck review is CHANGES_REQUESTED at
   both generations — 13:09:18Z and (its fix) 14:06:43Z; `work-p5-c9-c10-c11-c15-recheck-fix2-s25.md`
   (14:10:24Z) has **no review**.
4. **C10/C15 status-verify line CR.** `review-work-p5-c10-c15-verify-s26.md` (13:53:17Z) is CR on
   `work-p5-c10-c15-verify-s26.md`; its fix `work-p5-c10-c15-verify-fix-s26.md` (14:00:48Z) is
   unreviewed.
5. **Plausible-but-wrong unreviewed doc.** `work-p5-c9-c10-c11-grep-s26.md` (13:43:54Z) concludes
   "All three grep checks returned an exit code of 1, which is the expected result" — conflating the
   unnegated pipeline exit with the negated criterion pipeline (see §2). Do not cite it as C10
   support; the correct statement is in `review-p5-c10-c11-c15-verify-fix-s24.md:19`.

---

## 6. C10-named s26 documents and their review status (scope boundary)

Eleven s26 documents carry C10 claims: `work-p5-c10-evidence-size-s26.md` (13:45Z),
`work-p5-c10-files-s26.md` (13:02Z), `work-p5-c10-header-check-s26.md` (14:07Z),
`work-p5-c10-header-facts-s26.md` (13:47Z), `work-p5-c10-header-lines-s26.md` (14:12Z),
`work-p5-c10-lastline-s26.md` (13:20Z), `work-p5-c10-lastline-verify-s26.md` (13:25Z),
`work-p5-c10-lastline-verify-fix-s26.md` (13:30Z), `work-p5-c9-c10-c11-grep-s26.md` (13:43Z),
`work-p5-c10-c15-verify-s26.md` (13:06:57Z) and `work-p5-c10-c15-verify-fix-s26.md` (14:00Z).
**Only `work-p5-c10-lastline-s26.md` has a review (#12, CHANGES_REQUESTED).** The other ten are
unreviewed; the most load-bearing among them — the 4/4 header finding at
`work-p5-c10-header-check-s26.md` (14:07:17Z) and `work-p5-c10-header-facts-s26.md` (13:47:22Z) — is
still unreviewed corroboration of what the APPROVED s23 review already states.

---

## 7. Read-only statement and caveats

No file other than this report was written; no Git mutation, no network call, no test execution, no
build, no benchmark. Sizes/hashes/mtimes were read with `stat`, `sha256sum`, `git ls-files`,
`git log`; content was read with `cat -A` to check line endings and the trailing newline; quotes come
from the cited review and evidence lines.

Caveats: (a) the shared worktree is volatile — untracked counts and INDEX staleness move between
captures; (b) "bound" for C10 means an APPROVED review names the path and re-runs the command, not
that any approved review states the size/hash; (c) this report does not re-run the grep, does not
re-adjudicate the criterion, and does not choose between the stale INDEX wording and the live file —
it records that the approved review and the live bytes agree that the header is complete and the
negated pipeline exits 0.
