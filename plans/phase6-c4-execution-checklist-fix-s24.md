# Phase 6 — C4 Execution Checklist, fix 2 (session 24)

**Status:** DRAFT (Awaiting Supervisor Execution Order) — unchanged: the gate is still closed.
**Supersedes:** `plans/phase6-c4-execution-checklist-s24.md` (CHANGES_REQUESTED).
**Basis:** `plans/phase6-c4-prep-s23.md` (the prep; §1.3 addendum text, §3 predicates, §6.2
dispositions, §8 pre-execution re-grep; both review rounds APPROVED),
`plans/work-phase6-c4-addendum-draft-s23.md` (approved addendum text, §2), and
`plans/phase6-c4-d5-live-map-s23.md` (occurrence map). The fix *record*
`plans/work-phase6-c4-prep-fix-s23.md` is background only, not the authority.
**Mode:** READ-ONLY. No source edits, no Git mutations, no benchmarks. This file is the only write.
**Capture:** 2026-12-17T08:24:06Z–08:24:46Z, branch `phase5-parity` @
`64fae9be3e4e729893fcbe87dc66d3e42e71062e`.

## 0. Review-change closure map

| Required change (`plans/review-phase6-c4-execution-checklist-s24.md`) | Closed in |
|---|---|
| 1. Stale link-gate baseline (“FAIL=86”) — carry the live number and/or the capture time | **§4** — fresh capture `Scanned 2028 … OK=531 WARN=0 FAIL=359`, exit 2 at 08:24:06Z; 86 is labelled prep-era; the gate records a fresh run at execution time and never claims green |
| 2. P7 weakened by addendum-only scope — restore the whole-file predicate | **§3 P7a/P7b** — `"copies remain" not in plans/phase-plan.md` (prep P7 verbatim) plus a scoped diagnostic; §3.2 records why whole-file matters |
| 3. Missing pre-execution re-grep (prep §8) | **§2 Step 0** — the five prep §8 commands with expected output, live capture and the drift-response rule |
| 4. *(minor)* prep §6.2 C4-scoped items 5 and 12 omitted | **§2.4** — D4 commit-status verify (item 5) and E5 runbook path if kept live (item 12) |
| 5. *(minor)* P4 was a 3-token subset | **§3 P4** — prep P4’s full token list + date regex, quoted from prep §3 |
| 6. *(minor)* P3 merged two prep predicates and read loosely | **§3 P3 / P5** — P3 is the READY-count predicate only; P5 carries the per-fragment frozen-line checks |
| 7. *(minor)* Basis cited the fix record as “approved prep” | Header — cites `plans/phase6-c4-prep-s23.md`; the fix record is background |
| 8. *(minor)* Gate item 5’s “link gate remains red” clause was relocated silently | **§1** (note under item 5) and **§4** |

Verbatim preservation is unchanged and re-proved in §2.1: the Step 1 block is byte-identical across
this checklist, prep §1.3 and the addendum draft §2 (14 lines, 1,360 bytes, sha256
`d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd`).

---

## 1. Execution Gate (blocking requirements — unchanged)

Per `plans/work-phase6-c4-addendum-draft-s23.md:§7` and prep §9, C4 **must not execute** the edits
below until the supervisor records the decisions in `decisions.md` and updates the execution plan:

1. **Mechanism approval:** dated supersession addendum approved in place of row 9’s rewrite.
2. **Boundary approval:** widened C4 boundary approved (“D5 row + its adjacent dated addendum block”).
3. **Ownership assignment:** `plans/stale-claims-recheck.md` §4 amendment assigned to an independent
   owner (not C4).
4. **Execution-plan amendment:** row 9 replacement text; check 2 wording; row 10 owner `C4/C3` → `C3`.
5. **Row-10 BUMP confirmation:** supervisor confirmation of the no-op/BUMP for row 10.

> Note on item 5 and the link gate: addendum §7 item 5 (“link gate remains red”) is **not** an
> approval item here; it is a delivery-gate recording requirement, carried verbatim into §4. The gate
> is *recorded*, not waived and not claimed green.

The gate is open only when all five are recorded. None is recorded as of this capture
(`decisions.md` carries no C4 addendum entry), so status stays **DRAFT**.

---

## 2. Ordered execution sequence

### Step 0: Pre-execution re-grep (prep §8) — run immediately before any edit

Purpose: catch concurrent drift in line numbers, titles and file presence before C4 touches
`plans/phase-plan.md`. Run all five; **any** difference from the expected column is a stop-and-
re-locate event, not an edit.

