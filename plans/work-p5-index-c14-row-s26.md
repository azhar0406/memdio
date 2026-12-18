# P5-INDEX-C14-ROW-S26 — INDEX row 14 vs live C14 evidence identity

**Task:** compare the `phase5-results/INDEX.md` row for criterion 14 against the live C14 evidence
identity and report mismatches with citations.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, INDEX, plan, decision or
review file was edited; no Git-mutating command; no network, test, build or benchmark. Static reads
plus in-memory JSON parsing and one pure-function recomputation (`run_repeats.aggregate` over the
four already-committed 5-round sets) were used; nothing was executed on a benchmark host.
**Capture:** 2026-12-17T14:47:57Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Verdict: row 14 matches the live C14 evidence on file identity, presence and all seven criterion-14
checks.** One expected file, present, right size/hash, tracked and clean, with the four Phase-4
fixtures, the `--help` no-`aggregate`-subcommand check and the re-aggregation equality all live-true.
Three defects sit around the row rather than in it: (M1) `INDEX.md:5` still says c14 is untracked —
live it is tracked and committed at `dfdef82`; (M2) row 14's "Proper evidence header" conflicts with
the INDEX's own warning list at `:69` ("not a text header but sufficient"), and the JSON in fact
carries none of the S3 header fields (host OS, UTC, tool versions, exit code); (M3) the "Seven checks"
wording is defensible but the evidence's 7-entry `checks` array is not the criterion's seven items —
items 1–6 plus an "absent flat field" check, with item 7 (re-aggregation) as a separate object.

---

## 1. The INDEX row under test

`phase5-results/INDEX.md:24`:

> | 14 | Phase 4 schema compatible | `c14-phase4-schema-fixture.json` | **PRESENT** | Seven checks from
> exit-criteria item 14. Proper evidence header (JSON with fixture paths, checks, verdicts). |

Related INDEX statements:

- `INDEX.md:5`: "`git ls-files phase5-results` shows only `local-evidence.md` and `INDEX.md`
  committed; c9/c10/c11/c12/c14/c15 are untracked."
- `INDEX.md:69`: "c14: Has JSON structure (fixture paths, checks, verdicts) - not a text header but
  sufficient".
- `INDEX.md:66–70`: the ⚠️ missing-header list, which annotates c9/c10/c11/c15 as "(untracked)".
- INDEX.md mtime `2026-12-17 04:36:25Z`; committed in `dfdef82` (2026-12-17T08:28:07Z).

Criterion source: `plans/phase5-exit-criteria.md:18` (item 14, seven checks, four named fixtures).
Plan source: `plans/phase5-ci-evidence-plan.md:37` (expected file `c14-phase4-schema-fixture.json`,
local-only, fixture-based) and `:67` (naming summary).

## 2. Live C14 evidence identity

| Property | Live value |
|---|---|
| Path | `phase5-results/c14-phase4-schema-fixture.json` |
| Bytes / lines | **9,403 B / 275 lines** |
| SHA-256 | **`8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`** |
| Git | tracked (`git ls-files --error-unmatch` succeeds); clean (`git status --porcelain` = 0 lines); last commit `dfdef82` |
| mtime / birth | `2026-12-16 18:47:20.901133308Z` / same; mode 644 |
| Snapshot copies | three byte-identical copies (9,403 B / `8828a0f0…defcb`) under `source-snapshot-final-s24/tree/phase5-results/`, `source-snapshot-s24/tree/phase5-results/`, and the nested `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/` |

Top-level JSON keys (exactly five): `criterion: 14`, `plan: "plans/phase5-exit-criteria.md"`,
`cli_subcommand_check`, `fixtures` (4), `overall: "PASS"`.

**No run-header fields exist:** there is no UTC timestamp for the check run, no host, no tool
version, no exit code and no HEAD — only descriptive `invocation` strings. (Contrast the text
evidence files c4/c7, which do carry host/UTC/versions.)

### 2.1 `cli_subcommand_check`

