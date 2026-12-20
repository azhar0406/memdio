# P5 INDEX root inventory check, FIX (s24)

**Task:** fix the four required changes of `plans/review-work-p5-index-root-inventory-check-s24.md`
(**CHANGES_REQUESTED**) against `plans/work-p5-index-root-inventory-check-s24.md`.
**Mode:** READ-ONLY. No evidence/source edit, no git mutation, no benchmark; this file is the only
write. **No deletion or mutation of any evidence file is recommended here** (RC4); any INDEX update
is a separate, authorized task.
**Capture:** 2026-12-17T09:59:40Z · branch `phase5-parity` · HEAD `4563094`. The worktree is shared
and moving; entries may appear/disappear after this stamp.

---

## 1. RC1 — reproducible, unique, timestamped root census

The audited report's ~80-row table with repeated `(dup)` rows was **fabricated by its own loop**; a
directory cannot contain repeated child names. Correct census (one row per entry, `stat` sizes;
directory sizes are the 4,096 B inode allocation, **not** recursive content size):

```bash
python3 - <<'PY'
import pathlib
for p in sorted(pathlib.Path('phase5-results').iterdir()):
    print(f"{p.name}\t{'dir' if p.is_dir() else 'file'}\t{p.lstat().st_size}")
PY
```

**45 entries: 37 files, 8 directories** (INDEX.md, audit_index.py, audit_index_fix.py,
c1-goldens-check{,-s24,-final-s24}.txt, c10/c11 greps, c12-raw-clippy/extra/fmt/machete-deny/test/
versions .txt, c12-raw-final-{s23,s23-retry2,s24,s24-fix,s24-fix2,s24-toolchain-fix}/ (6 dirs),
c12-rust-verification-loop{,-pre-toolchain-fix-s24}.txt, c14 JSON, c15, c16, c2×3, c3×3, c4×2,
c5, c6, c7, c8×2, c9, local-evidence.md, source-snapshot-{s24,final-s24} (2 dirs),
source-snapshot-s24-provenance-amendment-01.{json,sha256}, source-snapshot-s24-verify-v2.py).

**Byte/MB corrections:** `c8-red-leg-scratch-venv.txt` is **35,134 B ≈ 35.1 KiB** (not 35.134 MB);
`c12-rust-verification-loop-pre-toolchain-fix-s24.txt` is **23,812 B ≈ 23.8 KiB** (not 23.812 MB).
The largest content is the snapshot trees (multi-MB), measured recursively, not by `stat`.

**Snapshot/amendment path corrections (verified, not claimed):**
- The amendment files live at the **root level**: `source-snapshot-s24-provenance-amendment-01.json`
  (4,762 B) and `.sha256` (115 B). **Neither snapshot directory contains a provenance-amendment file**
  (`ls phase5-results/source-snapshot*/provenance*` → both absent).
- `source-snapshot-final-s24/` does **not** directly contain a `c12-raw-final-s24*` directory at its
  top level; the C12 raw dirs are at the root of `phase5-results/` (the snapshot has its own
  `tree/` copy deeper inside). `source-snapshot-s24/` likewise holds `tree/`, `native/`,
  `manifest.json`, `verify_snapshot.py` — no C12 dir.

---

## 2. RC2 — Git tracking and ignore status, recomputed and captured

The audited `grep .gitignore phase5-results` is **not** an ignore check (it greps file *contents*)
and its `git ls-files` claim ("only local-evidence.md and INDEX.md tracked") is **false today**.

Captured now (exact commands, reproducible):

```bash
git ls-files phase5-results | wc -l          # 2310 tracked paths (incl. nested)
git ls-files phase5-results/INDEX.md         # tracked
for f in $(ls -p phase5-results | grep -v '/$'); do
  git check-ignore -q "phase5-results/$f" && echo "IGNORED $f"; done   # no output: none ignored
git status --porcelain --ignored -- phase5-results/ | grep '^!!'      # nested only
```

Results:
- **All 37 root files are tracked** (0 untracked, 0 ignored at the root level). The older INDEX
  sentence "c9/c10/c11/c12/c14/c15 are untracked" described a historical tree state and no longer
  holds (everything was committed since, e.g. `dfdef82`).
