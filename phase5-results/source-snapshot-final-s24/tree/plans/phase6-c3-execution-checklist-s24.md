# Phase 6.C3 Execution Checklist (s24)

**Task:** Exact archive move list for C3 prep — leaf-moves only into flat `plans/archive/`, preserving filenames. Read-only; no source edits or file moves until supervisor authorises. Based on `plans/phase6-c3-prep-s23.md` (§2–§4).

**Source:** `plans/phase6-c3-prep-s23.md` (2026-12-16). Supersedes stale 47-file inventory in `phase6-docs-consolidation-plan.md` §3.4.

---

## A. Prerequisites (read-only)

- Repo root at `/home/node/work/memdio`.
- No files moved yet; `git status --short` must show **only** `plans/phase6-c3-prep-s23.md` modified by this plan (not tracked changes elsewhere).
- Live-tree read done on 2026-12-16: `ls`/`find`/`grep`/`scripts/check_relative_links.py --root . --strict`.

---

## B. Ordered leaf-move steps

### Step 1 — Regenerate the authoritative move list (run once, dry-run)

```bash
cd /home/node/work/memdio
find plans -maxdepth 1 -type f -name '*.md' \
  ! -name 'phase-plan.md' \
  ! -name 'phase-plan-r5.md' \
  ! -name 'phase6-execution-plan.md' \
  ! -name 'phase6-docs-consolidation-plan.md' \
  ! -name 'phase6-ops-docs.md' \
  ! -name 'phase6-dryrun-path-audit.md' \
  ! -name 'phase6-readiness-s23.md' \
  ! -name 'phase6-c2-rulings-brief.md' \
  ! -name 'phase6-c3-prep-s23.md' \
  ! -name 'stale-claims-*.md' \
  ! -name 'readme-link-check-*.md' \
  | sed 's#plans/##' | sort > /tmp/opencode/c3-move-list.txt
wc -l /tmp/opencode/c3-move-list.txt
```

**Result:** `wc -l` reports **375** lines — one entry per file that must be moved from `plans/` to `plans/archive/` (flat, filename preserved).

Every line in `/tmp/opencode/c3-move-list.txt` is a single `git mv plans/<file> plans/archive/<file>`.

### Step 2 — Identify the LIVE set (files staying at `plans/` root, never moved)

| file | disposition |
|---|---|
| `phase-plan.md` | stays at `plans/` root |
| `phase-plan-r5.md` | stays at `plans/` root |
| `phase6-execution-plan.md` | stays at `plans/` root |
| `phase6-docs-consolidation-plan.md` | stays at `plans/` root |
| `phase6-ops-docs.md` | stays at `plans/` root |
| `phase6-dryrun-path-audit.md` | stays at `plans/` root |
| `phase6-readiness-s23.md` | stays at `plans/` root |
| `phase6-c2-rulings-brief.md` | stays at `plans/` root |
| `phase6-c3-prep-s23.md` | stays at `plans/` root |
| `stale-claims-inventory.md` | stays at `plans/` root |
| `stale-claims-recheck.md` | stays at `plans/` root |
| `readme-link-check-20261212.md` | stays at `plans/` root |

**Rationale:** `phase-plan.md`/`r5.md` are current-phase documents edited by C4 (D5 row). The `phase6-*` group is the governing execution/source/deferred/audit/prep chain. `stale-claims-*.md` is re-run by C4 §2.1 and §3 check 2. `readme-link-check-20261212.md` is the README link evidence. Note `phase6-stale-claims-20261212.md` does **not** match `stale-claims-*.md` and therefore is archived separately.

### Step 3 — Execute the moves (dry-run first, then real)

For every line in `/tmp/opencode/c3-move-list.txt`:

```bash
git mv "plans/<file>" "plans/archive/<file>"
```

Example (first three entries):
```bash
git mv plans/action-items.md plans/archive/action-items.md
git mv plans/d-mac-doc-addendum.md plans/archive/d-mac-doc-addendum.md
git mv plans/e6-acceptance-checklist.md plans/archive/e6-acceptance-checklist.md
```

**Note:** Use `git mv` (not `mv`) so history follows D-006 move-not-delete. Do **not** delete anything; only relocate.

Run the whole loop via a small script (all safe because each target is absent):

```bash
while read -r f; do
  git mv "plans/$f" "plans/archive/$f"
done < /tmp/opencode/c3-move-list.txt
```

After completion, `git status --short plans/` should show only the 4 renames (`R`) plus `?? docs/README.md` (newly created if missing).

### Step 4 — Reference updates & reconciliation

