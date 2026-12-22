# P5 criterion 2 — latest review verdicts and required changes (s26) — FIX2

**Revision:** applies `plans/review-work-p5-c2-review-status-fix-s26.md` (CHANGES_REQUESTED, 4 changes);
supersedes `plans/work-p5-c2-review-status-fix-s26.md` (and the original
`plans/work-p5-c2-review-status-s26.md`). Verified facts unchanged.

**Task:** summarize criterion 2's latest review verdicts and the required changes review has demanded,
with citations.

**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, test, evidence,
plan, decision, review, index, ledger or fixture file was edited, created, moved or deleted; no Git
mutation; no network call; no test, build or benchmark. Reads used `sed`, `awk`, `nl`, `grep`,
`stat`, `wc`, `sha256sum`, and `git status/ls-files/log/diff/rev-parse` only.

**Capture:** 2026-12-17. Two cutoffs are distinguished: the **original** report's cutoff is its own
write time **14:21:48Z** (mtime; latest source read `work-p5-c2-approval-status-s26.md` at 14:12:11Z),
and this **FIX**'s verification cutoff ends by its last modification **14:59:05Z** (created
14:58:35Z; its text includes a 14:29Z check and a ~14:49Z inventory). The latest cited review is
**14:51:03Z** (`review-work-p5-c2-unpinned-s26.md`). **Repo:** `/home/node/work/memdio`, branch
`phase5-parity`, `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); tracked tree differs
from HEAD only by ` M status.md`; the untracked plan/review set is ~490 files and grows continuously.

---

## 0. Corrections applied (vs the original `plans/work-p5-c2-review-status-s26.md`)

The original report was CHANGES_REQUESTED by
`plans/work-p5-c2-review-status-check-s26.md`; all four findings are corrected here (live-verified).
The original file was **not** edited — this is a new corrected report.

| # | Defect | Original | Corrected (live) |
|---|---|---|---|
| **D1** (provenance) | Capture window `2026-12-17T14:44–14:58Z` (`:8`) is *future* relative to the original file's write time | Original report mtime is **14:21:48Z**; the claimed window starts ~23 min after the original was written, so for the original it is impossible/unreproducible. This FIX was created **14:58:35Z** and last modified **14:59:05Z**, and its text includes a 14:29Z check and a ~14:49Z inventory, so the FIX verification cutoff is distinct from the original cutoff and ends by **14:59:05Z** | Header now states both cutoffs separately: original 14:21:48Z, FIX verification ending by 14:59:05Z; latest cited review updated to 14:51:03Z. See `## 0`. |
| **D2** (count) | "Twelve `plans/work-p5-c2-*-s26.md` reports exist" omits the target itself | The 12 named files all exist. The target is the **13th** such report; live count is higher and volatile (14 at the check's 14:29Z, 19 at this FIX's ~14:49Z) | Now "Twelve **OTHER** … (not counting this report)" and a note naming the target as the 13th and the live count as volatile (§7). |
| **D3** (citation) | Verdict line mis-cited; "two reviews on 6/8" wrong | `review-work-p5-c2-inventory-s25.md` "verdict at `:8`" (`:149`); only **one** review (this one) sits off line 3, on **line 6** (`:8` is the explanatory sentence) | `inventory-s25.md` verdict at `:6`; header note now "one review … on line 6". |
| **D4** (live workflow claim) | "`parity.yml` job `parity-rust`" stated as live | Live `.github/workflows/parity.yml` has a single job id **`parity`** (line 28); `parity-rust` appears nowhere; `phase5-ci-capture-recipe-fix-s24.md:9` records the id is `parity` | Plan-row quote kept verbatim and labelled as plan wording; live job id is `parity`. |

