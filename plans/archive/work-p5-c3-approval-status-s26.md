# P5 criterion 3 — approval status and latest review verdicts (s26)

**Task:** record criterion 3's approval status and its latest review verdicts, with citations.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, test, evidence,
plan, decision, review or fixture file was edited, created, moved or deleted; no Git mutation; no
network call; no test, build or benchmark.
**Capture:** 2026-12-17T14:10:41Z. **Repo:** `/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); tracked tree differs from HEAD only by
` M status.md`; 462 untracked plan/review files.

**Citations.** `exit :N` = `plans/phase5-exit-criteria.md`; `plan :N` =
`plans/phase5-ci-evidence-plan.md`; `INDEX :N` = `phase5-results/INDEX.md`; `map :N` =
`plans/work-p5-evidence-map-s26.md`; `path :N` = `plans/work-p5-exit-path-s26.md`; `ledger :N` =
`plans/work-p5-approvals-ledger-s26.md`; `audit :N` = `plans/work-p5-c3-final-evidence-s24.md`.
Review verdicts are quoted from line 3 of each named review unless stated otherwise.

---

## 0. Bottom line

**Criterion 3 is APPROVED and its evidence approval is *bound*** (one APPROVED review names the exact
final file, its size and its hash). The criterion is **local-only**, so no CI run or artifact is owed
for it (`exit :7`; `plan :26`).

| Question | Answer | Source |
|---|---|---|
| Evidence of record | `phase5-results/c3-native-python-byte-parity-final-s24.txt` — 5,516 B, 73 lines, sha256 `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`, tracked (blob `c26f038`), committed at `dfdef82`, unchanged since | live `stat`/`sha256sum`/`git ls-files`; `audit :12`; `map :44` |
| Recorded result | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` → `exit code: 0`, `11 passed in 1.29s`, `C3-VERDICT=PASS` | evidence file `:61`, `:68`, `:73` |
| Binding approval | **APPROVED**, `review-p5-c3-final-evidence-s24.md:3` (08:06:01Z); it names the final path, `5,516 B` and `sha256 7dbc44e7…` at `:10` | `map :44`; `path :79` |
| Latest C3-scoped verdict | **CHANGES_REQUESTED** at 13:50:53Z on a *hash-bookkeeping* report (`review-work-p5-c3-hash-s26.md:3`), not on the evidence file; the verdict on the evidence chain is unchanged | §4, §5 |
| Newest verdict that touches the approved evidence chain | **APPROVED**, `review-work-p5-c3-parity-verify-s26.md:3` (13:41:22Z), independent rerun 11/11 exit 0 | §4 |
| Open issues | (a) canonical-name mismatch: `INDEX :13`, `plan :26,:56` name the older 4,562 B `c3-native-python-byte-parity.txt`; (b) `work-p5-c3-hash-fix-s26.md` is unreviewed and contains leaked drafting text; (c) the evidence file records one run only | §5, §6 |

**Read the approval as evidence-file approval, not as a blanket pass of the 15 C3-named s23–s26
documents.** Nine of those documents have no review (§6), and the newest C3-scoped review is
CHANGES_REQUESTED on a side report.

---

## 1. The criterion and its proof

- **Text:** "Python/native byte parity and authority/ECC guards pass. Proof:
  `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` exits 0.
  **Local-only.**" (`exit :7`)
- **CI mapping:** declared **Local-only** in the evidence plan; the CI cell that would exercise the
  same test is `parity.yml` → `parity-python`, `USE_RUST=1` only; the plan's optional CI artifact is
  `ci/<run-id>/native-byte-parity-py3<minor>-<os>.log` (`plan :26`).
- **Index row:** `INDEX :13` — "Native/Python byte parity + guards | `c3-native-python-byte-parity.txt`
  \+ `ci/<run-id>/native-byte-parity-py3<minor>-<os>.log` | **PRESENT** | Proper evidence header;
  must pair with c8 red leg."
- **Pairing requirement:** criterion 3 must pair with the criterion-8 red leg (`INDEX :13`); the red
  leg file `phase5-results/c8-red-leg-scratch-venv.txt` (35,134 B) is present (`INDEX :18`). C8's own
  approval status is out of scope for this report.