`invocation: "python memdio-rs/bench/run_repeats.py --help"`,
`has_aggregate_subcommand: false`, ten options listed (`--host --workload --rounds --seed
--gate-dir --workdir --attestation --out --dry-run --selftest`), `verdict: "PASS"`. This is exactly
the negative half of criterion 14 (`plans/phase5-exit-criteria.md:18`: "there is **no `aggregate`
CLI subcommand**").

### 2.2 Fixtures and checks

All four named fixtures exist and are tracked; each has a single workload block with
`round_files` length 5 and `rounds_valid: 5`, and all 20 referenced round docs exist (`r01..r05`).

| Fixture | Bytes | checks PASS | fixture verdict | re-aggregation |
|---|---:|---:|---|---|
| `phase4-results/mac2/results/short/postfix-parity-mac.json` | 9,628 | 7/7 | PASS | PASS, `diff {}` |
| `phase4-results/mac2/results/long/postfix-parity-mac.json` | 9,622 | 7/7 | PASS | PASS, `diff {}` |
| `phase4-results/a37/results/short/postfix-parity-a37.json` | 9,735 | 7/7 | PASS | PASS, `diff {}` |
| `phase4-results/a37/results/long/postfix-parity-a37.json` | 9,713 | 7/7 | PASS | PASS, `diff {}` |

## 3. Row 14 claims vs live

| Row 14 element | Live check | Result |
|---|---|:---:|
| Criterion 14 = Phase 4 schema compatible | `plans/phase5-exit-criteria.md:18` | ✅ |
| Expected file `c14-phase4-schema-fixture.json` | exactly one file of that name in `phase5-results/`; 9,403 B / sha `8828a0f0…defcb` | ✅ |
| Presence **PRESENT** | file on disk with the full JSON structure | ✅ |
| "Seven checks from exit-criteria item 14" | (1) py status PASS, (2) rust status PASS, (3) `wrong_fraction_max` 0.0, (4) `known_divergences` `[]`, (5) `python.decode_errors_total` 0, (6) `rust.decode_errors_total` 0 — all verified live in all four fixture files; (7) re-aggregation equality **recomputed live** with `run_repeats.aggregate(<5 round docs>)`: the regenerated `accuracy` block equals the committed block for all four fixtures | ✅ (see M3 for shape) |
| "no flat `accuracy.decode_errors_total`" (criterion wording) | absent at workload level in all four fixtures (`flat_de False`); the evidence's 7th check records `observed: absent` | ✅ |
| "Proper evidence header (JSON with fixture paths, checks, verdicts)" | JSON does contain fixture paths, checks and verdicts — but no host/UTC/tool-version/exit/HEAD fields, and INDEX `:69` itself says "not a text header but sufficient" | ⚠️ (M2) |

Independent corroboration: `plans/review-work-p5-c14-consistency-s26.md:3` (APPROVED) re-verifies
"Evidence record … 9,403 B; `criterion: 14`, `overall: PASS`; 4 fixtures, each with 7 PASS checks and
fixture verdict PASS; `cli_subcommand_check` PASS. All listed paths exist." Identity is also
independently pinned in `plans/work-p5-ev-c14-identity-s26.md` §1. The last content commit touching
the fixtures is `27976d7` (2026-12-12), with file mtimes `2026-12-16 12:27:45Z` — i.e. the evidence
at `18:47:20Z` post-dates the fixture content it describes, so no fixture drift can have occurred
between the check and now (both unchanged, tracked, clean).

## 4. Mismatches and notes

### M1 — INDEX tracked-state line is false live (medium, INDEX-wide)

`INDEX.md:5` says only `local-evidence.md` and `INDEX.md` are committed and that
`c9/c10/c11/c12/c14/c15` are untracked. Live `git ls-files phase5-results` lists **2,310** tracked
paths, including `c14-phase4-schema-fixture.json` (committed at `dfdef82`). The same stale claim
reappears as the "(untracked)" annotations in the ⚠️ header list at `INDEX.md:66–70`. Row 14 itself
does not claim untracked, but the surrounding status text contradicts the row's live identity.

### M2 — "Proper evidence header" vs the INDEX's own warning (medium)

`INDEX.md:24` calls the C14 header proper; `INDEX.md:69` says "not a text header but sufficient".
Under the plan's evidence-header convention (host OS, UTC timestamp, tool versions, exact command,
working dir, exit code — as the c1/c2/c3/c8/c12 ✅ list at `INDEX.md:59–63` applies), the C14 JSON
has **none** of the runtime header fields: it records the plan path, the fixture paths, the checks
and the verdicts, but no UTC, host, toolchain, exit code or HEAD. Both INDEX statements cannot stand
as written; the accurate phrasing is "JSON result record with verifiable fixture paths/checks/
verdicts, but no runtime header (no UTC/host/toolchain/exit)".

### M3 — "Seven checks" is defensible but the evidence's 7-entry array is not the criterion's 7 (low)

Each fixture's `checks` array has seven entries: criterion items 1–6 plus an extra
"`accuracy` has no flat `decode_errors_total`" absence check (`observed: absent`). Criterion item 7
(the re-aggregation equality) is a separate `reaggregation` object per fixture
(`asserted: regenerated accuracy block == committed accuracy block`, `verdict: PASS`, `diff {}`).
So the claim "seven checks" is true of the criterion and of the evidence collectively, but nobody
reading only the `checks` array sees item 7; and the array's 7th entry is an extra structural check
the criterion states as a warning, not a numbered item.

### Note — no recorded HEAD/UTC means freshness rests on file identity, not a run receipt

The JSON does not state which HEAD the checks ran against. Live, the fixture content last changed at
commit `27976d7` (2026-12-12) and the evidence file was written 2026-12-16T18:47:20Z; since then the
four fixtures are byte-unchanged and tracked-clean, and the seven checks recompute true today (the
re-aggregation was re-derived in this check with the pure function). So the absence of a HEAD line
does not create a factual defect in row 14 — but a HEAD/UTC line would be needed if the evidence is
ever offered as a run receipt.

### Not a mismatch

- Only one C14 file exists (plus its three byte-identical snapshot copies); row 14 lists exactly it.
- `INDEX.md:74` lists c14 among regenerable criteria in the rerun checklist; row 14 does not claim
  the evidence is fresh relative to source fixes, so this is not a row-level contradiction.
- `INDEX.md:79` omits c14 from "Regenerate c5, c6, c7, c9, c16", consistent with row 14's PRESENT.

## 5. Read-only statement

No file other than this report was written; no Git mutation, no network call, no `cargo`, `pytest`,
test, build or benchmark. Facts came from `ls`, `find`, `wc`, `sha256sum`, `stat`, `nl`, `grep`,
`git ls-files`, `git status`, `git log`, `sed`, in-memory JSON parsing with the project's own
`.venv/bin/python`, and one call to the pure function `run_repeats.aggregate` over the four
already-committed round-doc sets.

---

*Read-only comparison at HEAD `e1b9066`; INDEX mtime and tracked-state facts are capture-time.*