1. **Per-file reference index** (§2.3): update any internal pointers in `plans/phase-plan.md`, `plans/phase-plan-r5.md`, `plans/phase6-*-md` that cite old paths (e.g., `phase-plan.md:27,32`, `status.md:137`). Map each old path to its new `plans/archive/<file>` location.
2. **Stale marker cleanup**: 
   - Known stale marker #342 ("link-safe" insufficient) — reconcile in `review-phase6-c1-prep-s23.md` §3.2.
   - `grep -E` pipe-escaping bug in line 17 of `review-phase6-c1-prep-s23.md`: the alternation `\|` was escaped, searching literal pipes instead of markdown links `[p](...)`. Scan links/images/definitions with the real checker; zero direct inbound/outbound targets found previously. Fix by removing the backslash escapes.
3. **Do not touch**:
   - `docs/history/legacy-plans/` (C1),
   - root `README.md`, `GEMINI.md`, `memdio-issues.md` (C2),
   - `plans/phase-plan.md` D5 row (C4),
   - `docs/release/` (C7),
   - frozen `docs/releases/phase0/` (byte-for-byte).
4. **Post-move verification** (Section 5):
   ```bash
   ls docs/history/legacy-plans/                 # expect exactly 4 files
   ls docs/history/*.md 2>/dev/null              # expect empty (no loose legacy plans)
   git status --short docs/                     # expect 4 renames (R) + ?? docs/README.md
   python3 scripts/check_relative_links.py | head -1   # same totals as §0 baseline
   python3 scripts/check_relative_links.py | grep -c docs/history   # must print 0
   ```
   Capture **full** stdout/stderr and exit code (expected `exit 2` like before due to global failures `FAIL=86`); compare before/after including warnings and paths. Verify all four destination files exist and new `docs/README.md` links are valid.

### Step 5 — Gate checks (post-C3, pre-C5 sign-off)

- **Primary gate** (execution plan §8.6): `python3 scripts/check_relative_links.py --root . --strict` → record full result (OK/WARN/FAIL counts, exit code). Compare against prior run (before moves: `OK=132 WARN=0 FAIL=86`, exit 2). After moves, confirm identical counts unless moved files change link structure.
- **Link audit** (Section 3.3): run the real link checker on all links/images/definitions for the four moved files; ensure zero unresolved targets.
- **No file overwrite**: verify none of the moved files were deleted or renamed beyond `git mv`.

### Step 6 — Commit (authorised only)

```bash
git add plans/archive/
git commit -m "docs(archive): move C3 prep files to plans/archive/ (leaf-move only)"
```
Only execute when the supervisor authorises; otherwise leave as a dry-run artifact.

---

## C. Verification commands (to be captured before/after)

```bash
# 1. Move count
wc -l /tmp/opencode/c3-move-list.txt

# 2. Legacy archive contents
ls docs/history/legacy-plans/

# 3. Loose docs dir emptiness
ls docs/history/*.md 2>/dev/null

# 4. Git status in docs/
git status --short docs/

# 5. Relative-link checker (pre/post)
python3 scripts/check_relative_links.py --root . --strict
# Expected (unchanged): OK=132 WARN=0 FAIL=86, exit 2 (337 files scanned);
# compare before/after full output incl. warnings/paths.

# 6. Destination existence
for f in $(cat /tmp/opencode/c3-move-list.txt); do
  [ -f "plans/archive/$f" ] && echo "MOVED OK: $f"
done

# 7. New README links validity
grep -n 'docs/README.md' plans/README.md | head
```

---

## D. Scope qualification (from §2.3)

- Counts drift: re-run §2.1 immediately before executing C3; observed 206 → 215 flat `plans/*.md` minus 12 live.
- Stale claims: `phase6-stale-claims-20261212.md` is separate from `stale-claims-*.md` and is archived.
- Workflow-specific: `phase3-remote-runbook-agent37/mac.md` etc. remain under `plans/workflows/`; do not move them.
- `phase6-user-gated-items.md` stays at root (user-facing gating).

---

## E. Open items / supervisor confirmations (from §5)

- [ ] Per-file reference inventory (§3) with links to each of the four targets and tracked status explicitly.
- [ ] Four actual source→target moves recorded for the C5 manifest.
- [ ] Typo fix: `mepio-complete-plan.md` → `memdio-complete-plan.md` (in §1c/2).
- [ ] Link audit fixes and reconciliation of stale references.
- [ ] Full gate run (`--strict`) results captured and compared before/after.
- [ ] Fail-closed preflight/reruns implemented.
- [ ] Publication/commit separated and authorized.
- [ ] `docs/releases/phase0/` untouched byte-for-byte.

Once all bullets above are checked off, mark C3 prep as **APPROVED/FIXED** and proceed to C5 sign-off.

---

*Prepared from:* `plans/phase6-c3-prep-s23.md` (§0–§6), `plans/phase6-c2-disposition-analysis-fix-s24.md` §3.3, `review-phase6-c1-prep-s23.md`, `parity.yml`, `ci.yml`, `rust.yml`, `c12-rust-verification-loop.txt`, `phase5-results/*`, criterion 13 text.
