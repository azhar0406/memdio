# P5 criterion 1 — approval status and latest review verdicts (s26)

**Task:** record criterion 1's approval status and its latest review verdicts, with citations.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, test, evidence,
plan, decision, review or fixture file was edited, created, moved or deleted; no Git mutation; no
network call; no test, build or benchmark.
**Capture:** 2026-12-17T14:10–14:16Z. **Repo:** `/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); tracked tree differs from HEAD only by
` M status.md`; 462 untracked plan/review files at capture.

**Citations.** `exit :N` = `plans/phase5-exit-criteria.md`; `plan :N` =
`plans/phase5-ci-evidence-plan.md`; `INDEX :N` = `phase5-results/INDEX.md`; `map :N` =
`plans/work-p5-evidence-map-s26.md`; `path :N` = `plans/work-p5-exit-path-s26.md`; `ledger :N` =
`plans/work-p5-approvals-ledger-s26.md`. Review verdicts come from line 3 of each named review unless
a different line is given.

---

## 0. Bottom line

**Criterion 1's evidence is PASS locally, but its approval is NOT bound to the final file.** Two
APPROVED reviews exist in the C1 chain, yet neither names the 5,093 B final evidence file; the
criterion-scoped approvals name the earlier 1,264 B generation. One APPROVED inventory review does
reference the final file, without size/hash binding. This is the single binding gap `path :77`
already records, and it is a documentation/allocation gap — not a failing check.

| Question | Answer | Source |
|---|---|---|
| Criterion | "Golden vectors are stable. Proof: `python memdio-rs/tests/gen_parity_goldens.py --check` exits 0. **Local-only.**" | `exit :5` |
| Evidence of record | `phase5-results/c1-goldens-check-final-s24.txt` — 5,093 B, 80 lines, sha256 `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea`, tracked (blob `2232c07`), committed at `dfdef82`, mtime 07:52:11Z | live `stat`/`sha256sum`/`git ls-files`; `map :43`; `path :77` |
| Recorded result | two runs, each `exit code: 0`, complete output `--check OK: no drift` (21 B), `C1-VERDICT=PASS` | evidence file `:61–63`, `:72–74`, `:78–80` |
| Criterion-scoped approval | **APPROVED but non-binding**: `review-p5-c1-c2-rerun-fix2-s24.md:3` (07:50:56Z) and `review-p5-c1-snapshot-evidence-fix-s24.md:3` (08:22:05Z); neither names the final file | `map :43`; `path :77` |
| Only review naming the final file | `review-p5-c11-evidence-inventory-s24.md` (APPROVED, 08:20:52Z) — references `c1-goldens-check-final-s24.txt` at `:14` while inventorying C11; no size/hash of the C1 artifact in that line | `map :43`; review `:14` |
| Latest C1-scoped verdict | **CHANGES_REQUESTED** at 14:03:16Z (`review-work-p5-c1-golden-check-fix-s25.md:3`); the other s25 C1 reviews are CR (12:53:24Z, 13:02:05Z). Newest approval anywhere in the C1 chain is 08:22:05Z | §4 |
| Live status at HEAD | `--check` exit 0, `--check OK: no drift`; 3/3 golden hashes and 11/11 inputs match the final snapshot manifest | s26 reports, §5 |

**Net:** criterion 1 is satisfied by execution and by an approved evidence chain, but the approval
does not attach to the final 5,093 B artifact, so the criterion's *approval status* is "approved
chain, unbound final file" — the precise gap `path :77` lists as "Binding review naming the 5,093 B
final file + hash".

---

## 1. The criterion and its proof form

- **Text:** `python memdio-rs/tests/gen_parity_goldens.py --check` exits 0; **Local-only**
  (`exit :5`).
- **Plan form:** "command echo + exit 0 + regenerated-vs-golden diff (must be empty)"; the naming
  summary lists `phase5-results/c1-goldens-check.txt` as the C1 evidence name (`plan :25`, `:56`).
- **Index row:** `INDEX :13`-family row 1 — "Golden vectors stable | `c1-goldens-check.txt` |
  **PRESENT** | Command echo + exit 0 + empty diff required. Proper evidence header (Host OS, UTC
  timestamp, tool versions)." (row at `INDEX :12`/`:13` region; row text confirmed live).
- **No CI obligation:** criterion 1 is local-only; no workflow run is owed for it (`exit :5`;
  `plan :25`).

---

## 2. Evidence lineage (three tracked files)

| File | Size / lines | SHA-256 | mtime | Tracked | Recorded result | Review status |
|---|---|---|---:|---|---|---|
| `phase5-results/c1-goldens-check.txt` | 3,003 B / 51 | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` | 03:27:59Z | yes (blob `4dea9ae`) | 03:23Z dirty-worktree run | labeled **HISTORICAL** by `review-p5-c1-c2-rerun-fix2-s24.md:45`; superseded |
| `phase5-results/c1-goldens-check-s24.txt` | 1,264 B / 22 | `17d6f8244275c4c85101901940d52e2abc624187a1add01657ccfbe6bec4ecbe` | 07:45:18Z | yes (blob `1d18d9d`) | 07:45Z run | **APPROVED chain, but this is the file those reviews name** (`review-p5-c1-snapshot-evidence-fix-s24.md:9` calls it HISTORICAL); superseded by the final file |
| **`phase5-results/c1-goldens-check-final-s24.txt`** | **5,093 B / 80** | **`0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea`** | **07:52:11Z** | **yes (blob `2232c07`)** | **run 1 + run 2 each exit 0, `--check OK: no drift`, `C1-VERDICT=PASS`** | **no C1-scoped review names it**; referenced by `review-p5-c11-evidence-inventory-s24.md:14` (APPROVED 08:20:52Z) |

