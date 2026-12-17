# P5 final snapshot drift watch (s24)

**Task:** compare the live working tree against
`phase5-results/source-snapshot-final-s24/manifest.json` / `manifest.sha256`; list files added/changed
since the snapshot (excluding `phase5-results/`, `plans/`, evidence), note the gitignored native `.so`
and any drift class; record exact commands/exits.

**Mode:** READ-ONLY. No source, evidence, plan, Git, or snapshot file was modified; only this report
was written. All outputs went to `/tmp/opencode` scratch. No benchmark.

**Snapshot:** `p5-final-s24-20261217T075112Z-faa149c6`, captured `2026-12-17T07:51:12Z` at HEAD
`64fae9b`; live HEAD is now **`c53a224`**.

**Verdict:** **Snapshot integrity intact; live worktree drifted.** The preserved snapshot passes its
own checks (default verifier PASS, exit 0). Against the live tree there are **3 content-changed files**,
of which exactly **1 is outside `phase5-results/` / `plans/` (`status.md`)**; **0 new source files
outside those excluded trees**. The `--repo` verifier exits 1 only because of a methodology mismatch
(now 3,257 tracked files vs the 527 recorded at capture) — not because of source corruption. The
native `.so` is gitignored, untracked, and still byte-identical to the captured binary.

---

## 1. Exact commands and exit codes

All run from `/home/node/work/memdio`; `S = phase5-results/source-snapshot-final-s24`.

**C1 — recompute both hashes:**
```
$ sha256sum "$S/manifest.json" "$S/manifest.sha256"
b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808  .../manifest.json
e68b2f8217020c7efb07e64d3387876e511c13b7ac92ff05519c41ce2ae7fb86  .../manifest.sha256
exit=0
```

**C2 — verify checksum file:**
```
$ (cd "$S" && sha256sum -c manifest.sha256)
manifest.json: OK
exit=0
```

**C3 — verifier, default snapshot-only mode:**
```
$ python3 "$S/verify_snapshot.py"
OK   manifest.json sha256 b3944c7e… 
OK   identity_digest faa149c6…
OK   snapshot p5-final-s24-…: 1542/1542 files, 30602759 bytes

RESULT: PASS
VERIFY_DEFAULT_EXIT=0
```

**C4 — verifier, `--repo /home/node/work/memdio` (read-only live comparison):**
```
$ python3 "$S/verify_snapshot.py" --repo /home/node/work/memdio
OK   manifest.json sha256 b3944c7e…
OK   identity_digest faa149c6…
OK   snapshot …: 1542/1542 files, 30602759 bytes

-- live repo check: /home/node/work/memdio
WARN live worktree differs from snapshot for 3 file(s):
     - phase5-results/source-snapshot-s24-verify-v2.py (content changed)
     - plans/phase5-ci-capture-recipe-fix-s24.md (content changed)
     - status.md (content changed)
     (expected if agents edited the shared worktree after capture)
FAIL tracked files absent from manifest (2730):
     - deny.toml
     - phase5-results/INDEX.md
     - phase5-results/audit_index.py
     … (2,730 total)
OK   native .so sha256 d70bd1e9…

RESULT: FAIL (1 error(s))
VERIFY_REPO_EXIT=1
```

**C5 — independent Python drift classification** (reads manifest + live files, hashes each):
```
manifest entries: 1542
MISSING files: 0
CHANGED files (all): 3
CHANGED excluding phase5-results/plans: 1  -> status.md
live tracked NOT in manifest: 1716
   by top-level: phase5-results 1553, plans 163
   excluding phase5-results/plans: 0
```

**C6 — verifier-exact membership comparison** (`git ls-files` vs manifest `origin=tracked`):
```
manifest_tracked: 527   live tracked: 3257   missing_tracked: 2730
missing_tracked by top-level: phase5-results 2309, plans 420, deny.toml 1
missing_tracked excluding phase5-results/plans: 1  -> deny.toml
```

**C7 — native `.so` status:**
```
$ git check-ignore -v .venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so
.gitignore:113:.venv    ...    (check-ignore exit=0 -> IGNORED)
$ git ls-files --error-unmatch ...   -> UNTRACKED/IGNORED
$ sha256sum ...
d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5  (matches manifest native)
```

---

## 2. Files added/changed since snapshot (excluding phase5-results/, plans/, evidence)

