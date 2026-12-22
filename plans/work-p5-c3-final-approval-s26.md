# P5-C3-FINAL-APPROVAL-S26 — C3 final approval bindings and latest review verdicts

**Task:** Summarize criterion 3's final approval bindings and its latest review verdicts, with
citations.
**Mode:** READ-ONLY. Only this report file was written. No source, test, evidence, review, plan,
decision, ledger, index or fixture file was edited; no Git mutation; no network call; no test,
build or benchmark; the criterion command was not re-run.
**Capture:** 2026-12-17T14:39–14:42Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity`
· HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Only tracked change is the
pre-existing ` M status.md`.

**Citations.** `exit :N` = `plans/phase5-exit-criteria.md`; `plan :N` =
`plans/phase5-ci-evidence-plan.md`; `INDEX :N` = `phase5-results/INDEX.md`; `map :N` =
`plans/work-p5-evidence-map-s26.md`; `path :N` = `plans/work-p5-exit-path-s26.md`; `ledger :N` =
`plans/work-p5-approvals-ledger-s26.md`; `audit :N` = `plans/work-p5-c3-final-evidence-s24.md`;
`fin :N` = `phase5-results/c3-native-python-byte-parity-final-s24.txt`. Review verdicts are read
from line 3 of the named review unless another line is stated.

---

## 0. Bottom line

**Criterion 3 is APPROVED, local-only, and its evidence approval is bound by one review.**
`plans/review-p5-c3-final-evidence-s24.md` (APPROVED, 08:06:01Z) names the exact final file, its
size and hash at `:10`; it approves the audit `plans/work-p5-c3-final-evidence-s24.md`, whose own
verdict is C3 PASS (local-only) (`audit :6`). No review after 08:06:01Z withdraws that verdict.

| Question | Answer | Citation |
|---|---|---|
| Evidence of record | `phase5-results/c3-native-python-byte-parity-final-s24.txt` — **5,516 B / 73 L**, sha256 `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`, tracked blob `c26f038`, commit `dfdef82`, mtime `07:52:14.896Z` | live `stat`/`wc`/`sha256sum`/`git ls-files`; `audit :14`; `map :44`; `path :79` |
| Recorded result | `MEMDIO_PARITY_REQUIRE=1 … pytest -q tests/test_native_python_byte_parity.py` → `exit code: 0`, `11 passed in 1.29s`, `RUN 1` only, `run 1: exit code 0; output_bytes=793`, `C3-VERDICT=PASS` | `fin :51,:55,:61,:68,:72,:73` |
| Criterion scope | **Local-only**; no hosted CI run/artifact owed | `exit :7`; `plan :26` |
| Binding approval | **APPROVED** — `review-p5-c3-final-evidence-s24.md :3` (mtime 08:06:01.681Z); binds path, `5,516 B`, `7dbc44e7…` at `:10` | §2 |
| Latest C3-scoped verdict | **CHANGES_REQUESTED** — `review-work-p5-c3-hash-s26.md :3` (13:50:53.535Z), on the hash-bookkeeping report `work-p5-c3-hash-s26.md`; 2 required changes (`:7`, `:8`), not a rejection of the evidence | §4 |
| Latest verdict on the run/evidence chain | **APPROVED** — `review-work-p5-c3-parity-verify-s26.md :3` (13:41:22.402Z), independent rerun at `e1b9066` exit 0, 11/11 passed, zero skipped (`:9`); approves the s26 rerun report only | §3, §4 |
| Latest review naming the final C3 file | `review-work-p5-c123-recheck-s26.md :3` **APPROVED** (13:32:25.588Z), names it with 5,516 B / `7dbc44e7…6ce75` at `:12`; scope = the C1/C2/C3 recheck report | §3 |
| Open issues | (a) canonical-name mismatch (`INDEX :13`, `plan :26,:56` name the 4,562 B s23 file); (b) `work-p5-c3-hash-fix-s26.md` unreviewed with leaked drafting text; (c) one recorded run; (d) newer s26 C3 docs unreviewed | §5 |

**Live review state (14:41Z):** 7 C3-scoped reviews exist — **4 APPROVED, 3 CHANGES_REQUESTED**;
newest is 13:50:53Z (CR on bookkeeping). No C3 review is newer than 13:50:53Z. Nineteen
`plans/work-p5-c3-*.md` documents exist live: 7 reviewed (the census in §4), **12 unreviewed**.

---

## 1. Criterion 3 and evidence-of-record identity

- **Criterion text** (`exit :7`): "3. **Python/native byte parity and authority/ECC guards pass.**
  Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` exits 0.
  **Local-only.**"