All three are tracked and unmodified since `dfdef82` (2026-12-17 08:28:07Z). The final file records
the two-run freeze at HEAD `64fae9b` with the full header (host Debian 12 / Linux 7.0.0-38, UTC
07:52:10–11Z, toolchain pins, snapshot id `p5-final-s24-20261217T075112Z-faa149c6`, manifest
`b3944c7e…`) — see `phase5-results/c1-goldens-check-final-s24.txt:1–20`.

---

## 3. Approval status in detail

**What is approved, and what it targets.**

- `plans/review-p5-c1-c2-rerun-fix2-s24.md` — "**Verdict: APPROVED.** Dev closed all three required
  changes of `plans/review-p5-c1-c2-rerun-fix-s24.md`: the report is complete (§§3–5 present), both
  criteria were actually rerun against the C12 frozen state …" (`:3`; review mtime 07:50:56Z,
  `ledger :84`, row 16). Its §"Historical labels" line names
  `c1-goldens-check.txt` (03:23Z) and `c1-goldens-check-s24.txt` (`:45`) — i.e. the older
  generations — and the rerun it approves is the 07:47:58–59Z frozen-state run.
- `plans/review-p5-c1-snapshot-evidence-fix-s24.md` — "**Verdict: APPROVED.** The fix fully addresses
  the single required change: it labels the earlier 07:45Z check/report as historical, cites the
  approved 07:47:58Z frozen-state C1 run as current evidence, and proves snapshot-byte attribution
  for the C1 input set through per-file manifest hashes …" (`:3`; 08:22:05Z, `ledger :95`, row 27).
  At `:9` it names `phase5-results/c1-goldens-check-s24.txt` as one of the files labelled
  HISTORICAL. It does **not** name `c1-goldens-check-final-s24.txt`.
- `plans/review-p5-c11-evidence-inventory-s24.md` — "**Verdict: APPROVED.** The submitted
  `plans/work-p5-c11-test-evidence-s24.md` (197 lines) is an accurate, honestly-scoped evidence
  inventory for criterion 11." (`:3`; 08:20:52Z, `ledger :94`, row 26). At `:14` it confirms the
  frozen-state anchors "all match `c1-goldens-check-final-s24.txt` at the cited lines" — the only
  approval that references the final file, and it does so inside a C11 inventory, without stating
  the C1 artifact's size or hash.

**Consequences.**

