# P6 C3 move set — 9 historical leads and 12 live-set files (s26)

**Task:** list the 9 historical leads and the 12 live-set files referenced in the C3 plans and verify
existence.
**Mode:** READ-ONLY. Only this file was written; no source, plan, decision or evidence file was
edited or moved; no Git-mutating command; no benchmark. Inventory computation was in-memory
(Python `glob`/`fnmatch`) — the plan's own script writes to `/tmp/opencode`, so it was not needed.
**Capture:** 2026-12-17 (UTC) · branch `phase5-parity` · HEAD `e1b9066`
(`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`), root `/home/node/work/memdio`.

**Verdict: DONE — all 9 leads and all 12 live-set files exist.** No missing path, no archive
basename collision, and the live set recomputes to exactly those 12 names. Existence confers no
move authority (fix3 reclassification), as recorded below.

---

## 0. Where the two sets are defined

| Set | Authoritative text | Lines |
|---|---|---|
| **9 historical leads** | `plans/work-p6-c3-prep-final-recheck-s24.md` §3.1 “9 Files That Should Be Moved (from prep §3.2)” and the prep §3.2 audit claim | `:80` (heading), `:82–101` (table); the “57 resolving `../` links across 9 moved files” claim is `plans/phase6-c3-prep-s23.md:332` |
| 9 — reclassified | `plans/work-p6-c3-prep-final-recheck-fix3-s24.md` §4: “Nine files named in the old recheck's §3.1 are historical link-audit observations, not an approved move list” | `:332–334`, `:345`, `:355–361` |
| 9 — restated as leads only | `plans/phase6-c3-execution-plan-draft-s24.md` §2.2 “Historical nine-file link-audit set — inventory leads only” | `:53–77` (table `:61–71`), summary `:224` |
| 9 — independence fact | `plans/review-phase6-c3-execution-plan-draft-s24.md`: “All nine named leads exist and currently have no archive basename collision” | `:18` |
| **12 live set** | `plans/phase6-c3-prep-s23.md` §2.2 “LIVE set — files that stay at `plans/` root (never moved)” | `:54–67`; exclusion list §2.1 `:40–46` |
| 12 — recency | `plans/phase6-c3-live-inventory-fix-s24.md` §3 “Live set kept today (12)” | `:82–84`; exclusion list `:40–46`; headline table `:14` |

---

## 1. The 9 historical leads — all present

Path prefix `plans/`. `T` = tracked in the Git index (`git ls-files --error-unmatch`); archive
collision = same basename under `plans/archive/`; refs = number of other `plans/*.md` files that
mention the basename.

| # | Lead | Exists | Size (B) | Git | Archive collision | In 203-row snapshot | Inbound refs | SHA-256 (short) |
|---|---|---:|---:|---:|---:|---:|---:|---|
| 1 | `e6-acceptance-checklist.md` | **yes** | 9,758 | T | none | yes | 35 | `aeafc29ad492…` |
| 2 | `e6-verify-completion.md` | **yes** | 15,172 | T | none | yes | 45 | `98d9bd185830…` |
| 3 | `phase3-abi3-decision.md` | **yes** | 22,008 | T | none | yes | 40 | `c2556350562f…` |
| 4 | `phase3-linux-targets.md` | **yes** | 24,432 | T | none | yes | 76 | `e9ca134b5346…` |
| 5 | `phase3-wheel-matrix.md` | **yes** | 11,426 | T | none | yes | 77 | `feb8f81f231d…` |
| 6 | `phase4-orchestration-spec.md` | **yes** | 32,121 | T | none | yes | 18 | `ee31bc31a1fe…` |
| 7 | `phase4-runbook-mac.md` | **yes** | 25,892 | T | none | yes | 19 | `d1e716cc1cbf…` |
| 8 | `release-cut-workflow.md` | **yes** | 12,448 | T | none | yes | 66 | `297ae3d601f4…` |
| 9 | `review-phase3-ci-matrix-analysis-20261212.md` | **yes** | 3,619 | T | none | yes | 18 | `667559a91cd7…` |

- All nine are tracked and present at `plans/`, all nine are in the prep's historical 203-row
  snapshot, and none has an archive basename collision — matching the draft's §2.2 “Current source
  exists? yes / collision? no” column and `review-phase6-c3-execution-plan-draft-s24.md:18`.
- Only lead 9 is a `review-*` record; its exact partner `work-phase3-ci-matrix-analysis-20261212.md`
  does **not** exist (orphan review under the fix3 exact-pairing rule). None of the other eight is a
  `review-*`/`work-*` file, so none has a partner by that rule.
- Lead 8 (`release-cut-workflow.md`) is flagged in fix3 as a C7 sibling input and “not assumed
  archival” (`work-p6-c3-prep-final-recheck-fix3-s24.md:332–334`).
- Inbound-reference counts are high (18–77 files), which is exactly why the plan requires per-file
  review and a reviewed reference-update plan before any leaf move.

### 1.1 The “57 resolving `../` links” claim revalidated

The historical claim is “**57 resolving `../` links across 9 moved files**” (prep §3.2, observed
2026-12-16). Re-run read-only with the same rule today (count every Markdown link target beginning
`../` that resolves from `plans/`):

