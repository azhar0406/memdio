# Work — C4 addendum draft (session 23)

**Date:** 2026-12-17 · **Branch:** `phase5-parity` @ `64fae9b` · **Mode:** DRAFT ONLY.
**Basis:** `plans/phase6-c4-prep-s23.md` revision 2 (APPROVED — all review blockers resolved),
which governs the D5 disposition by **dated supersession addendum, not rewrite** (ops-docs L101/L126).
**Writes:** this file only. **No live doc was edited; no addendum file was created.** No file was
moved, and no destructive git command (`rm`, `git mv/reset/checkout/restore/clean`, force-push) was run.

---

## 0. Purpose and execution gate

Draft the **exact text** C4 will insert, the disposition of the **four D5 lines**, the stale-claims
recheck handling, and the row-10 no-op — so the supervisor can issue an execution order. Per prep §1.5
and §9, **C4 must not execute any of it** until the supervisor records the decisions in `decisions.md`:
addendum mechanism in place of row 9's rewrite, widened C4 boundary, independent recheck owner, and
row-10 owner amendment. This document only proposes; it never applies.

---

## 1. Live anchor verification (all verified 2026-12-17, read-only)

| anchor | expected content (verified) | result |
|---|---|---|
| `plans/phase-plan.md:55` | `| D5 duplicates | **READY, NOT DELETED** — 3 root files byte-identical and unreferenced; … |` | ✅ exact; **1** `READY, NOT DELETED` line in file |
| `plans/phase-plan.md:57` | `| Auth packet | updated draft written + reviewed APPROVED | auth-packet-update-draft-20261211.md |` | ✅ Phase 0 table's last row |
| `plans/phase-plan.md:59` | `## Blocked on explicit user authorization (do not start)` | ✅ insertion is before this heading |
| `plans/phase-plan.md:63` | `| 1 | **D5** — delete 3 byte-identical root duplicates: … | destructive, local | … user-only |` | ✅ pending-action row |
| `plans/phase-plan.md:75` | `E5 GREEN on both hosts, E6 four runs PASS, D5/D4/C resolved, … **Not met today.**` | ✅ conditional / exit criterion |
| `plans/phase-plan.md:86` | `1. D5 deletion (user-authorized) and D4 commit.` | ✅ work-order step |
| whole-word `\bD5\b` in `phase-plan.md` | **4** lines: 55, 63, 75, 86 | ✅ (plain `grep D5` adds L64/L87 "**MD5** recapture" — not D5 statements) |
| `plans/stale-claims-recheck.md:76` | `### 4. D5 Deletion Status — ACTIVE` | ✅ match by title (heading number drifted from 6 to 4) |
| `plans/stale-claims-recheck.md:78` | `**Claim from inventory:** phase-plan.md L50 …` | ✅ stale anchor L50 vs live L55 |
| `plans/stale-claims-recheck.md:86` | `**Corrected sentence:** … copies remain in .cao-tasks/20261205-phase0-resume/.` | ✅ stale "copies remain" clause |
| `plans/review-phase-plan-r4-staleness-20261212.md:17` | historical 8-file membership naming `AGENTS`/`GEMINI` (both absent) | ✅ |
| same file L75 / L98 | `11 live` counts **2** and **1** → exact `[(75, 2), (98, 1)]` | ✅ |
| `plans/phase6-ops-docs.md:101` | "Historical docs are never rewritten. Append dated addenda or supersession banners …" | ✅ governing policy |
| `plans/phase6-ops-docs.md:126` | "Phase-plan Phase 0 table superseded … needs a dated supersession addendum, not a re[write]" | ✅ |
| `status.md:159` | D5 ✅ DONE, supervisor-verified, three files absent; task-dir copies intact (2197/2047/768 B) | ✅ historical copy evidence |
| `decisions.md:44` / `:64` | D-006 (move-not-delete default) / D-010 (Claude docs removed) | ✅ |
| `plans/phase6-execution-plan.md:88/:89/:137` | rows 9–10 and check 2 (D5 row "must be resolved or phase-plan archived") | ✅ |
| path checks | three root duplicates, `.cao-tasks/20261205-phase0-resume/`, `d5-deletion-readiness-20261211.md` | ✅ **all absent** (`os.path.lexists` False) |

