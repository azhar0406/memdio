# P5-C2-REVIEW-STATUS-CHECK-S26 — Verification of `work-p5-c2-review-status-s26.md` against live files

**Task:** Verify the claims in `plans/work-p5-c2-review-status-s26.md` against live files.
**Mode:** READ-ONLY. Only this report file was written. No source, test, evidence, review, plan,
index, decision, ledger or fixture file was edited; no Git mutation; no test, build, benchmark,
probe or network call. Checks used `stat`, `wc`, `sha256sum`, `sed`, `nl`, `grep`, `cat`, `find`,
`git status`, `git ls-files`, `git log`, `git diff`, `git rev-list`, `git show`, and read-only
`python3`/JSON parsing.
**Capture:** 2026-12-17T14:29–14:32Z UTC · worktree `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Only tracked change
is the pre-existing ` M status.md`.
**Target checked:** `plans/work-p5-c2-review-status-s26.md` — 237 lines, 17,779 B, SHA-256
`10e8f9652826619e3ecadeaaf05c8d0626c7c0984013cef2ab059c2e5f6f67a2`, mtime 2026-12-17T14:21:48Z
(unchanged during this check).

---

## 0. Bottom line

**Substantively accurate on the evidence, the 9-review census and the required changes, with four
defects (D1–D4).** Nearly all load-bearing claims reproduce live: criterion/plan/INDEX text, the
three evidence files' sizes/hashes/line counts/mtimes/tracking and content markers, all nine
criterion-2-scoped review verdicts/times and required-change details, the 4-APPROVED / 5-CR tally,
the four adjacent reviews, the 4,249 B vs 7,551 B approval split, `df4d6f9` facts, and the
unreviewed/absent follow-ups.

| # | Severity | Defect | Target text | Live fact |
|---|---|---|---|---|
| D1 | **High (provenance)** | **Impossible/future capture window** | "**Capture:** 2026-12-17T14:44–14:58Z" (`:8`) | Target file mtime is **2026-12-17T14:21:48Z** (written before the claimed window starts); live clock during this check was **14:29–14:32Z** (window had not yet occurred). All cited sources are older still (latest cited: `work-p5-c2-approval-status-s26.md` 14:12:11Z; `path` 14:02:17Z; latest cited review 13:55:12Z). Correct the capture window to the actual read period before 14:21:48Z |
| D2 | **Low–medium (count)** | **s26 report count omits the target itself (and a later concurrent file)** | "Twelve `plans/work-p5-c2-*-s26.md` reports exist (13:01–14:12Z, 19–211 lines)" + 12 names (`:216–218`) | The 12 named files all exist with the stated time/line ranges, but the target **itself** is a 13th `work-p5-c2-*-s26.md` (mtime 14:21:48Z, 237 L) at its own write time. Live at 14:29Z there are **14**, because `work-p5-c2-prefinal-shas-s26.md` appeared at 14:28:56Z (59 L). Say "twelve other reports" (13 including this report; 14 live with the concurrent new file) |
| D3 | **Minor (citation)** | **Verdict line mis-cited; "two reviews on 6/8" wrong** | "`review-work-p5-c2-inventory-s25.md` (13:05:19Z, verdict at `:8`)" (`:149`); "two reviews put the verdict on line 6/8" (`:14–15`) | Verdict heading is `## Verdict: CHANGES_REQUESTED` at **`:6`**; `:8` is the explanatory sentence ("The inventory body … is accurate, but … wrong") and does not contain the verdict. Among the nine listed reviews, **only this one** puts the verdict off line 3, and it is on line 6 (the other eight are all line 3). Point to `:6` and say "one review" |
| D4 | **Minor–moderate (live workflow claim)** | **`parity-rust` job id does not exist in live `parity.yml`** | "Plan row (`plan :25`): … CI counterpart is `parity.yml` job `parity-rust` (ubuntu + macos) running the same command." (`:44–47`) | `plan :25` genuinely contains the text "parity.yml, job `parity-rust`", so the plan-row quotation is accurate, **but the live assertion is false**: `.github/workflows/parity.yml` has a single job id **`parity`** (`:28`), with matrix `os: [ubuntu-latest, macos-latest]` (`:35`) and the byte_parity step at `:98–103`; `parity-rust` appears nowhere in the workflow. `plans/phase5-ci-capture-recipe-fix-s24.md:9` explicitly records that the job id is `parity`, not `parity-rust`. Qualify the sentence as the plan row's wording and note the actual job id |

Non-blocking observations: the target's "~490" untracked files (`:10`) is volatile (live at 14:30Z:
**567** untracked; the target itself caveats volatility). The map-staleness note in the target is
correct and live (`map :43` mtime 13:22:55Z predates the 13:32:25Z review). The target's claim that
no C2-scoped review is newer than 13:55:12Z still holds (newer reviews mention `C2` only
incidentally; none targets a C2 evidence/report file).

