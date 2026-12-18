# P5 C10 — final approval bindings and latest review verdicts (s26)

**Task:** summarize criterion 10's final approval bindings and its latest review verdicts, with
citations.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, test, evidence,
plan, decision or fixture file was edited, created, moved or deleted; no Git mutation; no test,
build or benchmark; no network. The criterion command was re-run read-only with output redirected
to a scratch file outside the repo.
**Capture:** 2026-12-17T14:42–14:47Z (UTC from `date -u`). **Repo:** `/home/node/work/memdio`,
branch `phase5-parity`, `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); tracked tree
differs from HEAD only by ` M status.md`.

**Citations.** `exit :N` = `plans/phase5-exit-criteria.md`; `ev` =
`phase5-results/c10-no-pymc-grep.txt`; `idx :N` = `phase5-results/INDEX.md`; `revA` =
`plans/review-p5-c9101115-audit-s23.md`; `revB` = `plans/review-p5-c10-c11-c15-verify-fix-s24.md`;
`revC` = `plans/review-work-p5-c9-c10-c15-status-fix-s24.md`.

---

## 0. Bottom line

**Criterion 10 is APPROVED at path level and passes live, but no APPROVED review carries the
artifact's size or SHA-256, and the newest criterion-10 verdict is CHANGES_REQUESTED (14:42:30Z).**
`ev` (447 B, 9 lines, sha `311b2b00…07a4c`) is the only top-level `c10*` artifact; it is tracked,
committed `dfdef82`, and its header is complete — contrary to `idx :20`. Three APPROVED reviews
name it and restate the PASS (`revA :3,18–19`; `revB :3–5`; `revC :3,10`). The size+hash identity
appears only in two CHANGES_REQUESTED reviews, and four C10 s26 documents are unreviewed or
under an open CR.

| Question | Answer | Citation |
|---|---|---|
| Criterion text | "No `_PyMC` framing authority remains. Proof: `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'` exits 0. **Local-only.**" | `exit :14` |
| Final artifact | `ev` — 447 B, 9 lines, sha256 `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`, tracked, commit `dfdef82`, mtime 2026-12-16T18:45:20Z; exit 0, empty output | §2 |
| Binding approval | **APPROVED** `revA :3` (04:00:57Z, 1,781 B) — names `c10-no-pymc-grep.txt` at `:5` and records the filtered pipeline "re-runs to exit 0 with empty output" at `:18–19` | §3.1 |
| Restated approvals | `revB :3–5` (07:44:44Z, 2,468 B, "C10/C15 stand as PASS on reproduced results"); `revC :3,:10` (09:53:59Z, 809 B, "C9 and C10 inverted commands exit 0") | §3.2 |
| Identity binding (size + SHA-256) | **NONE APPROVED** — the hash appears only in CR reviews `review-work-p5-c10-c15-verify-s26.md` (13:53:17Z) and `review-work-p5-c10-lastline-verify-fix-s26.md` (14:42:30Z) | §3.3 |
| Latest verdict | **CHANGES_REQUESTED** `review-work-p5-c10-lastline-verify-fix-s26.md:3` (14:42:30Z, 3,907 B), 4 required changes | §4 |
| Review census | **13 C10-touching reviews: 3 APPROVED, 10 CHANGES_REQUESTED, 0 BLOCKED**; newest APPROVED is 09:53:59Z | §4 |
| INDEX row | `idx :20` is stale: says "Untracked … Missing tool version/host/UTC header"; live file is tracked and its header has both | §5 |
| Closure verdict | **NONE** — no review approves criterion 10 itself | §5 |

---

## 1. The criterion and the live result

`exit :14` requires `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py
PARITY.md | grep -v 'DSP'` to exit 0, local-only. Re-ran read-only at capture:

- raw `grep -rn '_PyMC' …` → **exit 0**, exactly two matches, both `PARITY.md` lines: `:20` and
  `:46`, each a DSP-signal cross-check reference (`test_rust_dsp_cross_language.py` L163–171,
  `dsp.rs`);
- un-negated `… | grep -v 'DSP'` → **exit 1**, zero lines;
- the criterion's negated pipeline `! … | grep -v 'DSP'` → **exit 0**, no output.

Caveat carried from the newest CR (`review-work-p5-c10-lastline-verify-fix-s26.md`, RC 4): shell
`!` negates the whole pipeline, so an upstream grep error could be masked. The live run shows no
stderr, but the correct scoped statement is "no non-DSP `_PyMC` framing-authority lines", not a
general absence of every possible framing authority.