Verification commands (read-only):

```bash
grep -n 'READY, NOT DELETED' plans/phase-plan.md
grep -nw 'D5' plans/phase-plan.md
grep -n 'D5 Deletion Status' plans/stale-claims-recheck.md
python3 - <<'PY'
import pathlib
rv = pathlib.Path('plans/review-phase-plan-r4-staleness-20261212.md').read_text().splitlines()
print([(i, l.count('11 live')) for i, l in enumerate(rv, 1) if '11 live' in l])
PY
python3 -c "import os; print([(f, os.path.lexists(f)) for f in ('e4-auth-runbook-path-consistency-review.md','e6-gate-run-checklist-draft.md','manifest-pending-recheck.md','.cao-tasks/20261205-phase0-resume','d5-deletion-readiness-20261211.md')])"
git status --short
```

---

## 2. Exact proposed C4 addendum (not yet inserted)

**Insertion point:** `plans/phase-plan.md`, immediately **after the Phase 0 table's last row (L57)**
and **before the `## Blocked on explicit user authorization` heading (L59)**. Insert as-is; **no
existing line is changed**. Coordinates are pre-insertion; afterwards L63/L75/L86 shift down by the
block's length, so those lines are identified by content, not number.

**EXACT TEXT TO INSERT (verbatim from approved prep §1.3):**

```
> **D5 supersession — 2026-12-17 (Phase 6 C4).** The D5 statements in this section are superseded:
> the D5 row above ("READY, NOT DELETED", pre-insertion L55), the "D5 — delete 3 byte-identical
> root duplicates" item in the user-authorization table (pre-insertion L63), and the "D5 deletion"
> work-order step (pre-insertion L86). The three root
> duplicates `e4-auth-runbook-path-consistency-review.md`, `e6-gate-run-checklist-draft.md` and
> `manifest-pending-recheck.md` were deleted from the repo root and are **verified absent in this
> checkout**; `.cao-tasks/20261205-phase0-resume/` (the historical copy location named by the older
> text) is also absent from this checkout. Governing policy: `decisions.md` D-006 (L44–47: superseded
> root artifacts are moved, not deleted); the authorization table above classes this deletion as
> `destructive` and `user-only`, so the user's authorisation is the deletion authority. Historical record of the deletion and of the copies:
> `status.md:159`; the copy statement is also quoted in `plans/stale-claims-recheck.md` §4.
> The pointer `d5-deletion-readiness-20261211.md` is an **unavailable historical citation** (not
> present in this checkout); the preserved evidence is the two tracked records named here.
> Historical text above is preserved unrewritten per `plans/phase6-ops-docs.md` L101/L126.
```

Design constraints already approved:

- Dated supersession banner — the L101 mechanism; names the L126 finding.
- Preserves all four historical D5 lines; `READY, NOT DELETED` remains greppable with its banner
  two lines below.
- "in this checkout" for every present-day fact; no claim about other hosts.
- No invented decision id; D-006 + user-only authorization row + `status.md:159` are the authority.
- `d5-deletion-readiness-20261211.md` is an **unavailable historical citation**, not a followable link.

---

## 3. Disposition of the four D5 lines (all preserved, none rewritten)

| pre-insertion line | exact live text | type | disposition |
|---:|---|---|---|
| **L55** | `` | D5 duplicates | **READY, NOT DELETED** — 3 root files byte-identical and unreferenced; `rm` commands prepared; review APPROVED | `d5-deletion-readiness-20261211.md` | `` | assertion (only `READY, NOT DELETED`) | **No edit.** Preserved; superseded by the §2 block. |
| **L63** | `` | 1 | **D5** — delete 3 byte-identical root duplicates: `e4-auth-runbook-path-consistency-review.md`, `e6-gate-run-checklist-draft.md`, `manifest-pending-recheck.md` | destructive, local | none | task-dir copies stay; irreversible → user-only | `` | pending-action row (action already done) | **No edit.** Preserved; superseded by the same block; completion per `status.md:159`. |
| **L75** | `E5 GREEN on both hosts, E6 four runs PASS, D5/D4/C resolved, artifacts committed with SHA256s, tag cut. **Not met today.**` | conditional exit criterion (no D5-status assertion) | **No edit.** Not superseded; it is satisfied when D5 is resolved, and the addendum counts as resolution per the proposed check-2 amendment. |
| **L86** | `1. D5 deletion (user-authorized) and D4 commit.` | historical work-order step | **No edit.** Preserved; superseded by the same block. |