---

## 1. Verified claims — criterion, plan row, INDEX, map and path

| Target claim | Live verification |
|---|---|
| Criterion (`exit :6`): "Rust byte parity passes. Proof: `(cd memdio-rs && cargo test --locked --test byte_parity)` exits 0. **Local-only.**" | **Confirmed** verbatim at `plans/phase5-exit-criteria.md:6` |
| Plan row (`plan :25`): evidence `c2-byte_parity-<os>.txt`, `os ∈ {ubuntu, macos}`; CI artifact `ci/<run-id>/byte_parity-<os>.log`; job `parity-rust` | Plan row text at `plans/phase5-ci-evidence-plan.md:25` confirmed verbatim; **job name is inaccurate live (D4)** |
| `INDEX :12`: "Rust byte parity \| `c2-byte_parity-{ubuntu,macos}.txt` (2) + … \| **PRESENT (ubuntu)** \| macOS file **PENDING** (needs macOS run). Ubuntu file has proper evidence header." and names neither s24 nor final artifact | **Confirmed** at `phase5-results/INDEX.md:12` |
| `path :183` makes the macOS byte-parity leg optional; `:183–184` say "authorize a Mac Mini byte-parity run, or record it as deferred … not required by C2's local-only text" | **Confirmed** at `plans/work-p5-exit-path-s26.md:183–184`; file mtime 14:02:17Z matches target |
| `map :43` says approval is "**version-mismatch**: names `c2-byte-parity-s24.txt` (4,249 B, 06:51); the final 7,551 B file is named only by `review-p5-index-audit-fix-s24.md` (CHANGES_REQUESTED)" | **Confirmed** verbatim at `plans/work-p5-evidence-map-s26.md:43`; map mtime 13:22:55Z (predates 13:32:25Z review) |
| `path :78` still lists "Binding review naming the final 7,551 B file + hash" as remaining action | **Confirmed** at `plans/work-p5-exit-path-s26.md:78` (and records 7,551 B, 72 passed, exit 0) |
| `review-p5-index-audit-fix-s24.md` (08:11:53Z, CR) names the final C2 file in a wider index audit | **Confirmed**: file mtime 08:11:53Z, verdict CHANGES_REQUESTED, `:59` names `c2-byte-parity-final-s24.txt` |

---

## 2. Verified claims — evidence files

| Target claim | Live verification |
|---|---|
| `phase5-results/c2-byte-parity-final-s24.txt` — 7,551 B, 148 L, SHA-256 `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`, tracked, committed `dfdef82`, mtime 07:52:13Z; `C2-VERDICT=PASS`, `run 1: exit code 0`, 72 passed / 0 failed | **Confirmed**: 7,551 B, 148 L, exact hash, mtime `2026-12-17 07:52:13.275746618Z`, `git status --porcelain` empty, `git log -1` `dfdef82`, `git diff dfdef82 HEAD` empty, `git ls-files` tracked; content `:142` 72 passed, `:147` `run 1: exit code 0; output_bytes=3010`, `:148` `C2-VERDICT=PASS` |
| `phase5-results/c2-byte-parity-s24.txt` — 4,249 B, sha `4d16dd2f…`, 102 L, 72 passed, exit 0, 06:51:53Z, tracked | **Confirmed**: 4,249 B, 102 L, sha `4d16dd2f…75b12`, mtime `06:51:53.613023445Z`, tracked/committed `dfdef82`; `:99` 72 passed, `:102` `EXIT CODE: 0` |
| `phase5-results/c2-byte_parity-ubuntu.txt` — 4,538 B, sha `f9304987…`, 92 L, 03:28:32Z, tracked | **Confirmed**: 4,538 B, 92 L, sha `f9304987…143dd`, mtime `03:28:32.463046593Z` (birth `2026-12-16 18:48:26.168136420Z`), tracked/committed `dfdef82`; 72 passed appears at `:33`/`:82` |
| `phase5-results/c2-byte_parity-macos.txt` absent | **Confirmed** absent; `phase5-results/` contains only the three `c2-byte*` evidence files |
| Review #1 RC3 timestamps: mtimes 03:28:32.463Z, 06:51:53.613Z, 07:52:13.276Z; Ubuntu birth 2026-12-16T18:48:26.168Z vs claimed 03:28:02 | **Confirmed** against live `stat` (`%y`, `%w`); 07:52:13.275746618 rounds to the target's `.276Z`; review text has the full nanosecond values |
| Hash report errors: size 7,521 (not 7,551), total 16,308 (not 16,338), "Phase 2" title, 03:28:02 timestamp | **Confirmed** in `plans/work-p5-c2-hash-s26.md:1,32–33,59,90,110,112,191`; live total 7,551+4,249+4,538 = **16,338 B** |

---

