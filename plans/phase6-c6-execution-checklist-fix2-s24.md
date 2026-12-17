# Phase 6 C6 execution checklist, FIX2 (s24)

**Task:** revise `plans/phase6-c6-execution-checklist-fix-s24.md` to satisfy all three required
changes of `plans/review-phase6-c6-execution-checklist-fix-s24.md` (**CHANGES_REQUESTED**).
**Mode:** READ-ONLY. No checker edit, no test edit, no snapshot change, no git mutation, no
benchmark. This is the only file written.
**Date:** 2026-12-17 · **Branch:** `phase5-parity` @ `64fae9b`.
**Status: BLOCKED** (D1–D7 unrecorded; see §G). C6 is read-only and runs after C1–C5.

**Supersedes:** `plans/phase6-c6-execution-checklist-fix-s24.md`. Every accepted item of the fix
revision (read-only scope, order after C1–C5, named decisions, rejection of the broad
segment-anywhere rule, live/snapshot/full-root counter separation, snapshot preservation, removed
Cargo matrix, tmp-path tests, rc captured before `cat`/`rm`, mktemp probe dirs) is kept unchanged;
this document replaces only §3.1, §3.4, §5.3 and the D1–D5 gates.

**Review-change map**

| Required change | Fixed in |
|---|---|
| 1. Freeze the complete checker-visible input set, not only Markdown sources | §1 |
| 2. Executable skipped-identity set-equality assertion/negative control per policy | §2 |
| 3. All seven D1–D7 decisions required at every stop/scope gate | §3 |

---

## 0. Facts verified live for this revision (read-only)

- The checker walks every file for its **source** set only through `*.md`
  (`check_root` globs Markdown), but resolves **targets of any type**: YAML, TOML, Python, JSON,
  TXT, `.so`, etc. (`resolve()` does no suffix filter).
- Immutable snapshot `phase5-results/source-snapshot-s24/tree`, scanned directly:
  `Scanned 424 Markdown files, 218 relative link(s). OK=132 WARN=0 FAIL=86`, exit 2.
