# Review — plans/phase4-exit-audit.md (R4) against HEAD 489f517

**Reviewer verdict: CHANGES_REQUESTED**

**Method:** re-verified every cited file, hash, command output and verdict at HEAD
`489f517` (`origin/phase4-repeats` == HEAD, push already done). No source, artifact or
audit file was edited. The audited tree has advanced past the audit's snapshot
commit `cdf908d` (parent `7aa7bee`), which the audit itself describes as "not pushed /
not merged" — that description is now false.

## Stale items (must be updated)

### 1. Headline snapshot (line 3) — STALE
Audit claims "audited at local commit `cdf908d` … **not pushed** to any upstream and
**not merged**". At HEAD the push is done: `origin/phase4-repeats` == `489f517`, and
`cdf908d` is now an ancestor on the pushed branch. The whole audit should be re-run
against `489f517`, not `cdf908d` + working tree.

### 2. (b) `pytest memdio-rs/bench -q` — verdict FAIL is STALE
The audit cites `SyntaxError` at `compose_parity.py:347` (`as_ratio=ratio,`). That is
fixed. At HEAD `compose_parity.py` is 585 lines (commit `301ba2a`), parses clean, and
`git status` shows no modification. Actual: **2970 passed** in 16.38s, exit 0.
→ re-verdict **PASS**.

### 3. (c) `ruff check memdio-rs/bench/` — verdict FAIL is STALE
The two `invalid-syntax` errors at `compose_parity.py:347` are gone.
Actual: `.venv/bin/python -m ruff check memdio-rs/bench/` → **"All checks passed!"**, exit 0.
→ re-verdict **PASS**.

### 4. (e) manifest r2 — verdict PENDING is STALE
Audit says "Fresh independent APPROVED file does not exist yet." It now exists:
`plans/review-phase4-manifest-tooling-r2-20261212.md`, **verdict APPROVED** (tooling
correct by design; the long-manifest path issue is ruled an artifact/relocation defect,
not a tool defect). → re-verdict **APPROVED** (the relocation artifact item folds into
§7-3 / residual O2).

### 5. (f) Agent37 cell — FAIL verdict holds, but BOTH cited blockers are STALE
- "`ad91c42` exists only locally … no authorized `git push`" → **FALSE**: `ad91c42` is
  now on `origin/phase4-repeats` (push done; `git merge-base --is-ancestor ad91c42
  origin/phase4-repeats` == true).
- "A37 runner fresh review is CHANGES_REQUESTED (raw-mode `aexec` …)" → **FALSE**: the
  second review `plans/review-phase4-a37-runner-r2-20261212.md` is **APPROVED** (sha
  `48d70032…`, B1–B4 all PASS; 7 non-blocking residuals N1–N7).
- The core verdict (cell NOT RUN) still holds: `phase4-results/a37/` does not exist.

### 6. (e) compose r4 — citation partially stale (minor)
The r4 review notes "working tree is identical to commit `cdf908d`" (530 lines). The
file is now 585 lines (`301ba2a`, +65/−10). The APPROVED verdict is likely still valid
(tests green), but the cited line count/state is out of date and should be re-verified.

## Items whose evidence is still intact at HEAD

| Item | Verdict | Re-checked |
|---|---|---|
| (a) harness md5 pin | PASS | `run_bench.py` md5 `bd648092b2ddb460c0c6d392df47c6e6` ✓; `run_repeats.py` sha256 `771cd858…d1a97b` ✓ |
| (d) Mac per-cell artifacts + MANIFESTs | PARTIAL | short `verify_manifest` exit 0 (7 OK); long exit 2 (7 FAIL, `results/<file>` vs `results/long/<file>`); `RELOCATION.md` present |
| (g) Mac speedup reproduce | PASS | `stats-recompute-mac.md` present; all rows delta 0.0, both cells STABLE |
| §7-1 harness md5 | PASS | `bd648092…` ✓ |
| §7-2 gate JSON hashes | PASS | 4 gate JSONs sha256 match verification.md exactly (`bae307fe…`, `616a8f9d…`, `bf7375d3…`, `c7826e2f…`) |
| §7-3 manifest hashes/sizes | PARTIAL | short 7/7; long 7/7 by content per RELOCATION.md, but `verify_manifest` still exit 2 |
| §7-4 ten timing schemas | PASS | verification.md row intact |
| §7-5 filename matching | PASS | verification.md row intact |

Note: `verification.md` line 11 now marks "Manifest hashes and byte sizes" **PASS**
(via a manual `results/`-stripping check), while the `verify_manifest.py` tool still
exits 2 for the long manifest. The audit's §7-3 correctly reflects the tool exit 2, but
the two documents now disagree; this should be reconciled.

## Promotion conditions for every PARTIAL/PENDING item (after mac2 + a37 cells exist)

- **(d) Mac per-cell artifacts + MANIFESTs — PARTIAL → PASS**: requires the long
  manifest paths be reconciled so `verify_manifest` exits 0 for the long cell — either
  the mac2 re-run regenerates `phase4-results/mac2/results/long/postfix-MANIFEST.txt`
  with `results/long/…` paths, or `RELOCATION.md` is formally accepted as the exit
  bridge and verification.md + §7-3 are updated to match the tool. Present condition is
  only content-hash-clean (7/7), not tool-CLEAN.
- **§7-3 manifest hashes/sizes — PARTIAL → PASS**: same long-manifest path
  reconciliation; short is already 7/7 tool-CLEAN.
- **(e) manifest r2 — PENDING → APPROVED**: already satisfied — the R2 tooling review
  (`review-phase4-manifest-tooling-r2-20261212.md`) is APPROVED; re-verdict now.
- **(f) Agent37 cell — FAIL → PASS**: requires `phase4-results/a37/{short,long}/` to
  exist with 5 timing JSONs + parity JSON + parity summary.md + `postfix-MANIFEST.txt`
  each, and `verify_manifest` exit 0 for both a37 manifests, plus a green gate
  (B3 per-cell completeness/parity) on the pulled artifacts. Only then can the
  composed cross-host summary (residual #6) be produced and Phase 4 exit unblocked.
- **(b)/(c) pytest/ruff — FAIL → PASS**: already satisfied at HEAD (2970 passed, ruff
  clean); these are stale, not pending.

## Bottom line

Five of the audit's verdict/citation cells are stale against the current tree (pytest
FAIL, ruff FAIL, manifest-r2 PENDING, the two Agent37 blocker citations, and the
snapshot header). The hard blocker (Agent37 cells not run) and the long-manifest
relocation PARTIAL remain real, so Phase 4 exit is still blocked — but the audit must
be re-verdicted against `489f517` before it can be treated as current.