- **Plan row** (`plan :26`): declares **Local-only**; optional CI cell `parity.yml` →
  `parity-python`, `USE_RUST=1` only; names `c3-native-python-byte-parity.txt` plus CI artifact
  `ci/<run-id>/native-byte-parity-py3<minor>-<os>.log`. The plan's naming summary (`plan :56`)
  likewise lists `c3-native-python-byte-parity.txt`.
- **Index row** (`INDEX :13`): "Native/Python byte parity + guards | `c3-native-python-byte-parity.txt`
  \+ `ci/<run-id>/native-byte-parity-py3<minor>-<os>.log` | **PRESENT** | Proper evidence header;
  must pair with c8 red leg." `INDEX :18` records the paired red-leg file
  `phase5-results/c8-red-leg-scratch-venv.txt` PRESENT. (C8's own approval state is out of scope
  here.)

**The three tracked C3 evidence files (live identity):**

| File | Lines / size | SHA-256 | mtime (UTC) | Git | Review association |
|---|---|---|---:|---|---|
| `phase5-results/c3-native-python-byte-parity.txt` | 71 L / 4,562 B | `e4b223e60651416a420dccf5a3c2b9057361597433a87dbc54233789bf875711` | 03:46:03.854Z | tracked, blob `25637f0`, `dfdef82` | APPROVED — `review-p5-c3-rerun-s23.md :3` (03:56:32Z), which reviews this file and `work-p5-c3-rerun-s23.md` (`:5–6`) |
| `phase5-results/c3-native-python-byte-parity-s24.txt` | 30 L / 2,919 B | `30b2458797a0b1273d0fa9257989698c20172d88d80b47bf2de4c9b8cdfb5da8` | 06:52:39.533Z | tracked, blob `4e11a73`, `dfdef82` | CHANGES_REQUESTED — `review-p5-c3-snapshot-evidence-s24.md :3` (06:55:12Z); superseded by the rebuild (§3) |
| **`phase5-results/c3-native-python-byte-parity-final-s24.txt`** | **73 L / 5,516 B** | **`7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`** | **07:52:14.896Z** | **tracked, blob `c26f038`, `dfdef82`** | **APPROVED — `review-p5-c3-final-evidence-s24.md :3` (08:06:01Z), names it at `:10`** |

All three are tracked, unmodified at HEAD `e1b9066`, and committed in `dfdef82` (2026-12-17
08:28:07Z).

**Why the final file is the evidence of record:** the 06:55:12Z review rejected the pre-rebuild
snapshot (`review-p5-c3-snapshot-evidence-s24.md :3`, required change `:7`: resolve the
native-binary/source mismatch). The C12 toolchain fix rebuilt the extension at 07:47:33Z (sha256
`d70bd1e9…`, 9,188,200 B; `fin :17–19`), and the final C3 run at 07:52:13–14Z used that rebuilt
binding (`fin :59–61`). The audit records the native hash as identical in four locations (live
venv, final snapshot `native/`, the C3 header line 17, the C12 record) and the snapshot
self-check PASS (`audit :12–25`, `:29–66`; summary `review-p5-c3-final-evidence-s24.md :17–26`).

Final-file markers verified live: `# HEAD: 64fae9be…` (`fin :4`), header capture UTC
`2026-12-17T07:52:14Z` (`fin :7`), single `RUN 1` (`fin :55`), `exit code: 0` (`fin :61`),
`11 passed in 1.29s` (`fin :68`), `VERIFY SUMMARY: run 1: exit code 0; output_bytes=793` (`fin
:71–72`), `C3-VERDICT=PASS` (`fin :73`).