Non-blocking observations left unchanged (not among D1–D4): the "~490" untracked-file figure is
volatile — live at 14:30Z it was 567; the target itself caveats volatility. The map-staleness note is
correct and live (`map :43` mtime 13:22:55Z predates the 13:32:25Z review). The earlier claim that no C2-scoped
review is newer than 13:55:12Z is withdrawn: three direct C2 reviews were created before the FIX cutoff
(§4: 14:37:49Z, 14:47:00Z, 14:51:03Z), all CHANGES_REQUESTED.

---

**Citations.** `exit :N` = `plans/phase5-exit-criteria.md`; `plan :N` =
`plans/phase5-ci-evidence-plan.md`; `INDEX :N` = `phase5-results/INDEX.md`; `map :N` =
`plans/work-p5-evidence-map-s26.md`; `path :N` = `plans/work-p5-exit-path-s26.md`. Verdicts are taken
from line 3 of each review unless another line is named (**one** review puts the verdict on line 6).

## 1. Bottom line

**Criterion 2 passes locally and is approved twice over, but no single review both names the final
artifact and certifies its execution.** The execution approval re-runs the command (72 passed,
exit 0) at 13:04:23Z; the identity of `c2-byte-parity-final-s24.txt` (7,551 B,
`b3edf050…7d757`) is verified inside an APPROVED C1/C2/C3 recheck review at 13:32:25Z. The two
newest criterion-2-scoped verdicts are **CHANGES_REQUESTED**, both on read-only inventory/hash
reports rather than on the evidence.

| Question | Answer | Source |
|---|---|---|
| Criterion | "Rust byte parity passes. Proof: `(cd memdio-rs && cargo test --locked --test byte_parity)` exits 0. **Local-only.**" | `exit :6` |
| Final evidence | `phase5-results/c2-byte-parity-final-s24.txt` — 7,551 B, 148 lines, sha256 `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`, tracked, committed `dfdef82`, mtime 07:52:13Z; `C2-VERDICT=PASS`, `run 1: exit code 0`, 72 passed / 0 failed | live `stat`/`sha256sum`; `path :78`; `map :43` |
| Earlier artifacts | `c2-byte-parity-s24.txt` 4,249 B, sha256 `4d16dd2f…`, 102 L (72 passed, exit 0, 06:51:53Z); `c2-byte_parity-ubuntu.txt` 4,538 B, sha256 `f9304987…`, 92 L (03:28:32Z). All three tracked | live; `map :43`; `path :78` |
| Execution approval | **APPROVED** `review-work-p5-c2-byte-parity-s25.md:3` (13:04:23Z): re-ran `cargo test --locked --test byte_parity`, exit 0, 72 passed, no required changes | §2 |
| Identity binding | Final file named with size + SHA-256 in **APPROVED** `review-work-p5-c123-recheck-s26.md:3` (13:32:25Z) — "c2-byte-parity-final-s24.txt 7,551 B `b3edf050…7d757`" | §2 |
| Evidence approval (older generation) | **APPROVED** `review-p5-c2-snapshot-evidence-s24.md:3` (06:53:24Z) — names the 4,249 B `c2-byte-parity-s24.txt`, independently reproduced 72 passed / exit 0 | §2 |
| Latest verdicts | Newest: **CHANGES_REQUESTED** 14:51:03Z (`review-work-p5-c2-unpinned-s26.md:3`, changes at `:28–47`); then **CHANGES_REQUESTED** 14:47:00Z (`review-work-p5-c2-c6-test-hashes-s26.md:3`, 3 changes at `:7–9`); **CHANGES_REQUESTED** 14:37:49Z (`review-work-p5-c2-parity-facts-s26.md:3`); **CHANGES_REQUESTED** 13:55:12Z (`review-work-p5-c2-hash-s26.md:3`, 4 changes); **CHANGES_REQUESTED** 13:38:33Z (`review-work-p5-c2-inventory-verify-s26.md:3`, 3 changes); newest APPROVED 13:32:25Z (`review-work-p5-c123-recheck-s26.md:3`) | §3–§4 |
| Criterion-level status | PASS (local, Debian); approval scattered (execution vs identity); `path :78` still lists "Binding review naming the final 7,551 B file + hash" as the remaining action | §5 |
| Open | macOS named file absent (`INDEX :12` PENDING; not required for the local criterion, `path :183–184`); INDEX row 12 never names the later local s24/final files; 8 s26 C2-scoped reviews CHANGES_REQUESTED (newest 14:51:03Z); no review names the final file *and* certifies its run | §5–§6 |

