# Phase 6 — C4 prep, revision 2 (session 23)

**Status:** revised to address every required change in `plans/review-phase6-c4-prep-s23.md`
(CHANGES_REQUESTED → resubmitted; both review rounds, including the independent rows-9/10 recheck,
are answered in §0).
**Date:** 2026-12-17 (~03:50Z) · **Branch:** `phase5-parity` @ `64fae9b`.
**Mode:** READ-ONLY prep. **No source doc is edited by this revision** (that is C4's later,
separately approved execution); no git mutating command was run.
**Owns:** this file only. **Inputs:** `plans/phase6-execution-plan.md` §2 rows 9–10 / §3 check 2 /
§4 C4, `plans/phase6-ops-docs.md` (§4 principles, findings), `plans/stale-claims-recheck.md`,
`plans/phase-plan.md`, `plans/review-phase-plan-r4-staleness-20261212.md`, `decisions.md`,
`status.md`, live tree.

---

## 0. How this revision answers the review

| review item | resolution |
|---|---|
| **1. D5 edit conflicts with the supersession policy** | §1: the addendum policy governs. The Phase 0 table is **not** rewritten; C4 inserts one dated supersession block (§1.3) naming the superseded statements. Governing text: `plans/phase6-ops-docs.md` **L101** ("Historical docs are never rewritten. Append dated addenda or supersession banners …") and **L126** ("Phase-plan Phase 0 table superseded … D5 'READY, NOT DELETED' …"). The reviewer's "§4.3" points at the sweep-mechanism subsection; the operative rules are §4's principles (L101) and the findings list (L126) — cited exactly here. Execution-plan row 9 is reconciled by a proposed amendment (§1.4) because it currently demands a rewrite. |
| **2. canonical stale-claim check unsatisfied** | §2: the recheck's "Corrected sentence" is **itself stale** (wrong line anchor L50 vs L55, and a now-false "copies remain in `.cao-tasks/…`" clause). Resolution: the addendum supersedes that clause; the recheck entry is amended by an **independent owner** (plan owner/C5), never by C4 on its own verification source, and until that amendment lands C4 records a mapping-decision reference. §3 replaces the heading grep with a fail-closed validator (named predicates, 0/1/2 exit semantics). |
| **3. historical evidence citation** | §5: `d5-deletion-readiness-20261211.md` is **not present anywhere in this checkout** (searched by name) and is marked an unavailable historical citation; preserved evidence is `status.md:159` (tracked supervisor record) and `plans/stale-claims-recheck.md` §4 (tracked quote of the vanished HANDOFF). Governance id: `decisions.md` **D-006** (L44–47: 9 superseded root artifacts moved, **not deleted**; the phase-plan authorization table at L63 classes the D5 deletion as `destructive`/`user-only`, so D-006 supports the move-not-delete default but does **not** itself authorise a D5 deletion). **No D5-specific decision id exists** in `decisions.md` — recorded as a gap, not invented. |
| **4a. handle all D5 statements** | §2.1 inventories `phase-plan.md` **L55, L63, L75, L86** with type and disposition; the addendum names all of them. Only L55 is an assertion; L63 is a pending-action row; L75 is conditional; L86 is a work-order step. No overall "D5 resolved" claim is made from a single grep. |
| **4b. verify evidence and the whole recheck** | §3: exact predicate set (P1–P8), per-file absence checks, shell-error vs absence distinction (`test`/python `lexists`, exit 2 for IO/command errors), separate check of the three files, and detection of remaining stale D5 text; `status.md:159` cited as historical record; present-day claims limited to this checkout. |
| **4c. row 10 no-op qualification and all matches** | §4: **three** "11 live" occurrences (L75 ×2, L98 ×1) plus the L17 eight-file membership; the disposition is **proposed** BUMP pending owner approval, with pre/post paths documented; historical quotes preserved. |
| **4d. C4 scope and full verification** | §6: two-row prep scope vs the actual wider C4 contract (any kept-live stale doc; never `README.md`/archived; dependencies C1,C2,C3); all other ACTIVE recheck entries listed and assigned/deferred with gate impact; checks run with captured exits; strict link check is **red today (FAIL=86)**, so no green claim. |