- **Top-level directory status vs nested files differ:** the 8 root directories are tracked as
  directories containing tracked files, but their **nested `.log` files are ignored** — e.g.
  `c12-raw-final-s23/clippy.log`, `c12-raw-final-s23-retry2/fmt.log`,
  `c12-raw-final-s24-fix/pytest-native-parity.log` show as `!!` in `git status --ignored`.
- Scope discipline: root-level check = `check-ignore` per root file (none ignored); nested check =
  `git status --ignored --porcelain` scoped to `phase5-results/`.

---

## 3. RC3 — INDEX rows compared with live evidence

Each INDEX claim is quoted, then the current file state. **Presence is not criterion acceptance.**

| INDEX.md claim (line) | Live state at capture | Concrete gap |
|---|---|---|
| `5 Determinism` **PENDING** (L15) | `c5-codec-determinism-s24.txt` exists (858 B, 4 passed, exit 0) | INDEX row stale; the `{py}×{os}` 16-cell matrix is still absent |
| `6 Loader contract` **PENDING** (L16) | `c6-loader-pipeline-parity-s24.txt` exists (1,895 B, 12 passed, exit 0) | INDEX row stale; matrix cells absent |
| `7 Opt-out leg` **PENDING** (L17) | `c7-optout-leg-s24.txt` exists (1,256 B, 16 passed, exit 0) | INDEX row stale; matrix cells absent |
| `16 …` **PENDING** (L26) | `c16-divergence-review.md` exists (15,496 B, 243 lines) but its tail is **truncated mid-entry** (D5 section ends at `memdia-rs/src/lib.rs:641-735 (`#[`) | keep the C16 hold: present but incomplete; must not be cited as complete |
| `13 CI parity matrix` **CI-ONLY** (L25) | `c13-parity-ci-run.json` and `ci/` are **absent** | C13 hold retained |
| `c9/c10/c15` need header (L51–53) | c9/c10/c15 have command, tool version, host, UTC fields; c10/c15 lack the full S3 header set | absent header ≠ absent file |
| `c12 not green` (L54) | current `c12-raw-final-s24-fix2/results.tsv` records **exit 0 for all five required tools** (fmt, clippy, test, machete, deny) plus maturin/pytest | INDEX row stale as written; acceptance still pends the C12 review |
| `c2 macOS file missing` (L46) | only a Debian/Linux `c2-byte-parity-final-s24.txt` exists | absent expected macOS file ≠ missing header |
| Old `1.100.1` versions (L60 area) | `c12-raw-final-s24/versions.txt` shows `rustc 1.100.1`; `c12-raw-final-s24-fix2` shows `1.85.0` | **historical evidence is immutable**: record the toolchain as 1.85.0 in the INDEX, do not rewrite the 1.100.1 logs |

Extra root files not reflected in INDEX rows: `c5/c6/c7` s24 files, `c14-phase4-schema-fixture.json`,
`c15-parity-doc-set-equality.txt`, `c16-divergence-review.md`, `c2/c3` s24/final files,
`c4-*` two legs, `c8-native-green-run.txt`, `c12-raw-final-s24-fix2/` (and the other C12 dirs),
`source-snapshot-*-provenance-amendment-01.*`. Missing expected paths: the c5/c6/c7 matrix cells,
the c2 macOS file, `c13-parity-ci-run.json`, `ci/<run-id>/matrix-jobs.json`.

---

## 4. RC4 — leaked fragment and unsafe language removed

The audited report ended with a leaked tool-call fragment
(`<tool_call>… cao-ctl report changes …`) and recommended deleting/updating historical evidence as an
immediate action. Removed. Correct statement: this is a complete read-only report; it recommends
**no** deletion or mutation. Any `INDEX.md` update must be a separately authorized, evidence-aware
task that preserves the historical logs.

---

## 5. Summary

Root census: 45 entries (37 files, 8 dirs); all 37 root files tracked, none ignored, nested `.log`s
ignored. INDEX is stale for C5/C6/C7 (present), C12 (all five tools exit 0), C2 (macOS absent) and
C9/C10/C15 (header gaps); C13 is truly absent and C16 is present but truncated. Sizes are B/KiB,
not MB; the amendment lives at the root, not inside the snapshots.

*Read-only; no evidence or source file was modified; no git mutation; no benchmark.*