## 2. The criterion, plan row and index row

- **Criterion** (`exit :6`): the locked `byte_parity` test run must exit 0; **local-only**.
- **Plan row** (`plan :25`): evidence `c2-byte_parity-<os>.txt` with `os ∈ {ubuntu, macos}` plus the
  CI artifact `ci/<run-id>/byte_parity-<os>.log`; the plan row names the CI counterpart as
  `parity.yml` job **`parity-rust`** (ubuntu + macos) running the same command. **Live caveat (D4):**
  `parity-rust` is the plan row's wording only — the live workflow
  `.github/workflows/parity.yml` has a single job id **`parity`** (line 28), not `parity-rust`
  (confirmed; `parity-rust` appears nowhere in `.github/workflows/`;
  `phase5-ci-capture-recipe-fix-s24.md:9` also records the id as `parity`). The quotation from
  `plan :25` is verbatim-accurate; the live job id differs.
- **INDEX row** (`INDEX :12`): "Rust byte parity | `c2-byte_parity-{ubuntu,macos}.txt` (2) +
  `ci/<run-id>/byte_parity-{os}.log` | **PRESENT (ubuntu)** | macOS file **PENDING** (needs macOS
  run). Ubuntu file has proper evidence header." The row names neither the s24 rerun nor the
  final-freeze artifact — only the plan's expected names.