| # | Command (literal, repo root) | Expected | Live capture 2026-12-17T08:24:20Z | rc |
|---|---|---|---|---:|
| 0.1 | `grep -n 'READY, NOT DELETED' plans/phase-plan.md` | exactly L55 | L55 only | 0 |
| 0.2 | `grep -nw 'D5' plans/phase-plan.md` | exactly {55, 63, 75, 86} | 55, 63, 75, 86 | 0 |
| 0.3 | `grep -n 'D5 Deletion Status' plans/stale-claims-recheck.md` | title match; number may drift | L76 `### 4. D5 Deletion Status — ACTIVE` | 0 |
| 0.4 | `python3 -c "import os;[print(f, os.path.lexists(f)) for f in ('e4-auth-runbook-path-consistency-review.md','e6-gate-run-checklist-draft.md','manifest-pending-recheck.md','.cao-tasks/20261205-phase0-resume')]"` | four `False` | four `False` | 0 |
| 0.5 | `git status --short` | read-only baseline; no unexpected edits | 422 entries (398 `??`, 24 ` M`) in this shared worktree — recorded, **not** required empty | 0 |

**Drift-response rule:** if 0.1/0.2/0.3 differ, re-locate the four D5 lines by **exact text**, update
the live map (`plans/phase6-c4-d5-live-map-s23.md`, occurrence table) and the insertion anchor, and re-run Step 0.
If 0.4 differs, stop: the gate’s absence preconditions (P1/P2) are no longer met. Only 0.5 is
expected to be noisy in a shared worktree; the checklist does not treat unrelated `??`/` M` entries
as a failure, but any change to the C4 file set must be identified before editing.

> 0.2 note (from prep §8): plain `grep -n 'D5'` also returns L64/L87 (`MD5 recapture`); the whole-word
> form is the one that must equal {55,63,75,86}.

### Step 1: D5 supersession addendum (the primary edit)

**Target:** `plans/phase-plan.md`
**Insertion point:** immediately **after the Phase 0 table’s last row** (pre-insertion L57, the
`| Auth packet | … |` row) and **before** the `## Blocked on explicit user authorization` heading
(pre-insertion L59). No existing line changes.
**Action:** insert the following text verbatim:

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

### 2.1 Verbatim proof (re-run after this fix)

The block above was extracted from all three sources and hashed:

| Source | lines | bytes | sha256 |
|---|---:|---:|---|
| this checklist (Step 1 fence) | 14 | 1360 | `d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd` |
| `plans/phase6-c4-prep-s23.md` §1.3 fence | 14 | 1360 | `d31c9dae…d562dd` |
| `plans/work-phase6-c4-addendum-draft-s23.md` §2 fence | 14 | 1360 | `d31c9dae…d562dd` |

All three compare **equal as strings** (Python extraction, 08:24:46Z). If a later edit changes this
checklist’s block, the equality check fails and the edit must be rejected.

### Step 2: Row-10 disposition (no-op)

**Target:** `plans/review-phase-plan-r4-staleness-20261212.md`
**Action:** **No edit.** Log as a BUMP (no-op) per `plans/work-phase6-c4-addendum-draft-s23.md:§5`
and prep §4: the text already carries the corrected 8-file count and already flags “11 live” as
stale (L75 ×2, L98 ×1).

### Step 3: Stale-claims recheck reference (no C4 edit)

**Target:** `plans/stale-claims-recheck.md` §4 (currently L76–L86)
**Action:** **No edit by C4.** C4 records “resolved by addendum; recheck entry pending independent
amendment” in the final C4 report. The amendment is owned by the assigned independent owner (gate
item 3). The recheck’s L86 still contains the stale “copies remain in `.cao-tasks/…`” clause; that is
exactly what the amendment removes — see §3.2 on why P7 must not be scoped to the addendum to hide
this.

### 2.4 Other recheck entries with a C4-scoped disposition (prep §6.2)

The prep assigns 16 other ACTIVE recheck entries. Only two are C4-scoped; record their outcome in
the final C4 report:

| recheck item | subject | C4 action | Gate impact |
|---|---|---|---|
| 5 | D4 commit status | **Verify** the D4 statement in `plans/phase-plan.md` (same Phase 0 table as D5) against the recorded evidence; C4 edits nothing — an unqualified stale claim in a kept-live doc is reported to the plan owner. | C4 check |
| 12 | E5 runbook path match | **Only if** the doc is kept live: verify the path then; if it is archived/historical, no action. | none unless kept live |