---

## 1. Governing policy resolution — D5 addendum, not rewrite

### 1.1 The conflict, stated exactly

- Execution plan §2 row 9: *"`plans/phase-plan.md` D5 row | fix \"READY, NOT DELETED\" → files deleted | C4"* — a **rewrite** instruction.
- Execution plan §4 C4 file set: *"`plans/phase-plan.md` (**D5 row only**)"*.
- `plans/phase6-ops-docs.md` **L101**: *"**Historical docs are never rewritten.** Append dated addenda or supersession banners — the established pattern (`postfix-SOURCE_HASHES.txt` L14 addendum; `stale-claims-sweep.md` L2 supersede…)."*
- `plans/phase6-ops-docs.md` **L126** (§4 findings item 6; the review calls this "§4.3", which is the sweep-mechanism subsection, so the operative sentence is quoted here): *"**Phase-plan Phase 0 table superseded.** … The phase-plan needs a dated supersession addendum, not a rewrite."*

The policy and the finding both govern; the row-9 wording is the outlier. **Resolution:** the
historical row stays byte-identical; C4 adds one dated supersession block; the execution plan's row 9
and check 2 are amended (§1.4). C4's file-set boundary is interpreted as *the D5 row and its
immediately adjacent addendum block* — an insertion in the same section, not an edit elsewhere in
the file. That widening must be the approved one (§1.5).

### 1.2 Current live locations (verbatim, 2026-12-17)

| line | text (truncated for display; full text in the source) | type |
|---|---|---|
| `plans/phase-plan.md:55` | `\| D5 duplicates \| **READY, NOT DELETED** — 3 root files byte-identical and unreferenced; \`rm\` commands prepared; review APPROVED \| \`d5-deletion-readiness-20261211.md\` \|` | **assertion** (the only `READY, NOT DELETED`) |
| `plans/phase-plan.md:63` | `\| 1 \| **D5** — delete 3 byte-identical root duplicates: \`e4-auth-runbook-path-consistency-review.md\`, \`e6-gate-run-checklist-draft.md\`, \`manifest-pending-recheck.md\` \| destructive, local \| none \| task-dir copies stay; irreversible → user-only \|` | pending-action row (stale: action done) |
| `plans/phase-plan.md:75` | `E5 GREEN on both hosts, E6 four runs PASS, D5/D4/C resolved, … **Not met today.**` | conditional / exit criterion (no D5-status assertion) |
| `plans/phase-plan.md:86` | `1. D5 deletion (user-authorized) and D4 commit.` | work-order step (historical plan text) |

Occurrence counts, measured 2026-12-17: `grep -n 'READY, NOT DELETED' plans/phase-plan.md` → **1**
(L55); `grep -nw 'D5' plans/phase-plan.md` → **4** (L55, L63, L75, L86). A plain `grep -n 'D5'`
returns **6** because L64 and L87 mention "**MD5** recapture" — those are not D5 statements, which is
why P5 (§3) matches `D5` as a whole word. Any additional `grep -nw 'D5'` line appearing later is a
drift event → fail closed (P5).

### 1.3 Exact addendum text (the C4 change)