- **macOS question:** `exit :6` is local-only, so macOS is **not required** for criterion 2;
  `path :183` records the macOS byte-parity leg as optional ("authorize a Mac Mini byte-parity run,
  or record it as deferred … not required by C2's local-only text"). This does **not** supersede or
  disprove the separately named Ubuntu/macOS plan-matrix artifacts. As the pre-cutoff unpinned review
  (`review-work-p5-c2-unpinned-s26.md:41–47`) explains, INDEX row 12 is incomplete because it omits
  the later local s24 and final artifacts, while its macOS-PENDING statement concerns a different
  evidence set; that matrix status is not called stale here. (An earlier draft concluded "INDEX
  PENDING is stale" — that conclusion is withdrawn.)

## 3. Approval status in detail

**Three APPROVED reviews matter, and they approve different things.**

1. **`plans/review-work-p5-c2-byte-parity-s25.md` — APPROVED (13:04:23Z, `:3`).** It re-runs the
   criterion command itself: "**Command** `cd memdio-rs && cargo test --locked --test byte_parity`
   re-run: exit 0, summary `test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered
   out`"; test count from `--list` is 72; cited suites exist; HEAD/branch confirmed; "**Required
   changes** — None. Every factual claim, citation, command and verdict matches the live tree."
   It does **not** name the final 7,551 B artifact.
2. **`plans/review-work-p5-c123-recheck-s26.md` — APPROVED (13:32:25Z, `:3`).** It reviews the
   C1/C2/C3 recheck report and re-verifies: "**Evidence files (sizes / SHA-256):** … c2-byte-parity-final-s24.txt
   7,551 B `b3edf050…7d757` … All match the report's table." This is the only APPROVED review that
   states the final file's exact name, size and hash. Its scope limit is explicit: the recheck
   "explicitly distinguishes verified-bytes from re-executed tests (only C1 `--check` was run, twice,
   exit 0), records residuals (… C2/C3 not re-executed)". So it **binds identity, not execution**.
3. **`plans/review-p5-c2-snapshot-evidence-s24.md` — APPROVED (06:53:24Z, `:3`).** It verifies the
   *earlier* artifact: "Evidence file `phase5-results/c2-byte-parity-s24.txt` (untracked, new):
   header carries exact command, working dir, pre-run/written UTC, cargo 1.100.1 / rustc 1.100.1,
   host + uname, HEAD `64fae9b`, snapshot manifest path/sha256/snapshot id/identity digest,
   verbatim full output (82 lines between markers) and `EXIT CODE: 0`." It independently reran and
   got "rc=0, `test result: ok. 72 passed; 0 failed`". This is the substantive execution approval of
   record, but it names the 4,249 B generation, not the 7,551 B final freeze.
4. **`plans/review-p5-c1-c2-rerun-fix2-s24.md` — APPROVED (07:50:56Z, `:3`).** It closes the
   C1/C2 rerun chain: the report is complete, "both criteria were actually rerun against the C12
   frozen state with full captures and exit codes, and the 06:51Z `c2-byte-parity-s24.txt` is
   reconciled as historical/unattributed instead of being retro-attributed." It approves the
   process, not the final artifact's identity.

**Binding status as the s26 map records it:** `map :43` says the final file's approval is
"**version-mismatch**: names `c2-byte-parity-s24.txt` (4,249 B, 06:51); the final 7,551 B file is
named only by `review-p5-index-audit-fix-s24.md` (CHANGES_REQUESTED)". That map was captured at
13:22:55Z, **before** the 13:32:25Z APPROVED recheck review, so the map's "only named by a CR
review" clause is superseded in fact but has not been updated in the map. `path :78` (14:02:17Z)
still lists "Binding review naming the final 7,551 B file + hash" as the remaining action; the
13:32 review satisfies its literal wording for name+hash, but not for execution certification on
that artifact.

**Net statement:** criterion 2 is PASS locally and approved; the final artifact's identity is
verified by an APPROVED review, and its execution is approved on an earlier generation plus an
independent re-run on current source. No review certifies the final 7,551 B file's own execution.

## 4. Latest verdicts and their required changes

**#1c (newest) — `plans/review-work-p5-c2-unpinned-s26.md` (created 14:51:03Z), CHANGES_REQUESTED.** Required changes at `:28–47`: (1) the impossible capture label (`2026-12-17T13:5xZ` postdates the report's own 13:44:03Z birth/mtime); (2) "only git anchors it" is too narrow — the digest is also recorded outside Git (e.g. `work-p5-c123-recheck-s26.md:35`); (3) separate the INDEX omission from macOS status. This review's file has a later mtime (15:16:11Z); its content at 14:59Z is not back-projected from that later version.

**#1b — `plans/review-work-p5-c2-c6-test-hashes-s26.md` (14:47:00Z), CHANGES_REQUESTED.** Three required changes at `:7–9`: correct the claimed s26 C2 live rerun and its citation; qualify the C6 index conclusion (matrix vs local evidence); bound the final C2 provenance inference.

**#1a — `plans/review-work-p5-c2-parity-facts-s26.md` (created 14:37:49Z), CHANGES_REQUESTED.** Verdict at `:3`. This file has a later mtime (18:16:36Z); only its creation-time existence and verdict are relied on here.

**#1 — `plans/review-work-p5-c2-hash-s26.md` (13:55:12Z), CHANGES_REQUESTED.** Four required changes:

1. **Correct the final file size and total everywhere** (`work-p5-c2-hash-s26.md:59,91,110,112,191`):
   live size is **7,551 bytes, not 7,521**; hash `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`
   is correct; the three-file total is **16,338 B, not 16,308**.
2. **Correct the evidence-role and duplicate claims and remove the unsupported deletion advice**
   (`:10,40–64,85–92,120–123,134–152,187–191`): distinct hashes prove distinct artifacts, not byte
   duplicates; `plans/work-p5-report-draft-s26.md:45–49` identifies `c2-byte-parity-final-s24.txt` as
   the final local-Debian evidence, and `work-p5-phase5-final-report-draft-s24.md:37` calls
   `c2-byte_parity-ubuntu.txt` historical — do not invert those roles or recommend removing evidence.
3. **Remove or correct unsupported timestamps and the phase label** (`:1,32–33,48–49,60–61,200–203`):
   the task is P5, not "Phase 2"; live mtimes are 03:28:32.463Z (ubuntu), 06:51:53.613Z (s24),
   07:52:13.276Z (final); the Ubuntu birth time is 2026-12-16T18:48:26.168Z, not 2026-12-17T03:28:02.
   Simplest: omit creation/modification fields.
4. **Make counts and header summary internally consistent** (`:16–20,42–64,120–126,187–191`): the
   summary says one file has a proper header while all three rows say PROPER; define the standard
   and give one count; replace "3 files found (2 ubuntu, 1 duplicate)".

Verified in the same review: "Exactly the three listed files exist. All three recorded SHA-256 values
are correct … `c2-byte_parity-macos.txt` is absent; the PENDING statement agrees with
`phase5-results/INDEX.md:12`."

**#2 — `plans/review-work-p5-c2-inventory-verify-s26.md` (13:38:33Z), CHANGES_REQUESTED.** Three
required changes:

1. **Correct the file-history claim** (`:18–23,46–47,59–62`): being tracked and present at HEAD does
   not prove unchanged content since `df4d6f9`; `git diff --name-only df4d6f9 HEAD -- <14 inventory
   paths>` identifies **eight changed paths** (five Python …).
2. **Correct the inventory scope and unverified original claims** (`:18–20,29–47,70–76`): the named
   categories sum to **13 core paths**; the 14th is `memdio-rs/bench/test_compose_parity.py`;
   `PARITY.md:145–153` lists five Python test modules, not the helper or that benchmark.
3. **Separate stale current facts from disproven historical claims** (`:49–66`): there are **five**
   numbered discrepancies, not four; a current cache of 42 `.pyc` files does not disprove a
   historical count of six or establish the same scope.

Verified: the 14 paths exist and are tracked; `PARITY.md` is 204 lines / 14,688 B; `df4d6f9` is an
ancestor 33 commits behind HEAD dated 2026-12-13 +0530; golden sizes reproduce; JSON has 46 vectors.

**#3 — `plans/review-work-p5-c123-recheck-s26.md` (13:32:25Z), APPROVED.** No required changes. It
re-verifies the final file's size/hash (§2), the frozen snapshot (`p5-final-s24-20261217T075112Z-faa149c6`,
manifest `b3944c7e…`, identity `faa149c6…`), nine C2 build-input hashes, and the scope discipline of
the recheck. It notes only that the worktree's untracked-file count has grown (report said 97; live
255) as incidental context.