---

## 2. The final approval binding

**Binding review:** `plans/review-p5-c3-final-evidence-s24.md` (72 L, 4,437 B, mtime
2026-12-17T08:06:01.681Z).

- **Verdict** (`:3–6`): "**Verdict: APPROVED.** The audit's central claims were all re-verified live
  and read-only: the C3 evidence file's identity, the snapshot verifier results, the native-hash
  pairing across four locations, the build-input hash sets, and the recorded run result. Its five
  self-declared gaps are honest, and one minor enrichment is noted below."
- **Binding identity facts** (`:10`): "`c3-native-python-byte-parity-final-s24.txt`: sha256
  `7dbc44e7…`, 5,516 B, mtime 07:52:14Z — matches the report's table exactly."
- **Run result confirmed** (`:38–40`): "Evidence file carries `RUN 1` with the exact command, cwd,
  `MEMDIO_PARITY_REQUIRE=1`, UTC 07:52:13→14Z, **exit code 0**, verbatim merged output ending
  `11 passed in 1.29s`, and `VERIFY SUMMARY: run 1: exit code 0; output_bytes=793;
  C3-VERDICT=PASS`."
- **Five gaps accepted as honest** (`:43–52`): evidence written after snapshot capture; raw build
  log absent from snapshot; single recorded run (`grep ^RUN = 1`); local-only scope; live drift
  (2 files at report time). Two non-blocking notes follow at `:54–69` (gitignore `*.log` root
  cause for gap 2; drift count is time-bound).
- **What is approved:** the audit document `plans/work-p5-c3-final-evidence-s24.md` (240 L,
  11,976 B, mtime 07:58:35.644Z), whose verdict `:6` is "**C3 PASS (local-only), against the rebuilt
  native binding and the final frozen snapshot.** Non-blocking provenance gaps are listed in §6."
  The five numbered gaps sit at `audit :176–200` (1 `:178–181`; 2 `:183–188`; 3 `:190–193`; 4
  `:195–196`; 5 `:198–200`); the acceptance statement is `audit :204–216`, with
  `C3-VERDICT=PASS` at `:206`.

**Corroborating status rows (secondary, not the binding text):**

- `map :44`: "APPROVED — `review-p5-c3-final-evidence-s24.md:3` (08:06), second
  `review-work-p5-c3-pairing-recheck-fix-s24.md:3` (09:02) | **bound** (names path, size, hash) |
  `review-work-p5-c3-pairing-recheck-fix-s24.md:3` — APPROVED (09:02)". The map was written
  13:22:55Z, so its "latest verdict" column predates reviews #6 and #7 (§4).
- `path :79` (mtime 14:02:17Z): "PASS (local): `phase5-results/c3-native-python-byte-parity-final-s24.txt`
  5,516 B, 11 passed; s25 11/11 | APPROVED, **bound** (names path, size and hash) — strongest
  binding in the set | None required for evidence; optionally review s25/s26 recheck reports
  (several s26 C3 reports are CR)".
- `ledger :91` row 23 (`review-p5-c3-final-evidence-s24`, 08:06:01Z, target 07:58:35Z,
  `fix2 + independent`, current) and `ledger :112` row 44
  (`review-work-p5-c3-pairing-recheck-fix-s24`, 09:02:45Z, target 08:54:55Z, `fix2 + independent`,
  current). The ledger itself (mtime 13:10:25Z) is **CHANGES_REQUESTED** —
  `review-work-p5-approvals-ledger-s26.md :3` (14:00:22Z, four required changes at `:7–10`), so it
  corroborates the reviews' existence, not their binding force. The binding claim rests on the
  review text quoted above.

**Depth of the binding:** one review deep, and its object is the audit (which itself certifies the
final capture); the "second" review at `map :44` / `path :79` is a pairing recheck that does not
name the evidence file (§3).

---

## 3. Secondary and adjacent approvals (not second bindings)