Insertion point: immediately **after the Phase 0 status table's last row** (`plans/phase-plan.md`
L57, `| Auth packet | … |`) and **before** the `## Blocked on explicit user authorization` heading
(L59) — i.e. inside the same section as the D5 row, adjacent to it, with no change to any existing
line. (Line numbers are pre-insertion coordinates; after the insertion the later D5 lines shift down
by the block's length, so every reference below identifies them by content as well.)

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

Why this shape:

- It is a **dated supersession banner**, exactly the mechanism L101 prescribes, and it names the
  specific finding at L126.
- It touches none of the four historical D5 lines; a reader who greps `READY, NOT DELETED` still
  finds the historical assertion and, two lines below it, its dated supersession. Later references in
  this document use quoted text, not absolute line numbers, because the insertion shifts L63/L75/L86.
- It says **"in this checkout"** for every present-day fact; it does not claim to know the fate of
  files on other hosts.
- It does not fabricate a decision id: D-006 is real and governs the move-not-delete default; the
  deletion authority is the user-only authorization row plus the supervisor record (`status.md:159`).

### 1.4 Proposed execution-plan amendment (needed before C4 executes)

Row 9 (proposed replacement):

```
| 9 | `plans/phase-plan.md` D5 statements | insert dated D5 supersession addendum after the Phase 0 table's last row (historical D5 statements preserved, pre-insertion L55/L63/L75/L86; ops-docs L101/L126); no rewrite | C4 | fail-closed validator §3 of `plans/phase6-c4-prep-s23.md`; verify six-month-visible banner, three files absent, `.cao-tasks/20261205-phase0-resume/` absent |
```

§3 check 2 (proposed wording): *the kept-live `phase-plan.md` D5 claim is **resolved by a dated
supersession addendum** or `phase-plan.md` is archived* — "resolved" no longer means "rewritten".

Row 10's owner cell `C4/C3` → `C3` (see §4.3).

### 1.5 Approval record required (blocking for execution, not for this prep)

C4 must not execute the insertion until the supervisor records, in `decisions.md`, (a) approval of
the addendum mechanism for the D5 row in place of row 9's rewrite wording, and (b) the widened C4
boundary "D5 row + its dated addendum block". This prep cannot create that entry; it records the
requirement and cites the policy that motivates it.

---

## 2. The canonical stale-claim check — why it cannot pass verbatim

`plans/stale-claims-recheck.md` §4 (`### 4. D5 Deletion Status — ACTIVE`) says:

> **Claim from inventory:** `phase-plan.md` L50 claims D5 is "READY, NOT DELETED" but files are already deleted.
> …
> **Corrected sentence:** `phase-plan.md` L50 should read: "**DONE**: deleted … from repo root; **copies remain in `.cao-tasks/20261205-phase0-resume/`**."

Three independent defects make this entry unusable as a verbatim gate:

1. **Wrong anchor:** L50 vs the live L55.
2. **False tail clause:** `.cao-tasks/20261205-phase0-resume/` is absent from this checkout (only
   `.cao-tasks/verification/` survives), so "copies remain" is stale in exactly the way the entry is
   trying to correct.
3. **Policy conflict:** it prescribes a *rewrite* of the row, which ops-docs L101 forbids.

**Resolution (recorded, not silently assumed):**

- The addendum (§1.3) explicitly supersedes the "copies remain" clause and the rewrite instruction.
- The recheck entry is amended by an **independent owner** — plan owner or C5 (audit-trail scribe) —
  not by C4, because it is C4's verification source and self-certification would be worthless. The
  proposed replacement text is: *"Resolved by dated supersession addendum in `plans/phase-plan.md`
  (Phase 6 C4); historical row preserved per ops-docs L101; the 'copies remain' clause is superseded
  — the task directory is absent from this checkout (see `status.md:159`)."*
- Until that amendment lands, C4 records a **mapping-decision reference** in the addendum's approval
  record and the validator accepts exactly one of: (a) the amendment marker is present, or (b) the
  recorded mapping decision id is present. It accepts nothing else.
- C4 never claims "criterion 2 passes" from the old sentence; it reports "resolved by addendum,
  recheck entry pending independent amendment".

### 2.1 D5 dispositions in `phase-plan.md`

| line | disposition |
|---|---|
| L55 (assertion) | preserved; superseded by the §1.3 block |
| L63 (pending action) | preserved; superseded by the same block (action complete per `status.md:159`) |
| L75 (exit criterion) | conditional, **no edit**; satisfied when D5 is resolved (addendum counts as resolution per §1.4) |
| L86 (work-order step) | preserved; superseded by the same block |

---

## 3. Fail-closed canonical check (replaces the heading grep)

One validator, run after C4's edit. **Exit codes: 0 = all predicates pass; 1 = at least one predicate
failed (listing which); 2 = command/IO error** (unreadable file, bad path). Absence is never inferred
from a failed command: absence of a path is `os.path.lexists` returning `False`, while an `OSError`
is exit 2.

```python
#!/usr/bin/env python3
# run from the repo root; read-only
import os, pathlib, re, sys
P = pathlib.Path
fail, err = [], []
def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (f"  {detail}" if detail and not cond else ""))
    if not cond: fail.append(name)

try:
    plan   = P("plans/phase-plan.md").read_text(encoding="utf-8")
    recheck= P("plans/stale-claims-recheck.md").read_text(encoding="utf-8")
except OSError as exc:
    print("ERROR", exc); sys.exit(2)

lines = plan.splitlines()
THREE = ["e4-auth-runbook-path-consistency-review.md",
         "e6-gate-run-checklist-draft.md", "manifest-pending-recheck.md"]

# P1 — each duplicate absent from repo root, checked separately (not one ls for three)
for f in THREE:
    check(f"P1 absent: {f}", not os.path.lexists(f))
# P2 — historical copy directory absent
check("P2 .cao-tasks/20261205-phase0-resume absent",
      not os.path.lexists(".cao-tasks/20261205-phase0-resume"))
# P3 — the historical assertion still exists exactly once (preserved, not rewritten)
check("P3 historical row preserved exactly once", plan.count("**READY, NOT DELETED**") == 1,
      f"count={plan.count('**READY, NOT DELETED**')}")
# P4 — exactly one dated addendum, containing every required element
add = [l for l in lines if l.startswith("> **D5 supersession")]
check("P4 one addendum block", len(add) == 1, f"count={len(add)}")
# flatten the whole contiguous quoted block (strip "> " per line) so tokens that wrap still match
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
check("P4 addendum is dated 2026-12-17 or the actual execution date",
      bool(re.search(r"D5 supersession — \d{4}-\d{2}-\d{2}", blk)))
# P5 — no unpreserved D5 statement. Line numbers shift when the block is inserted, so the four
# historical D5 lines are identified by content; exactly one line must match each, and no fifth
# D5-bearing line may exist outside the quoted addendum.
# a bare-word match: "MD5 recapture" must not count as a D5 statement
D5WORD = re.compile(r"(?<![A-Za-z0-9])D5(?![A-Za-z0-9])")
d5 = [l for l in lines if D5WORD.search(l) and not l.startswith(">")]
FROZEN = ["**READY, NOT DELETED**",
          "**D5** — delete 3 byte-identical root duplicates",
          "D5/D4/C resolved",
          "1. D5 deletion (user-authorized)"]
check("P5 exactly four D5-bearing historical lines", len(d5) == 4, f"got={len(d5)}")
for frag in FROZEN:
    n = sum(1 for l in d5 if frag in l)
    check(f"P5 frozen D5 line present exactly once: {frag[:34]!r}", n == 1, f"matches={n}")
# P6 — recheck resolution: amendment marker OR recorded mapping-decision reference
amended = "supersession addendum" in recheck and "Resolved by dated supersession" in recheck
mapped  = re.search(r"mapping[- ]decision[^\n]{0,80}", blk) is not None
check("P6 recheck amended or mapping decision recorded", amended or mapped)
# P7 — no unqualified stale copy claim remains in phase-plan
check("P7 no unqualified 'copies remain' in phase-plan",
      "copies remain" not in plan)
# P8 — the three filenames appear in the addendum (traceability) and nowhere claim presence
for f in THREE:
    check(f"P8 addendum names {f}", f in blk)

print("RESULT:", "PASS" if not fail else f"FAIL {fail}")
sys.exit(0 if not fail else 1)
```

Notes:

- P5 is the drift detector the review asked for: if a concurrent edit adds or renumbers a D5 line, the
  check fails and the edit is re-reviewed — it never silently passes on a count.
- Distinguishing absence from error is explicit (P1/P2 use `lexists`; an unreadable file is exit 2
  before any predicate runs).
- The link checker is **not** folded in here: it is a separate, currently-red gate (§6.3).

### 3.1 Validator self-test (run 2026-12-17, read-only, no source edit)

The code above was extracted from this document and executed against (a) the live tree, (b) a
throw-away simulation of the approved change under `/tmp/opencode/c4sim`, and (c) two deliberate
drift injections. This proves the check is fail-closed rather than descriptive.

| scenario | how it was built | result |
|---|---|---|
| live tree, change **not** applied | real `plans/phase-plan.md` + `plans/stale-claims-recheck.md` | `RESULT: FAIL` (P4 ×12, P6, P8 ×3), **exit 1** — the pre-change tree does not pass, so the check cannot be satisfied by doing nothing |
| approved resolution applied | simulation: addendum inserted after the Phase 0 table's last row; recheck §4 amended | **all predicates PASS, exit 0** (26 PASS lines) |
| drift: a fifth D5 statement added | simulation plus one appended non-quoted line naming D5 | `FAIL P5 exactly four D5-bearing historical lines got=5`, exit 1 |
| drift: a second addendum added | simulation plus a duplicate `> **D5 supersession …` line | `FAIL P4 one addendum block count=2`, exit 1 |

Notes on the predicates themselves:

- P5 matches `D5` as a whole word (regex `(?<![A-Za-z0-9])D5(?![A-Za-z0-9])`), because the Phase 1
  work-order lines for C and D mention "**MD5** recapture"; a naive substring count reports six
  lines instead of four and would be a false positive. It identifies the four historical lines by
  content, not by line number, because the insertion shifts the numbers.
- P4 flattens the whole contiguous `>`-quoted block before token checks, because the addendum wraps
  across lines ("in this checkout", "unavailable historical citation" would otherwise be split).
- The simulation and the drift copies live only under `/tmp/opencode/`; nothing in the repository
  was modified by the self-test.

---

## 4. Row 10 — `review-phase-plan-r4-staleness-20261212.md` (BUMP, proposed)

### 4.1 All matches (corrected count)

`grep -c '11 live'` per line on 2026-12-17: **L75 = 2**, **L98 = 1** → **three** occurrences, not two
as the first draft said. L17 separately repeats the historical eight-file membership and names
`AGENTS`/`GEMINI` (both absent from this checkout), so a naive global replacement would damage a
second historical statement.

### 4.2 Disposition

**Proposed** BUMP/no-op: L75 already states `Root now holds **8** .md files` and calls the "11 live"
figure stale; both remaining occurrences are (a) a verbatim quote of the claim being flagged and
(b) the meta-commentary naming it stale. A literal replacement would corrupt the quote. L98 already
says `root now 8 .md files`.

This remains a **proposal**, not an executed archive or an approved ownership ruling. Pre-move path
`plans/review-phase-plan-r4-staleness-20261212.md`; post-C3 path
`plans/archive/review-phase-plan-r4-staleness-20261212.md` (flat leaf-move; the file is not in the C3
LIVE set). Execution-plan row 10's owner cell `C4/C3` must be amended to **C3** before either chunk
executes; C4 records the no-op, C3 owns the file and the move.

### 4.3 Verification (read-only; exact expected output)

```bash
python3 - <<'PY'
import pathlib
p = pathlib.Path('plans/review-phase-plan-r4-staleness-20261212.md')
lines = p.read_text().splitlines()
counts = [(i, l.count('11 live')) for i, l in enumerate(lines, 1) if '11 live' in l]
assert counts == [(75, 2), (98, 1)], counts        # exact multiset, not "some hits"
assert '**8** `.md` files' in lines[16] and '**8** `.md` files' in lines[74]   # corrected figure
assert 'root now 8 `.md` files' in lines[97]
assert 'AGENTS' in lines[16] and 'GEMINI' in lines[16]   # historical membership recorded
print("row10 BUMP verified:", counts)
PY
```

## 5. Historical evidence and citations

| citation | status | what it proves |
|---|---|---|
| `d5-deletion-readiness-20261211.md` | **not present anywhere in this checkout** (`find . -name '*d5-deletion-readiness*'` → empty) | originally the readiness record; now an unavailable historical citation. Must not be presented as followable. |
| `status.md:159` | tracked, read 2026-12-17 | supervisor-verified: all 3 root files absent; all 3 task-dir copies intact at the time (2197/2047/768 B) — the historical copy record |
| `plans/stale-claims-recheck.md` §4 | tracked | quotes the vanished `HANDOFF-2026-12-11-supervisor-restart.md` L44 ("deleted from root") and carries the (now stale) "copies remain" clause |
| `decisions.md` **D-006** (L44–47) | tracked | 9 superseded root artifacts were **moved, not deleted**; it supports the no-delete default but does **not** authorise the D5 deletion (that row is `destructive`/`user-only` in `plans/phase-plan.md` L63) |
| `decisions.md` D-010 (L64) | tracked | unrelated (Claude docs removal); must not be cited as D5 authority |
| D5-specific decision id | **absent** | recorded gap: no `decisions.md` entry authorises the D5 deletion. The addendum cites the policy (D-006) plus the supervisor record (`status.md:159`) and flags the missing id; it does not invent one. |
| `plans/phase6-ops-docs.md` L126 | tracked | already documents the Phase 0 table (incl. the D5 row) as superseded — corroborates the addendum approach |

Scope qualifier used everywhere: "absent **in this checkout**". Absence of a root file or of the
gitignored task directory does not prove a deletion event on any other host, nor the fate of copies
outside this checkout; the historical record does that, and it is cited as history.

## 6. C4's actual contract vs this two-row prep

### 6.1 Scope

This prep covers **two rows** (9, 10) from execution-plan §2. The C4 contract itself is wider:
*"`plans/phase-plan.md` (**D5 row only**), and any kept-live doc whose re-grep finds a stale claim —
but **never `README.md`** (C2 owns it) and **never archived files**"*, with dependencies C1, C2, C3 and
the §3 checks. The first draft's statement that "all other kept-live docs are excluded" was wrong;
corrected: **this prep** is narrow, **C4** is not.

### 6.2 Other ACTIVE recheck entries — assign or defer explicitly

`plans/stale-claims-recheck.md` has 16 ACTIVE entries besides D5 (items 1,2,3,5,6,7,8,9,11,12,14–19).
Disposition for each, so nothing is silently "archived":

| recheck item | subject | disposition | gate impact |
|---|---|---|---|
| 1 | Branch State SHA | C4 verify after C3 (file may be archived); no edit if historical | Phase 6 C4 check |
| 2 | E5 status | C4 verify in kept-live docs only; archive-resident text exempt | none |
| 3 | E6 status (partial) | defer to C7 (ops docs owns E6 runbook text) | C7 |
| 5 | D4 commit status | C4 verify in `phase-plan.md` (D4 row is in the same table as D5) | C4 |
| 6 | local test pass rate | defer to C6 (verification engineer) | C6 |
| 7 | Python CI red | defer to C6/CI work | C6 |
| 8 | E2 matrix caveat | defer to C7 | C7 |
| 9 | fleet status | defer (ops/host state, not docs) | none |
| 11 | Agent37 instance deletion | defer (host state) | none |
| 12 | E5 runbook path match | C4 only if the doc is kept live; otherwise historical | none |
| 14–19 | packet/audit claims | historical records; exempt unless the file is kept live and the claim is presented as current | none |

The D5 addendum does **not** assert that the other entries are resolved.

### 6.3 Checks and captured exits (today)

| check | command | today's result |
|---|---|---|
| stale-claim recheck | the §3 validator | run 2026-12-17 on the **unapplied** tree: `RESULT: FAIL`, exit 1 (P4/P6/P8) — correct, nothing is yet applied; on the simulated applied tree: `RESULT: PASS`, exit 0 (§3.1). The heading-based grep is retired. |
| duplicate narrative | `git grep -n "Phase [0-9]" README.md status.md backlog.md decisions.md plans/phase-plan.md` | informational; shows the Phase 0/1 narrative in `phase-plan.md`, no duplicate verbatim blocks |
| repository links | `python3 scripts/check_relative_links.py --root . --strict` | **exit 2, OK=132 WARN=0 FAIL=86** (85 vanished `.cao-tasks` targets + the `phase3-wheel极matrix.md` typo). **No C4/global green claim is possible today**; the absolute gate is owned by the link-fix plan (`plans/phase6-link-fix-plan-s23.md`) and C6. |

## 7. Executable change manifest (for C4's later, approved execution)

| # | file | change | exact content | owner | gate |
|---|---|---|---|---|---|
| 1 | `plans/phase-plan.md` | insert one block after L57 (before the `## Blocked on explicit user authorization` heading at L59) | §1.3 | C4 (approved widened boundary) | §3 validator P1–P8 |
| 2 | `plans/phase-plan.md` D5 lines at pre-insertion L55/L63/L75/L86 | **no change** | — | — | P3/P5 |
| 3 | `plans/review-phase-plan-r4-staleness-20261212.md` | **no change** (BUMP) | — | C3 owns file | §4.3 exact-count check |
| 4 | `plans/stale-claims-recheck.md` §4 | amend the "Corrected sentence" to the §2 resolution | §2 text | **independent owner** (plan owner/C5), not C4 | P6 |
| 5 | `plans/phase6-execution-plan.md` rows 9/10 + check 2 | amendment | §1.4 | plan owner | review |

No file in this table is edited by this prep. Nothing under `docs/releases/phase0/`, `README.md`, or
`plans/archive/` is touched by C4.

## 8. Pre-execution re-grep (run immediately before C4 edits)

```bash
grep -n 'READY, NOT DELETED' plans/phase-plan.md          # expect exactly L55
grep -nw 'D5' plans/phase-plan.md                         # expect exactly {55,63,75,86} (plain grep adds the two "MD5 recapture" lines 64/87)
grep -n 'D5 Deletion Status' plans/stale-claims-recheck.md # match by title, number may drift
python3 -c "import os;[print(f, os.path.lexists(f)) for f in ('e4-auth-runbook-path-consistency-review.md','e6-gate-run-checklist-draft.md','manifest-pending-recheck.md','.cao-tasks/20261205-phase0-resume')]"
git status --short                                        # read-only baseline; no unexpected edits
```

If any number or text differs, re-locate by exact text and update §1.2 before editing; concurrent
agents shift line numbers.

## 9. Open decisions for the supervisor (recorded, not blocking this prep)

1. Approve the addendum mechanism (and the §1.3 text) in place of row 9's rewrite wording, and record
   it in `decisions.md` (also the missing D5-specific decision id).
2. Approve the widened C4 boundary "D5 row + adjacent dated addendum block".
3. Assign the `plans/stale-claims-recheck.md` §4 amendment to an independent owner (plan owner or C5).
4. Amend row 10's owner cell `C4/C3` → `C3` and confirm the BUMP disposition.
5. Note that the strict link gate is red for unrelated pre-existing reasons; C4 cannot claim it green.

## 10. Grounding

`plans/phase6-execution-plan.md` §2 rows 9–10, §3 check 2, §4 C4/C5; `plans/phase6-ops-docs.md`
L101 (no-rewrite/addenda principle), L126 (Phase 0 table superseded); `plans/phase-plan.md`
L55/L57/L63/L75/L86; `plans/stale-claims-recheck.md` §4 (L76–L86) and its 16 other ACTIVE entries;
`plans/review-phase-plan-r4-staleness-20261212.md` L17/L75/L98; `decisions.md` D-006 (L44), D-010
(L64); `status.md:159`; `plans/review-phase6-c4-prep-s23.md` (both rounds). Live reads on 2026-12-17:
`grep`, `sed -n`, `find -name`, `python3` path checks. No file moved; no git mutating command.