Post-insertion, re-locate each by the exact strings above; do not trust the pre-insertion numbers.
The fail-closed validator's P5 predicate requires **exactly four** whole-word D5 lines (a fifth is a
drift/fail) and P3 requires each historical line to remain present exactly once.

---

## 4. Stale-claims recheck disposition (independent owner, not C4)

Live §4 at `plans/stale-claims-recheck.md:76–86`:

- L78: `` **Claim from inventory:** `phase-plan.md` L50 claims D5 is "READY, NOT DELETED" but files are already deleted. ``
- L84: `**Status:** ✅ ACTIVE — Deletion status stale in phase-plan.md`
- L86: `` **Corrected sentence:** `phase-plan.md` L50 should read: "**DONE**: deleted `e4-auth-runbook-path-consistency-review.md`, `e6-gate-run-checklist-draft.md`, `manifest-pending-recheck.md` from repo root; copies remain in `.cao-tasks/20261205-phase0-resume/`." ``

Three defects make the old sentence unusable as a verbatim gate: stale anchor (L50 vs live L55), a
false "copies remain" tail (the task directory is absent here), and a rewrite instruction that
conflicts with ops-docs L101.

**Proposed replacement text for the recheck entry** (to be applied by the **plan owner or C5**, never
by C4 — C4 uses this file as its verification source, so self-certification would be worthless):

> Resolved by dated supersession addendum in `plans/phase-plan.md` (Phase 6 C4); historical row
> preserved per ops-docs L101; the "copies remain" clause is superseded — the task directory is
> absent from this checkout (see `status.md:159`).

Until that independent amendment lands, C4 records a **mapping-decision reference** in the addendum's
approval record; the validator (P6) accepts **either** the amendment marker **or** the recorded
mapping-decision id, and nothing else. C4 must not claim "criterion 2 passes" from the old sentence —
it reports "resolved by addendum; recheck entry pending independent amendment". The D5 addendum does
not assert resolution of the recheck's 16 other ACTIVE entries.

---

## 5. Row-10 no-op (`review-phase-plan-r4-staleness-20261212.md`)