| Review | Time (UTC) | Verdict | Scope and key facts | Names the final C3 evidence file? |
|---|---:|---|---|---|
| `review-work-p5-c3-pairing-recheck-fix-s24.md` | 09:02:45.906 | **APPROVED** (`:3`) | Both required changes from `review-p5-c3-pairing-recheck-s24.md` closed; corrected nested command re-executed → 9/9 MATCH (`:7`); manifest 523,936 B `b3944c7e…` structure corrected (`:8`); live/snapshot `.so` pairing `d70bd1e9…` 9,188,200 B, Build ID `142fc95a…` (`:9`) | **No** — no occurrence of `c3-native-python-byte-parity-final-s24` or `c3-native` in the file |
| `review-work-p5-c3-parity-verify-s26.md` | 13:41:22.402 | **APPROVED** (`:3`) | Approves `plans/work-p5-c3-parity-verify-s26.md`; independently ran `MEMDIO_PARITY_REQUIRE=1 uv run pytest tests/test_native_python_byte_parity.py -v`: exit 0, all 11 tests passed, zero skipped (`:9`); `uv run` used the project venv (`:10`); "No required changes." (`:14`) | **No** — approves the s26 rerun report; no final-file name in the review |
| `review-work-p5-c123-recheck-s26.md` | 13:32:25.588 | **APPROVED** (`:3`) | Cross-criterion recheck of `work-p5-c123-recheck-s26.md` (`:8`); independently confirms `c3-native-python-byte-parity-final-s24.txt` 5,516 B `7dbc44e7…6ce75` (`:12`) and C3 inputs `test_native_python_byte_parity.py` `1b7c3a75…`, `_parity_native.py` `01aacb2c…`, native `.so` `d70bd1e9…` 9,188,200 B (`:18`); scope discipline noted (`:19`) | **Yes** (`:12`), but it approves the C1/C2/C3 recheck report, not C3 evidence |
| `review-p5-c3-rerun-s23.md` | 03:56:32 | **APPROVED** (`:3`) | Reviews `phase5-results/c3-native-python-byte-parity.txt` and `plans/work-p5-c3-rerun-s23.md` (`:5–7`) — the **older 4,562 B** s23 capture | No (binds the old `.txt`) |

**Superseded CHANGES_REQUESTED verdicts (not current rejection):**

- `review-p5-c3-snapshot-evidence-s24.md` (06:55:12Z, **CHANGES REQUESTED**, `:3`): the evidence
  did not establish parity against the native extension built from the source snapshot; required
  change `:7` to resolve the native-binary/source mismatch. Closed by the 07:47:33Z rebuild and
  the 07:52:14Z final run (§1).
- `review-p5-c3-pairing-recheck-s24.md` (08:45:16Z, **CHANGES_REQUESTED**, `:3`): two required
  changes — the embedded command dropped `src/`/`tests/` (`:15`) and the manifest `contents`
  structure was misdescribed (`:17`); both fixed and APPROVED at 09:02:45Z (`review-work-p5-c3-pairing-recheck-fix-s24.md :3`).

Adjacent mention only: `review-p5-c10-c11-status-recheck-fix-s24.md` (09:06:42Z, CHANGES_REQUESTED)
quotes `c3-native-python-byte-parity-final-s24.txt` while reviewing a C10/C11 status report — not
a C3 evidence review.

---

## 4. C3-scoped review census and latest verdicts (live)

