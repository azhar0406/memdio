# P6 C4 — Addendum target verify FIX (s24)

**Task:** fix the three required changes in
`plans/review-work-p6-c4-addendum-verify-s24.md` (CHANGES_REQUESTED) against
`plans/work-p6-c4-addendum-verify-s24.md` and the live files.

**Measured (UTC):** `2026-12-17T09:16:20Z` · **Branch / HEAD:** `phase5-parity` @
`fba10873a37b6ecf585b06e0208407b73e48578a`.

**Mode:** READ-ONLY. Only this fix file was written. No source, README, plan, config,
evidence, checklist, Git-mutating command, benchmark, or network mutation. The prior
verification file `plans/work-p6-c4-addendum-verify-s24.md` was left unchanged; its
defective hash row and misassigned/incomplete references are withdrawn and corrected here.

---

## 0. Review required changes and closure

| Review required change | Disposition in this fix |
|---|---|
| **1. Correct the prep digest row 2 (duplicated token inside the hash), give exact fence-body coordinates, and identify draft §7 as execution gates distinct from §2 addendum text.** | **Closed in §1 and §2.** Row 2 now carries the actual 64-hex SHA-256 `d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd`. Exact fence-body ranges are listed: checklist `88–101`, prep `69–82`, draft `71–84`. Draft §7 (`192–203`) is explicitly described as the still-open supervisor execution order, distinct from the §2 addendum fence body (`71–84`). |
| **2. Correct L76/L86 file attribution, complete the requested map, retain the `phase-plan.md:57,59` insertion anchors, drop the prior claim that L76 fell outside the request, and state that the stale-claim file requires separately authorized disposition.** | **Closed in §3.** The map now file-qualifies both files: `plans/stale-claims-recheck.md:76` is the D5 ACTIVE heading and `:86` is the stale corrected sentence asserting copies remain in the absent task directory; `plans/phase-plan.md:86` is a different D5 work-order step and `:76` is blank. Both `:57`/`:59` insertion anchors are retained, and the map states the stale-claim sentence requires its own authorized disposition per draft §7 item 3, not merely the addendum. |
| **3. Preserve the execution gate and fix cited reference details.** | **Closed in §1 and §4.** The referenced review is APPROVED but does not authorize insertion; draft §7 requires the recorded decisions, approved boundary and plan/ownership amendments first, and the prep records the missing D5-specific authorization record. This verification is scoped to bytes and present path absence only — not authority or the truth of the addendum's user-authorization claim. The broken checklist gate-evidence link at `phase6-c4-execution-checklist-fix-s24.md:302` and the correct review section/line coordinates (hash section `41–45`; closing note starts at line `64`) are identified. |

---

## 1. Cited review, execution gate, and verification scope (RC3)

### 1.1 Referenced review (APPROVED, but not insertion authority)

- File: `plans/review-phase6-c4-execution-checklist-fix-s24.md` — 3,665 B, 65 lines,
  sha256 `fc3852ec78367405abd4247aa7dc608d08d73e6185c69b5c16410976b4c05e06`,
  verdict **APPROVED**.
- **Hash section:** lines **41–45** (`## Addendum block hash (verified)` at L41;
  the quoted digest is at L44; L45 records byte-identical diffed clean). The prior
  audit's "43–45" was off by two lines.
- **Closing verification note:** starts at line **64** (its continuation is L65), not
  line 65. Quote: *"Read-only review; block hashes, greps, the checker, and the validator
  (three scenarios) re-run once each."*
- **Authority:** APPROVED establishes the reviewer's verification of the checklist fix;
  it does **not** itself authorize inserting the addendum into `plans/phase-plan.md`.

### 1.2 Required execution gate remains closed (draft §7, lines 192–203)

`plans/work-phase6-c4-addendum-draft-s23.md` §7, lines **192–203**
(`## 7. Required supervisor execution order (still open)`), is the execution gate and is
distinct from the §2 addendum text at lines 61–85 (fence body **71–84**). It requires, in
order:

1. Record in `decisions.md` the addendum mechanism and §2 text approved in place of row 9's
   rewrite wording, and note the missing D5-specific decision id without inventing one.
2. Approve the widened C4 boundary: "D5 row + its adjacent dated addendum block".
3. Assign the `plans/stale-claims-recheck.md` §4 amendment to an independent owner
   (plan owner or C5).
4. Amend execution-plan row 9 (§6 text), check 2 wording, and row 10's owner cell to `C3`.
5. Confirm the BUMP/no-op for row 10 and that the strict link gate remains red for unrelated
   reasons (C4 cannot claim it green).

Only after items 1–5 are recorded may C4 insert the §2 block, leave the four §3 lines
untouched, and log the row-10 no-op (L202–203). No item is recorded as done by this
verification; the gate remains closed.