## 3. Verified claims — the nine criterion-2-scoped reviews (4 APPROVED / 5 CR)

| # | Review | Live mtime (UTC) | Live verdict | Target's required-change summary verified |
|---:|---|---|---|---|
| 1 | `review-p5-c1-c2-rerun-s23.md` | 03:54:28 | CHANGES_REQUESTED (`:3`) | 3 required changes (stable source state, full output, local-vs-CI/macOS distinction) — confirmed |
| 2 | `review-p5-c2-snapshot-evidence-s24.md` | 06:53:24 | APPROVED (`:3`) | Names `c2-byte-parity-s24.txt` (untracked/new at review time), 82-line verbatim output, `EXIT CODE: 0`; independent rerun rc=0, 72 passed / 0 failed — confirmed (`:3–20`) |
| 3 | `review-p5-c1-c2-rerun-fix-s24.md` | 07:15:28 | CHANGES_REQUESTED (`:3`) | "report truncated, blocker not closed" — confirmed (`:3`) |
| 4 | `review-p5-c1-c2-rerun-fix2-s24.md` | 07:50:56 | APPROVED (`:3`) | Confirms report complete, both reruns against frozen state, 06:51Z `c2-byte-parity-s24.txt` reconciled as historical/unattributed — confirmed (`:3–7`) |
| 5 | `review-work-p5-c2-byte-parity-s25.md` | 13:04:23 | APPROVED (`:3`) | Re-ran `cargo test --locked --test byte_parity`: exit 0, exactly the quoted 72-passed summary (`:9`), `--list` 72 (`:10`), cited suites exist (`:11`), HEAD/branch confirmed (`:13`), Required changes "None. Every factual claim, citation, command and verdict matches the live tree." (`:19`) — all confirmed |
| 6 | `review-work-p5-c2-inventory-s25.md` | 13:05:19 | CHANGES_REQUESTED (heading at **`:6`**, not `:8` — D3) | Six required changes match `:12–17` (HEAD/commit date, clean-tree claim, PARITY ~8 KB vs 14,688 B, `grep -i compose` exit 1, category framing; body verified) — content confirmed; line citation wrong |
| 7 | `review-work-p5-c123-recheck-s26.md` | 13:32:25 | APPROVED (`:3`) | Names final file 7,551 B `b3edf050…7d757` (`:12`); snapshot `p5-final-s24-20261217T075112Z-faa149c6`, manifest `b3944c7e…`, identity `faa149c6…` (`:14`); nine C2 build-input hashes (`:17`); scope discipline quote `:19`; untracked note "report says 97; live now 255" (`:22`) — all confirmed; no required changes |
| 8 | `review-work-p5-c2-inventory-verify-s26.md` | 13:38:33 | CHANGES_REQUESTED (`:3`) | **3 required changes** match `:7–9`: (1) history claim — 8 changed paths via `git diff --name-only df4d6f9 HEAD -- <14 paths>`; (2) scope — 13 core paths + benchmark 14th, `PARITY.md:145–153` five modules; (3) five discrepancies not four, 42 `.pyc` current cache. Verified section (`:13`) matches target: 14 paths exist/tracked, PARITY.md 204 L/14,688 B, `df4d6f9` 33 commits behind dated 2026-12-13 +0530, 46 JSON vectors |
| 9 | `review-work-p5-c2-hash-s26.md` | 13:55:12 | CHANGES_REQUESTED (`:3`) | **4 required changes** match `:16–38`: (1) 7,551 not 7,521 B, total 16,338 not 16,308; (2) distinct hashes not duplicates; report-draft `:45–49` and final-report-draft `:37` role citations (verified live); (3) timestamps/phase label; (4) header-count consistency. Verified section (`:10–12`) matches target |

