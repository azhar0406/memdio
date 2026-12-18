# P5-INDEX-C14-ROW-S26 — INDEX row 14 vs live C14 evidence identity

**Task:** compare the `phase5-results/INDEX.md` row for criterion 14 against the live C14 evidence
identity and report mismatches with citations.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, INDEX, plan, decision or
review file was edited; no Git-mutating command; no network, test, build, benchmark. Static reads
plus in-memory JSON parsing and one pure-function recomputation (`run_repeats.aggregate` over the
four already-committed 5-round sets) were used; nothing was executed on a benchmark host.
**Capture:** 2026-12-17T14:47:57Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dcL` (`e1b9066`).

**Verdict: row 14 matches the live C14 evidence on file identity and the seven criterion-14 checks, but is PARTIAL on presence due to the missing runtime header.** One expected file, present, right size/hash, tracked and clean, with the four Phase-4 fixtures, the `--help` no-`aggregate`-subcommand check and the re-aggregation equality all live-true. Three defects sit around the row rather than in it: (M1) `INDEX.md:5` still says c14 is untracked —
live it is tracked and committed at `dfdef82`; (M2) row 14's "Proper evidence header" contradicts the INDEX's own warning list at `:69` ("not a text header but sufficient"), and the JSON in fact
carries none of the S3 header fields (host OS, UTC, tool versions, exit code); (M3) the "Seven checks"
wording is defensible but the evidence's 7-entry `checks` array is not the criterion's seven items —
items 1–6 plus an "absent flat field" check, with item 7 (re-aggregation) as a separate object.

---

## 1. The INDEX row under test

`phase5-results/INDEX.md:24`:

> | 14 | Phase 4 schema compatible | `c14-phase4-schema-fixture.json` | **PRESENT** | Seven checks from
> exit-criteria item 14. Proper evidence header (JSON with fixture paths, checks, verdicts). |

---

## 2. Evidence identity and metadata

`phase5-results/c14-phase4-schema-fixture.json`:
- **Size:** 9,403 B / 276 lines (275 LF characters), SHA-256 `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`.
- **Status:** tracked and clean, committed at `dfdef82`.
- **Snapshot copies:** three identical copies exist in `source-snapshot-final-s24`.

---

## 3. Row 14 claims vs live

| Row 14 element | Live check | Result |
|---|---|:---:|
| Criterion 14 = Phase 4 schema compatible | `plans/phase5-exit-criteria.md:18` | ✅ |
| Expected file `c14-phase4-schema-fixture.json` | exactly one file of that name in `phase5-results/`; 9,403 B / sha `8828a0f0…defcb` | ✅ |
| Presence **PRESENT** | file on disk with the full JSON structure; lacks the required runtime header (UTC, host, toolchain, exit) mandated by the evidence-plan base convention | ⚠️ (M2) |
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

### M3 — "Seven checks" vs actual check set (minor)

The report identifies a 7-entry `checks` array in the evidence JSON, but this does not map
one-to-one to the criterion's seven items. The a la carte list of checks in the JSON is:
- (1) `accuracy.python.status`
- (2) `accuracy.rust.status`
- (3) `accuracy.wrong_fraction_max`
- (4) `accuracy.known_divergences`
- (5) `accuracy.python.decode_errors_total`
- (6) `accuracy.rust.decode_errors_total`
- (7) `accuracy has no flat decode_errors_total`
The criterion's seventh item (re-aggregation equality) is a separate object (`reaggregation`)
in the JSON. Thus, the a la carte list has 7 entries, but item 7 is an internal check for the
JSON's own consistency, not the criterion's requirement. The 7L-item check is verified
live, but the evidence's 7-entry array is not the same as the criterion's 7 items.

## 5. Bottom line

The `INDEX.md` row for C14 matches on file identity and the seven criterion-14 checks, but is **PARTIAL** on presence because it lacks the mandatory runtime header (UTC, host, toolchain, exit), contradicting the "Proper evidence header" claim. The row's "PRESENT" verdict is an overstatement of the header's compliance with the evidence-plan convention.
