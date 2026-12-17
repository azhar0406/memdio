# P6 C4 — Addendum target verify FIX2 (s24)

**CAPTURE:** 2026-12-17 09:35Z · HEAD `fba1087` · **Mode:** read-only.

**Task:** Correct the single defect from `plans/review-p6-c4-addendum-verify-s24.md` (CHANGES_REQUESTED):
the `prep §1.3` hash cell in `plans/work-p6-c4-addendum-verify-s24.md:71` prints a 74-character
malformed string (`…2373deb4762373deb476…`); the true 64-char value is
`d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd`. FIX2 corrects that cell and
retains every other verified fact from the original verify.

**No other defect is found.** All other claims in the original verify file reproduce live.

---

## A. The corrected defect (single change)

**Location:** `plans/work-p6-c4-addendum-verify-s24.md:71` (the `prep §1.3` table row).

**As printed (incorrect — 74 hex chars, `2373deb476` repeated):**
```
`d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762373deb4762d562dd`
```

**Corrected (recomputed live this session, matches row 1 and row 3):**
```
`d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd`
```

All three cells, after correction, carry the same valid 64-char digest:

| # | Label | Source (file) | Lines | Bytes | sha256 |
|---|---|---|---:|---:|---|
| 1 | checklist Step 1 | `plans/phase6-c4-execution-checklist-fix-s24.md` (fence L87–101) | **14** | **1,360** | `d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd` |
| 2 | prep §1.3 | `plans/phase6-c4-prep-s23.md` (fence L68–82) | **14** | **1,360** | `d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd` |
| 3 | draft §2 | `plans/work-phase6-c4-addendum-draft-s23.md` (fence L70–84) | **14** | **1,360** | `d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd` |

**Recomputation command:**
```bash
cd /home/node/work/memdio
.venv/bin/python -c "
import hashlib
for p in ['plans/phase6-c4-prep-s23.md','plans/phase6-c4-execution-checklist-fix-s24.md',
          'plans/work-phase6-c4-addendum-draft-s23.md']:
    lines = open(p).readlines()
    for i, l in enumerate(lines):
        if l.strip() == '\`\`\`':
            j = i+1; buf = ''
            while j < len(lines) and lines[j].strip() != '\`\`\`':
                buf += lines[j]; j += 1
            if 'D5 supersession — 2026-12-17' in buf:
                b = ''.join(lines[i+1:j]).encode()
                print(p, ''.join(lines[i+1:j]).rstrip().count(chr(10))+1, len(b),
                      hashlib.sha256(b).hexdigest())
                break
"
```

---

## B. All previously verified facts — re-confirmed unchanged

Everything else in `plans/work-p6-c4-addendum-verify-s24.md` reproduces live. No further corrections
needed.

### B.1 File sizes (§1)

| File | Bytes (live) | Bytes (verify) | Match |
|---|---:|---:|---|
| `plans/phase6-c4-execution-checklist-fix-s24.md` | 18,034 | 18,034 | ✓ |
| `plans/phase6-c4-prep-s23.md` | 28,881 | 28,881 | ✓ |
| `plans/work-phase6-c4-addendum-draft-s23.md` | 15,550 | 15,550 | ✓ |

### B.2 ops-docs L101 / L126 (§ 3)

- **L101:** "Historical docs are never rewritten. Append dated addenda or supersession banners…" ✓
- **L126:** "Phase-plan Phase 0 table superseded… phase-plan needs a dated supersession
  addendum, not a rewrite." ✓
- `plans/phase6-ops-docs.md`: 32,963 B, sha `21a122e4…`, mtime 2026-12-16 12:27Z. ✓

### B.3 phase-plan.md line refs (§ 4)

| Line | Content (key phrase) | Verified |
|---:|---|---|
| L55 | `\| D5 duplicates \| READY, NOT DELETED — 3 root files…` | ✓ |
| L57 | `\| Auth packet \| updated draft written + reviewed APPROVED…` | ✓ |
| L59 | `## Blocked on explicit user authorization (do not start)` | ✓ |
| L63 | `\| 1 \| D5 — delete 3 byte-identical root duplicates…` | ✓ |
| L76 | *(blank line; Phase 0 exit criteria section ends L75, separator L77)* | ✓ (noted as blank, not a D5 ref) |
| L86 | `1. D5 deletion (user-authorized) and D4 commit.` | ✓ |

- `plans/phase-plan.md`: 13,200 B / 185 L, sha `62490148…`, mtime 2026-12-16 12:27Z. ✓

### B.4 D5 deletion evidence (§ 5)

All four ABSENT confirmed:
- `e4-auth-runbook-path-consistency-review.md` — ABSENT ✓
- `e6-gate-run-checklist-draft.md` — ABSENT ✓
- `manifest-pending-recheck.md` — ABSENT ✓
- `.cao-tasks/20261205-phase0-resume/` — ABSENT ✓

### B.5 Summary line (§ 6)

"All three: **14 lines / 1,360 B / sha256 `d31c9dae…d562dd` — byte-identical. CONFIRMED.**" — the
short-form `d31c9dae…d562dd` in the summary line is correct; only the full-cell entry at row 2 was
wrong. The summary line required no change.

---

## C. Read-only assertion

No source, plan, evidence, config, or Git file was modified. The verify file
`plans/work-p6-c4-addendum-verify-s24.md` is unchanged; this FIX2 records the correction.
No benchmark or build was run.