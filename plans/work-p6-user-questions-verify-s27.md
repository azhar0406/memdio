# Verify — Phase 6 user questions extraction (s27, read-only)

**Task:** verify `plans/work-p6-user-questions-s27.md` against `decisions.md` and the live Phase 6
plans; confirm the exact Q1–Q7 text, that no rulings are recorded, and which questions are
required before any Phase 6 source/doc change.
**Mode:** READ-ONLY. The only write is this file. No source/doc/plan edit, no Git mutation, no
test/build/benchmark.
**Capture:** 2026-12-18 · `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

| Artifact | Identity |
|---|---|
| Subject: `plans/work-p6-user-questions-s27.md` | 20 L / 1,374 B / sha256 `749d33b88c26f152863dd0a2f7b922516e264eb0d3ca6e97076030b749c7249c` |
| `plans/phase6-execution-plan.md` (governing plan) | 276 L / sha256 `6ee16d972a12d09082b8b4f1c2537227e298abb8f47f1eada70ecb5077fc3860` (same hash the readiness doc cites at `:424`) |
| `decisions.md` | 232 L / 35,536 B / sha256 `ca76a4978655ddadf755b136d87e41bac0729f363224365769ff85b3ec874164` |
| `plans/work-p6-readiness-s26.md` | 480 L / sha256 `67da96bc717fac4a0b00005c3241b55f1b37097257c12dfb346b37f4c431f7a2` |

## 1. Verdict: CHANGES — the subject is a placeholder, not an extraction

`plans/work-p6-user-questions-s27.md` contains **no question text at all**. Lines 9–15 are literal
unfilled placeholders:

```text
*   **Q1:** [Exact text from plans/phase6-execution-plan.md, line 195] (Status: OPEN)
…
*   **Q7:** [Exact text from plans/phase6-execution-plan.md, line 201] (Status: OPEN)
```

The file's own closing note concedes it (`:21`): "Exact text and options for Q1-Q7 were **not
available in the head output** of the source files and require full content reads/context search".
So it cannot confirm any text, and its only substantive claim is the decisions.md conclusion
(`:19`), which is checked in §4 and is correct.

Its line anchors are also wrong. `plans/phase6-execution-plan.md` §5 spans 195–205, but the
per-line mapping points at a heading and a blank line:

| Subject's anchor | What is actually at that line | Verdict |
|---|---|---|
| `:195` (its "Q1") | `## 5. Blocked on user decisions (listed separately)` | ❌ heading |
| `:196` (Q2) | blank line | ❌ empty |
| `:197` (Q3) | §5 **item 1** (`GEMINI.md`) | ❌ off by two |
| `:198` (Q4) | item 2 (`memdio-issues.md`) | ❌ |
| `:199` (Q5) | item 3 (deletion of files this project did not create) | ❌ |
| `:200` (Q6) | item 4 (publishing) | ❌ |
| `:201` (Q7) | item 5 (`README.md` perf table) | ❌ |

§5 actually lists **nine** unlabelled items (`:197-205`), not seven, and items 6–9 are never
reached by the subject. There is also **no Q1–Q7 enumeration anywhere in the execution plan**
(`grep -n 'Q[1-9]' plans/phase6-execution-plan.md` → only `:67`, "§5 decision Q5"), and the cited
second source `plans/work-p6-readiness-s26.md` does not contain one either (it references Q1/Q2/Q5
only, at `:51,108-113,140-141,397-400`).

## 2. Exact text of the live Phase 6 user decisions (verbatim, `plans/phase6-execution-plan.md:197-205`)