Because the criterion is local-only, the 5,516 B record plus its header is the form of proof the plan
asks for; a hosted CI log is not a precondition (`plan :26`; `audit :200–206` gap 3).

---

## 2. Evidence lineage (three tracked files, same name family)

| File | Size / lines | SHA-256 | mtime | Tracked | Recorded result | Review status |
|---|---|---|---:|---|---|---|
| `phase5-results/c3-native-python-byte-parity.txt` | 4,562 B / 71 | `e4b223e60651416a420dccf5a3c2b9057361597433a87dbc54233789bf875711` | 03:46:03Z | yes (blob `25637f0`) | historical s23 run | **APPROVED** — `review-p5-c3-rerun-s23.md:3` (03:56:32Z), which names this file at `:5` |
| `phase5-results/c3-native-python-byte-parity-s24.txt` | 2,919 B / 30 | `30b2458797a0b1273d0fa9257989698c20172d88d80b47bf2de4c9b8cdfb5da8` | 06:52:39Z | yes (blob `4e11a73`) | s24 interim | **CHANGES_REQUESTED** — `review-p5-c3-snapshot-evidence-s24.md:3` (06:55:12Z): reproduces, but the native extension did not correspond to the referenced snapshot source |
| **`phase5-results/c3-native-python-byte-parity-final-s24.txt`** | **5,516 B / 73** | **`7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`** | **07:52:14Z** | **yes (blob `c26f038`)** | **exit 0, `11 passed in 1.29s`, `C3-VERDICT=PASS`** | **APPROVED** — `review-p5-c3-final-evidence-s24.md:3` (08:06:01Z), binding |

All three were committed in `dfdef82` (2026-12-17 08:28:07Z) and are unmodified at HEAD. The final
file is the newest run and the one that the C3 audit, the evidence map and the exit-path table treat
as the criterion's evidence (`audit :12`; `map :44`; `path :79`).

**Why the s24 catch-up matters.** The 06:55 CHANGES_REQUESTED review found the native `.so` had been
built at 03:38:16Z, before `memdio-rs/src/lib.rs` / `src/dsp.rs` edits at 04:08Z. The C12 toolchain
fix rebuilt the extension at 07:47:33Z (`sha256 d70bd1e9…`, 9,188,200 B), and the final C3 run at
07:52:14Z used that rebuilt binding; the audit re-verified the hash in four locations (live venv,
final snapshot `native/`, the C3 header, the C12 record) and the snapshot self-check (1,542/1,542
files, manifest `b3944c7e…`, RESULT: PASS) (`audit :12–21`, `:33–40`, `:219–232`; summary in
`review-p5-c3-final-evidence-s24.md:10–24`).

---

## 3. Approval status in detail (what is approved, by whom, how tightly)

**Primary approval — binding on the final file.**

- `plans/review-p5-c3-final-evidence-s24.md` — "**Verdict: APPROVED.** The audit's central claims were
  all re-verified live and read-only: the C3 evidence file's identity, the snapshot verifier results,
  the native-hash pairing across four locations, the build-input hash sets, and the recorded run
  result." (`:3`)
- Binding facts: at `:10` the review states
  "`c3-native-python-byte-parity-final-s24.txt`: sha256 `7dbc44e7…`, 5,516 B, mtime 07:52:14Z —
  matches the report's table exactly." At `:40` it confirms
  "`VERIFY SUMMARY: run 1: exit code 0; output_bytes=793; C3-VERDICT=PASS`."
- What it approves: the *audit document* `plans/work-p5-c3-final-evidence-s24.md`, whose verdict is
  "**C3 PASS (local-only), against the rebuilt native binding and the final frozen snapshot**"
  (`audit :6`), with five **non-blocking** provenance gaps declared at `audit :176–216`.
- The approval is recorded as current in the approvals ledger (`ledger :91`, row 23, `fix2 +
  independent`), but the ledger itself is **CHANGES_REQUESTED** (`review-work-p5-approvals-ledger-s26.md:3`,
  four required changes about mtime-based "current" inference); the ledger therefore corroborates the
  review's existence, not its binding force. The binding claim rests on the review text above.

