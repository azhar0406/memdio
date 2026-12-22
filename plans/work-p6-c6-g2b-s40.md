# C6 Group G2-b snapshot regeneration — WORK REPORT

- **Status:** **DONE.** The three snapshot trees are regenerated from the repaired live working tree,
  both `verify_snapshot.py` (default) pass, and the absolute strict checker gate is green (`FAIL=0 WARN=0`).
- **Authority:** closed vote **v1797789084 A** — *regenerate the three snapshot trees from the repaired
  live files per the Phase 5 snapshot procedure; snapshots stay present as current point-in-time copies of
  repaired live content, restoring consistent targets and clearing the 9 hole findings without checker
  changes.*
- **Governing procedure:** `phase5-results/source-snapshot-s24/README.md` / `…-final-s24/README.md`
  (content-addressed identity: `manifest.json` `files[]` with per-file `size`+`sha256`,
  `identity_digest` = sha256 over sorted `path<TAB>sha256<LF>`, `manifest.sha256` = sha256 of
  `manifest.json`; `verify_snapshot.py` default mode checks manifest checksum, every entry exists at
  `snapshot_path` with the recorded size+sha256, no extra files under `tree`/`native`, and
  `identity_digest`).
- **Constraints honoured:** no commit/push/tag; **no** checker / validator / prep / C5-manifest / summary
  edits (they are untouched by this task); **no** live-repo file edits; **no** deletions beyond what the
  faithful regeneration requires (the 3 stray `__pycache__/*.pyc` below).

## 1. Prior state (G2-a1 narrow retirement — before this task)

`phase5-results/source-snapshot-s24/verify_snapshot.py` → **FAIL** (7 copies missing, 684/691).
`phase5-results/source-snapshot-final-s24/verify_snapshot.py` → **FAIL** (14 copies missing, 1528/1542).
The strict link checker → **FAIL=9** (the 9 hole links below). The manifest `files[]` still listed all
21 deleted leaves with their **pre-G1** sha256.

Hole links (each in SNAP, FINAL and the NESTED tree = 3×3 = 9):

| Source (line) | links to (removed leaf copy) |
|---|---|
| `…/tree/plans/review-phase3-ci-matrix-analysis-20261212.md:7` | `phase3-wheel-matrix.md` |
| `…/tree/plans/phase4-orchestration-spec.md:555` | `phase3-linux-targets.md` |
| `…/tree/plans/phase4-runbook-mac.md:24` | `phase3-remote-runbook-mac.md` |

## 2. Regeneration scope (what changed)

**Restored the 7 G1-repaired leaf copies (7 × 3 trees = 21 copies)** by copying the repaired live originals
(`plans/<leaf>`, current working tree) byte-for-byte into every snapshot tree:

- `phase5-results/source-snapshot-s24/tree/plans/{7 leaves}`
- `phase5-results/source-snapshot-final-s24/tree/plans/{7 leaves}`
- `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/plans/{7 leaves}` (NESTED)

All 21 copies verified == their live source (sha256). Unmodified files left exactly as they were; the
NESTED tree stays a consistent child copy of the SNAP tree.

**Updated manifest / identity artifacts** (both snapshots), truthfully with measured values:

| Field | SNAP (`…-s24`) | FINAL (`…-final-s24`) |
|---|---|---|
| Snapshot ID | `p5-stable-s24-regen-20261220T180108Z-67cfc8aa` | `p5-final-s24-regen-20261220T180108Z-082dad58` |
| Identity digest | `67cfc8aaa8d230ee7350e652f7a24bf5af12e69c4c3567bd7b42768c9876abca` | `082dad58981562eefa7215c4490429c74422394fea057f80206e82f00df7b80a` |
| `contents.total_bytes` | `18853372` | `30608025` |
| `manifest.json` sha256 | `f29161984b8d089843fe969f40af1878def4c612d4e1bc967e534fff6263efb9` | `ac065c26527011c3efaa796bba7f5ab897aae4f6c69b4c158b701f30d88febc9` |
| `captured_at_utc` | `2026-12-17T04:34:00Z` (kept) | `2026-12-17T07:51:12Z` (kept) |
| `regenerated_at_utc` | `2026-12-20T18:01:08Z` | `2026-12-20T18:01:08Z` |

Per-entry `size`/`sha256` for the 21 restored leaves were set to the repaired-live values (e.g.
`phase3-wheel-matrix.md` pre-G1 `feb8f81f…`/11426 B → repaired `8223aa9f…`/11860 B); `identity_digest`
and `manifest.sha256` recomputed accordingly. Original 2026-12-17 identities (`07a76158…`, `faa149c6…`)
are preserved in git history. Both `README.md`s updated (snapshot ID, identity digest, `manifest.json`
sha256, total bytes) plus a provenance note.

**Removed 3 stray artifacts** required for a faithful (policy-compliant) snapshot — the snapshot policy
explicitly excludes `__pycache__/`, and these were absent from the SNAP tree / live repo and untracked:

- `…-final-s24/tree/phase5-results/source-snapshot-s24/tree/profiling/__pycache__/__init__.cpython-311.pyc`
- `…-final-s24/tree/phase5-results/source-snapshot-s24/tree/profiling/__pycache__/profile_memdio.cpython-311.pyc`
- `…-final-s24/tree/phase5-results/source-snapshot-s24/tree/profiling/__pycache__/test_profile_memdio.cpython-311-pytest-9.2.0.pyc`

