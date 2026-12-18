# P5 criterion 14 — approval status and latest review verdicts (s26)

**Task:** record criterion 14's approval status and its latest review verdicts, with citations.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, test, evidence,
plan, decision, review or fixture file was edited, created, moved or deleted; no Git mutation; no
network call; no test, build or benchmark.
**Capture:** 2026-12-17T14:34–14:44Z. **Repo:** `/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); tracked tree differs from HEAD only by
` M status.md`; the untracked plan/review set is ~480 files and grows continuously.

**Citations.** `exit :N` = `plans/phase5-exit-criteria.md`; `plan :N` =
`plans/phase5-ci-evidence-plan.md`; `INDEX :N` = `phase5-results/INDEX.md`; `map :N` =
`plans/work-p5-evidence-map-s26.md`; `path :N` = `plans/work-p5-exit-path-s26.md`. Verdicts are quoted
from line 3 of each review unless another line is stated.

---

## 0. Bottom line

**Criterion 14 is APPROVED and bound by path, size and SHA-256.** Three APPROVED reviews name the
evidence file; one of them re-computes its 9,403 B / `8828a0f0…defcb` identity explicitly. The
fixture record covers 4 aggregates × their 20 round docs with every criterion assertion PASS and
`overall: PASS`. The last two C14-scoped verdicts are APPROVED (13:44:17Z and 14:00:50Z).

| Question | Answer | Source |
|---|---|---|
| Criterion | "Phase 4 schema remains compatible." No `aggregate` CLI subcommand; verify the four committed `postfix-parity-*` aggregates or call `run_repeats.aggregate(round_docs)` and require seven checks (both statuses PASS, `wrong_fraction_max == 0.0`, `known_divergences == []`, both `decode_errors_total == 0`, re-aggregated accuracy equals committed) across four fixtures. **Local-only; fixture, no benchmark host.** | `exit :18` |
| Evidence of record | `phase5-results/c14-phase4-schema-fixture.json` — 9,403 B, 275 lines, sha256 `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`, tracked, committed at `dfdef82` (2026-12-17 08:28:07Z), mtime 2026-12-16 18:47Z | live `stat`/`sha256sum`/`git log`; `map :55`, `:115–117` |
| Recorded result | `"criterion": 14`; `cli_subcommand_check.has_aggregate_subcommand: false`, verdict PASS; 4 fixtures (mac2 short/long, a37 short/long), each 5 round docs, all check verdicts PASS, `reaggregation.verdict: PASS` with empty `diff`; `"overall": "PASS"` | evidence `:1–19`, `:33–83`, `:275` |
| Binding approvals | `review-p5-c14-hash-audit-s24.md:3` (APPROVED 09:04:00; re-computes `9,403 B` / `8828a0f0…defcb`, `:9`); `review-p5-c14-repro-recheck-fix-s24.md:3` (APPROVED 08:28:43; names the evidence file, `:23`); `review-p5-c14-live-fixture-manifest-s24.md:3` (APPROVED 09:53:25; names it in the "Reviewed" line `:4`) | §3 |
| Latest C14 verdicts | **APPROVED** 14:00:50Z (`review-work-p5-c14-round-consistency-fix-s25.md:3`) and **APPROVED** 13:44:17Z (`review-work-p5-c14-rounds-verify-s26.md:3`) | §4 |
| Open items | CLI-contract document is **CHANGES_REQUESTED** (12:56:55Z) with no fix — `path :90`'s "+ CLI contract APPROVED" is not supported for that document; five hash-census verdicts are CR and their fixes unreviewed; the part-A exit-audit fix is unreviewed; 15 of 16 s26 C14 reports are unreviewed; `INDEX :5` still says c14 is untracked | §5–§6 |

---

## 1. The criterion and its proof form

- **Text** (`exit :18`, condensed): `memdio-rs/bench/run_repeats.py` must have **no `aggregate` CLI
  subcommand** (options are only `--host/--workload/--rounds/--seed/--gate-dir/--workdir/
  --attestation/--out/--dry-run/--selftest`); verify either the committed `postfix-parity-v1`
  aggregate directly or call `run_repeats.aggregate(round_docs)`, and require the seven listed checks
  across the four committed fixtures (`phase4-results/{mac2,a37}/results/{short,long}/
  postfix-parity-{mac,a37}.json`, five round docs each). There is **no flat
  `accuracy.decode_errors_total` field**. **Local-only**; uses fixtures, not a benchmark host.
- **Plan row:** `c14-phase4-schema-fixture.json` — "the fixture path, exact `run_repeats.py aggregate`
  invocation, and the asserted fields (`accuracy.*.status == PASS`, `wrong_fraction…`)" (`plan :37`;
  naming summary `plan :67`).
- **Index row:** `INDEX :24` — "Phase 4 schema compatible | `c14-phase4-schema-fixture.json` |
  **PRESENT** | Seven checks from exit-criteria item 14. Proper evidence header (JSON with fixture
  paths, checks, verdicts)."
- **Index caveats:** `INDEX :5` still states that `c14` is untracked — **stale**: the file is tracked
  and has been since `dfdef82`. `INDEX :69` calls the JSON structure "not a text header but
  sufficient".
- **Counting note:** the criterion enumerates **seven** checks; the JSON asserts **eight** rows per
  fixture (the six accuracy predicates, the flat-field absence, and re-aggregation equality).
  APPROVED reviews use both counts — `review-p5-c14-command-check-s24.md:11` says "eight checks",
  `review-work-p5-c14-rounds-verify-s26.md` says "4 fixtures × 7 PASS checks", `path :90` says
  "4 fixtures × 7 checks". The evidence is accepted under either convention; the criterion's own
  seven items are all covered.

---

## 2. The evidence record (9,403 B, 275 lines, tracked, unmodified)

Structure read live (`head`/`tail`):

- `"criterion": 14`, `"plan": "plans/phase5-exit-criteria.md"`.
- `cli_subcommand_check`: invocation `python memdio-rs/bench/run_repeats.py --help`,
  `has_aggregate_subcommand: false`, the ten long options listed, `verdict: PASS` (`:4–20`).
- `fixtures[]`: four entries, each with `aggregate_path`, five `round_docs`
  (`postfix-timing-*-r01..r05.json`), `workload`, `n_round_docs: 5`, a `checks[]` array whose every
  `verdict` is `PASS`, a `reaggregation` object (`invocation:
  run_repeats.aggregate(<5 round docs …>)`, `asserted: regenerated accuracy block == committed
  accuracy block`, `verdict: PASS`, `diff: {}`) and `verdict: PASS` (`:22–273`).
- `"overall": "PASS"` (`:275`).

The evidence map records it as 9,403 B / `8828a0f0…` with "4 fixtures × 7 checks,
`has_aggregate_subcommand: false`" and notes "The 08:28 review names the file" (`map :115–117`).

---

## 3. Approval status in detail

**Identity + execution binding (three APPROVED reviews).**

- `plans/review-p5-c14-hash-audit-s24.md` — "**Verdict: APPROVED**" (`:3`, 09:04:00Z, 22 lines).
  Reviewed `plans/work-p5-c14-hash-audit-s24.md` (123 lines) and re-computed the target hash:
  "`sha256sum phase5-results/c14-phase4-schema-fixture.json` = `8828a0f0...defcb`, 9,403 B — exactly
  as the audit states" (`:9`). This is the **path + size + hash** binding.
- `plans/review-p5-c14-repro-recheck-fix-s24.md` — "**Verdict: APPROVED**" (`:3`, 08:28:43Z, 27
  lines). Reviewed the 256-line fix against both required changes of the 08:16:54Z CHANGES_REQUESTED
  review and criterion 14 (`exit :18`). It records fixture sizes/hashes (9628/9622/9735/9713 B) and
  states "evidence `c14-phase4-schema-fixture.json` 9403 B present" (`:23`).
- `plans/review-p5-c14-live-fixture-manifest-s24.md` — "**Verdict: APPROVED**" (`:3`, 09:53:25Z).
  "Reviewed: `plans/work-p5-c14-live-fixture-manifest-s24.md` (142 lines) against
  `phase5-results/c14-phase4-schema-fixture.json` and the `work-p5-c14-*-s24` records" (`:4`).
- `plans/review-p5-c14-command-check-s24.md` — "**Verdict: APPROVED**" (`:3`, 06:47:05Z). This one
  does **not** name the file; it re-ran the checklist §7 body and the durable reproduction in memory,
  independently loaded the four aggregates plus their five round docs and called
  `run_repeats.aggregate(round_docs)`: "All four regenerated `workloads.<wl>.accuracy` blocks exactly
  equalled their committed blocks. Each fixture passed all eight checks (six accuracy predicates,
  absence of the flat `decode_errors_total`, and exact re-aggregation equality)" (`:11–16`).
- `plans/review-p5-c14-repro-fix2-s24.md` — "**Verdict: APPROVED**" (`:3`, 07:15:24Z), on the honest
  two-part authoritative-check fix requested by the s23 review.

**What is approved:** the fixture record's identity and its assertion content, plus repeated
independent re-aggregation of the four committed accuracy blocks (parsed-object equality, see §5).
**What is not approved:** several surrounding audit threads (§5), including the document literally
titled "CLI contract".

**Superseded CHANGES_REQUESTED verdicts (history).**

- `review-p5-c14-command-repro-s23.md:3` (04:03:36Z) — overstated what its "authoritative check"
  executed; no durable reproduction command.
- `review-p5-c14-repro-recheck-s24.md:3` (08:16:54Z) — fixture data still satisfied the criterion, but
  the re-check lacked the claimed runnable artifact.
- `review-p5-c14-parta-exit-audit-s24.md:3` (08:54:06Z) — one inconsistency in the proposed
  `sys.exit(1)` snippet's evidence-path claim; the fail-open defect analysis was accepted.

---

## 4. Review census (C14-scoped reviews, chronological)

| # | Review | Time (UTC) | Verdict | Target / note |
|---:|---|---|---|---|
| 1 | `review-p5-c14-command-repro-s23.md` | 04:03:36 | **CHANGES_REQUESTED** | `work-p5-c14-command-repro-s23.md` |
| 2 | `review-p5-c14-command-check-s24.md` | 06:47:05 | **APPROVED** | re-ran fixture + re-aggregation; does not name the evidence file |
| 3 | `review-p5-c14-repro-fix2-s24.md` | 07:15:24 | **APPROVED** | `…repro-fix2-s24.md` two-part check |
| 4 | `review-p5-c14-repro-recheck-s24.md` | 08:16:54 | **CHANGES_REQUESTED** | `…repro-recheck-s24.md` |
| 5 | `review-p5-c14-repro-recheck-fix-s24.md` | 08:28:43 | **APPROVED** | `…repro-recheck-fix-s24.md`; names the evidence file |
| 6 | `review-p5-c14-parta-exit-audit-s24.md` | 08:54:06 | **CHANGES_REQUESTED** | `…parta-exit-audit-s24.md` |
| 7 | `review-p5-c14-hash-audit-s24.md` | 09:04:00 | **APPROVED** | `…hash-audit-s24.md`; re-computes 9,403 B / `8828a0f0…` |
| 8 | `review-p5-c14-live-fixture-manifest-s24.md` | 09:53:25 | **APPROVED** | `…live-fixture-manifest-s24.md`; names the file |
| 9 | `review-work-p5-c14-hash-crosscheck-s24.md` | 10:28:43 | **CHANGES_REQUESTED** | hash ledger did not record the 24 fixture hashes it claimed |
| 10 | `review-work-p5-c14-fixture-hash-final-census-s24.md` | 11:38:07 | **CHANGES_REQUESTED** | census incomplete (one file inspected, 23 rows pending); wrong `d424815f…` attribution |
| 11 | `review-work-p5-c14-hash-fix-verify-prep-s24.md` | 11:42:36 | **CHANGES_REQUESTED** | verify-prep for the hash fix |
| 12 | `review-work-p5-c14-hash-crosscheck-fix-s24.md` | 11:46:02 | **CHANGES_REQUESTED** | fix of the cross-check ledger |
| 13 | `review-work-p5-c14-cli-contract-s25.md` | 12:56:55 | **CHANGES_REQUESTED** | CLI-contract doc: 5 required changes (seed paths, option count 10 not 9, invalid fixture template, unusable snapshot citation, inaccurate "Overall status: APPROVED" label) |
| 14 | `review-work-p5-c14-fixture-census-s25.md` | 12:57:58 | **CHANGES_REQUESTED** | census values reproduce (24 paths, 129,532 B, 24/24) but the reproduction command neither checks snapshot copies nor exits nonzero on mismatch |
| 15 | `review-work-p5-c14-round-consistency-s25.md` | 13:03:46 | **CHANGES_REQUESTED** | `claim_eligible` mis-attributed to round docs (0/20); older `mac/` tree count wrong (15, not 20) |
| 16 | `review-work-p5-c14-rounds-verify-s26.md` | 13:44:17 | **APPROVED** | verifies 24 paths, 4 aggregates, 20 round docs, 20/20 hashes, four medians, `overall: PASS`; notes the `phase4-results/mac/` discrepancy is correctly scoped |
| 17 | `review-work-p5-c14-round-consistency-fix-s25.md` | 14:00:50 | **APPROVED** | three prior required changes resolved; re-verifies 9,403 B / `overall: PASS`, 0/20 `claim_eligible`, 2/15 `mac/` counts, four medians |

Tally: **7 APPROVED, 10 CHANGES_REQUESTED**. Newest verdict: #17 (APPROVED). Newest verdict on a
previously rejected target: also #17, which closes the round-consistency line (13:03:46Z CR →
14:00:50Z APPROVED).

---

## 5. Latest verdicts and what remains open

**Latest two verdicts (both APPROVED).**

- #17 (14:00:50Z) re-verified: 24 fixture files (4 aggregates + 20 round docs) parse, `rounds_total: 5`,
  `valid: true`; 20/20 artifact `bytes`/`sha256` match disk; `round_files` basenames match; per-round
  speedups and medians equal `workloads.<wl>.speedup.{per_round,median_of_rounds}` with the four
  constants `0.9710127329896368`, `0.9700022028564146`, `1.2577068955445934`, `0.9385577780568831`;
  round `harness`/`gate_artifact`/`seed` match the aggregate; evidence record 9,403 B with
  `criterion: 14`, `overall: PASS`; limits (`required_speedup` 1.3, gate-failure strings,
  `decision_grade` true for mac2 / false for a37) match. It notes the Appendix A1 repo-wide
  "30 round docs" is a point-in-time count (35 at check) and the load-bearing claim (0 contain
  `claim_eligible`) holds.
- #16 (13:44:17Z) independently reproduced the same facts, including the one reported discrepancy
  (`phase4-results/mac/` holds 2 aggregates and 15 round docs, not "4 + 20").

**Open, and directly relevant to the approval statement.**

1. **CLI contract is not approved.** The only document titled CLI contract
   (`work-p5-c14-cli-contract-s25.md`, 93 L) is **CHANGES_REQUESTED** with five required changes
   (#13), and no fix file exists. The review explicitly warns that
   `review-p5-c14-command-check-s24.md:3–11` "approves the earlier command-check work, not this new
   document" and that the report's own "Overall status: APPROVED" label is wrong. `path :90`'s
   "CLI contract APPROVED" therefore refers, at most, to the CLI behaviour checks inside #2 (help
   exit 0, positional `aggregate` rejected with exit 2, option contract) — not to the CLI-contract
   document. The criterion's CLI requirement (no `aggregate` subcommand) is nevertheless covered by
   the evidence's `cli_subcommand_check: PASS` and by #2/#17.
2. **Hash-census thread unresolved on review.** Five consecutive CR verdicts (#9–#12, #14); the
   s25 census review records that the **values** reproduce (24 unique paths, 129,532 B, 24/24 live and
   snapshot matches, manifest identity `faa149c6…`) and requires only a fail-closed reproduction
   command. The fixes `work-p5-c14-fixture-census-fix-s25.md` (13:06:37Z, 209 L, states exit 0 and
   24/24 live+snapshot matches) and `work-p5-c14-fixture-hash-final-census-fix-s24.md` (11:45:51Z,
   140 L) are **unreviewed**. `path :90`'s "s25 census 24/24 byte-identical/consistent" is the fix's
   claim, not an approved statement.
3. **Part-A exit-audit fix unreviewed.** #6 rejected one evidence-path claim; the fix
   `work-p5-c14-parta-exit-audit-fix-s24.md` (08:59:11Z, 186 L, records `PART_A_EXIT=0`/`1`
   fail-closed behaviour) has no review. `path :90` lists "Close residual audit gaps G9" as the
   remaining action, naming exactly this fix and the census fix.
4. **Counting conventions.** The 7-vs-8 check count (§1) is a convention difference between APPROVED
   reviews, not a disagreement about the evidence: both counts are satisfied by the JSON.

---

## 6. s26 C14 documents and their review status (scope boundary)

Sixteen `plans/work-p5-c14-*-s26.md` reports exist (13:03–14:16Z, 21–191 lines):
`aggregate-check`, `aggregate-count`, `aggregate-facts`, `aggregates`, `consistency`, `count`,
`files`, `measures-facts`, `measures`, `median-recheck`, `round-check`, `round-names`,
`round-speedups`, `rounddoc-hashes`, `rounds-verify`, `variance`. **Only `work-p5-c14-rounds-verify-s26.md`
is reviewed (#16, APPROVED).** The other fifteen — including the large `round-speedups` (154 L) and
`variance` (174 L) analyses and the `aggregate-check` (74 L, 14:16Z) — are unreviewed.

`INDEX` remains stale in one place (`:5`, "c14 … untracked") and correct in another (`:24`,
PRESENT). The evidence map's C14 row records the binding and the CR on the round-consistency line
(`map :55`), and its summary calls C14 one of the eleven criteria with a review that names the exact
final file (`map :134`).

---

## 7. Read-only statement and caveats

No file other than this report was written; no Git mutation, no network call, no test execution, no
build, no benchmark. Sizes/hashes/mtimes were read with `stat`, `sha256sum`, `git ls-files`,
`git log`; the evidence structure with `head`/`tail`/`grep`; quotes come from the cited lines.

Caveats: (a) time-scoped counts on a shared, volatile worktree (the round-doc census moves as new
files appear — #17 records 35 `postfix-timing-*` files against a report's 30); (b) "bound" here is
stronger than for most criteria because #7 states the size and hash, but #7's scope is a hash-audit
report, not the evidence file itself — the binding is by stated identity, as `map :55` records;
(c) this report does not re-run the aggregate function, does not re-adjudicate the criterion, and
does not decide whether the exit-path's CLI-contract phrase is a typo or a reference to #2's CLI
checks — it records that no APPROVED review of the CLI-contract document exists.