| Lead | `../` link occurrences | Resolving | Unresolvable |
|---|---:|---:|---:|
| `e6-acceptance-checklist.md` | 10 | 1 | 9 |
| `e6-verify-completion.md` | 30 | 1 | 29 |
| `phase3-abi3-decision.md` | 20 | 17 | 3 |
| `phase3-linux-targets.md` | 8 | 5 | 3 |
| `phase3-wheel-matrix.md` | 28 | 14 | 14 |
| `phase4-orchestration-spec.md` | 3 | 3 | 0 |
| `phase4-runbook-mac.md` | 1 | 1 | 0 |
| `release-cut-workflow.md` | 39 | 14 | 25 |
| `review-phase3-ci-matrix-analysis-20261212.md` | 1 | 1 | 0 |
| **Total** | **140** | **57** | **83** |

**57 resolving links — the claim reproduces exactly.** The 83 unresolvable `../` targets point into
`../.cao-tasks/…`, which is absent from this checkout, so they are not part of the resolving set.
A leaf move one level deeper would invalidate the 57 unless rewritten (`../X` → `../../X`); that is
a content edit outside leaf-move-only C3 scope, as fix3 states.

---

## 2. The 12 live-set files — all present, and the set recomputes exactly

Path prefix `plans/`. All are tracked.

| # | Live-set file | Exists | Size (B) | Git | SHA-256 (short) |
|---|---|---:|---:|---:|---|
| 1 | `phase-plan.md` | **yes** | 13,200 | T | `6249014830a5…` |
| 2 | `phase-plan-r5.md` | **yes** | 54,803 | T | `5c61b795851d…` |
| 3 | `phase6-execution-plan.md` | **yes** | 22,875 | T | `6ee16d972a12…` |
| 4 | `phase6-docs-consolidation-plan.md` | **yes** | 22,873 | T | `d52802d0f0bb…` |
| 5 | `phase6-ops-docs.md` | **yes** | 32,963 | T | `21a122e47453…` |
| 6 | `phase6-dryrun-path-audit.md` | **yes** | 10,067 | T | `87cf234e47a0…` |
| 7 | `phase6-readiness-s23.md` | **yes** | 25,712 | T | `fce8f25cf7a2…` |
| 8 | `phase6-c2-rulings-brief.md` | **yes** | 11,316 | T | `43bbb12ec15c…` |
| 9 | `phase6-c3-prep-s23.md` | **yes** | 22,601 | T | `a7dba37963e0…` |
| 10 | `stale-claims-inventory.md` | **yes** | 19,496 | T | `4b7691538829…` |
| 11 | `stale-claims-recheck.md` | **yes** | 19,995 | T | `d8cb406308b0…` |
| 12 | `readme-link-check-20261212.md` | **yes** | 4,200 | T | `5104b68f3ef8…` |

**Independent recomputation of the live set.** Applying the §2.1 exclusion rule (nine exact names
plus `stale-claims-*.md` and `readme-link-check-*.md`) to the current top-level set yields
`live = 12`, and the twelve names are **byte-identical** to the table above — no missing entry, no
extra entry. So the “12 live set” is not stale in composition, only in the surrounding count
context.

**Drift note (context only).** Top-level `plans/*.md` is now **1,139** (`ls plans/*.md | wc -l`;
it read 1,136 moments earlier in the same capture, so concurrent writers are active). The
live-inventory-fix recorded 330 at its 2026-12-17 capture. The live set is stable at 12; the
candidate pool is not. `plans/archive/` contains only `CONSOLIDATION-SUMMARY.md` (2,453 B).
These are capture-time facts, not approvals.

---

## 3. Authority caveat (unchanged by this verification)

- The nine names are **leads only**: fix3 (`:332–334,345,355–361`) withdraws the “should be moved”
  wording; the 0 approved archive candidates and every hold remain in force.
- The live set is excluded from any proposed move list (`phase6-c3-prep-s23.md:40–46,54–67`), and
  `phase6-c2-rulings-brief.md` additionally carries the C2 user-gate hold
  (`phase6-c3-prep-fix-s24.md:76–77`, `phase6-c3-live-inventory-fix-s24.md:108`).
- The old `plans/phase6-c3-execution-checklist-s24.md` 375-line list remains superseded and is not
  authority (`phase6-c3-execution-plan-draft-s24.md:48–51`).

## 4. Result

| Category | Count | Outcome |
|---|---:|---|
| Historical leads verified present | **9 / 9** | PASS |
| Live-set files verified present | **12 / 12** | PASS |
| Live set recomputed = declared names | **yes** | PASS (exact set equality) |
| Archive basename collisions among the 21 | **0** | PASS |
| “57 resolving `../` links” revalidated | **57** | PASS (exact) |
| Missing or misnamed paths | **0** | — |

**DONE.** Both sets named in the C3 plans exist exactly as described, and the historical 57-link
figure reproduces. This record adds no approval and changes no disposition; the C3 gate
(per-file disposition, named owner, reviewed reference-update plan, control-file prerequisites)
remains as fix3 left it.

---

*Read-only verification. Only this file was written. No plan, source, evidence or decision file was
modified; no move, rename or deletion was performed; no Git-mutating command was run; no test,
build or benchmark was executed. All sizes and hashes are capture-time on the shared worktree.*