- The evidence map therefore classifies C1 as **version-mismatch**, not bound: "both name
  `c1-goldens-check-s24.txt` (1,264 B, 07:45); the final 5,093 B file is named only by an inventory
  audit, `review-p5-c11-evidence-inventory-s24.md:14` (APPROVED 08:20)" (`map :43`).
- The exit-path table records the same: "APPROVED, but both reviews name the earlier 1,264 B file
  (non-binding to final file) | Obtain a binding review naming the 5,093 B final file + hash" (`path
  :77`).
- The evidence map's cross-cutting finding names C1 among the five criteria without a binding
  approval (`map :134–135`: "Five do not: C1 and C2 (approvals name earlier generations), C7 …, C13
  and C16 …").

**Why the earlier CHANGES_REQUESTED verdicts are history, not current rejection.**

- `review-p5-c1-c2-rerun-s23.md:3` (03:54:28Z) rejected the s23 rerun as "historical dirty-worktree
  observations".
- `review-p5-c1-c2-rerun-fix-s24.md:3` (07:15:28Z) rejected the truncated fix.
- `review-p5-c1-snapshot-evidence-s24.md:3` (07:51:10Z) rejected the 07:45Z live-worktree observation
  as not snapshot-attributable.
- Each was closed by the next generation: fix2 (APPROVED 07:50:56Z) and the snapshot-evidence fix
  (APPROVED 08:22:05Z). The 1,264 B file those reviews bind is itself labelled HISTORICAL in the
  approved fix — an internal inconsistency of the approval chain: the approved text points to the
  5,093 B file, while the review machine names the 1,264 B one.

---

## 4. Review census (C1-scoped reviews, chronological)

| # | Review | Time (UTC) | Verdict | Target |
|---:|---|---|---|---|
| 1 | `review-p5-c1-c2-rerun-s23.md` | 03:54:28 | **CHANGES_REQUESTED** | `work-p5-c1-c2-rerun-s23.md` |
| 2 | `review-p5-c1-c2-rerun-fix-s24.md` | 07:15:28 | **CHANGES_REQUESTED** | `work-p5-c1-c2-rerun-fix-s24.md` |
| 3 | `review-p5-c1-c2-rerun-fix2-s24.md` | 07:50:56 | **APPROVED** | `work-p5-c1-c2-rerun-fix2-s24.md` (names the 1,264 B file) |
| 4 | `review-p5-c1-snapshot-evidence-s24.md` | 07:51:10 | **CHANGES_REQUESTED** | `work-p5-c1-snapshot-evidence-s24.md` |
| 5 | `review-p5-c11-evidence-inventory-s24.md` | 08:20:52 | **APPROVED** | `work-p5-c11-test-evidence-s24.md`; references the 5,093 B file at `:14` |
| 6 | `review-p5-c1-snapshot-evidence-fix-s24.md` | 08:22:05 | **APPROVED** | `work-p5-c1-snapshot-evidence-fix-s24.md` (names the 1,264 B file as HISTORICAL) |
| 7 | `review-work-p5-c1-inputs-s25.md` | 12:53:24 | **CHANGES_REQUESTED** | `work-p5-c1-inputs-s25.md` |
| 8 | `review-work-p5-c1-golden-check-s25.md` | 13:02:05 | **CHANGES_REQUESTED** | `work-p5-c1-golden-check-s25.md` |
| 9 | `review-work-p5-c1-golden-check-fix-s25.md` | 14:03:16 | **CHANGES_REQUESTED** | `work-p5-c1-golden-check-fix-s25.md` |

Tally: **3 APPROVED, 6 CHANGES_REQUESTED**. Of the three approvals, two are criterion-scoped but bind
the older file (#3, #6), and one is a C11 inventory that merely cites the final file (#5).

**Latest verdicts (#7–#9) and their substance:**

- #9 (`14:03:16Z`) requires two corrections in the s25 fix: (a) the "check mode performs no write"
  claim is wrong — `check()` calls `rustfmt_text()`, which writes, invokes rustfmt on, and unlinks a
  temporary `.rs` file (`work-p5-c1-golden-check-fix-s25.md:23–25,44,68`); (b) the comparison and
  determinism claims must be bounded — `stable_document()` retains `generator`, `signal_sidecar`,
  `signals_sha256`, JSON is compared in that projection and Rust as normalized tokens, and two
  matching runs establish two observed results, not general cross-host determinism. The review's
  "Verified" section confirms the 03:23:47–03:23:59Z window, all three golden sizes/hashes, the
  two 21-byte outputs and the scoped clean Git status, and states it did not rerun the generator.
- #8 (`13:02:05Z`) is a full re-execution review of `work-p5-c1-golden-check-s25.md`; verdict
  CHANGES_REQUESTED.
- #7 (`12:53:24Z`) is CHANGES_REQUESTED on `work-p5-c1-inputs-s25.md`; its fix
  (`plans/work-p5-c1-inputs-fix-s25.md`, 13:04:17Z) has **no review**.

No later review exists: `ls plans/review-*` shows nothing C1-scoped after 14:03:16Z.

---

## 5. Live status at HEAD (context, from unreviewed s26 reports)

Nine `work-p5-c1-*-s26.md` reports exist (13:31–14:05Z, 24–170 lines), **all unreviewed**:

- `work-p5-c1-check-exit-s26.md` — `.venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check`
  → exit 0, `--check OK: no drift`, at `e1b9066` (its own bottom line).
- `work-p5-c1-golden-hashes-s26.md` — 3/3 golden artifact hashes match the final snapshot manifest.
- `work-p5-c1-check-snapshot-s26.md` — 4/4 golden sha256 + sizes reproduce in snapshot tree and live
  worktree; all `origin=tracked`.
- `work-p5-c1-inputs-verify-s26.md` — 11/11 input hashes from the s25 fix report match live files.
- Plus `work-p5-c1-check-mode-s26.md`, `work-p5-c1-golden-exists-s26.md`,
  `work-p5-c1-golden-names-s26.md`, `work-p5-c1-golden-sizes-s26.md`,
  `work-p5-c1-inputs-facts-s26.md` — descriptive checks, no verdicts of their own.

These corroborate that the goldens are unchanged at HEAD, but per `map :136–139` a recheck report is
not itself an approval of the evidence file. They do not close the binding gap.

---

## 6. What would change the status

Only a new **binding** review — an APPROVED review that names
`phase5-results/c1-goldens-check-final-s24.txt`, its 5,093 B size and its sha256 `0b8f76d4…` —
would move C1 from "approved chain, unbound final file" to "approved and bound" (`path :77`;
`map :43`). The criterion's pass/fail result is not in question: the recorded command exits 0 and
the live re-execution at HEAD exits 0. The open items are paperwork:

1. the missing binding review (§3–§4);
2. the s25 line is still CHANGES_REQUESTED at both generations (#8, #9), with its fix (#9's target)
   now itself CR — no approved s25 C1 report exists;
3. `work-p5-c1-inputs-fix-s25.md` and all nine s26 C1 reports are unreviewed;
4. `INDEX :12–13` still names `c1-goldens-check.txt` (the 3,003 B historical file), not the final
   evidence file — a naming/index inconsistency of the same kind recorded for C3.

---

## 7. Read-only statement and caveats

No file other than this report was written; no Git mutation, no network call, no test execution, no
build, no benchmark. Sizes/hashes were read with `stat`, `sha256sum`, `git ls-files` and `git log`;
verdicts and quotes were read from the review and evidence files at the cited lines.

Caveats: (a) file inventory and mtimes are point-in-time on a shared worktree with 462 untracked
files that other sessions keep writing; (b) the approvals ledger is itself CHANGES_REQUESTED
(`review-work-p5-approvals-ledger-s26.md:3`, mtime-based "current" inference), so it is used only to
corroborate that the reviews exist and when they ran; (c) the C1 chain spans s23–s26 and several
approved documents describe earlier generations — this report records the mapping, not a new
adjudication of criterion 1; (d) the live re-executions cited in §5 were produced by other s26
reports and are unreviewed, so they are context, not approved evidence.