**Live matches:** `11 live` occurs exactly at L75 ×2 and L98 ×1 — `[(75, 2), (98, 1)]`.
- L75: `` 35. **L242** (Phase 6) — "The repo root now holds only the binding/config set — **10 `.md` files at R9 verification time; 11 live at R3 authoring time** (`memdio-issues.md` was added since; untracked)." → **Fact:** Claude attribution docs/a ``…
- L98: `` 6. **Correct Phase-6 root-`.md` figure.** L242: root now 8 `.md` files after Claude docs removal (D-010 / commit `3a98779`); the "11 live" and "binding/config set" description is stale. ``
- L17 (historical membership): `` 4. **Claude docs removed.** `decisions.md` D-010 (L64-71): deleted `CLAUDE.md`, `WARP.md` (claude-mem), `CLAUDE_INTEGRATION.md`, `.claude/`; local docs-only commit `3a98779` on `phase0-ci-verify` (not ``…

**Disposition: BUMP / no text change.** Both L75 and L98 already state the corrected figure
(`Root now holds **8** .md files`; `root now 8 .md files`) and call "11 live" stale. The surviving
strings are (a) a verbatim quote of the claim being flagged and (b) meta-commentary naming it stale;
a literal `11 live` → `8 live` substitution would corrupt the historical record. L17's eight-file
membership is likewise historical and out of scope.

**Ownership:** C3 owns this file and will flat-move it to
`plans/archive/review-phase-plan-r4-staleness-20261212.md`. C4 records the no-op and makes **no edit**.
Execution-plan row 10's owner cell `C4/C3` must be amended to **C3** before execution.

Exact read-only verification (expected output as shown):

```bash
python3 - <<'PY'
import pathlib
p = pathlib.Path('plans/review-phase-plan-r4-staleness-20261212.md')
lines = p.read_text().splitlines()
counts = [(i, l.count('11 live')) for i, l in enumerate(lines, 1) if '11 live' in l]
assert counts == [(75, 2), (98, 1)], counts
assert '**8** `.md` files' in lines[16] and '**8** `.md` files' in lines[74]
assert 'root now 8 `.md` files' in lines[97]
assert 'AGENTS' in lines[16] and 'GEMINI' in lines[16]
print("row10 BUMP verified:", counts)
PY
# expected: row10 BUMP verified: [(75, 2), (98, 1)]
```

If C3 has already moved the file, run the same check against `plans/archive/…` and keep the no-op.

---

## 6. Proposed execution-plan amendment (for the supervisor's record, not applied here)

Row 9 replacement (verbatim from prep §1.4):

```
| 9 | `plans/phase-plan.md` D5 statements | insert dated D5 supersession addendum after the Phase 0 table's last row (historical D5 statements preserved, pre-insertion L55/L63/L75/L86; ops-docs L101/L126); no rewrite | C4 | fail-closed validator §3 of `plans/phase6-c4-prep-s23.md`; verify six-month-visible banner, three files absent, `.cao-tasks/20261205-phase0-resume/` absent |
```

Check 2 wording: *the kept-live `phase-plan.md` D5 claim is **resolved by a dated supersession
addendum** or `phase-plan.md` is archived* — "resolved" no longer means "rewritten".
Row 10 owner cell `C4/C3` → `C3`.

---

## 7. Required supervisor execution order (still open)

1. Record in `decisions.md`: addendum mechanism and §2 text approved **in place of** row 9's rewrite
   wording; note the missing D5-specific decision id without inventing one.
2. Approve the widened C4 boundary: "D5 row + its adjacent dated addendum block".
3. Assign the `plans/stale-claims-recheck.md` §4 amendment to an independent owner (plan owner or C5).
4. Amend execution-plan row 9 (§6 text), check 2 wording, and row 10's owner cell to `C3`.
5. Confirm the BUMP/no-op for row 10 and that the strict link gate remains red for unrelated reasons
   (C4 cannot claim it green; see `plans/phase6-link-baseline-s23.md`).

Only after items 1–5 are recorded may C4 insert the §2 block, leave the four §3 lines untouched, and
log the row-10 no-op.

---

## 8. Verification at execution time (prep's fail-closed validator)

Run the P1–P8 validator from `plans/phase6-c4-prep-s23.md` §3 after insertion: it checks the three
duplicates absent (P1), the task-dir absent (P2), all four historical D5 lines preserved exactly once
(P3/P5), exactly one dated addendum with all required tokens (P4), recheck resolution by amendment
marker **or** mapping-decision id (P6), no unqualified "copies remain" claim (P7), and the three
filenames present in the addendum (P8). Expected on the approved change: **all PASS, exit 0**;
a fifth D5 line or a second addendum must fail closed (exit 1). Pre-execution re-grep is in prep §8.

---

## 9. Grounding and file state

- Approved source: `plans/phase6-c4-prep-s23.md` revision 2 §§1.3, 1.4, 2, 2.1, 4, 7, 9; review
  approval recorded in session memory (all blockers resolved).
- Live reads 2026-12-17: `plans/phase-plan.md` L55/L57/L59/L63/L75/L86; `plans/stale-claims-recheck.md`
  L76–L86; `plans/review-phase-plan-r4-staleness-20261212.md` L17/L75/L98; `plans/phase6-ops-docs.md`
  L101/L126; `status.md:159`; `decisions.md` L44/L64; `plans/phase6-execution-plan.md` L88/L89/L137;
  path existence via `os.path.lexists`.
- **Files changed by this task:** only `plans/work-phase6-c4-addendum-draft-s23.md` (created).
  `plans/phase-plan.md`, `plans/stale-claims-recheck.md`, `plans/review-phase-plan-r4-staleness-20261212.md`,
  `plans/phase6-execution-plan.md` and `decisions.md` remain untouched by this draft.

---

*Prepared for session 23 (C4 addendum draft). Awaiting supervisor execution order.*
