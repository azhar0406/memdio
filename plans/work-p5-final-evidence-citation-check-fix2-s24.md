# P5 final evidence citation check — correction (s24)

**Task:** resolve `plans/review-p5-final-evidence-citation-check-s24.md` (CHANGES_REQUESTED) against `plans/work-p5-final-evidence-citation-check-s24.md`.  
**Mode:** read-only evidence/path audit. No evidence, source, plan input, or Git state was modified; no tests or benchmarks were run.

## 1. Corrected disposition

The earlier citation report's broad conclusion—every evidence path/claim is consistent and C16 is a completed review with only a rerun pending—is **not supported**. C16 is present on disk, but incomplete and internally inconsistent; it cannot support criterion-16 completion. C14 has four recorded reaggregation PASS results, but the earlier claimed SHA mismatch is fabricated by comparing hashes of different files, and the C14 JSON lacks the standard evidence-header fields the gap-table variants claim. Criterion-14's non-`cN` inputs must be audited explicitly, not excluded by a `cN`-filename token scan.

Readiness by independently observed issue:

| Criterion / evidence | Corrected status |
|---|---|
| C2 | Partial: Ubuntu evidence is present, but the named macOS evidence file is absent. |
| C13 | Outstanding: both `phase5-results/c13-parity-ci-run.json` and `phase5-results/c13-parity-ci-run.txt` are absent. Do not count this as successful CI evidence or as a complete set of 16 primary evidence paths. |
| C14 | Recorded result: four aggregates, 20 round documents, seven checks per fixture and four reaggregation comparisons are recorded PASS; CLI subcommand check also records PASS. All 24 referenced inputs exist now. However, no standard command/tool/host/UTC header fields or separate C14 sidecar were found. The recorded PASS values do not independently establish present input identity. |
| C16 | Pending/incomplete: `phase5-results/c16-divergence-review.md` exists (15,496 bytes, 244 lines in this live read), but ends mid-line at `#[` immediately after the D5 heading. D5 has no completed analysis/verdict. Do not describe D1–D5 as complete or the review as complete. |

These statuses are not a fresh verification of every C1–C15 execution; old captured PASS results remain historical evidence, subject to the staleness qualification in §5.

## 2. C16 completeness and cross-table consistency

### Live C16 finding