### 2.1 Content-changed source-tree files
| path | class | detail |
|---|---|---|
| `status.md` | **content changed** (tracked, `M` in git status) | 1,069 lines / 199,984 B; the **only** changed path outside the excluded trees. Covered by the verifier's WARN. |
| `phase5-results/source-snapshot-s24-verify-v2.py` | content changed | excluded (phase5-results) — audit tooling, not source. |
| `plans/phase5-ci-capture-recipe-fix-s24.md` | content changed | excluded (plans) — plan doc, not source. |

No manifest file is **missing** from the live tree (MISSING = 0), and no manifest path under a source
directory changed: `memdio/`, `memdio-rs/src/`, `tests/`, `scripts/`, `deny.toml` bytes all match the
manifest (the `deny.toml` membership issue in §3 is a tracking-label change, **not** a content change —
its bytes still hash to the recorded `65fe7562…`).

### 2.2 Files added since snapshot outside excluded trees
**None.** Live tracked paths not in the manifest number 1,716, but **all** are under `phase5-results/`
(1,553) or `plans/` (163). No new source, config, test, or root-level file appeared outside those
trees. (Untracked top-level entries are 24 per `git status --porcelain`; these are session artifacts
under the excluded trees, not new source.)

### 2.3 Native `.so`
- Path: `.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so`.
- **Gitignored** via `.gitignore:113` (`.venv`), therefore untracked; it is deliberately preserved
  *outside* `tree/` under the snapshot's `native/` entry per the manifest's `include_policy`.
- Live sha256 `d70bd1e9…` = manifest `native.sha256` `d70bd1e9…`, size 9,188,200 B — **no drift**.
- Drift class: expected-excluded binary; the verifier's `OK native .so` line confirms it.

---

## 3. Drift classification and why `--repo` FAILs

| class | count | explanation |
|---|---|---|
| snapshot internal integrity | PASS | manifest sha, identity digest, 1,542 preserved files, total bytes all match (C1–C3). |
| content drift, in scope (source) | **1** | `status.md` changed while tracking `M`. |
| content drift, excluded (evidence/plans) | 2 | verify-v2.py, capture-recipe doc — post-capture edits to session artifacts. |
| new files, in scope | 0 | all new tracked paths are evidence/plans. |
| missing files | 0 | every manifest path still present. |
| tracking-label drift | 1 (`deny.toml`) + 2,729 evidence/plan paths | see below. |
| native binary | no drift | gitignored, hash matches. |

**The `--repo` FAIL is a methodology artifact, not source corruption.** The verifier computes
`missing_tracked = git ls-files − {manifest paths with origin=tracked}`. At capture the manifest
recorded **527 tracked** paths; the live tree has **3,257 tracked** files (HEAD advanced from
`64fae9b` to `c53a224`, and ~2,730 evidence/plan files were committed afterward). Almost all
2,730 "absent" entries are under `phase5-results/` (2,309) and `plans/` (420); the only non-excluded
one is `deny.toml`, which the snapshot recorded as `origin=untracked` (bytes unchanged) but which is
tracked now. None of this indicates the snapshot's source copies are corrupt — it is a
capture-time membership set compared against a grown live index. This is the fail-closed membership
check doing exactly what it was written to do; it should be interpreted with the exclude-scope in
§2, not as a reason to modify the snapshot.

---

## 4. Limitations

- "Changed/added" is measured against the manifest's recorded paths, hashes, sizes, and the tracked
  set only; gitignored files other than the native `.so` (caches, `.cao-tasks`, etc.) are excluded by
  the snapshot policy and were not enumerated as new files.
- Counts are capture-time (`2026-12-17T07:51:12Z`) and live-at-audit; both drift as agents work.
  Re-run C5/C6 before relying on any specific number.
- The `--repo` comparison's membership rule treats any newly tracked file as an error; it does not
  apply the `phase5-results/`/`plans/` exclusion that this report applies for scope. Both views are
  recorded so the reader can reconcile them.
- No file was modified; the snapshot remains immutable evidence. No benchmark was run.

---

## 5. Conclusion

The final snapshot is internally intact (default verifier PASS, exit 0; manifest `b3944c7e…`,
identity `faa149c6…`, 1,542 files / 30,602,759 bytes). Live drift since capture: **3 content-changed
files** — `status.md` (in scope) plus two excluded `phase5-results/`/`plans/` artifacts — **0 new
source files**, **0 missing files**, and **no native `.so` drift** (gitignored, hash matches). The
`--repo` verifier exits 1 solely on a stale tracked-file membership comparison (2,730 newly tracked
entries, almost all evidence/plans, plus `deny.toml`'s origin label), not on source corruption. Read-only;
no mutations.

---

*Prepared for P5-SNAPSHOT-DRIFT-WATCH (s24). Read-only; no benchmark.*
