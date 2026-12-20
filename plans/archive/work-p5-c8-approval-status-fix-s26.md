# P5 criterion 8 — approval status and latest review verdicts (s26, revised fix)

**Task:** record criterion 8's approval status and its latest review verdicts, with citations.
**Revision:** revised from `plans/work-p5-c8-approval-status-s26.md` per the four minor documentation
defects in `plans/work-p5-c8-latest-facts-s26.md` (D1–D4): (D1) conclusion quote line corrected
`:36` → `:59`; (D2) "two required changes" corrected to **one required change + one Minor item**;
(D3) red-leg header range and tool-version line citations corrected (`:1–30`; Python `:26`, pytest
`:28`); (D4) the s26 report count is time-scoped. No substantive verdict or evidence identity changed.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, test, evidence,
plan, decision, review or fixture file was edited, created, moved or deleted; no Git mutation; no
network call; no test, build or benchmark.
**Capture:** original 2026-12-17T14:16–14:24Z; revised 2026-12-17T14:51Z. **Repo:**
`/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); tracked tree differs from HEAD only by
` M status.md`; untracked plan/review files are numerous and the count is volatile on this shared
worktree.

**Citations.** `exit :N` = `plans/phase5-exit-criteria.md`; `plan :N` =
`plans/phase5-ci-evidence-plan.md`; `INDEX :N` = `phase5-results/INDEX.md`; `map :N` =
`plans/work-p5-evidence-map-s26.md`; `path :N` = `plans/work-p5-exit-path-s26.md`; `fix4 :N` =
`plans/work-p5-c8-ready-check-fix4-s24.md`. Verdicts are quoted from line 3 of each review.

---

## 0. Bottom line

**Criterion 8 is APPROVED and bound — twice over: the execution evidence by an APPROVED s23 review
that independently reproduced both legs, and both files' identity (path + size + SHA-256) by an
APPROVED s26 inventory review at 14:10:06Z.** The red leg fails for the right reason (native
extension absent, `NativeExtensionRequired`, exit 1) and the paired green run passes (81 passed,
exit 0).

| Question | Answer | Source |
|---|---|---|
| Criterion | "Native-required gate fails when native extension is absent. Proof: run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv without the built wheel; require nonzero exit and retain the result alongside the successful native run. **Local-only.**" | `exit :12` |
| Evidence — red leg | `phase5-results/c8-red-leg-scratch-venv.txt` — 35,134 B, 634 lines, sha256 `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`, mtime 03:45:28Z, tracked (committed `dfdef82`) | live `stat`/`sha256sum`; `map :49`, `:91–94` |
| Evidence — green run | `phase5-results/c8-native-green-run.txt` — 1,212 B, 11 lines, sha256 `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f`, mtime 03:35:21Z, tracked | live; `map :49`, `:94–95` |
| Recorded result | red: `red_full_rc=1`, `red_single_rc=1`, `neg_rc=0`, `green_rc=0`; `grep_PASS … NativeExtensionRequired`, `… compiled memdio_rs_native extension not found`, `… ERROR at setup of test_zlib_stream_c0_c5`; `forbidden_ABSENT` for all four logs | evidence `:617–633` |
| Execution approval | **APPROVED**, `review-p5-c8-rerun-s23.md:3` (03:59:19Z): scope = both evidence files; independent reproduction; "Criterion 8 and review item 7 are fully satisfied by the evidence" (`:59`) | §3 |
| Identity binding (path + size + hash, both files) | **APPROVED**, `review-work-p5-c8-files-s26.md:3` (14:10:06Z), table with 1,212 B / `49e12730…` and 35,134 B / `c2c29cfb…`; it states it verifies "existence/size/hash claims only; it does not independently rerun or certify the historical test execution" | §3 |
| Readiness approval | **APPROVED**, `review-p5-c8-ready-check-fix4-s24.md:3` (07:52:30Z), on `plans/work-p5-c8-ready-check-fix4-s24.md`; names the red-leg path (`fix4 :32`) | §3 |
| Latest C8-scoped verdict | **APPROVED** (14:10:06Z, inventory/identity); the previous verdict was **CHANGES_REQUESTED** (13:08:58Z) on the s25 status report | §4 |
| Open items | s25 status line still CR (its fix `work-p5-c8-status-fix2-s25.md`, 14:00Z, is unreviewed); the approved s24 doc itself retains "criterion 8 is not certified" (`fix4` §5); green-run header lacks Version/Host lines; at the 14:14Z capture 11 of 12 s26 C8 reports were unreviewed (count volatile: 17 `work-p5-c8-*-s26.md` at 14:51Z, still only `files-s26` reviewed) | §5, §6 |

**Reading:** the criterion's *proof condition* is met and approved. What remains are documentation
qualifiers and an unreviewed s25 successor, not a missing or rejected evidence requirement.

---

## 1. The criterion and its proof form

- **Text:** see §0; **Local-only** (`exit :12`). The proof has two coupled parts: a scratch venv
  without the built wheel must make the gate fail with a nonzero exit, **and** that red result must
  be retained alongside the successful native run.
- **Plan row:** "Native-required gate fails without wheel (scratch venv, nonzero exit) … **Local-only**
  (needs a host without the wheel; CI always has one)" — evidence `c8-red-leg-scratch-venv.txt` "must
  show the pytest failure reason (native import absent) **and** exit ≠ 0; paired with c3 as the plan
  requires" (`plan :31`).
- **Index row:** `INDEX :18` — "Red leg without wheel | `c8-red-leg-scratch-venv.txt` | **PRESENT** |
  Native-import failure AND exit ≠ 0; paired with c3 as the plan requires. Proper evidence header."
- **CI counterpart:** the workflow's dedicated `gate-red-leg` job runs the scratch-venv red leg and
  asserts `test $? -ne 0` (`plan :31`; verified in `review-p5-c8-ready-check-fix4-s24.md` rows A/C).
  No CI record is owed for criterion 8 itself, which is local-only.

---

## 2. Evidence files (tracked, unchanged since `dfdef82`)

**Red leg — `phase5-results/c8-red-leg-scratch-venv.txt` (35,134 B, 634 lines).**

- Header (`:1–30`): UTC 2026-12-17T03:44:22Z (run window 03:39:13–03:44:23Z); subject = the
  criterion-8 test file; commands for identified test, whole file, flag-unset negative control, and
  the paired repo green control (`:1–7`); scratch venv/repo/HOME under `/tmp/opencode/p5-c8-rerun-*`
  (`:8–16`); repo HEAD `64fae9b` and captured working tree `M scripts/phase5_verify.sh;
  M tests/_parity_native.py; M tests/test_native_python_byte_parity.py` (`:19–20`); four source
  hashes (`:21–25`); tool versions — Python 3.11.2 (`:26`), pytest 9.2.0 (`:28`), numpy 2.4.6
  (`:29`), reedsolo 1.7.0 (`:30`).
- Isolation: scratch copy has "no .venv, no memdio-rs/target, no *.so, no memdio_rs_native package"
  (`:10`); env unsets `PYTHONPATH`/`VIRTUAL_ENV`/`CONDA_PREFIX`/`PYTHONHOME` and sets
  `PYTHONNOUSERSITE=1` (`:15`; setup block `:9–16`).
- Result block (`:617–633`): `red_full_rc=1`, `red_single_rc=1`, `neg_rc=0`, `green_rc=0`; diagnostic
  greps PASS on `NativeExtensionRequired` and "compiled memdio_rs_native extension not found", plus
  `ERROR at setup of test_zlib_stream_c0_c5`; `forbidden_ABSENT` for `ERROR collecting`,
  `ModuleNotFoundError`-style import failures and equivalent forbidden strings in all four logs.
- There is **no single `C8-VERDICT=` line**; the verdict is the rc/grep block above (`grep` for
  `C8-VERDICT|VERIFY SUMMARY` returns nothing). Cite the block, not a missing summary line.

**Green run — `phase5-results/c8-native-green-run.txt` (1,212 B, 11 lines).**

- UTC 03:34:42Z; command covers five parity files
  (`test_native_python_byte_parity.py`, `test_codec_determinism.py`, `test_codec_parity_matrix.py`,
  `test_loader_pipeline_parity.py`, `test_rust_dsp_cross_language.py`) with
  `MEMDIO_PARITY_REQUIRE=1`; result `81 passed in 38.12s`, `# exit: 0` (`:2–11`).