### 1.3 Missing D5-specific authorization record (prep)

- `plans/phase6-c4-prep-s23.md:22` records that `decisions.md` D-006 (L44–47) supports the
  move-not-delete default but does **not** itself authorize a D5 deletion; **no
  D5-specific decision id exists** in `decisions.md` — recorded as a gap, not invented.
- `plans/phase6-c4-prep-s23.md:94–95` repeats that the addendum does not fabricate a
  decision id and relies on the user-only authorization row plus the supervisor record.
- `plans/phase6-c4-prep-s23.md:322` (open-items/evidence table) marks the D5-specific
  decision id **absent** (recorded gap); `:396–400` §9 open decisions repeat the required
  supervisor approvals and the missing D5-specific decision id.
- `plans/phase6-c4-execution-checklist-fix-s24.md:302` cites the gate evidence as
  `plans/phase6-c4-addendum-draft-s23.md:§7`, which is a **broken link** — that path does
  not exist in this checkout and lacks the `work-` prefix. The live path is
  `plans/work-phase6-c4-addendum-draft-s23.md` §7, lines **192–203**. (Line 298 of the
  same checklist uses the correct `plans/work-phase6-c4-addendum-draft-s23.md:§2` path.)
  This verification identifies the live path; it does not edit the checklist.

### 1.4 Scope of this verification

This document validates **block bytes and present path absence only**. It does not validate
insertion authority, does not open the §7 gate, and does not establish the truth of the
addendum's user-authorization claim. Absence statements are explicitly **"absent in this
checkout"** and do not prove deletion or copy fate on any other host.

---

## 2. Addendum block — exact coordinates and corrected hashes (RC1)

All three sources were re-extracted as raw UTF-8 from the live files at the measured
timestamp:

| # | Label | Source file | Fence-body lines | Lines | Bytes | sha256 |
|---|---|---|---:|---:|---:|---|
| 1 | checklist Step 1 | `plans/phase6-c4-execution-checklist-fix-s24.md` | **88–101** | **14** | **1,360** | `d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd` |
| 2 | prep §1.3 | `plans/phase6-c4-prep-s23.md` | **69–82** | **14** | **1,360** | `d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd` |
| 3 | draft §2 | `plans/work-phase6-c4-addendum-draft-s23.md` | **71–84** | **14** | **1,360** | `d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd` |

- **Row 2 correction:** the prior audit printed a malformed 80-hex string that repeated
  the `2373deb476` token inside the hash. It is withdrawn; the actual 64-hex digest is the
  value in the table above, identical for all three blocks.
- **Fence-body coordinates:** the line ranges above are the content **between** the fences:
  checklist opening fence L87 / closing L102; prep opening L68 / closing L83; draft
  opening L70 / closing L85. Lines/Length/Byte count/hash are over the body only.
- **Draft §7 distinction:** the draft's §2 addendum is the fence body at **71–84**; the
  draft's §7 supervisor execution gates are at **192–203** and are not part of the
  addendum text.

Read-only extraction check:

```bash
cd /home/node/work/memdio
python3 - <<'PY'
import hashlib
specs = [
    ("checklist Step 1", "plans/phase6-c4-execution-checklist-fix-s24.md", 88, 101),
    ("prep §1.3",        "plans/phase6-c4-prep-s23.md",                  69, 82),
    ("draft §2",         "plans/work-phase6-c4-addendum-draft-s23.md",   71, 84),
]
for label, path, a, b in specs:
    lines = open(path, "rb").read().decode("utf-8").splitlines(keepends=True)
    body = "".join(lines[a-1:b])
    raw = body.encode("utf-8")
    nlines = body.rstrip("\n").count("\n") + 1
    print(label, "lines=%d-%d" % (a, b),
          "nlines=%d" % nlines, "bytes=%d" % len(raw),
          "sha256=" + hashlib.sha256(raw).hexdigest())
PY
```

Expected output: three lines, each `nlines=14 bytes=1360 sha256=d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd`.

---

## 3. Target line-reference map — complete and file-qualified (RC2)

All line numbers below are the current live coordinates in the measured checkout; the
insertion-point lines are pre-insertion coordinates. The prior audit's attribution of
L76/L86 only to `plans/phase-plan.md` is withdrawn; L76 and L86 map to both files as shown
below.

