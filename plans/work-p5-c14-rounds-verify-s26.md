# WORK — P5-C14 round-consistency claims verification (s26)

**Task:** verify the claims in `plans/work-p5-c14-round-consistency-s25.md` against the live
C14 fixture JSON files.

**Mode:** READ-ONLY. Only this report file was written. No fixture, round doc, evidence file,
source, plan or decision file was edited; no git mutation; no benchmark, test or build was run.
All work was JSON parsing, hashing and file-existence checks in memory.

**Capture:** 2026-12-17T13:03Z · repo `/home/node/work/memdio` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` · branch `phase5-parity`. The older report records
the same HEAD (`e1b9066`), so the findings below are not explained by a HEAD change.

## Verdict

**All seven numbered checks, the PASS result and every "Limits" statement reproduce exactly
against the live fixture JSONs (0 discrepancies).** One **non-load-bearing parenthetical scope
note** is inaccurate: the older `phase4-results/mac/` tree holds **2 aggregates + 15 round
docs**, not "4 aggregates + 20 round docs". This concerns an out-of-scope tree and does not
affect the verification of the 24 C14 fixture files (mac2 + a37), which fully passes.

## 1. Verified claims (all PASS)

| # | Claim in s25 report | Live result |
|---|---|---|
| 1 | 24 fixture JSONs + 9,403 B evidence record load as JSON; 0 parse failures | **PASS** — 25 documents parsed, 0 failures; evidence record is 9,403 B. |
| 2 | 4 aggregates + 20 round docs; each aggregate dir has 5 round docs (`rounds_total: 5`, `valid: true`) | **PASS** — 4+20=24; every one of the 4 dirs has r01–r05; all 20 round docs have `rounds_total=5`, `valid=true`. |
| 3 | Each aggregate `artifacts` lists exactly its 5 round docs as roles `r01`–`r05`; recorded `bytes`/`sha256` match disk | **PASS** — all 4 aggregates: roles `['r01'..'r05']`, 0 size mismatches, 0 hash mismatches, 0 missing. |
| 4 | Aggregate `round_files` basenames identical to actual files | **PASS** — all 4 aggregates (checked under `workloads.<wl>.round_files`). |
| 5 | Round `gate_snapshot.codec.speedup` == aggregate `speedup.per_round`; median of 5 == `median_of_rounds`, with the four quoted constants | **PASS** — per-round sequences match in order for all 20 rounds; medians: mac2/short `0.9710127329896368`, mac2/long `0.9700022028564146`, a37/short `1.2577068955445934`, a37/long `0.9385577780568831` — all four quoted constants match (values located under `workloads.<wl>.speedup.per_round` / `.median_of_rounds`). |
| 6 | Round `harness` == aggregate's; `gate_artifact` and `seed` match aggregate workload entry | **PASS** — all 20 rounds match their aggregate's `harness` and `workloads.<wl>.gate_artifact` / `.seed`. |
| 7 | Evidence record: `criterion: 14`, `overall: PASS`, 4 fixtures each with 7 PASS checks and PASS verdict, `cli_subcommand_check` PASS, all listed paths exist | **PASS** — all sub-claims hold; the record lists exactly the 24 in-scope fixture paths (set equality with the 24 live files). |
| Result | PASS — 24 files parse and match aggregates | **PASS** (consistent with checks 1–7). |
| Limits | Rounds carry `exit_code: 1`, gate not passed, `required_speedup` 1.3 unmet, `valid: true`, `claim_eligible: true`; a37 `decision_grade: false`, mac2 `true` | **PASS** — all 20 rounds: `exit_code=1`, `gate_snapshot.gate.passed=false`, `gate_snapshot.required_speedup=1.3`, `valid=true`; aggregate `workloads.<wl>.claim_eligible=true`; decision grades as stated. |

Minor path clarification (not an error): `required_speedup` lives at `gate_snapshot.required_speedup`
(not under `gate_snapshot.gate`), and `claim_eligible` lives at `workloads.<wl>.claim_eligible` on
the aggregates (not on the round docs). The report states these facts without naming a path, so
the claims remain correct.

## 2. Discrepancy found — out-of-scope parenthetical

The Scope section (`:21–22`) states: "An older `phase4-results/mac/` tree also holds 4 aggregates
+ 20 round docs; it is not part of the C14 fixture set, which references `mac2`."

- **The exclusion is correct:** the 24 C14 files are the `mac2` (short/long) and `a37`
  (short/long) sets, confirmed by set equality with the evidence record's 24 listed paths. The
  `work-p5-c14-live-fixture-manifest-s24.md:108,136` "4 aggregates + 20 round files = 24"
  describes that C14 set, not the older `mac/` tree.
- **The count is inaccurate:** the live `phase4-results/mac/` tree contains **2** aggregates
  (`results/short/postfix-parity-mac.json`, `results/long/postfix-parity-mac.json`) and **15**
  `postfix-timing-*.json` round docs — 5 in `results/short`, 5 in `results/long`, and 5 in
  `archive-pre-rerun-20261212/`. All are tracked and the tree is git-clean, so this is not a
  worktree deletion. The "4 + 20" figure appears to have been copied from the C14 fixture set.

This is a descriptive aside about an out-of-scope tree; correcting it would not change the
report's PASS result. No fix was applied, per the read-only scope of this task.

## 3. Method / files

- Verification by in-memory `json.load`, `sha256sum` of file bytes, byte-length checks and
  path-existence checks; no fixture or evidence file was regenerated or rewritten.
- No scratch file inside the repo was created; no Git state changed (the only tracked
  modification observed is the pre-existing `M status.md`).

| Path | Status |
|---|---|
| `plans/work-p5-c14-rounds-verify-s26.md` | created (this report) |