- It carries only UTC and CMD header lines — **no Version/Host block**; the APPROVED header audit
  records exactly that (`review-p5-evidence-header-audit-fix-s24.md:18`).

**Pairing with C3:** the plan requires the red leg to be paired with criterion 3; the s23 review
confirms `phase5-results/c3-native-python-byte-parity.txt` exists with `11 passed`, exit 0, and that
the red-leg run's green control re-confirms the same 11-test pass against current source. `fix4 :§5`
retains the qualifier that "c8/c3 pairing remains observed/partial; shared-snapshot identity and
binary identity are unverified for final acceptance".

---

## 3. Approval status in detail

**Execution approval (the substantive one).**

- `plans/review-p5-c8-rerun-s23.md` — "**Verdict: APPROVED**" (`:3`, 03:59:19Z). Scope (`:5`):
  "Read-only review of `phase5-results/c8-red-leg-scratch-venv.txt`,
  `phase5-results/c8-native-green-run.txt`, and `plans/work-p5-c8-rerun-s23.md` against criterion 8
  …". It records blocking review-item-7 requirements (dependency install, locator isolation, absence
  proof via the real locator, diagnostic assertion, nonzero exit, flag-unset negative control, paired
  green) and reproduces them: red single-test exit **1** with `NativeExtensionRequired` and no
  collection/import errors; full-file result `3 passed, 8 errors`; negative control skip; green
  `11 passed`, exit 0; four source hashes match live. Conclusion: "Criterion 8 and review item 7 are
  fully satisfied by the evidence" (`:59`; Conclusion section `:57–59`; line `:36` is the
  flag-unset negative-control result instead).