All other entries are deferred to C5/C6/C7 or exempt as historical per prep §6.2; the D5 addendum
does not assert that any of them is resolved.

---

## 3. Validation and gate

After Step 1, run this single fail-closed validator. **Exit codes: 0 = all predicates pass; 1 = at
least one predicate failed (the failing list is printed); 2 = IO/usage error.** Absence is never
inferred from a failed command: `os.path.lexists` returning `False` is absence; an `OSError` is exit 2.

Predicate changes versus the reviewed draft (all other predicates unchanged from prep §3):

- **P3** is the READY-count predicate only (prep P3); the per-fragment frozen-line checks live in P5.
- **P4** restores prep P4’s full token list and date regex (not the 3-token subset).
- **P7** is whole-file (`"copies remain" not in plans/phase-plan.md`, prep P7 verbatim) with P7b as an
  attribution diagnostic.

```python
#!/usr/bin/env python3
# run from the repo root; read-only. PLAN/RECHECK env vars may point at copies for simulation.
import os, pathlib, re, sys
P = pathlib.Path
PLAN = P(os.environ.get("PLAN", "plans/phase-plan.md"))
RECHECK = P(os.environ.get("RECHECK", "plans/stale-claims-recheck.md"))
fail = []
def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (f"  {detail}" if detail and not cond else ""))
    if not cond: fail.append(name)

try:
    plan   = PLAN.read_text(encoding="utf-8")
    recheck= RECHECK.read_text(encoding="utf-8")
except OSError as exc:
    print("ERROR", exc); sys.exit(2)

lines = plan.splitlines()
THREE = ["e4-auth-runbook-path-consistency-review.md",
         "e6-gate-run-checklist-draft.md", "manifest-pending-recheck.md"]

# P1 — each duplicate absent from repo root, checked separately
for f in THREE:
    check(f"P1 absent: {f}", not os.path.lexists(f))
# P2 — historical copy directory absent
check("P2 .cao-tasks/20261205-phase0-resume absent",
      not os.path.lexists(".cao-tasks/20261205-phase0-resume"))
# P3 — the historical assertion still exists exactly once (preserved, not rewritten)
check("P3 historical row preserved exactly once", plan.count("**READY, NOT DELETED**") == 1,
      f"count={plan.count('**READY, NOT DELETED**')}")
# P4 — exactly one dated addendum containing every required element (prep P4 list, verbatim)
add = [l for l in lines if l.startswith("> **D5 supersession")]
check("P4 one addendum block", len(add) == 1, f"count={len(add)}")
blk_lines = []
if add:
    for l in lines[lines.index(add[0]):]:
        if not l.startswith(">"):
            break
        blk_lines.append(l)
blk = " ".join(l.lstrip("> ").strip() for l in blk_lines)
for token in THREE + ["superseded", "status.md:159", "D-006", "in this checkout",
                      "unavailable historical citation", "stale-claims-recheck"]:
    check(f"P4 addendum contains {token!r}", token in blk)
check("P4 addendum dated", bool(re.search(r"D5 supersession — \d{4}-\d{2}-\d{2}", blk)))
# P5 — exactly four D5-bearing historical lines (whole word; not 'MD5'), each frozen fragment once
D5WORD = re.compile(r"(?<![A-Za-z0-9])D5(?![A-Za-z0-9])")
d5 = [l for l in lines if D5WORD.search(l) and not l.startswith(">")]
FROZEN = ["**READY, NOT DELETED**",
          "**D5** — delete 3 byte-identical root duplicates",
          "D5/D4/C resolved",
          "1. D5 deletion (user-authorized)"]
check("P5 exactly four D5-bearing historical lines", len(d5) == 4, f"got={len(d5)}")
for frag in FROZEN:
    n = sum(1 for l in d5 if frag in l)
    check(f"P5 frozen line once: {frag[:34]!r}", n == 1, f"matches={n}")
# P6 — recheck amended OR mapping-decision reference
amended = "supersession addendum" in recheck and "Resolved by dated supersession" in recheck
mapped  = re.search(r"mapping[- ]decision[^\n]{0,80}", blk) is not None
check("P6 recheck amended or mapping decision recorded", amended or mapped)
# P7 — no unqualified 'copies remain' anywhere in phase-plan (prep whole-file scope)
check("P7a no 'copies remain' in phase-plan (whole file)", "copies remain" not in plan)
check("P7b no 'copies remain' in the addendum block", "copies remain" not in blk,
      "addendum contains the phrase")
# P8 — the three filenames appear in the addendum (traceability)
for f in THREE:
    check(f"P8 addendum names {f}", f in blk)

print("RESULT:", "PASS" if not fail else f"FAIL {fail}")
sys.exit(0 if not fail else 1)
```

