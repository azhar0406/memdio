# P5-EV-C14-IDENTITY-S26 — live size and SHA-256 of `c14-phase4-schema-fixture.json`

**Task:** verify, live and read-only, the size and SHA-256 of
`phase5-results/c14-phase4-schema-fixture.json`.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan, decision, review or
INDEX file was edited; no Git-mutating command; no network, cargo, pytest or benchmark; static
byte reads plus in-memory JSON parsing only.
**Capture:** 2026-12-17T14:41:08Z (UTC, session 26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Live identity

| Property | Live value |
|---|---|
| Path | `phase5-results/c14-phase4-schema-fixture.json` |
| Exists | yes (`-rw-r--r--`, mode 644) |
| **Size** | **9,403 bytes** (`wc -c`, `stat`, `ls -l`) |
| Lines | 275 (`wc -l`; LF-terminated pretty-printed JSON) |
| **SHA-256** | **`8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`** (`sha256sum`, computed twice, identical) |
| Git | tracked (`git ls-files --error-unmatch` succeeds); clean (`git status --porcelain -- <path>` = 0 lines); last commit `dfdef82 2026-12-17T08:28:07Z` |
| mtime | `2026-12-16 18:47:20.901133308Z` |
| Birth | `2026-12-16 18:47:20.900133308Z` |

SHA-256 recomputed twice in the same capture, both times
`8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` — no read instability.

## 2. File content sanity (context)

The bytes parse as a JSON object (`json.load`, in-memory, no write) with five top-level keys:
`criterion` (= `14`), `plan` (= `plans/phase5-exit-criteria.md`), `cli_subcommand_check` (object),
`fixtures` (4 entries) and `overall` (= `PASS`). Each fixture carries `aggregate_path`, `checks`,
`n_round_docs`, `reaggregation`, `round_docs`, `verdict` and `workload`. Nothing in the measured
identity depends on this parse; it is recorded so the digest has a content anchor.

## 3. Cross-check against recorded values

The live size and digest agree exactly with values already recorded elsewhere in the repo:

| Source | Recorded | Agreement |
|---|---|:---:|
| `plans/review-p5-c14-hash-audit-s24.md:9` | `sha256sum … = 8828a0f0...defcb`, 9,403 B | ✅ |
| `plans/review-work-p5-c14-hash-crosscheck-fix-s24.md:12` | `9,403 bytes, SHA-256 8828a0f0326ae7fa…50bdefcb` (full) | ✅ |
| `plans/review-work-p5-c14-hash-fix-verify-prep-s24.md:12` | 9,403 B, full digest identical | ✅ |
| `plans/review-work-p5-c14-consistency-s26.md:15` | 9,403 B; `criterion: 14`, `overall: PASS` | ✅ |
| `plans/review-p5-c14-live-fixture-manifest-s24.md:8` | 9,403 B, `8828a0f0…defcb`, 5 keys incl. 4 fixtures + PASS | ✅ |

Snapshot copies also hash identically (all 9,403 B / `8828a0f0…defcb`):

- `phase5-results/source-snapshot-final-s24/tree/phase5-results/c14-phase4-schema-fixture.json`
- `phase5-results/source-snapshot-s24/tree/phase5-results/c14-phase4-schema-fixture.json`
- `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c14-phase4-schema-fixture.json`

## 4. Result

| Question | Answer |
|---|---|
| File exists | ✅ |
| **Size** | **9,403 bytes** |
| **SHA-256** | **`8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`** |
| Stable across repeats | ✅ (two identical computations) |
| Matches prior records | ✅ full digest and size match every cited record |
| Tracked / clean | ✅ tracked, unmodified at `dfdef82` |
| Snapshot copies | ✅ three copies, byte-identical |

Read-only respected: only this report was written; no file edited, no Git mutation, no network,
test, build or benchmark.

---

*Read-only identity measurement at HEAD `e1b9066`; values are capture-time facts.*