## 2. The evidence artifact

| Property | Value | Source |
|---|---|---|
| Path | `phase5-results/c10-no-pymc-grep.txt` — the only top-level `c10*` file | `ls phase5-results \| grep -i c10` |
| Size / lines | 447 B / 9, newline-terminated | `stat`, `wc` |
| SHA-256 | `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` | `sha256sum` |
| Git | tracked, committed `dfdef82` (2026-12-17 08:28:07 +0000) | `git ls-files`, `git log` |
| mtime | 2026-12-16T18:45:20Z | `stat` |
| Header | `:1–2` exact command + "run from /home/node/work/memdio"; `:3` grep 3.8 / bash 5.2.15; `:4` Debian 12 host; `:5` UTC 2026-12-16T18:45:09Z; `:7–9` exit 0, output "(no output — empty match set)" | `ev :1–9` |

The file's own header predates the repo commit (18:45Z on 12-16, committed 08:28Z on 12-17), which
is normal for an evidence artifact captured before the commit that froze it.

## 3. Approval bindings

### 3.1 Primary binding (`revA`)

`plans/review-p5-c9101115-audit-s23.md` — **APPROVED** at `:3`, mtime 04:00:57Z, 1,781 B. It
reviews the four criterion-9/10/11/15 artifacts plus `work-p5-c9101115-audit-s23.md`, names
`c10-no-pymc-grep.txt` at `:5`, and states at `:18–19`: "**c10:** same header quality;
`! grep -rn '_PyMC' ... | grep -v 'DSP'` re-runs to exit 0 with empty output." Its `Verified`
section also says the INDEX complaints about missing c10 headers are resolved by the
2026-12-16T18:45Z rebuild.

**What it binds:** `ev` by path, with header quality and a green re-run. **What it does not bind:**
size or SHA-256 (never stated), and it does not certify criterion 10 as closed.

### 3.2 Restated approvals (`revB`, `revC`)

- `plans/review-p5-c10-c11-c15-verify-fix-s24.md` — **APPROVED** at `:3`, 07:44:44Z, 2,468 B.
  Approves `plans/work-p5-c10-c11-c15-verify-fix-s24.md` (9,923 B, 07:15:52Z) for narrowing C11
  while letting "C10/C15 stand as PASS on reproduced results" (`:3–5`); it also records that
  provenance-matched evidence for criteria 3–8 is "noted but **not** accepted as proof" (`:13–14`).
- `plans/review-work-p5-c9-c10-c15-status-fix-s24.md` — **APPROVED** at `:3`, 09:53:59Z, 809 B.
  Approves the status fix and confirms at `:10` that "C9 and C10 inverted commands exit 0".

Neither adds an artifact identity. They are approvals of C10-bearing reports, useful as
corroboration that the PASS survived three independent reviews.

### 3.3 Where the identity lives (and why it is not a binding)

The full 447 B / `311b2b00…07a4c` identity is stated only in reviews whose verdict is
CHANGES_REQUESTED:

- `plans/review-work-p5-c10-c15-verify-s26.md` (13:53:17Z, 3,708 B), "Confirmed live results":
  `ev` is "447 bytes, SHA-256 `311b2b00…07a4c`, clean and last committed by `dfdef82`";
- `plans/review-work-p5-c10-lastline-verify-fix-s26.md` (14:42:30Z, 3,907 B), "Verified": 447 B,
  nine lines, `311b2b00…07a4c`, mtime 18:45:20Z, tracked/clean/`dfdef82`, and the final snapshot
  manifest binds the same path/hash/size.

Both reviews are accurate on these points (re-verified live), but a CR verdict is not an
approval, so the identity binding remains unreviewed rather than bound.

## 4. Latest review verdicts (criterion-10 census)

Scope: reviews whose filename marks C10 (`p5-c10`, 8 files) plus group reviews that audit or
status-check C10 (`p5-c9101115`, `p5-c9-c10`, 5 files) — 13 reviews.