**Secondary approval — adjacent, not a second binding of the evidence file.**

- `plans/review-work-p5-c3-pairing-recheck-fix-s24.md` — "**Verdict: APPROVED.** Both required changes
  in `plans/review-p5-c3-pairing-recheck-s24.md` are closed, and the retained pairing claims reproduce
  read-only." (`:3`; `ledger :112`, row 44, 09:02:45Z)
- It verifies the corrected nested-file command (9/9 MATCH), the manifest structure (523,936 B,
  `b3944c7e…`), and the native `.so` pairing. **It does not name
  `c3-native-python-byte-parity-final-s24.txt`** — a full-text grep finds no occurrence.
- Therefore `map :44` and `path :79` ("APPROVED, **bound** … strongest binding in the set") are
  accurate, but their "second" review is a pairing verification, not a second binding of the evidence
  file. The binding is one review deep, and that review's object is the audit, not the raw capture.

**Superseded CHANGES_REQUESTED verdicts (do not read as current rejection).**

- `review-p5-c3-snapshot-evidence-s24.md:3` (06:55:12Z) rejected the *pre-rebuild* snapshot evidence;
  the rebuild and the 07:52 final run closed that finding (§2).
- `review-p5-c3-pairing-recheck-s24.md:3` (08:45:16Z) rejected `work-p5-c3-pairing-recheck-s24.md`
  (nested-file glob bug and manifest-structure error); its fix was APPROVED at 09:02:45Z, and the
  reviewer re-executed the corrected command (`review-work-p5-c3-pairing-recheck-fix-s24.md:7–9`).

---

## 4. Review census (all C3-scoped reviews, chronological)

| # | Review | Time (UTC) | Verdict | Target | Names the 5,516 B evidence file? |
|---:|---|---|---|---|---|
| 1 | `review-p5-c3-rerun-s23.md` | 03:56:32 | **APPROVED** | `work-p5-c3-rerun-s23.md` + the 4,562 B `.txt` | no (names the older `.txt`, `:5`) |
| 2 | `review-p5-c3-snapshot-evidence-s24.md` | 06:55:12 | **CHANGES_REQUESTED** | `work-p5-c3-snapshot-evidence-s24.md` | no |
| 3 | `review-p5-c3-final-evidence-s24.md` | 08:06:01 | **APPROVED** | `work-p5-c3-final-evidence-s24.md` (audit) | **yes** — path, 5,516 B, `7dbc44e7…` (`:10`) |
| 4 | `review-p5-c3-pairing-recheck-s24.md` | 08:45:16 | **CHANGES_REQUESTED** | `work-p5-c3-pairing-recheck-s24.md` | no |
| 5 | `review-work-p5-c3-pairing-recheck-fix-s24.md` | 09:02:45 | **APPROVED** | `work-p5-c3-pairing-recheck-fix-s24.md` | no |
| 6 | `review-work-p5-c3-parity-verify-s26.md` | 13:41:22 | **APPROVED** | `work-p5-c3-parity-verify-s26.md` (s26 rerun) | no (approves the s26 rerun, not the capture) |
| 7 | `review-work-p5-c3-hash-s26.md` | 13:50:53 | **CHANGES_REQUESTED** | `work-p5-c3-hash-s26.md` (hash bookkeeping) | no (names the 4,562 B `.txt` as canonical) |

Tally: **4 APPROVED, 3 CHANGES_REQUESTED**. All seven review existing files; no review file is
missing for a reviewed target. `map :137–139` notes that most C3-adjacent CR verdicts review
recheck/report artifacts rather than the evidence file; that holds here for #2, #4 and #7.

**Newest verdict that bears on the criterion outcome:** #6 (13:41:22Z, APPROVED) — an independent
rerun of the criterion command at HEAD `e1b9066`, `exit 0`, "all 11 tests passed, zero skipped"
(`review-work-p5-c3-parity-verify-s26.md:7–11`). **Newest C3-scoped verdict overall:** #7
(13:50:53Z, CHANGES_REQUESTED), whose two required changes are about which file is the evidence
artifact and the test module's exact size — bookkeeping, not the pass/fail of the run.

