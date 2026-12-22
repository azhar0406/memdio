# Phase 6 · C1 prep (session 23) — docs archivist, exact steps

**Task:** PHASE6-C1-PREP · **Mode:** PLANNING ONLY (nothing moved, no doc edited) · **Owns this file only.**
**Sources read:** `plans/phase6-execution-plan.md` (§1c, §2 rows 1–5, §4 chunk C1), `plans/phase6-docs-merge-map.md` §1e,
`plans/phase6-docs-consolidation-plan.md` (C2 items), `plans/phase6-chunk-precheck.md`, live tree (branch `phase5-parity`).

C1 file set (disjoint): `docs/README.md` (new) + 4 leaf moves into `docs/history/legacy-plans/` via `git mv`. No other file.

---

## 0. Live-tree facts verified before writing this plan

| Fact | Command | Result |
|---|---|---|
| 4 sources exist and are tracked | `git ls-files docs/history/` | all 4 tracked at `docs/history/` |
| `docs/history/` holds only these 4 files | `find docs/history -type f` | 4 files |
| No markdown **link** targets the 4 files | `grep -rnE "\]\([^)]*(IMPLEMENTATION_PLAN\|MVP_PLAN\|memdio-complete-plan\|progress-checklist)" --include='*.md' .` | empty |
| No markdown link targets `docs/history/` at all | `grep -rnE "\]\([^)]*docs/history" --include='*.md' .` | empty |
| Inside the 4 files: no relative or http links | `grep -E "\]\(" docs/history/*.md` | only `](#anchor)` self-anchors in `memdio-complete-plan.md` (10) |
| Link checker exists | `ls scripts/check_relative_links.py` | present |
| Link checker baseline | `python3 scripts/check_relative_links.py` | `Scanned 306 Markdown files, 218 relative link(s). OK=132 WARN=0 FAIL=86`, exit 2 |

**Consequences**

1. The move is link-safe: nothing links to the four files, and they contain no outbound relative links.
2. The "11 / 10 / 3 / ≤2 external refs" figures in the execution plan are **textual mentions** (backticked paths in
   planning records), not links. Verified mention counts per file are in §3.
3. The `missing=0` acceptance cannot be met on this tree even before C1 (86 pre-existing failures, all in `plans/`).
   C1's real gate is **no new failure and no `docs/history` hit** in the checker output.

---

## 1. Exact, idempotent C1 steps

Run from the repo root. Each step is safe to re-run (§2).

### Step 1 — preflight (read-only)

```bash
cd /home/node/work/memdio
git rev-parse --abbrev-ref HEAD
for f in IMPLEMENTATION_PLAN.md MVP_PLAN.md memdio-complete-plan.md progress-checklist.md; do
  test -f "docs/history/$f" && echo "SRC ok: $f" || echo "SRC already moved: $f"
done
git status --short docs/
```

Expected first run: 4 × `SRC ok`. After the move: 4 × `SRC already moved`.

### Step 2 — create the directory

```bash
mkdir -p docs/history/legacy-plans
```

### Step 3 — move, one `git mv` per file, guarded (no-op on re-run)

```bash
for f in IMPLEMENTATION_PLAN.md MVP_PLAN.md memdio-complete-plan.md progress-checklist.md; do
  if [ -f "docs/history/$f" ]; then
    git mv "docs/history/$f" docs/history/legacy-plans/
  else
    echo "skip (already moved): $f"
  fi
done
```

Use `git mv` (not `mv`) so history follows (D-006 move-not-delete).

### Step 4 — create `docs/README.md` only if absent

```bash
[ -f docs/README.md ] && echo "EXISTS - review, do not overwrite" || echo "CREATE from §4 draft"
```

### Step 5 — post-checks

```bash
ls docs/history/legacy-plans/                 # exactly 4 files
ls docs/history/*.md 2>/dev/null              # empty: no loose legacy plans left
git status --short docs/                     # 4 renames (R) + ?? docs/README.md
python3 scripts/check_relative_links.py | head -1   # same totals as §0 baseline
python3 scripts/check_relative_links.py | grep -c docs/history   # must print 0
```

### Step 6 — commit (only when the supervisor authorises it)

```bash
git add docs/ && git status --short
git commit -m "docs(history): group legacy plans under legacy-plans/ and add docs/README.md"
```

## 2. Why each step is idempotent

| Step | Re-run behaviour |
|---|---|
| 2 | `mkdir -p` is a no-op when the directory exists. |
| 3 | Guarded by `[ -f ... ]`: a moved file prints `skip` and nothing else happens. `git mv` into `legacy-plans/` of an already-moved file would otherwise fail. |
| 4 | Creates only when absent; never overwrites a reviewed README. |
| 5 | Read-only. |
| 6 | Run once; if already committed, `git status` shows nothing to add. |