### 3.1 Validator self-test (run 2026-12-17T08:24:46Z, read-only)

| scenario | construction | result |
|---|---|---|
| live tree, change **not** applied | real `plans/phase-plan.md` + recheck | `RESULT: FAIL` (P4 ×11, P6, P8 ×3), **exit 1** — the check cannot be satisfied by doing nothing |
| approved disposition applied | `/tmp/opencode/c4fix2/sim-plan.md` (block inserted after L57) + sim recheck with the amendment marker | **27 PASS lines, `RESULT: PASS`, exit 0** |
| drift: a fifth D5 statement added | sim plan + one appended non-quoted D5 line | `FAIL P5 exactly four D5-bearing historical lines got=5`, exit 1 |

The simulation and drift copies live only under `/tmp/opencode/c4fix2/`; no repository file was
modified.

### 3.2 Why P7 must stay whole-file

Prep P7 is `"copies remain" not in plan` — the *whole* phase plan. The clause that motivates it
(“copies remain in `.cao-tasks/20261205-phase0-resume/`”) sits in
`plans/stale-claims-recheck.md:86`, not in `plans/phase-plan.md`; a concurrent edit could reintroduce
it into the phase plan anywhere (including a later addendum). Scoping P7 to the addendum would let
such an edit pass. The live whole-file check currently passes (`grep -n 'copies remain'
plans/phase-plan.md` → rc 1), and P7b tells the operator *where* a future failure landed.

---

## 4. Link gate — current, time-stamped, recorded not waived

Command (exactly the delivery-gate command):

```bash
python3 scripts/check_relative_links.py --root . --strict
```

| Capture | Files scanned | Links | OK | WARN | FAIL | Exit |
|---|---:|---:|---:|---:|---:|---:|
| prep-era, quoted in prep §6.3 and the reviewed draft | — | — | 132 | 0 | **86** | 2 |
| **live, 2026-12-17T08:24:06Z** (this fix) | **2028** | **890** | **531** | **0** | **359** | **2** |

The reviewed draft’s “current baseline is FAIL=86” is **stale**: it is the prep-era capture, and the
live checker now reports 2,028 Markdown files / 890 relative links / FAIL=359. The number moves
continuously because concurrent agents add plan files under `plans/` (the working tree is shared);
it will differ again at execution time.

**Gate rule (replaces the stale baseline):**

1. Run the exact command immediately before the C4 report, capture stdout, its exit code and the UTC
   timestamp, and record all three in the C4 delivery record.
2. The gate is **red today for unrelated pre-existing reasons** (the same class as the prep-era
   failures: vanished `.cao-tasks` targets and typo filenames). C4 does **not** claim it green, does
   not fix it, and does not waive it; the absolute gate remains owned by
   `plans/phase6-link-fix-plan-s23.md` and C6.
3. Quote the freshest local capture **with its timestamp**, never the 86 and never “zero failures”.

**C4 final delivery gate (blocking):**

- Validator returns **exit 0** (all predicates PASS); failing list empty.
- Step 0 was run immediately before the edit and its five results recorded.
- Row-10 no-op is logged.
- All edits are localised to the approved boundary (one 14-line block after L57).
- Execution-plan row 9 is marked resolved by addendum.
- Link checker run at report time; output, exit code and timestamp recorded, **not** claimed green.

---

## 5. Grounding

- **Prep / predicates:** `plans/phase6-c4-prep-s23.md` §1.3 (text), §3 (P1–P8 + exit semantics),
  §6.2 (other recheck entries), §8 (pre-execution re-grep), §9 (open decisions).
- **Approved text:** `plans/work-phase6-c4-addendum-draft-s23.md:§2` (byte-identical to Step 1, §2.1).
- **Occurrence map:** `plans/phase6-c4-d5-live-map-s23.md` (L55/L63/L75/L86).
- **Policy:** `plans/phase6-ops-docs.md` L101 (addenda, never rewrite) and L126 (Phase 0 table
  superseded); `decisions.md` D-006 (L44–47).
- **Gate evidence:** `plans/phase6-c4-addendum-draft-s23.md:§7`; row-10 sources at
  `plans/review-phase-plan-r4-staleness-20261212.md` L75/L98.

*Read-only checklist fix; gate remains closed. No source edit, move or Git-mutating command.*