```text
1. **`GEMINI.md` keep-or-move:** delete (→ single-pointer convention, update **16** `GEMINI` refs) **or** banner as secondary pointer. *Affects C2.*
2. **`memdio-issues.md` keep-or-move:** keep at root as live tracker **or** move to `docs/history/`. *Affects C2.*
3. **Deletion of files this project did not create:** `docs/history` legacy roadmaps, `docs/releases/phase0` gate artifacts, and `.cao-tasks/*` session archives were authored by earlier sessions. Per **D-006** the default is **move (archive), not delete**; any **deletion** is user-gated. *Affects C1/C3.*
4. **Publishing:** per **D-010/D-011**, this round is **local-only** (docs-only commit like `3a98779`, **not pushed**). No `git push`/PR until the user authorises. *Affects all chunks' final commit step.*
5. **`README.md` perf-table source (L18–26):** verify each number against a ≥5-repeat median+IQR report, **or** mark the table "UNVERIFIED — needs Phase 4 benchmark data." *Affects C2.*
6. **`plans/` restructure depth:** lean (index README + leaf-move archive) **or** the full `active/`+`archive/phase0/{9 categories}` from the consolidation plan. Full restructure touches the 49 `phase-plan` refs and risks archive-bloat (§6.4 of the consolidation plan). *Affects C3.*
7. **`phase6-ops-docs.md` fate:** keep as a separate **deferred** plan (C7) **or** fold a summary into the consolidation doc. *Affects C7.*
8. **Licence:** `LICENSE` stays at root (no move planned); relocating it would be user-gated. *No action required unless flagged.*
9. **Claude history trailers (already ruled, D-010):** the 24 `Co-Authored-By: Claude …` trailers stay; no history rewrite. *No action.*
```

Status: items 1–7 are **OPEN** (no ruling recorded — §4); item 8 needs no action unless the user
flags a relocation; item 9 is **already ruled** by D-010 and is not an open question.

## 3. The "Q1–Q7" numbering is not canonical — four schemes are in use

| Scheme | Q1 | Q2 | Q3 | Q4 | Q5 | Q6/Q7 | Citations |
|---|---|---|---|---|---|---|---|
| **C2 line** (reviewed C2 artifacts) | `GEMINI.md` (item 1) | `memdio-issues.md` (item 2) | — | — | `README.md` perf table (item 5) | — | `work-p6-readiness-s26.md:51,108-113,140-141`; `phase6-chunk-precheck.md:30,43`; `review-phase6-chunk-precheck-20261212.md:21,28` |
| **Execution plan §1e** | — | — | — | — | **`plans/` restructure depth (item 6)** | — | `plans/phase6-execution-plan.md:67` ("see §5 decision Q5") |
| **Consolidation plan §7** | `GEMINI.md` | **`README.md` perf table** | `memdio-issues.md` | `phase6-ops-docs.md` coordination | archive-strategy depth | — | `plans/phase6-docs-consolidation-plan.md:405-411`, as checked by `work-p6-docs-plan-check-b-s26.md:74` |
| **`phase-plan.md` review** | phase numbering | Phase 0/1 boundary | — | Phase 3 target list | — | — | `plans/review-phase-plan-r2-detailed.md:105,113,141` |
| **Chunk precheck (C7)** | — | — | — | — | — | **Q7 = C7 "user go"** (D-009/E6 gate) | `plans/phase6-chunk-precheck.md:17`; refuted scope in `review-phase6-chunk-precheck-20261212.md:22,29` |

Two hard collisions follow: **Q5 means the perf table** in the C2 line but **the `plans/`
restructure depth** in the execution plan's own §1e; and the consolidation plan reorders Q2 and Q3
relative to the C2 line. **Q3, Q4 and Q6 have no defined referent in the Phase 6 execution line.**
Any document that says "Q1–Q7" for Phase 6 is therefore ambiguous; item numbers are the only
unambiguous key. (The precheck's Q7 is a C7 gate, not a seventh execution-plan question, and the
precheck review records that D-009 authorized the E6 benchmark, "not a generic E6 release or Q7
answer" — `review-phase6-chunk-precheck-20261212.md:29`.)

## 4. No rulings recorded — confirmed

`decisions.md` (232 L) holds D-001…D-016, the 2026-12-11 USER RULINGS block and later vote
entries. A keyword scan (`GEMINI|memdio-issues|perf|UNVERIFIED|licen|restructur|ops-docs|phase 6`)
finds **no** Phase 6 item answered:

| Item | Ruling present? | Evidence |
|---|---|---|
| 1 `GEMINI.md` keep-or-move | **No** | no `GEMINI`/pointer ruling anywhere in `decisions.md` |
| 2 `memdio-issues.md` keep-or-move | **No** | no `memdio-issues` occurrence |
| 3 Deletion of third-party files | **Default only** | D-006 (`decisions.md:44-49`): superseded artifacts were "moved (not deleted)"; deletion itself never authorized |
| 4 Publishing | **Phase-3-era only** | D-010 (`:64-72`) local-only commit `3a98779` "not pushed"; D-011 (`:87-91`) pushed `phase2-python-ci`; D-012 (`:92-93`) merged phase2 to main — none authorizes a Phase 6 push/PR |
| 5 `README.md` perf table | **No** | no perf/`UNVERIFIED` ruling; the live table is unchanged (`work-p6-c2-q5-status-s27.md` §2) |
| 6 `plans/` restructure depth | **No** | no restructure-depth entry |
| 7 `phase6-ops-docs.md` fate | **No** | no ops-docs entry |
| 8 Licence | n/a | item needs no action |
| 9 Claude trailers | **Yes (D-010)** | `decisions.md:69-71,90`: trailers stay, no history rewrite |

Nearest misses, so they are not mistaken for rulings:

- `decisions.md:34` — "Approval of `plans/phase-plan.md` Phases 1–6 and its 4 open questions" is
  listed under **Pending (not yet decided)**. It is a plan-approval item, not an answer to any §5
  item, and it is still pending.
- `decisions.md:147-148` — the only Phase 6 mentions are Phase 5 vote options that "defer R3 to
  Phase 6 as a recorded user-approved exception". That adds Phase 6 scope; it answers nothing in §5.
- `work-p6-readiness-s26.md:397-400` states the same conclusion independently: "`decisions.md`
  contains no Q1/Q2/Q5, restructure-depth or D5/D1–D7 Phase 6 entries (only the approved Phase 5
  C12 MSRV exception)" and lists items 1, 2, 5, 6, 7, 3-deletion and 4-publishing as remaining gates.

So the subject's line 19 conclusion — "No decision text found in `decisions.md` matching Q1-Q7. All
questions remain open" — is **substantively correct**, but it must be restated against items 1–9
(§2), not the non-existent Q1–Q7.

## 5. Which are required before any Phase 6 source/doc change

No §5 item gates **every** chunk; the gates are per-chunk plus publication. Authoritative mapping
(item text "Affects …", corroborated by `work-p6-readiness-s26.md:139-155,397-400` and
`phase6-chunk-precheck.md:30,43`):

| Chunk | User decision required before its first edit | Consequence |
|---|---|---|
| **C1** docs archivist (4 `git mv` + `docs/README.md`) | **none** — the plan is move/archive, which item 3 already sanctions by default (D-006); only a *deletion* would need a user ruling | C1's blocker is its own plan/review chain, not a user question (`plans/phase6-execution-plan.md:149-153`) |
| **C2** root-docs maintainer | **items 1, 2, 5** (C2-line Q1/Q2/Q5) | `work-p6-readiness-s26.md:140-143`: "execution-plan §5 items 1, 2, 5 gate C2. No file edit/decision may be inferred from a recommendation." C2 is a user-gated HOLD |
| **C3** plans librarian | **item 6** (restructure depth: lean vs full 9-category) | must be ruled before any `plans/` leaf move |
| **C4** claim corrector | none of its own | starts only after C1–C3 (`plans/phase6-execution-plan.md:191`) |
| **C5** audit-trail scribe | none | sequential after C4 |
| **C6** verification engineer | none | sequential after C5 |
| **C7** ops-docs (deferred) | **item 7** + D-009/E6 release + user go (the precheck's "Q7") | `phase6-chunk-precheck.md:17`; `review-phase6-chunk-precheck-20261212.md:29` |
| **any chunk — delete** | **item 3** (explicit deletion authorization) | default remains move-not-delete (D-006) |
| **any chunk — push/PR** | **item 4** (user authorization); a local commit still needs its own separate authorization | `plans/phase6-execution-plan.md:200` |

Short form: **the only globally applicable gates are item 3 (deletion) and item 4 (publishing)**.
Everything else is chunk-scoped: **C2 → items 1/2/5, C3 → item 6, C7 → item 7**. The shortest path
to an actual Phase 6 doc change is C1, which needs no user ruling — but C1 is currently blocked on
its own execution-plan approval and provenance gates (`plans/phase6-c1-execution-plan-draft-fix2-s27.md`
§0, §7), not on any question in §5.

## 6. Required corrections to `plans/work-p6-user-questions-s27.md`

1. Replace lines 9–15 with the nine verbatim items (§2) — or, if seven are wanted, say explicitly
   that items 8–9 are no-action/already-ruled and are excluded.
2. Fix the anchors: §5 heading = `:195`; items = `:197`–`:205`.
3. Drop the "Q1–Q7" framing or attach the labels to the scheme actually in use (C2-line Q1/Q2/Q5
   and C7's Q7), and record the §1e Q5 collision so "Q5" is never used unqualified.
4. Keep the decisions.md conclusion, but cite `:34` (pending phase-plan approval) and D-006/D-010,
   and add the per-chunk gating table from §5 above.
5. Rename the file to a verify/extraction form only after the text is real; as written it cannot be
   cited as evidence of the questions.

## 7. Read-only statement

No file was edited except this one; no Git command was run beyond reads; no test, build, benchmark
or network access. Checks performed: `wc`/`sha256sum` on the five documents above; `grep`/`awk`/`sed`
on `plans/phase6-execution-plan.md` (§5 verbatim, §1e, DAG line 191), `decisions.md` (headings,
D-006/D-010/D-011/D-012, pending block, keyword scan), `plans/work-p6-readiness-s26.md`
(`:46-62,130-155,384-400`), `plans/phase6-chunk-precheck.md` (`:5,17,30,43`),
`plans/review-phase6-chunk-precheck-20261212.md` (`:20-30`),
`plans/phase6-docs-consolidation-plan.md` (`:405-411`), `plans/work-p6-docs-plan-check-b-s26.md`
(`:74`), `plans/review-phase-plan-r2-detailed.md` (`:105,113,141`).