| # | Review file | mtime (UTC) | Verdict (line) | Target | Names the 5,516 B final file? |
|---:|---|---:|---|---|---|
| 1 | `review-p5-c3-rerun-s23.md` | 03:56:32 | **APPROVED** (`:3`) | `work-p5-c3-rerun-s23.md` + `c3-native-python-byte-parity.txt` | no (older `.txt`, `:5`) |
| 2 | `review-p5-c3-snapshot-evidence-s24.md` | 06:55:12 | **CHANGES_REQUESTED** (`:3`, "CHANGES REQUESTED") | `work-p5-c3-snapshot-evidence-s24.md` | no |
| 3 | `review-p5-c3-final-evidence-s24.md` | 08:06:01 | **APPROVED** (`:3`) | `work-p5-c3-final-evidence-s24.md` (audit) | **yes** — path, 5,516 B, `7dbc44e7…` (`:10`) |
| 4 | `review-p5-c3-pairing-recheck-s24.md` | 08:45:16 | **CHANGES_REQUESTED** (`:3`) | `work-p5-c3-pairing-recheck-s24.md` | no |
| 5 | `review-work-p5-c3-pairing-recheck-fix-s24.md` | 09:02:45 | **APPROVED** (`:3`) | `work-p5-c3-pairing-recheck-fix-s24.md` | no |
| 6 | `review-work-p5-c3-parity-verify-s26.md` | 13:41:22 | **APPROVED** (`:3`) | `work-p5-c3-parity-verify-s26.md` | no |
| 7 | `review-work-p5-c3-hash-s26.md` | 13:50:53 | **CHANGES_REQUESTED** (`:3`) | `work-p5-c3-hash-s26.md` | no (directs the 4,562 B `.txt` as canonical, `:7`) |