- This review names both files but **no sizes or hashes**; its binding is on the run facts.

**Identity binding (both files, path + size + hash).**

- `plans/review-work-p5-c8-files-s26.md` — "**Verdict: APPROVED**" (`:3`, 14:10:06Z). Its table gives
  live size and SHA-256 for both files and states "Match" for each: green run 1,212 B /
  `49e12730…`, red leg 35,134 B / `c2c29cfb…`. It adds the limit: "This review verifies the inventory
  report's existence/size/hash claims only; it does not independently rerun or certify the historical
  test execution."

**Readiness approval (scope-limited, latest s24 statement).**

- `plans/review-p5-c8-ready-check-fix4-s24.md` — "**Verdict: APPROVED.**" (`:3`, 07:52:30Z). It
  verifies fix4's row-B split: B1 (historical transcript, path named at `fix4 :32`, commands at
  `:4–6`, window 03:39–03:44Z, scratch paths now absent — "transcript is the only record, not a
  reproduction specification"); B2 (current helper `scripts/phase5_verify.sh:127` `run_criterion8_red`
  — installs only pytest/numpy, no reedsolo, runs the whole file, `rm -rf`s the venv; "The open
  concern (any nonzero exit accepted; no `NativeExtensionRequired` diagnostic assertion) is correctly
  carried over"); row A (`parity.yml:120+` asserts rc=1 + diagnostic greps + controls); row C
  (`parity.yml:105–119`, both 1 MiB case IDs survive the `-k "not test_c6_1mib"` selector). Two minor
  non-blocking observations are recorded.
- `fix4`'s own retained qualifications (`:§5`): "Review readiness is not acceptance: criterion 8 is
  **not certified**, the Phase 5 gate and `scripts/phase5_verify.sh` are not approved"; "Historical
  transcript observations remain observations only, not independently reproduced."