**#4 — `plans/review-work-p5-c2-inventory-s25.md` (13:05:19Z, verdict at `:6`), CHANGES_REQUESTED.**
Six required changes: wrong "current HEAD `df4d6f9`" and commit date (live `e1b9066`; `df4d6f9` is
2026-12-13 01:03:19 +0530); "working tree clean" false (`status.md` modified plus ~137 untracked);
`PARITY.md` "~8 KB" is 14,688 B; the claim that `test_compose_parity.py` is referenced in `PARITY.md`
§4 is false (`grep -i compose` exits 1); category framing errors (three categories but four plus
"Additional"; a Python generator counted among "Rust Parity Test Files"). Body facts (14 tracked
files, sizes, PARITY cross-checks) were verified. (Live verdict heading `## Verdict: CHANGES_REQUESTED`
is at `:6`; `:8` is the explanatory sentence, not the verdict.)

**#5 — `plans/review-work-p5-c2-byte-parity-s25.md` (13:04:23Z), APPROVED** (§2).

---

## 5. Review census (criterion-2-scoped, chronological)

| # | Review | Time (UTC) | Verdict | Target / note |
|---:|---|---|---|---|
| 1 | `review-p5-c1-c2-rerun-s23.md` | 03:54:28 | **CHANGES_REQUESTED** | C1–C2 rerun: stable source state, full output, local-vs-CI distinction |
| 2 | `review-p5-c2-snapshot-evidence-s24.md` | 06:53:24 | **APPROVED** | the 4,249 B `c2-byte-parity-s24.txt`; independent 72-pass rerun |
| 3 | `review-p5-c1-c2-rerun-fix-s24.md` | 07:15:28 | **CHANGES_REQUESTED** | rerun fix: report truncated, blocker not closed |
| 4 | `review-p5-c1-c2-rerun-fix2-s24.md` | 07:50:56 | **APPROVED** | durable rerun against the frozen state; 06:51Z file reconciled |
| 5 | `review-work-p5-c2-byte-parity-s25.md` | 13:04:23 | **APPROVED** | re-ran the command: 72 passed, exit 0; no changes |
| 6 | `review-work-p5-c2-inventory-s25.md` | 13:05:19 | **CHANGES_REQUESTED** | inventory: 6 corrections (HEAD, dates, sizes, citation, categories) |
| 7 | `review-work-p5-c123-recheck-s26.md` | 13:32:25 | **APPROVED** | C1/C2/C3 recheck; **names final 7,551 B / `b3edf050…`** |
| 8 | `review-work-p5-c2-inventory-verify-s26.md` | 13:38:33 | **CHANGES_REQUESTED** | verification: history, scope, discrepancy count |
| 9 | `review-work-p5-c2-hash-s26.md` | 13:55:12 | **CHANGES_REQUESTED** | hash/size record: 7,521→7,551 B, roles, timestamps, counts |
| 10 | `review-work-p5-c2-parity-facts-s26.md` | 14:37:49 | **CHANGES_REQUESTED** | parity facts (file later modified 18:16:36) |
| 11 | `review-work-p5-c2-c6-test-hashes-s26.md` | 14:47:00 | **CHANGES_REQUESTED** | 3 changes at `:7–9`: false s26-rerun citation, C6 INDEX scope, bounded C2 provenance |
| 12 | `review-work-p5-c2-unpinned-s26.md` | 14:51:03 | **CHANGES_REQUESTED** | changes at `:28–47`: impossible capture, non-Git hash anchors, INDEX/macOS separation (file later modified 15:16:11) |