**Tally: 4 APPROVED (#1, #3, #5, #6), 3 CHANGES_REQUESTED (#2, #4, #7).** All seven review
files exist; all seven target reports exist.

**Latest verdict details:**

- **#7 (newest C3-scoped, 13:50:53.535Z, CHANGES_REQUESTED)** —
  `review-work-p5-c3-hash-s26.md` has two required changes, both on
  `plans/work-p5-c3-hash-s26.md`:
  1. `:7` "Hash the actual C3 evidence artifact." — the report mislabels the test module as the
     evidence file; the review points to `plan :26` and `INDEX :13` naming
     `phase5-results/c3-native-python-byte-parity.txt` and requires its path, exact size
     **4,562 bytes** and SHA-256
     **`e4b223e60651416a420dccf5a3c2b9057361597433a87dbc54233789bf875711`**.
  2. `:8` "Correct the separate test-module size." — exact size **17,529 bytes**, not 18,432;
     label the test module separately from run evidence.
  Verified section (`:12`): test module SHA-256
  `1b7c3a75a83a040336c0e338c23a4f23bebd5a000b6c19145c21db44e8205379`, permissions 0644, December
  16 18:55 UTC mtime, and criterion command match live files. Neither change questions the
  pass/fail of the recorded run; this is bookkeeping.
- **#6 (latest evidence-chain verdict, 13:41:22.402Z, APPROVED)** —
  `review-work-p5-c3-parity-verify-s26.md`: independent rerun at HEAD `e1b9066` produced exit 0,
  all 11 tests passed, zero skipped, with the pytest-asyncio deprecation warning (`:9`); no
  required changes (`:14`). It approves `work-p5-c3-parity-verify-s26.md`
  (13:01:44.071Z) whose comparison table records exit 0, 11/11 passed, gate enforced, warning
  present (`work-p5-c3-parity-verify-s26.md :12–26`).
- **Map chronology note:** `map :136–139` states that of the 16 newest criterion-scoped reviews, 2
  are APPROVED (C3, C6) and 14 CHANGES_REQUESTED, and that those CRs review s25/s26 recheck
  reports rather than evidence files. That holds for #2, #4 and #7. The map (mtime 13:22:55Z)
  predates #6 and #7, so its per-row "latest verdict" column (#5) is chronologically stale but its
  binding statement remains accurate.

---

## 5. What the latest state leaves open (procedural, not a withdrawal)

1. **Canonical-name mismatch.** `INDEX :13`, `plan :26` and `plan :56` name the older 4,562 B
   `c3-native-python-byte-parity.txt`; the newest approved capture is the 5,516 B
   `c3-native-python-byte-parity-final-s24.txt`. #7 `:7` explicitly asks for the 4,562 B file to
   be hashed as "the actual C3 evidence artifact". Both files are tracked and each has an APPROVED
   review (#1 for the `.txt`, #3 for the final file); no record declares the other void. This is a
   naming/indexing inconsistency, not evidence that criterion 3 failed.
2. **Fix of #7 is unreviewed and defective.** `plans/work-p5-c3-hash-fix-s26.md` (14:04:54Z,
   41 L, 2,045 B) supplies the right 4,562 B / `e4b223e6…` values (`:16`, `:35`) and the 17,529 B
   test-module size (`:26`, `:36`), but `:13–14` contains leaked drafting text ("… `e4b223e6… la de
   3 la` (Wrong format, I should use the hex)" / "Wait, let me re-verify the hash from the shell
   output…"). No review of this fix exists. Treat as draft.
3. **Test module live facts.** `tests/test_native_python_byte_parity.py`: 436 L, 17,529 B, sha256
   `1b7c3a75a83a040336c0e338c23a4f23bebd5a000b6c19145c21db44e8205379`, mtime 2026-12-16
   18:55:18.595Z, no diff from HEAD; exactly 11 top-level `def test_` functions at lines
   247, 257, 271, 284, 300, 322, 344, 364, 379, 405, 420. (Unreviewed
   `work-p5-c3-test-count-s26.md :118` says "425 lines (file size)" — live is 436 lines; noted as
   an unreviewed discrepancy, not affecting any binding.)
4. **One recorded run.** The final file has only `RUN 1` (`fin :55`); `audit :190–193` gap 3 and
   `review-p5-c3-final-evidence-s24.md :49` accept this because criterion 3 is local-only. The s25
   and s26 reruns are separate reports; the s26 one has an APPROVED independent rerun (#6).
5. **Approval depth and no withdrawal.** Binding = one review, whose object is the audit; the
   audit's five gaps were accepted non-blocking. #5 approves a pairing fix, #6 a rerun report, #7
   a hash-bookkeeping report — none names the final evidence file or changes its verdict.
   `path :79`'s "None required for evidence" matches this.
6. **Newer C3-named s26 documents are unreviewed.** Live at 14:41Z there are 19
   `plans/work-p5-c3-*.md` files; the 15 that existed when
   `plans/work-p5-c3-approval-status-s26.md` was written (14:12:25Z; that report excluded itself)
   plus `work-p5-c3-approval-status-s26.md` itself, `work-p5-c3-test-count-s26.md` (14:26:03Z,
   229 L), `work-p5-c3-approval-status-check-s26.md` (14:35:04Z, 37 L) and
   `work-p5-c3-native-facts-s26.md` (14:36:44Z, 97 L). Only the 7 census targets have reviews;
   the other 12, plus `plans/work-p5-ev-c3-identity-s26.md` (14:38:00Z, 17 L, outside the
   `work-p5-c3-*` prefix), have none. Their claims are unapproved material.

---

## 6. Live citation check and read-only statement

Verified against live files during this capture: `exit :7`; `plan :26,:56`; `INDEX :13,:18`;
`map :44,:136–139`; `path :79`; `ledger :91,:112` and its review `:3`; audit `:6,:176–200,:204–216`;
final evidence `:4,:7,:17–19,:51,:55,:61,:68,:71–73`; old evidence `:15,:59`; test module 436 L /
17,529 B / `1b7c3a75…` / 11 `def test_` lines; all review mtimes and line-3 verdicts in §4; and the
absence of the final-file name from reviews #5 and #6. Sizes/hashes used `stat`, `wc`, `sha256sum`,
`git ls-files`, `git log`, `git rev-parse`, `git diff`; text used `sed`, `nl`, `grep`, `ls`.

Only `plans/work-p5-c3-final-approval-s26.md` was written. No source, test, evidence, review,
plan, decision, ledger, index or fixture file was modified; no Git-mutating command, test, build,
benchmark, probe or network call was performed; the criterion command was not re-executed. The
only tracked working-tree change observed remains the pre-existing ` M status.md`. All states are
point-in-time observations on a shared worktree at 2026-12-17T14:39–14:42Z UTC. This report
summarizes recorded approval bindings and verdicts; it approves nothing new and does not
re-adjudicate criterion 3.