---

## 5. What the latest verdicts leave open

1. **Canonical-name mismatch (open, procedural).** `INDEX :13`, `plan :26` and `plan :56` name
   `c3-native-python-byte-parity.txt` (the 4,562 B s23 file) and add a CI log path; the newest
   approved run is the 5,516 B `…-final-s24.txt`. Review #7 requires the 4,562 B file to be hashed as
   "the actual C3 evidence artifact" (`review-work-p5-c3-hash-s26.md:7–9`). Both files are tracked and
   each has an APPROVED review (#1 for the `.txt`, #3 for the final file), so no record says the other
   is void. This is a naming/indexing inconsistency in the corpus, not evidence that the criterion
   failed.
2. **Fix of #7 is unreviewed and defective.** `work-p5-c3-hash-fix-s26.md` (41 L) supplies the right
   4,562 B / `e4b223e6…` values and the 17,529 B test-module size, but §1 contains leaked drafting
   text ("`… la de 3 la` (Wrong format, I should use the hex)") before the corrected hex
   (`:14–16`). No review of this fix exists. Treat it as draft.
3. **One recorded run.** The final file records run 1 only (`audit :200–206`, gap 3); s25 and s26
   reruns are separate reports, and the s26 one is APPROVED with an independent rerun (11/11, exit 0).
   Nothing in the criterion demands a second run inside the capture.
4. **Approval depth.** As in §3: binding = one review, whose object is the audit; the audit's own five
   gaps (evidence file outside the snapshot, raw build log absent from the snapshot, single run,
   local-only scope, post-capture tree drift) are declared non-blocking and were accepted by that
   review.
5. **No withdrawal.** No review after 08:06:01Z changes the verdict on the 5,516 B file; #5 approves a
   different document, #6 approves a rerun report, #7 reviews a bookkeeping report. `path :79`'s
   "None required for evidence" for C3 matches this reading.

---

## 6. C3-named work documents without a review (scope boundary)

Of the 15 `plans/work-p5-c3-*.md` documents, only six have a C3-scoped review of that exact name
(`rerun-s23`, `snapshot-evidence-s24`, `final-evidence-s24`, `pairing-recheck-s24`, its `fix`, and
`parity-verify-s26`) plus `hash-s26` (reviewed, CR). **No review exists** for
`work-p5-c3-files-s26.md`, `work-p5-c3-hash-fix-s26.md`, `work-p5-c3-native-parity-s25.md`,
`work-p5-c3-native-test-s26.md`, `work-p5-c3-parity-test-s26.md`,
`work-p5-c3-snapshot-pairing-s26.md`, `work-p5-c3-snapshot-rebuild-s24.md`,
`work-p5-c3-test-lines-s26.md`. Their claims are therefore unapproved material — including the
"436 lines / 17,529 bytes" test-module figure (`work-p5-c3-test-lines-s26.md`), which reproduces
against live `stat` but carries no verdict.

The evidence map's C3 row and the exit-path's C3 row are themselves s26 artifacts; `map :136–139`
records that s25/s26 recheck reports are not themselves approved, and the map predates reviews #6 and
#7 (written 13:22Z), so its "latest C3 verdict" column is stale on chronology but not on the binding
fact.

---

## 7. Read-only statement and caveats

No file other than this report was written; no Git mutation, no network call, no test execution, no
build, no benchmark. Sizes and hashes were read with `stat`, `sha256sum`, `git ls-files` and
`git log`; verdicts were read from the review files' line 3.

Caveats: (a) mtimes and file sets are point-in-time on a shared worktree with 462 untracked files that
other sessions keep writing; (b) the approvals ledger is CHANGES_REQUESTED and its "current" labels
are mtime reconstructions, so only the review text is used here as the binding evidence; (c) "bound"
in `map :44` / `path :79` is accurate for one review, and this report records that #5 does not name
the evidence file; (d) this report does not re-adjudicate the criterion, re-run the test, or opine on
whether a CI log should also be captured for C3 — it records approval status only.
