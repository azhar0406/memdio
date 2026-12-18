# P5 C16 Review-Response Routing Check (s27)

**Mode:** READ-ONLY / planning only. Only this file is written. No plan, review, source,
decision, evidence or fixture edit; no git mutation.

**Capture:** 2026-12-18 · root `/home/node/work/memdio` · branch `phase5-parity` · HEAD `e1b9066`.

**Task:** Inspect the latest reviews of the named C16 artifacts and list each CHANGES_REQUESTED
item that still lacks a routed fix task in `status.md` / s27 files.

**Method:** For each artifact I took its most recent review, read its CHANGES_REQUESTED items,
then searched `status.md` (commit ledger lines) and `plans/` for a fix task / status entry
addressing each item. "Routed" = a fix report exists (or a done/fix ledger line) that applies the
specific required change. A read-only verify/static file does **not** count as a routed fix.

---

## Routing matrix (latest review per artifact)

| # | Artifact | Latest review | Review verdict | CHANGES_REQUESTED items | Routed? |
|---|---|---|---|---|---|
| 1 | ECC tests report | `review-work-p5-c16-ecc-tests-s27.md` | **CHANGES_REQUESTED** | 1. Correct scope/dirty-set statement (`work-p5-c16-ecc-tests-s27.md:4-7`). 2. Repair baseline citations + retain nine-file run evidence (`:45-47,56-5…`) | **NOT ROUTED** |
| 2 | ECC test-coverage report | `review-work-p5-c16-ecc-test-coverage-s27.md` | **CHANGES_REQUESTED** | 1. Add `tests/test_rust_extension.py` to audited set | routed — `work-p5-c16-ecc-test-coverage-fix-s27.md` (audited set now includes it) |
| 3 | D3 experiment | `review-work-p5-c16-d3-live-experiment-s27.md` | **CHANGES_REQUESTED** | 1. Wrong line for c12 provenance hash (`:14`) | routed — D3 live-experiment s27 fix, `status.md:3689` |
| 4 | D5 README | `review-work-p5-c16-d5-readme-fix-s27.md` | **CHANGES_REQUESTED** | 1. Restore real wheel filename / wheel-name rationale | routed — D5 README fix2, `status.md:3712` |
| 5 | D5 export-scope | *(review item 2 points here)* | same review as #4 | 2. Correct export-scope env claim by interpreter | routed — `work-p5-c16-d5-export-scope-fix-s27.md` (env-claim corrected per interpreter, lines 77-82) |
| 6 | Ledger | `review-work-p5-approvals-ledger-s26.md` | **CHANGES_REQUESTED** | 4 items (mtime=reviewed identity; seeded mappings; successor vs supersession; census as reconstruction) | routed — `work-p5-approvals-ledger-fix-s26.md` (maps all 4; see caveat) |
| 7 | Companion | `review-work-p5-c16-companion-check-s26.md` | **CHANGES_REQUESTED** | 1. Correct Git census + provenance caveat (`§3 :47-50`) | routed — companion-check fix, `status.md:1989` |
| 8 | Clauses quote | `review-work-p5-parity-clauses-quote-s27.md` | **CHANGES_REQUESTED** | 3 items (ruling labels swapped; wrong v1797581928 range; off-by-one v1797096661 range) | routed — `status.md:3678` "Fixed all 3 review errors" |
| 9 | Decisions register | `review-work-p5-decisions-register-s27.md` + `review-work-p5-decisions-register-fix-s27.md` | **CHANGES_REQUESTED** (2 + 2) | Missing vote v1797581928; line-count citation; range 222→223; entry-count arithmetic | routed — `status.md:3656` (add vote) + `status.md:3684` (fix2 all items) |
| 10 | Native surface list | `review-work-p5-c16-native-surface-list-s27.md` + `review-work-p5-c16-native-surface-list-fix-s27.md` | **CHANGES_REQUESTED** (1 + 2) | fallback-only 40 vs 41; non-dunder definition; preserve 23-native enumeration | routed — `status.md:3670/3700` (count) + `status.md:3728` (non-dunder + 23) |
| 11 | D4 grounding/audit | **none** | — | — | N/A (no review exists) |

---

## Unrouted CHANGES_REQUESTED items (the deliverable)

**`review-work-p5-c16-ecc-tests-s27.md` — 2 items, no routed fix task.**

Only a read-only `work-p5-c16-ecc-tests-verify-s27.md` and `work-p5-ecc-tests-static-s27.md`
exist for this artifact; neither is a fix. `status.md` has no done/fix ledger line for these two
corrections (searches for "dirty-set" and "baseline cit" return nothing).

1. **Correct the scope/dirty-set statement** — `work-p5-c16-ecc-tests-s27.md:4-7` asserts the only
   change is the new test file and enumeration; the review flags this as incomplete/inaccurate.
   Needs a report correction (or a fix report) routing the true scope. **No such fix exists.**
2. **Repair the baseline citations and retain the nine-file run evidence** —
   `work-p5-c16-ecc-tests-s27.md:45-47,56-5…` cite baselines that the review finds broken; the
   nine-file run evidence must be retained. **No such fix exists.**

Note: the Route-A code fix to `memdio_rs/__init__.py` that these tests exercise *did* land
(`status.md:3662`, `:3709`, and `tests/test_ecc_decode_contract.py` 42/42 at `:3692-3693`). That is
the underlying fix, but it does **not** route the two report-level corrections that the
`ecc-tests-s27` review still requires.

---

## Caveats (routed, but with a follow-on note)

- **Ledger (`review-work-p5-approvals-ledger-s26.md`):** all 4 required changes are applied by
  `work-p5-approvals-ledger-fix-s26.md` (its lines 11-14 map each item: mtime→"mtime-order" + bound
  §1; seed mappings carried forward §2; "later candidate" not supersession §3; census as mtime
  reconstruction §4). **Follow-on:** fix2 itself reports approval identity **UNKNOWN** for 2 rows
  where mtime order ≠ reviewed-byte identity (`fix2` lines 18, 25). Those are a new finding on the
  fix, not one of the original 4 review items, and the fix2 has no review of its own yet.
- **D4 grounding/audit:** `work-p5-c16-d4-history-ground-s27.md` and
  `work-p5-c16-d4-final-check-s27.md` have **no review file**, so there are no CHANGES_REQUESTED
  items to route.
- **ECC test-coverage (item routed):** `work-p5-c16-ecc-test-coverage-fix-s27.md` adds
  `tests/test_rust_extension.py` to the audited set (its line 10), satisfying the single item.

---

## Bottom line

- Of the 11 reviewed/checked artifacts, **10 have all their CHANGES_REQUESTED items routed**
  (D4 has no review).
- **Exactly 2 items are unrouted**, both from `review-work-p5-c16-ecc-tests-s27.md` (CHANGES_REQUESTED):
  (1) correct the scope/dirty-set statement (`work-p5-c16-ecc-tests-s27.md:4-7`) and
  (2) repair the baseline citations / retain the nine-file run evidence (`:45-47,56-5…`).
  Only read-only verify/static files exist for this artifact — no fix task.
- Ledger is routed but carries a fix2 follow-on (approval identity UNKNOWN for 2 rows) that warrants
  a second look; it is not one of the original 4 review items.
- No edits made; no git mutation.