Tally for the stated census scope (criterion-2-scoped reviews existing by 14:59:05Z): **4 APPROVED,
8 CHANGES_REQUESTED**. Newest verdict: #12 unpinned (CHANGES_REQUESTED, 14:51:03Z). Newest APPROVED:
#7 (13:32:25Z). #10 and #12 have later mtimes; their 14:59Z content is not back-projected from those
later versions.

**Adjacent, not counted above:** `review-p5-c2-ci-cells-plan-s24.md` (07:08:47, CR) reviews a
**criterion-13** CI-cells plan (it names 16 cells and absent C13 paths); `review-p5-index-audit-fix-s24.md`
(08:11:53, CR) names the final C2 file inside a wider index audit; `review-p5-final-freeze-s24.md`
(08:06:07, CR) and `review-p5-evidence-file-audit-s24.md` (08:08:12, CR) touch C1–C3 evidence
auditing. None of these is a criterion-2 evidence approval.

---

## 6. What the latest verdicts leave open

1. **No single review both names and certifies the final artifact.** Execution is approved on the
   4,249 B generation (#2) and re-run on current source (#5); identity is verified by an APPROVED
   recheck review (#7) that explicitly did **not** re-execute C2. `path :78` still lists "Binding
   review naming the final 7,551 B file + hash" as the remaining action, although #7 now satisfies
   the literal name+hash requirement.
2. **Map staleness.** `map :43` (13:22:55Z) predates #7 and says the final file is "named only by
   `review-p5-index-audit-fix-s24.md` (CHANGES_REQUESTED)". Live, #7 (APPROVED) names it. The map's
   "version-mismatch" label remains true for the *execution* approval, not for identity.
3. **The newest hash report is wrong on its primary number** (7,521 vs 7,551 B) and on the total
   (16,308 vs 16,338 B); its four required changes are unaddressed — no fix file exists for
   `work-p5-c2-hash-s26.md`.
4. **The inventory-verify fix is unreviewed.** `plans/work-p5-c2-inventory-verify-fix-s26.md`
   (13:42:00Z, 153 L) is a revised report; no `review-work-p5-c2-inventory-verify-fix-s26.md` exists,
   so the three required changes of #8 have no verdict.
5. **INDEX row 12 is incomplete for the later local evidence:** it names only the expected
   `c2-byte_parity-{ubuntu,macos}.txt` pair, omitting the later local s24 and final artifacts. Its
   "macOS PENDING" line concerns a separate evidence set and is **not** called stale: criterion 2 is
   local-only (`exit :6`), and `path :183–184` makes the macOS leg optional/deferrable, but that says
   nothing against the separate Ubuntu/macOS plan-matrix status. (Earlier draft conclusion withdrawn.)
6. **macOS leg absent.** `phase5-results/c2-byte_parity-macos.txt` does not exist; #9's reviewer
   confirms the absence agrees with INDEX. The plan's expected-name list is therefore partially
   unmet, while the criterion itself is local-only.
7. **An unreviewed prior report exists.** `plans/work-p5-c2-approval-status-s26.md` (14:12:11Z, 59 L)
   covers overlapping ground with this report; it carries no review and is not cited here as
   authority. This report derives from the reviews and live evidence directly.

---

## 7. s26 C2 documents and their review status (scope boundary)

**Historical fact at the original report's cutoff (14:21:48Z):** the original
`work-p5-c2-review-status-s26.md` was the **13th** `work-p5-c2-*-s26.md` document, and twelve
**other** reports existed then (13:01–14:12Z, 19–211 lines): `approval-status`, `bytes`,
`c6-test-hashes`, `evidence-size`, `final-evidence`, `hash`, `inventory-verify-fix`,
`inventory-verify`, `parity-facts`, `test-content`, `test-sha`, `unpinned`. At that cutoff only
`inventory-verify` (#8) and `hash` (#9) were reviewed, both CHANGES_REQUESTED, so the rest were
unreviewed **as of 14:21:48Z**.

**At the FIX verification cutoff (by 14:59:05Z):** 21 documents exist in total (this FIX is the
21st at its write; 20 others); 19 existed at ~14:49Z. Among the twelve original "other" reports,
**five** had pre-cutoff reviews, not two: `inventory-verify` (#8), `hash` (#9), `parity-facts`,
`c6-test-hashes`, and `unpinned` (all CHANGES_REQUESTED, §4/§5). The count is volatile because
concurrent sessions keep adding `plans/` files; the "21 / 20 other" figure is a point-in-time
observation at 14:59:05Z. `work-p5-c2-byte-parity-s25.md` and `work-p5-c2-inventory-s25.md` are the
s25 pair (#5, #6).

---

## 8. Read-only statement and caveats

No file other than this report was written; no Git mutation, no network call, no test execution, no
build, no benchmark. Sizes/hashes/mtimes were read with `stat`, `sha256sum`, `git ls-files`,
`git log`; content with `head`/`tail`; quotes come from the cited evidence and review lines.

Caveats: (a) the shared worktree is volatile — untracked counts and review mtimes move between
captures; (b) "approved" for C2 is split: execution approval (#2, #5) and identity verification (#7)
attach to different review scopes, and this report does not merge them into a single certification;
(c) this report does not re-run `cargo test` (no test execution) and does not re-adjudicate the
criterion or the INDEX wording.