**Tally:** live verdicts give **4 APPROVED (#2, #4, #5, #7) and 5 CHANGES_REQUESTED (#1, #3, #6,
#8, #9)** — matches the target. Newest overall verdict #9 CR; newest APPROVED #7 — matches.

**Adjacent reviews not counted (4):** all four exist with matching mtimes/verdicts —
`review-p5-c2-ci-cells-plan-s24.md` 07:08:47 CR; `review-p5-index-audit-fix-s24.md` 08:11:53 CR;
`review-p5-final-freeze-s24.md` 08:06:07 CR; `review-p5-evidence-file-audit-s24.md` 08:08:12 CR.
None is a C2 evidence approval.

**"Only APPROVED review naming the final file's exact name, size and hash":** grep across all
`plans/review-*.md` shows only three reviews name `c2-byte-parity-final-s24.txt`:
`review-p5-index-audit-fix-s24.md` (CR), `review-work-p5-c2-hash-s26.md` (CR), and
`review-work-p5-c123-recheck-s26.md` (APPROVED). Confirmed.

---

## 4. Verified claims — supporting facts and follow-ups

| Target claim | Live verification |
|---|---|
| Independently checked facts: 14 inventory paths exist and are tracked; PARITY.md 204 L / 14,688 B; `df4d6f9` ancestor 33 commits behind HEAD dated 2026-12-13 +0530; JSON 46 vectors; 42 `.pyc` in `tests/__pycache__` | **Confirmed** live: all 14 paths tracked (`git ls-files --error-unmatch`), PARITY.md 204 L / 14,688 B, `git rev-list --count df4d6f9..HEAD` = 33, `git show` commit date `2026-12-13 01:03:19 +0530`, `tests/parity_vectors/codec_vectors.json` `vectors` list length 46, `find tests/__pycache__ -name '*.pyc'` = 42 |
| `work-p5-c2-inventory-verify-fix-s26.md` — 13:42:00Z, 153 L, no review file | **Confirmed**: mtime 13:42:00Z, 153 L, 10,522 B; `plans/review-work-p5-c2-inventory-verify-fix-s26.md` absent; no review file names it |
| No fix file exists for `work-p5-c2-hash-s26.md` | **Confirmed**: no `*c2*hash*fix*`; only the hash report and its review exist |
| `work-p5-c2-approval-status-s26.md` — 14:12:11Z, 59 L, unreviewed | **Confirmed**: mtime 14:12:11Z, 59 L, 4,571 B; no review names it |
| `work-p5-c2-final-evidence-s26.md` — 14:04:22Z, states 7,551 B / `b3edf050…` correctly | **Confirmed**: mtime 14:04:22Z, 2,286 B; `:15–16` gives 7,551 B and exact SHA-256 |
| s26 C2 reports: 12 named exist, times 13:01–14:12Z, 19–211 lines; only inventory-verify (#8) and hash (#9) reviewed; others unreviewed | **Confirmed** for the 12 names/times/lines and review status (grep over `plans/review-*.md` finds no review naming the other s26 C2 files); **count omits the target itself (D2)**; live now 14 with `work-p5-c2-prefinal-shas-s26.md` (14:28:56Z, 59 L) |
| s25 pair `work-p5-c2-byte-parity-s25.md` / `work-p5-c2-inventory-s25.md` = #5 / #6 | **Confirmed** |
| `work-p5-evidence-map-s26.md` predates #7 and is stale; `path :78` still requests binding name+hash | **Confirmed** (§1) |
| "The two newest criterion-2-scoped verdicts are CR, both on read-only inventory/hash reports" | **Confirmed**: #8 targets inventory verification; #9 targets hash/size inventory; no newer C2-scoped review exists |

---

## 5. Required corrections to the target (in priority order)

1. **D1 — Fix the capture window (`:8`).** Replace "2026-12-17T14:44–14:58Z" with the actual
   read window, which must end no later than the file's write time **2026-12-17T14:21:48Z** (and
   is after `work-p5-c2-approval-status-s26.md` 14:12:11Z / `path` 14:02:17Z if those were read
   live). The stated window is impossible (file already existed; live clock at check was
   14:29–14:32Z).
2. **D2 — Correct the s26 count (`:216`).** Say "twelve other `plans/work-p5-c2-*-s26.md` reports"
   (13 including this report at capture; 14 live at 14:29Z after `work-p5-c2-prefinal-shas-s26.md`
   appeared at 14:28:56Z, 59 L). The listed 12 names and 13:01–14:12Z / 19–211 L range are correct
   for those twelve.
3. **D3 — Correct verdict-line citations (`:14–15`, `:149`).** `review-work-p5-c2-inventory-s25.md`
   carries `## Verdict: CHANGES_REQUESTED` at `:6` (not `:8`); and among the nine listed reviews
   only that one puts the verdict off line 3, at line 6 — not "two reviews … line 6/8".
4. **D4 — Qualify the workflow job name (`:44–47`).** The plan row at `plan :25` does say
   `parity-rust`, but live `.github/workflows/parity.yml` has one job id `parity` (`:28`) with
   matrix ubuntu/macos (`:35`) and the byte_parity step (`:98–103`). Either quote the plan row
   as-is and note the live job id is `parity`, or correct the live assertion.
5. **Optional note:** the "~490" untracked-file figure (`:10`) is a point-in-time count; live
   at 14:30Z was 567. The report already labels it approximate/growing; no change required if a
   timestamped capture range is fixed under D1.

---

## 6. Read-only statement

Only `plans/work-p5-c2-review-status-check-s26.md` was written. No source, test, evidence,
review, plan, decision, ledger, index or fixture file was modified; no Git-mutating command,
test, build, benchmark, probe or network call was performed. The only tracked working-tree
change observed remains the pre-existing ` M status.md`. All states are point-in-time
observations at 2026-12-17T14:29–14:32Z UTC. This report verifies claims; it approves nothing.