| File:line | Current content (abbreviated) | Role |
|---|---|---|
| `plans/phase-plan.md:55` | Phase 0 table row: `D5 duplicates` — **READY, NOT DELETED** (3 root files byte-identical …) | D5 assertion line (superseded by the addendum) |
| `plans/phase-plan.md:57` | Phase 0 table row: `Auth packet` — updated draft written + reviewed APPROVED | Phase 0 table last row; **insertion immediately after L57** |
| `plans/phase-plan.md:59` | `## Blocked on explicit user authorization (do not start)` | Heading; **insertion immediately before L59** |
| `plans/phase-plan.md:63` | User-authorization table row 1: **D5** — delete 3 byte-identical root duplicates; type `destructive, local`; notes `user-only` | D5 authorization item named by the addendum |
| `plans/phase-plan.md:76` | *(blank line)* | No D5 content; the requested L76 is `plans/stale-claims-recheck.md:76` below |
| `plans/phase-plan.md:86` | `1. D5 deletion (user-authorized) and D4 commit.` | Different D5 **Phase 1 work-order step** named by the addendum |
| `plans/stale-claims-recheck.md:76` | `### 4. D5 Deletion Status — ACTIVE` | D5 **ACTIVE heading** — the requested **L76** |
| `plans/stale-claims-recheck.md:86` | `**Corrected sentence:** … "copies remain in `.cao-tasks/20261205-phase0-resume/`."` | Stale corrected sentence asserting copies remain in an **absent** task directory |

Notes:

- **Retained insertion anchors:** `plans/phase-plan.md:57` (after the Phase 0 table's last
  row) and `plans/phase-plan.md:59` (before the blocked-on-authorization heading). No
  existing line changes.
- **`plans/stale-claims-recheck.md:86` requires separately authorized disposition:** the
  sentence asserts `.cao-tasks/20261205-phase0-resume/` copies remain, while that directory
  is absent in this checkout. The addendum alone does not amend that file; draft §7 item 3
  assigns the §4 amendment to an independent owner (plan owner or C5), and the file's
  disposition must be separately authorized. The prior audit's omission of this
  file-qualified reference is corrected here.
- **`plans/phase-plan.md:76` is blank**; the task's L76/L86 request maps to both files as
  shown above, and `plans/stale-claims-recheck.md:76` is the requested L76.
- The `plans/phase-plan.md` line-63 table row's task-dir copies claim ("task-dir copies
  stay") is historical plan text; the addendum's dated banner is the mechanism that
  supersedes the D5 statements, while the stale-claims file remains a separate disposition.

---

## 4. Ops-docs rule/finding and D5 absence (retained)

### 4.1 `plans/phase6-ops-docs.md` L101 / L126 (verified)

- File: `/home/node/work/memdio/plans/phase6-ops-docs.md`, 32,963 B, sha256
  `21a122e47453a104…`, 461 lines.
- **L101** (rule): `2. **Historical docs are never rewritten.** Append dated addenda or
  supersession banners — the established pattern …` — the addendum's mechanism.
- **L126** (finding): `6. **Phase-plan Phase 0 table superseded.** plans/phase-plan.md
  Phase 0 rows … contradict handoff §4; … The phase-plan needs a dated supersession
  addendum, not a rewrite …` — the trigger for the addendum.

### 4.2 D5 deletion present-path absence (verified; in this checkout only)

The three named root files and the task directory are all absent in this checkout:

| Path | Present? |
|---|---|
| `e4-auth-runbook-path-consistency-review.md` | ABSENT |
| `e6-gate-run-checklist-draft.md` | ABSENT |
| `manifest-pending-recheck.md` | ABSENT |
| `.cao-tasks/20261205-phase0-resume/` | ABSENT |

This matches the addendum's "verified absent in this checkout" wording. It is present-path
absence only; it does not establish deletion authority or the truth of the user-authorization
claim (see §1.4).

---

## 5. Summary

- RC1 closed: row-2 digest corrected to
  `d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd` (all three blocks),
  exact fence-body coordinates checklist `88–101`, prep `69–82`, draft `71–84`; draft §7
  `192–203` identified as the open execution gates distinct from §2 `71–84`.
- RC2 closed: complete file-qualified map added — `plans/stale-claims-recheck.md:76` (D5
  ACTIVE heading), `:86` (stale "copies remain" sentence needing separately authorized
  disposition), `plans/phase-plan.md:86` (different D5 work-order step), `:76` blank;
  `phase-plan.md:57,59` insertion anchors retained.
- RC3 closed: review coordinates fixed (hash section `41–45`; closing note starts L64,
  not L65),
  APPROVED review does not authorize insertion, draft §7 gate and missing D5-specific
  authorization record preserved, broken checklist link at L302 identified with live path
  `plans/work-phase6-c4-addendum-draft-s23.md` §7 L192–203; scope limited to bytes and
  present-path absence.
- Read-only; file: `/home/node/work/memdio/plans/work-p6-c4-addendum-verify-fix-s24.md`.

---

*Prepared for P6-C4-ADDENDUM-VERIFY-FIX (s24). Read-only; no benchmark or Git mutation.*