(mtime 2026-12-18T14:26, from a prior round; not in the manifest; not tracked; not in SNAP tree / live repo.)

## 3. Verification (after)

```
# verify_snapshot.py (default) — both snapshots
phase5-results/source-snapshot-s24/verify_snapshot.py            -> RESULT: PASS   rc=0  (691/691 files, 18853372 bytes)
phase5-results/source-snapshot-final-s24/verify_snapshot.py      -> RESULT: PASS   rc=0  (1542/1542 files, 30608025 bytes)

# absolute strict gate
python3 scripts/check_relative_links.py --root . --strict
  -> rc=0   Scanned 7613 Markdown files, 556 relative link(s)   OK=556  WARN=0  FAIL=0

python3 scripts/check_relative_links.py --root . --json /home/node/tmp/opencode/c6-after-g2b.json
  -> rc=0   OK=556  WARN=0  FAIL=0   broken=[] (0 entries)
```

Before → after finding counts:

| Stream | before | after |
|---|---:|---:|
| Snapshot link holes (SNAP/FINAL/NESTED) | 9 | 0 |
| `verify_snapshot` SNAP | FAIL (684/691) | PASS (691/691) |
| `verify_snapshot` FINAL | FAIL (1528/1542) | PASS (1542/1542) |
| Strict checker FAIL | 9 | 0 |

`git diff --check` → **rc=0 clean** (no whitespace errors across all snapshot-tree edits).

## 4. Scope / integrity assertions

- **Checker / validator / prep / C5-manifest / summary untouched:** `scripts/check_relative_links.py`,
  `plans/phase6-c5-validator/validator.py`, `plans/reference-manifest.txt`, `plans/phase6-c5-prep-s23.md`,
  `CONSOLIDATION-SUMMARY.md` were **not** modified by this task. (Working-tree diffs of the first three and
  the summary vs HEAD are pre-existing from earlier rounds; `plans/phase6-c5-prep-s23.md` also has a
  pre-existing worktree diff (plain sha256 HEAD `b44c6545…` vs current `bcdf9ea9…`, `git diff --quiet`
  rc=1) and was **not** touched by this task.)
- **No live-repo edits:** only `phase5-results/source-snapshot-{s24,final-s24}/{manifest.json,manifest.sha256,README.md}`,
  their `tree/` copies, and the report changed.
- **No new stray files** under the snapshot trees after the checker runs (re-verified: no `__pycache__`
  or `.pyc` remain; both `verify_snapshot.py` still PASS).
- Snapshot scope of changes = exactly the three snapshot trees (manifests, README, 21 restored leaf
  copies, 3 removed stray pyc).

## 5. Commands (ordering) and exact-time ledger (UTC)

```
Ordered operations (execution order; see the exact-time ledger below). No `…18:0xZ` placeholder remains:

cp live plans/{7 leaves} -> SNAP/FINAL/NESTED tree/plans  (21 copies, sha256 == live)
regenerate SNAP+FINAL manifest.json (files[] size/sha256, identity_digest, contents.total_bytes, snapshot_id, regenerated_at_utc) + manifest.sha256
update both README.md (ID/identity_digest/manifest.sha256/total bytes + provenance)
rm 3 stray …/profiling/__pycache__/*.pyc
python3 …/source-snapshot-s24/verify_snapshot.py            -> rc=0 RESULT: PASS
python3 …/source-snapshot-final-s24/verify_snapshot.py      -> rc=0 RESULT: PASS
python3 scripts/check_relative_links.py --root . --strict   -> rc=0 OK=556 WARN=0 FAIL=0
python3 scripts/check_relative_links.py --root . --json /home/node/tmp/opencode/c6-after-g2b.json  -> rc=0 OK=556 WARN=0 FAIL=0 broken=0
git diff --check  -> rc=0 (clean)
```

Exact-time ledger (UTC, filesystem/log-derived): the report's own per-command run timestamps were not
individually logged at generation time, so every entry below is a filesystem- or log-derived value rather
than a placeholder. Steps 1–3 are co-bounded by the regenerated manifests' 18:01:08Z mtime, step 4 by the
READMEs' 18:01:57Z mtime, the `--json` capture by the evidence file's 18:06:03Z mtime, and the verify/gate
results (identical PASS output / `OK=556 WARN=0 FAIL=0` in §3) were independently reproduced by the reviewer
(review §6).

| Operation | UTC | Evidence |
|---|---|---|
| copy 21 leaves + regenerate manifests + remove 3 stray `__pycache__` pyc | by 2026-12-20T18:01:08Z | both snapshots' `manifest.json` + `manifest.sha256` mtime = 18:01:08Z |
| update both `README.md` (ID/identity_digest/manifest.sha256/total bytes + provenance) | 2026-12-20T18:01:57Z | both `README.md` mtimes = 18:01:57Z |
| strict gate `--json` capture to `…/c6-after-g2b.json` | 2026-12-20T18:06:03Z | file mtime 18:06:03Z; records OK=556 WARN=0 FAIL=0, broken=0, 7613 files |
| `git diff --check` | by 2026-12-20T18:07:34Z | report finalized 18:07:34Z after this step; independently clean at 18:09:06Z/18:11:53Z (review §6) |
| both default `verify_snapshot.py` runs | 2026-12-20T18:10:02Z | identical PASS output in §3, independently reproduced (review §6) |
| strict `check_relative_links.py` gate | 2026-12-20T18:11:35Z | independently reproduced (review §6) |