**Chronology tension to record, not resolve.** The earliest C8 review (03:59:19Z) states the criterion
is "fully satisfied"; the later approved readiness document (07:52:30Z) says "not certified", because
it is a readiness review, not the criterion gate. The s26 evidence map and exit-path adopt the
earlier reading and record C8 as PASS(local)/APPROVED with the red leg bound (`map :49`, `path :84`).
This report records both statements with their dates; it does not re-adjudicate.

**Superseded CHANGES_REQUESTED verdicts (history).**

- `review-p5-c8-ready-check-s23.md:3` (03:56:07Z) — factual errors, overstated provenance.
- `review-p5-c8-ready-check-fix-s23.md:3` (04:10:23Z) — false test-selection claim, unsafe recipe.
- `review-p5-c8-ready-check-fix2-s24.md:3` (06:48:39Z) — missing one test-set distinction.
- `review-p5-c8-ready-check-fix3-s24.md:3` (07:45:53Z) — unsupported snapshot identity claim.
- `review-p5-c8-ready-check-fix4-s24.md:3` (07:52:30Z) — closed both, APPROVED.

---

## 4. Review census (C8-scoped reviews, chronological)

| # | Review | Time (UTC) | Verdict | Target | Binds evidence identity? |
|---:|---|---|---|---|---|
| 1 | `review-p5-c8-ready-check-s23.md` | 03:56:07 | **CHANGES_REQUESTED** | `work-p5-c8-ready-check-s23.md` | no |
| 2 | `review-p5-c8-rerun-s23.md` | 03:59:19 | **APPROVED** | both evidence files + `work-p5-c8-rerun-s23.md` | names both files; no size/hash |
| 3 | `review-p5-c8-ready-check-fix-s23.md` | 04:10:23 | **CHANGES_REQUESTED** | `work-p5-c8-ready-check-fix-s23.md` | no |
| 4 | `review-p5-c8-ready-check-fix2-s24.md` | 06:48:39 | **CHANGES_REQUESTED** | `work-p5-c8-ready-check-fix2-s24.md` | no |
| 5 | `review-p5-c8-ready-check-fix3-s24.md` | 07:45:53 | **CHANGES_REQUESTED** | `work-p5-c8-ready-check-fix3-s24.md` | no |
| 6 | `review-p5-c8-ready-check-fix4-s24.md` | 07:52:30 | **APPROVED** | `work-p5-c8-ready-check-fix4-s24.md` | names red-leg path |
| 7 | `review-work-p5-c8-status-s25.md` | 13:08:58 | **CHANGES_REQUESTED** | `work-p5-c8-status-s25.md` | no |
| 8 | `review-work-p5-c8-files-s26.md` | 14:10:06 | **APPROVED** | `work-p5-c8-files-s26.md` (inventory) | **yes — both paths, sizes, hashes** |

Tally: **3 APPROVED, 5 CHANGES_REQUESTED**. Newest verdict overall: #8 (APPROVED, identity only).
Newest verdict on a C8 status document: #7 (CHANGES_REQUESTED) — see §5.
At 14:51Z no further C8-scoped review had appeared (checked `plans/review-*p5-c8*.md` and reviews
referencing `work-p5-c8-`).

---

## 5. What the latest verdicts leave open

1. **s25 status line is still CR.** `review-work-p5-c8-status-s25.md:3` (13:08:58Z) carried **one
   required change** — the untracked-file count ("51 lines: 1 modified, 50 untracked") is wrong; live
   `git status --porcelain` showed 152+ and 159 at re-check, volatile on this shared worktree
   (`:18–20`) — plus **one Minor item**: the `run_criterion8_red` line range should be 127–155, not
   127–154 (`:22–24`; a minor off-by-one, not a required change). It verified everything else
   (snapshot identity, hash check 1539/3, native sha, files present, chain docs).
   The fix `plans/work-p5-c8-status-fix2-s25.md` (11,252 B, mtime 14:00Z) has **no review**.