- Same bytes copied with the fix revision's Markdown-only copier:
  `Scanned 424 Markdown files, 218 relative link(s). OK=95 WARN=0 FAIL=123`, exit 2.
  → **37 valid targets become failures purely because their non-Markdown targets were not copied**
  (the reviewer's 132→95 OK and 86→123 FAIL are reproduced exactly).
- The snapshot contains **57 non-Markdown relative targets** (e.g. `../memdio-rs/Cargo.toml`,
  `../memdio-rs/Cargo.lock`, `../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt`).
- Checker today has no target-side `.cao-tasks` skip (`is_skipped_target` absent), so the
  `.cao-tasks` targets are failures by absence, not by policy.

---

## 1. Required change 1 — freeze the COMPLETE checker-visible input set

Replace §3.1 with this copier. A relative target is *checker-visible* if any Markdown source links
to it, so the copy must include every Markdown source (minus the approved skipped source dirs and
the immutable snapshot) **and every target those sources reference**, Markdown or not, with the same
relative structure.

```bash
FROZEN="$(mktemp -d /tmp/opencode/c6-frozen.XXXXXX)" || exit 1
python3 - "$FROZEN" <<'PY'
import pathlib, shutil, sys
src = pathlib.Path('.').resolve()
dst = pathlib.Path(sys.argv[1])
skip_src = {'.git', '.venv', '.venv_d2test', 'node_modules', 'target', 'dist'}
skip_any = skip_src | {'.cao-tasks'}          # .cao-tasks: approved skipped SOURCE dir; targets are recorded absent
snapshot = ('phase5-results', 'source-snapshot-s24')

def excluded(rel):
    return (rel.parts[:2] == snapshot) or any(
        p in skip_any or p.startswith('.venv') or p == '__pycache__' for p in rel.parts)

md_sources = [p for p in src.rglob('*.md')
              if not excluded(p.relative_to(src)) and p.is_file()]
copied = set()
for p in md_sources:
    rel = p.relative_to(src)
    q = dst / rel; q.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(p, q); copied.add(rel)

# Materialize every checker-visible TARGET (any suffix), preserving relative structure.
for p in md_sources:
    for target in checker_targets(p):     # the checker's own extraction/resolve on this file
        t = target.relative_to(src) if target.is_relative_to(src) else None
        if t is None or excluded(t) or not target.exists():
            continue                      # outside root / skipped / genuinely missing: keep missing
        if target.is_symlink():
            raise SystemExit(f"SYMLINK TARGET needs explicit review: {t} -> {target.resolve()}")
        q = dst / t; q.parent.mkdir(parents=True, exist_ok=True)
        if t not in copied:
            shutil.copy2(target, q); copied.add(t)
print(f"copied {len(copied)} files ({len(md_sources)} markdown sources)")
PY
set +e
python3 scripts/check_relative_links.py --root "$FROZEN" --strict \
  --json "$FROZEN/pre.json" > "$FROZEN/pre.txt" 2>&1
pre_rc=$?
set -e
sha256sum "$FROZEN/pre.json" "$FROZEN/pre.txt"
echo "frozen_pre_exit=$pre_rc"
```

**Symlink handling (explicit):** symlinked targets abort the copy and must be reviewed per case;
do not silently follow or drop them.

**Assert before any patch** (fail closed), all against `"$FROZEN/pre.json"`:

1. `scanned_files` equals the frozen Markdown source count, and `total_targets` / `ok` / `warn` /
   `fail` equal the frozen baseline captured once (values drift with live files; they are frozen,
   never hard-coded from the snapshot).
2. The **exact finding identities** (path, line, target) equal the frozen baseline set, compared as
   sets in both directions (`missing == ∅`, `extra == ∅`).
3. `.cao-tasks` findings are exactly the approved identities (Appendix A / D7), and the only
   non-`.cao-tasks` failure is the documented typo.
4. The fixture must NOT manufacture failures: every non-Markdown target that exists under the
   frozen root is present in the copy. Cross-check by comparing the frozen failure set with the
   direct full-root scan's `.md`-source subset (path-normalized).

---

## 2. Required change 2 — executable skipped-identity validation and a policy-correct negative control

### 2.1 §3.4 replacement: executable set-equality (fail closed)

Run after an authorized patch, on the same frozen root and against `pre.json` plus the post JSON:

```bash
python3 - "$FROZEN/pre.json" "$FROZEN/post.json" plans/phase6-c6-execution-checklist-fix2-s24.md <<'PY'
import json, re, sys
def ids(p):
    d = json.load(open(p))
    return {(f["path"], f["line"], f["target"]) for f in d["broken"]}
pre, post = ids(sys.argv[1]), ids(sys.argv[2])
appendix = {(p, int(n), t) for p, n, t in
            re.findall(r"\|\s*`([^`]+)`\s*\|\s*(\d+)\s*\|\s*`([^`]+)`\s*\|",
                       open(sys.argv[3]).read())}         # (path, line:int, target) from Appendix A
skipped = pre - post
assert skipped == appendix, f"missing={appendix-skipped} extra={skipped-appendix}"
typo = {i for i in post if "phase3-wheel极matrix.md" in i[2]}
assert len(typo) == 1, "the live typo identity must remain until the authorized typo fix"
assert not (post - pre), f"retargeted/line-shifted/new: {post-pre}"
print("SKIP SET-EQUALITY PASS:", len(skipped), "identities")
PY
```

The tuple `(path, line, target)` makes a **retargeted** or **line-shifted** identity a mismatch, and
the bidirectional equality rejects **missing** and **extra** identities.

### 2.2 §5.3 replacement: split policy cases

The old fixture created a new `task.md → .cao-tasks/gone.md` identity and then required it to be
ignored, which is only valid under broad count-exclusion. Under the reviewed policy (anchored
exact identities, baseline §1.1) an unapproved identity must still FAIL. The two cases are separate
probes with their own assertions:

| Case | Policy under test | Fixture | Assertions |
|---|---|---|---|
| N1 | **Anchored exact-identity exemption** (default; D1 option b) | `real.md`→`missing.md`; `task.md`→`.cao-tasks/gone.md` (unapproved path) | `neg_rc == 2`; `fail == 2`; `total_targets == 2`; broken set == `{missing.md, .cao-tasks/gone.md}` exactly; `warn == 0`; no `exemptions[]` field unless the schema defines it |
| N2 | **Exemption manifest** (only if D1 chooses it) | same, plus a manifest entry for `task.md:1 → .cao-tasks/gone.md` | `neg_rc == 2` (the real breakage still fails); `fail == 1`; the independent exemption inventory contains exactly the approved identity and no other; `total_targets == 2` |

Both cases capture `neg_rc` before cleanup, assert the full broken set (not one count), the
counters, the inventory (N2), and the process status, then remove the mktemp dir. A checker that
merely drops the new identity fails N1. The baseline's 85 approved identities are never exercised
by these probes.

---

## 3. Required change 3 — D1–D7 at every stop/scope gate

Replace every "D1–D5" gate with **D1–D7**:

- §1.2 closing note: "**If any of D1–D7 is not recorded, stop**: do not apply Patch A or B, do not
  edit tests, do not update baseline docs, do not move files, do not claim C6 completion."
- §3.1 opening: freeze only "after D1–D7 are authorized".
- §7 first bullet: "**No edits without D1–D7 authorization**".
- §8 step 1: "If any of D1–D7 is missing, **stop — blocked**".

Rationale: D6 controls baseline-document/output work and D7 controls the exact identity list and
mapping, both of which §1.2/§7 gate today while only checking D1–D5. No exception may proceed with
Appendix A/mapping (D7) or output ownership (D6) unresolved. There is no narrower alternative
authorized; if the supervisor wants one, it must be recorded explicitly and must state how the
mandatory exact-identity approval (D7) is still satisfied.

---

## 4. Unchanged expected counts (kept from the fix revision, with one guard)

§3.2's table (frozen live-only 218/132/86 → A-only 133/1 → A+B 133/0) applies **only** to the drafted
count-exclusion semantics. With this revision's complete input set, the frozen pre-patch counters
will differ from the snapshot numbers (the live tree has extra files); do not carry the snapshot
values over. Assert them from the actual frozen run (§1), never from this document.

---

## 5. Remaining blockers

- D1–D7 are still unrecorded (no owner, no policy, no identity approval, no baseline/output owner).
- Patch A and Patch B remain unowned and unapplied; T1–T9 tests do not exist.
- The actual full-root gate stays red while the immutable snapshot typo remains (D5).

*Read-only: no checker edit, no test edit, no snapshot change, no git mutation.*