| # | mtime (UTC) | Verdict | Review | Size |
|---|---|---|---|---|
| 1 | 04:00:57 | **APPROVED** | `review-p5-c9101115-audit-s23.md:3` | 1,781 B |
| 2 | 04:11:50 | CHANGES_REQUESTED | `review-p5-c10-c11-c15-verify-s23.md:3` | 1,324 B |
| 3 | 07:44:44 | **APPROVED** | `review-p5-c10-c11-c15-verify-fix-s24.md:3` | 2,468 B |
| 4 | 08:26:54 | CHANGES_REQUESTED | `review-p5-c10-c11-status-recheck-s24.md` | 3,602 B |
| 5 | 09:06:42 | CHANGES_REQUESTED | `review-p5-c10-c11-status-recheck-fix-s24.md` | 1,873 B |
| 6 | 09:45:45 | CHANGES_REQUESTED | `review-work-p5-c9-c10-c15-status-s24.md` | 2,152 B |
| 7 | 09:53:59 | **APPROVED** | `review-work-p5-c9-c10-c15-status-fix-s24.md:3` | 809 B |
| 8 | 12:54:59 | CHANGES_REQUESTED | `review-work-p5-c10-c15-status-s25.md:3` | 5,545 B |
| 9 | 13:09:18 | CHANGES_REQUESTED | `review-work-p5-c9-c10-c11-c15-recheck-s25.md` | 3,107 B |
| 10 | 13:53:17 | CHANGES_REQUESTED | `review-work-p5-c10-c15-verify-s26.md:3` | 3,708 B |
| 11 | 14:06:43 | CHANGES_REQUESTED | `review-work-p5-c9-c10-c11-c15-recheck-fix-s25.md` | 1,264 B |
| 12 | 14:14:46 | CHANGES_REQUESTED | `review-work-p5-c10-lastline-s26.md:3` | 1,893 B |
| 13 | 14:42:30 | CHANGES_REQUESTED | `review-work-p5-c10-lastline-verify-fix-s26.md:3` | 3,907 B |

**Counts: 3 APPROVED, 10 CHANGES_REQUESTED, 0 BLOCKED.** Newest = #13 (CR); newest APPROVED = #7.
The three newest CRs concern derived reports, not the artifact:

- #13 (14:42:30) targets `work-p5-c10-lastline-verify-fix-s26.md` (10,949 B, `7772f45e…73c5`),
  with 4 required changes: drop the invented seven-field score (`:35`), narrow the "every clause"
  INDEX assertion (`:121–122`), substantiate or narrow the stdout/stderr compliance claim
  (`:84–85`), and carry the prior review's upstream-error qualification (`:8`).
- #12 (14:14:46) targets `work-p5-c10-lastline-s26.md` (7,956 B) and corrects a report that had
  wrongly called the evidence header incomplete.
- #10 (13:53:17) targets `work-p5-c10-c15-verify-s26.md` (4,607 B) with 4 required changes
  (C15 wording exit claim, set-equality command, commit attribution, command inventory).

## 5. What is bound, what is not, and what closure would need

**Bound:** (a) `ev` by path with complete header and a green re-run (`revA :5,18–19`); (b) the C10
PASS restated on reproduced results in two further APPROVED reviews (`revB :3–5`, `revC :10`).

**Not bound:** (c) `ev`'s byte count and SHA-256 — only CR reviews state them; (d) any criterion-10
closure verdict; (e) `idx :20`, which still reads "**PRESENT, INCOMPLETE HEADER** … Untracked; …
Missing tool version/host/UTC header per plan S3" while the live file is tracked with all three
header elements; only its "has command, empty output, exit 0" clause is still accurate; (f) the
s26 C10 documents: `work-p5-c10-lastline-verify-fix-s26.md` is under CR #13,
`work-p5-c10-c15-verify-fix-s26.md` (16,638 B), `work-p5-c10-lastline-fix-s26.md` (2,667 B) and
`work-p5-c10-exit-facts-s26.md` (3,164 B) have no review at all; `work-p5-c10-proof-s26.md`, the
target of an earlier blocked check, still does not exist.

**Closure would need:** a review of the C10 docs that closes #13's four RCs (or a fresh report),
then a criterion-level approval that names `ev` with its size and hash — or an amended `idx :20`
row that records the true tracking/header state — and an explicit statement that the local-only
criterion is certified. Nothing here certifies criterion 10; every verdict quoted is read from the
review's own verdict line.

## 6. Read-only statement

No file other than this report was written inside the repo; no Git mutation, no network call, no
test, build or benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git ls-files`,
`git log -1 --format`, `git status`, `sed`, `nl`, `grep`, `ls` and `date -u`; the criterion grep
was re-run with output redirected to `/tmp` (outside the repo). Caveats: (a) the worktree is
shared, so mtimes and untracked counts are capture-bound; (b) the recorded 2026-12-16T18:45Z run is
accepted as evidenced — the live re-run is a separate observation; (c) the verdict census is
capture-bound at 14:42–14:47Z, and a newer review may appear at any time.