2. **Unreviewed self-verdict on that fix.** `work-p5-c8-status-check-s26.md` (14:06:41Z) ends
   "**APPROVED with the documented qualifications**" and reproduces the fix's numbers at its own
   capture ("1 modified + 434 untracked", 0 untracked under `memdio-rs/`), noting one literal
   sentence no longer holds because `verdict-tally-s26.txt` sits at repo root. A verification report
   carrying its own APPROVED label is not a review; treat the s25 status line as CR-pending.
3. **The approved s24 doc's own qualifier.** `fix4` §5 says criterion 8 "is not certified", the
   transcript is not independently reproduced, and c8/c3 pairing is "observed/partial". These are
   retained qualifications of an APPROVED document (07:52:30Z), later than the s23 approval of the
   same evidence.
4. **Green-run header.** The 1,212 B green artifact has UTC + CMD but no Version/Host block — recorded
   in the APPROVED header audit (`review-p5-evidence-header-audit-fix-s24.md:18`). It does not affect
   the exit-0 fact (`81 passed in 38.12s`) but weakens self-contained provenance.
5. **Reproducibility.** All scratch paths (`/tmp/opencode/p5-c8-rerun-{repo,venv,home}`) are gone;
   the `review-p5-c8-ready-check-fix4-s24.md` certification states the transcript is "the only
   record, not a reproduction specification", and the current helper in `scripts/phase5_verify.sh`
   accepts any nonzero exit without asserting the `NativeExtensionRequired` diagnostic (documented,
   non-blocking; the CI job does assert rc=1 + greps).
6. **Historical dirty-worktree caveat.** The red-leg capture ran from a working tree with three
   tracked files modified (`scripts/phase5_verify.sh`, `tests/_parity_native.py`,
   `tests/test_native_python_byte_parity.py`); those paths are clean at HEAD now, and the file records
   the four source hashes it used, so the caveat is provenance, not a mismatch.

---

## 6. C8-named s26 documents and their review status (scope boundary)

**At the original 14:14Z capture, twelve `plans/work-p5-c8-*-s26.md` reports existed** (13:03–14:09Z,
15–270 lines): `evidence-exist`, `evidence-header`, `evidence-ls`, `evidence-names`, `evidence-sha`,
`files`, `header-order`, `snapshot-entry`, `status-check`, `status-facts`, `status-live`,
`status-verify`. **Only `work-p5-c8-files-s26.md` was reviewed (#8, APPROVED).** The other eleven were
unreviewed read-only checks (existence, header fields/order, listing, names, SHA-256, snapshot entries,
status verification).

**Time scope:** the count is volatile on this shared worktree. It stood at **17**
`plans/work-p5-c8-*-s26.md` files at 14:51Z, the five added after the original 12 being
`approval-status`, `latest-facts`, `evidence-sha-check`, `approval-status-check` and `status-check2`.
No review names the approval-status, latest-facts or checker files (`grep -rl 'work-p5-c8-'
plans/review-*.md` still shows only `work-p5-c8-files-s26.md` among s26 work files); the "twelve" and
"eleven unreviewed" figures are as-of-14:14Z statements, not a live count.

Neighbouring C4–C7 recheck material is also not authority for C8: the C4–C7 recheck
review is CHANGES_REQUESTED (`review-work-p5-c4567-recheck-s26.md:3`), and its fix
`work-p5-c4567-recheck-fix-s26.md` (13:55Z) is unreviewed.

---

## 7. Read-only statement and caveats

No file other than this report (`plans/work-p5-c8-approval-status-fix-s26.md`) was written; no Git
mutation, no network call, no test execution, no build, no benchmark. Sizes/hashes were read with
`stat`, `sha256sum`, `git ls-files`, `git log`; quotes were read from the evidence and review files
at the cited lines.

Caveats: (a) the worktree is shared and volatile — the untracked count and the s26 report count move
between captures, which is exactly the defect review #7 found in the s25 status report; (b) "bound"
here means an APPROVED review names path + size + hash (#8), while the execution certification is the
earlier APPROVED review (#2) and the later approved doc (#6) declines to certify — both are recorded;
(c) this report does not rerun the red or green legs, re-derive the criterion, or take a position on
whether the s24 qualifier or the s26 map/path reading is the better governance call.