`phase5-results/c16-divergence-review.md` is a real path, but path existence, size, and line count do not establish review completeness. The file begins with a 2026-12-17 review at HEAD `c1ec536` (lines 1–26), includes deviation headings and analysis, but the final line 244 is literally `` `memdia-rs/src/lib.rs:641-735` (`#[ ``. It terminates inside the D5 source reference, before D5 analysis/verdict. The review also reports conflicting D1/D4 framing: D1's initial heading says “UNDOCUMENTED-DEVIATION,” followed by an explicit retraction that calls the pipeline identical (`phase5-results/c16-divergence-review.md:38–76`); D4's earlier claim is later rescinded in the discussion at `:238–240`. The D3 disposition/approval inference remains unresolved. These defects are identified by the current review (`plans/review-p5-final-evidence-citation-check-s24.md:7`) and are apparent in the file; this correction does not attempt to resolve the technical deviations.

### Table-variant cross-check

| Variant | C16 primary-row claim | Other C16 claim | Summary-table treatment | Correction |
|---|---|---|---|---|
| Original `plans/work-p5-gap-table-s24.md` | `:40` says review completed with a deviation register, pending rerun, but also “Review incomplete; waiting for source fixes.” | `:54` calls C16 pending rerun/manual review incomplete. | `:167` pending; `:169` says 11/16 pass, one CI-only, one pending, and one partial. | Preserve pending/incomplete status; do not turn “completed manual review” wording into a D1–D5 completeness claim. |
| Fix `plans/work-p5-gap-table-fix-s24.md` | `:40` says proper header and pending rerun. | `:48` puts C16 in “Entirely Missing (2)” while describing it as pending rerun. | `:85` says review pending; `:87` overall gives 13/16. | Internally inconsistent: existing-but-incomplete is not “entirely missing.” Correct row and summary must say present, incomplete, pending—not missing or reviewed to completion. |
| Fix2 `plans/work-p5-gap-table-fix2-s24.md` | `:86` asserts full header, manual review completed, D1–D5 per-deviation verdicts, and rerun pending. | `:96–99` repeats that D1–D5 analysis and per-deviation verdicts exist and says only rerun is pending. | `:149` says review done/rerun pending; `:151–155` counts 14 pass marks plus C13/C16 pending, qualified for C2/C12. | The live C16 tail falsifies the completeness claim. Replace with “file exists but is truncated at D5; D5 unfinished; D1/D4 contradictions and D3 unresolved; criterion 16 pending.” A rerun after fixes alone does not repair the incomplete review record. |

All three variants treat C13 as missing/CI-only (`original :37`, `fix :37`, `fix2 :37` and the corresponding summaries), but the previous citation check says only the JSON is absent and calls it the single intentional absence. The sidecar `phase5-results/c13-parity-ci-run.txt` is also absent. C2 macOS absence is separately stated in each variant (`original :26,74`; `fix :26`; `fix2 :72,110`), and remains a separate partial-evidence gap, not part of the C13 absence. Current filesystem checks found no `phase5-results/c2-byte_parity-macos.txt` and no `plans/work-p5-c2-macos-run-s23.md`; the latter is a missing plan reference in the original variant, not evidence that the macOS run occurred.

The phrase “all 16 primary paths exist” is invalid even at the prior report's own count: its table says 15 of 16 and C13 absent (`work-p5-final-evidence-citation-check-s24.md:47,52–54`). Correct scope is: 16 criterion rows were inventoried; C13's primary JSON is absent and C16's file exists but is incomplete. Do not count C13 as present, and do not count C16 as complete merely because its path exists.

## 3. C14 hash and metadata correction

The live hashes are:

| File | SHA-256 | What it identifies |
|---|---|---|
| `phase5-results/c14-phase4-schema-fixture.json` | `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` | The live C14 evidence JSON (9,403 bytes). |
| `plans/work-p5-rerun-checklist-s23.md` | `1b37e275efef3e66809a9cdc4e6a3510d51303f4caff62c8da0ae816b3a0acd7` | The checklist file itself, as documented in `plans/work-p5-c14-command-check-s23.md:210–214`. |

These hashes identify **different files**. `1b37e275…` is not a fixture hash claimed by the checklist and must not be compared with the C14 JSON hash as a mismatch (`review-p5-final-evidence-citation-check-s24.md:8`; `work-p5-c14-command-check-s23.md:210–219`). Remove the earlier report's mismatch claim at `plans/work-p5-final-evidence-citation-check-s24.md:120–123` and any implication that it indicates a fixture/checklist coverage error.

What the C14 JSON does establish: the JSON records four aggregate paths, five round paths for each, seven checks per fixture, overall PASS, each reaggregation verdict PASS with empty diff, and a PASS CLI-subcommand check. All four aggregate files and all 20 listed round files exist in this checkout. This is a recorded historical result; presence of those verdicts is not a fresh reaggregation or independent proof that the inputs are the same bytes used when the verdict was recorded.

What it does **not** establish: it has no `Exact command`, `Tool version`, `Host OS`, or `UTC timestamp` fields, and no separate `c14` sidecar exists under `phase5-results/`. The JSON's paths/checks/verdicts are useful structured evidence, but calling it a full standard evidence header is inaccurate. The original table says “Proper evidence header” (`work-p5-gap-table-s24.md:38`); the fix says the same (`work-p5-gap-table-fix-s24.md:38`); fix2 calls the fixture paths/checks/verdicts “sufficient” (`work-p5-gap-table-fix2-s24.md:170–171`). Correct qualification: **structured fixture/result metadata present; standard command/tool/host/time header absent; no sidecar found**. Do not invent metadata retroactively.

## 4. Criterion-14 non-`cN` citation/input coverage

The old method extracted only `\bc\d+…\.(txt|json|md)\b` (`work-p5-final-evidence-citation-check-s24.md:21–27`). That can inventory the primary evidence-file column but cannot justify “every evidence path”: it misses the non-`cN` aggregate and round inputs expressly required by criterion 14 (`plans/phase5-exit-criteria.md:18`). The criterion requires four committed aggregates and five round documents for each; the C14 JSON records those exact 24 paths. Every path below was checked for existence in this checkout, and each associated record says PASS.

| Group | Aggregate path | Round-document paths (each individually verified present) | Recorded result |
|---|---|---|---|
| mac2 / short | `phase4-results/mac2/results/short/postfix-parity-mac.json` | `phase4-results/mac2/results/short/postfix-timing-mac-short-r01.json`; `phase4-results/mac2/results/short/postfix-timing-mac-short-r02.json`; `phase4-results/mac2/results/short/postfix-timing-mac-short-r03.json`; `phase4-results/mac2/results/short/postfix-timing-mac-short-r04.json`; `phase4-results/mac2/results/short/postfix-timing-mac-short-r05.json` | 5 rounds; 7 checks PASS; reaggregation PASS; empty accuracy diff. |
| mac2 / long | `phase4-results/mac2/results/long/postfix-parity-mac.json` | `phase4-results/mac2/results/long/postfix-timing-mac-long-r01.json`; `phase4-results/mac2/results/long/postfix-timing-mac-long-r02.json`; `phase4-results/mac2/results/long/postfix-timing-mac-long-r03.json`; `phase4-results/mac2/results/long/postfix-timing-mac-long-r04.json`; `phase4-results/mac2/results/long/postfix-timing-mac-long-r05.json` | 5 rounds; 7 checks PASS; reaggregation PASS; empty accuracy diff. |
| a37 / short | `phase4-results/a37/results/short/postfix-parity-a37.json` | `phase4-results/a37/results/short/postfix-timing-a37-short-r01.json`; `phase4-results/a37/results/short/postfix-timing-a37-short-r02.json`; `phase4-results/a37/results/short/postfix-timing-a37-short-r03.json`; `phase4-results/a37/results/short/postfix-timing-a37-short-r04.json`; `phase4-results/a37/results/short/postfix-timing-a37-short-r05.json` | 5 rounds; 7 checks PASS; reaggregation PASS; empty accuracy diff. |
| a37 / long | `phase4-results/a37/results/long/postfix-parity-a37.json` | `phase4-results/a37/results/long/postfix-timing-a37-long-r01.json`; `phase4-results/a37/results/long/postfix-timing-a37-long-r02.json`; `phase4-results/a37/results/long/postfix-timing-a37-long-r03.json`; `phase4-results/a37/results/long/postfix-timing-a37-long-r04.json`; `phase4-results/a37/results/long/postfix-timing-a37-long-r05.json` | 5 rounds; 7 checks PASS; reaggregation PASS; empty accuracy diff. |

The seven recorded checks per fixture (following the exit-criteria framing: six field checks + the reaggregation equality) are: Python status PASS; Rust status PASS; `wrong_fraction_max == 0.0`; `known_divergences == []`; Python decode-error total 0; Rust decode-error total 0; and regenerated accuracy block exactly equals the committed accuracy block. The CLI check records `python memdio-rs/bench/run_repeats.py --help`, no `aggregate` subcommand, and PASS (`phase5-results/c14-phase4-schema-fixture.json`). This check did not rerun that command or reaggregate fixtures; it parsed the recorded JSON and verified the 24 referenced paths exist. Criterion 14 is local-only and uses fixtures/artifacts, not a benchmark host (`phase5-exit-criteria.md:18`).

For reproducibility, from repository root:

```bash
python3 - <<'PY'
import json
from pathlib import Path
evidence = json.loads(Path('phase5-results/c14-phase4-schema-fixture.json').read_text())
paths = []
for fixture in evidence['fixtures']:
    paths.append(fixture['aggregate_path'])
    paths.extend(fixture['round_docs'])
missing = [path for path in paths if not Path(path).is_file()]
print(f"fixtures={len(evidence['fixtures'])} input_paths={len(paths)} missing={len(missing)}")
for path in missing:
    print('MISSING', path)
print('recorded overall:', evidence['overall'])
print('recorded reaggregations:', [f['reaggregation']['verdict'] for f in evidence['fixtures']])
raise SystemExit(1 if missing else 0)
PY
```

Observed in this audit: `fixtures=4 input_paths=24 missing=0`, overall PASS, recorded reaggregations `[PASS, PASS, PASS, PASS]`. This command only checks path presence and reads recorded outcomes; it does **not** re-run C14 validation.

## 5. Expanded citation scope and qualified status rules

Replace the prior token-only “every path” conclusion (`work-p5-final-evidence-citation-check-s24.md:11–15,19–27,73–80,113–135`) with a typed inventory. For each table variant, distinguish these scopes:

1. **Primary criterion evidence**: each `Evidence File` cell for C1–C16, including multiple paths in a cell. Record path presence and read the cited command/result/header, not merely token occurrence.
2. **Criterion-specific inputs and supporting artifacts**: enumerate paths embedded in evidence JSON or named by the criterion itself. C14's 24 Phase 4 paths above are the concrete miss from the old method.
3. **Cross-reference/action links**: test referenced plans/reviews separately, and label references missing by design, historically absent, stale/broken, or simply not applicable. A path named as a required action but missing (for example the original C2 macOS-plan reference) is not the same as a deliberately disclaimed historical reference.
4. **Sidecars and metadata**: check expected headers and separate sidecars independently; absence cannot be inferred from the primary JSON's existence. Here the C13 JSON and `.txt` are both absent; C14 has no sidecar and no standard command/tool/host/time header.
5. **Proposed names and historical citations**: proposed rename targets are not required evidence paths and should not be counted as broken citations. Conversely, existing files can be stale for the final freeze even when their old run claims are internally consistent.
6. **Cross-table status/metadata**: compare each row, gap buckets, summary table, overall count, and action items inside each variant. Do not repair one variant's statement by silently projecting fix2's corrections backward to original/fix.

### Staleness qualification for the earlier report

The previous report notes that the generic C1/C2/C3 files exist, but are earlier 03:27–03:46Z captures and do not cite the final snapshot manifest; final-s24 copies exist (`work-p5-final-evidence-citation-check-s24.md:98–106`). Therefore, those generic PASS records can be described as **historical runs with internally consistent recorded exits**, not as demonstrated runs against the final frozen snapshot. A header naming a manifest does not, by itself, prove the run consumed those exact input bytes. The prior citation check reports that c1/c2/c3 final evidence filenames exist (`phase5-results/c1-goldens-check-final-s24.txt`, `c2-byte-parity-final-s24.txt`, `c3-native-python-byte-parity-final-s24.txt`); claims about which run is authoritative must cite/read the selected file and its manifest/input binding.

Do not treat fix2's correction of the original/fix C10/C11/C15 “missing header” statements as if all variants had always been consistent. The original and fix made that claim; fix2 reports full headers (`work-p5-gap-table-s24.md:140–144`; `work-p5-gap-table-fix-s24.md:34–35,39`; `work-p5-gap-table-fix2-s24.md:35–40,101–106`). Preserve the variant provenance and state which current files were inspected.

## 6. Corrected claims to use in any follow-up summary

- **C16:** “Evidence path exists, but review file is truncated at D5 and contains contradictory/retracted material; D5 has no verdict; C16 is incomplete and pending.” Do not say “D1–D5 per-deviation verdicts,” “review complete,” or “only rerun pending.”
- **C14 hash:** “The evidence JSON hashes to `8828a0f0…`; `1b37e275…` hashes the separate rerun checklist. There is no C14/checklist hash mismatch shown by these values.”
- **C14 metadata:** “Recorded JSON carries fixture paths, checks, verdicts and four PASS reaggregation records; no S3 command/tool/host/UTC fields or sidecar was found.”
- **C14 inputs:** “Four aggregate and 20 round paths named by criterion 14/C14 JSON all exist in this checkout; their recorded checks pass. They were not reaggregated afresh by this read-only audit.”
- **C2/C13:** “C2 macOS evidence is separately missing; C13 JSON and sidecar are both absent.” Do not call the C13 absence the sole missing/partial evidence item.
- **Coverage:** “Primary cN names were cross-checked, plus explicit non-cN criterion-14 fixture/round inputs and sidecars/cross-references.” Do not claim all conceivable repository paths or every input identity were proven by filename-token extraction.

---

*Read-only correction. No source/evidence/table input was modified; no C14 reaggregation, test, benchmark, or Git mutation was performed.*
