# C3 post-move refresh of plans/README.md (s39) — doc-fix

Scope: **docs only**. Refreshed only `plans/README.md` to reflect the executed C3 archive move. No `git mv`, rename, delete, stage, commit, push, tag, merge, or file move. No facts invented.

## Why

After the C3 archive run (commit `e6e42d8` on branch `phase6-archive`), `plans/README.md` still
stated draft/no-moves and `PENDING USER SIGN-OFF` — stale claims that conflict with the executed
move and the user-signed detached manifest. This refresh makes the lean index accurate.

## Before / after

Removed / changed (stale draft claims):
- "The C3 archive manifest ... is a **draft pending user signature** (`status: PENDING USER SIGN-OFF`)..."
- "**No files have been moved yet.** Nothing has been renamed, staged, committed, or deleted."
- "After sign-off, non-live, non-deferred files move flat ..." (pre-move prose)
- "currently holds only [`CONSOLIDATION-SUMMARY.md`]...; no candidate files have been moved yet."
- "Manifest (draft, pending signature):"
- "Before any `git mv`: the manifest must be refreshed and **signed by the user**... No move happens without that signature."
- "Overall live/archive gate ... — NOT established under this draft" + the draft-era link-fail narrative
- "Out of scope ... No archive candidate files have been moved into `plans/archive/`."

Added / current-state assertions:
- C3 executed on `phase6-archive` (e6e42d8, pushed to origin; no tag/merge); 3,029 ARCHIVE CANDIDATE
  files moved flat to `plans/archive/` (3,011 `git mv` + 18 untracked); archive total 3,030
  incl. `CONSOLIDATION-SUMMARY.md`; 279 ARCHIVE CANDIDATE rows held at original paths (0 moved).
- 2,717 KEEP LIVE + 9 DEFER/USER-GATED untouched; live-doc links unchanged.
- Signed manifest identity + detached-signature binding: SHA-256 `bfa34125ea1b9e21083403c1a03da0902408e7b64243cfb276558dd0c805f1ab`
  (revision 2, `scripts/c3_classify_plans.py`), bound by detached `sha256sum` (sidecar
  `/home/node/tmp/opencode/c3-final-manifest.sha256`).
- Classification legend (unchanged semantics).
- Link figures (fresh, 2026-12-20): current post-move `check_relative_links` = `OK=595 WARN=0 FAIL=392`
  (live-doc FAIL=0); current post-move archive-warn gate = `OK=595 WARN=6 FAIL=386`, `live_fail=386`,
  `FAIL=0` on all 7 manifest live docs, 0 moved files in LIVE FAIL; C3 pre-move baseline (historical)
  = `OK=594 WARN=0 FAIL=392` (kept only as the labelled pre-refresh/C3 baseline). +1 OK vs baseline is
  the extra live link present after this README refresh. reconcile `executed_dests=3029` exit 0.
- What remains pending: C4 (BLOCKED), C5 (APPROVED/exec blocked), C6 (BLOCKED), C7 (deferred,
  release/tag/merge user-only), 279 held rows; plus note that README/manifest/reports/C3 scripts
  are KEEP LIVE governance artifacts.
- Lean (no full file listing); all relative links verified to resolve.

## Verification

### 1. Link checker — `plans/README.md` originates 0 FAIL/WARN (acceptance)

Command: `python3 scripts/check_relative_links.py --root .`
- Filtered for `plans/README.md` → **0 FAIL / 0 WARN** (no broken or ambiguous links originate from it).
- Full run totals: `OK=595  WARN=0  FAIL=392` (FAILs all in `plans/` scratch docs; live-doc FAIL=0).

### 2. Post-move archive gate — `c3_link_gate --mode archive-warn`

Command: `python3 scripts/c3_link_gate.py --mode archive-warn --manifest plans/c3-archive-manifest.json --root .`
- `exit=2`, `OK=595  WARN=6  FAIL=386  live_fail=386`
- **FAIL=0 on all 7 manifest live docs** (README.md, docs/README.md, status.md, backlog.md,
  decisions.md, memdio-issues.md, rust-ai-tooling.md) — none of them appear in the FAIL/WARN set.
- **0 moved files in LIVE FAIL** (all FAILs originate in `plans/` scratch docs such as
  `e6-verify-completion.md`, `e6-acceptance-checklist.md`, `work-p5-master-evidence-index-s24.md`).
- Baseline `check_relative_links` unchanged: `exit=2 OK=594 WARN=0 FAIL=392` (pre-move figures).

### 3. Detached manifest signature — binding verified

- `sha256sum plans/c3-archive-manifest.json` → `bfa34125ea1b9e21083403c1a03da0902408e7b64243cfb276558dd0c805f1ab`
  (matches manifest `revision 2`; `signature.binding = detached`, sidecar
  `/home/node/tmp/opencode/c3-final-manifest.sha256`).
- `sha256sum -c /home/node/tmp/opencode/c3-final-manifest.sha256` → **`plans/c3-archive-manifest.json: OK`**.

### 4. Reconciliation

- `executed_dests=3029`, `exit=0` — every executed move reconciles against the signed manifest's
  ARCHIVE CANDIDATE destinations.

### 5. phase5_verify (acceptance: `bash scripts/phase5_verify.sh` → exit 0)

Diagnosis (environmental, NOT a source/code regression):
- Running as **root (uid=0)** with the inherited `TMPDIR=/home/node/tmp`. pytest's `tmp_path` factory
  created `/home/node/tmp/pytest-of-root`, which is owned by `node`, so its ownership check failed:
  `OSError: The temporary directory /home/node/tmp/pytest-of-root is not owned by the current user`
  → the four `test_rust_dsp_cross_language.py` fixtures errored at setup (`77 passed, 4 errors`).

Fix — **no code/test/script modified**: only an externally-owned, writable `TMPDIR` was passed to the
invocation. `/home/node/tmp/opencode/pytest-root` (owned by `root`, i.e. matches our uid=0) already
existed and was reused (this is the same dir the s38 remainder used for a passing run). The script's
green-leg line inherits `TMPDIR` (it runs `env MEMDIO_PARITY_REQUIRE=1 "$PY" -m pytest …`, no TMPDIR
override), so the fixtures create their tmp dirs under the root-owned base and pass.

Command: `TMPDIR=/home/node/tmp/opencode/pytest-root bash scripts/phase5_verify.sh`
- **Exit = 0** (`RESULT: PASS (all executed steps green)`: golden-generator, cargo test --locked,
  maturin develop --locked, parity pytest (5 files), criterion-9 grep gate, parity.yml parse,
  criterion-7 opt-out leg, criterion-8 red leg, c10–c16, criterion-14, c15).
- `13. criterion-13` is `EXTERNAL-PENDING` (recorded CI parity run verified separately via `gh`),
  which does not affect the script exit code.

### 6. Re-check after README edit (fresh counts still match)

- `python3 scripts/check_relative_links.py --root .` → **exit 2, `OK=595 WARN=0 FAIL=392`**.
- `python3 scripts/c3_link_gate.py --mode archive-warn --manifest plans/c3-archive-manifest.json --root .`
  → **exit 2, `OK=595 WARN=6 FAIL=386`, `live_fail=386`**.
- `plans/README.md` originates **0 FAIL / 0 WARN** (no diagnostic line starts at the README).
- **English-only confirmed**: all words are English; the only non-ASCII bytes are standard English
  typographic punctuation (`—` em dash, `–` en dash, `…` horizontal ellipsis), no CJK/Hangul/Kana.

## Acceptance check summary

- Fresh commands match the README's stated figures exactly: `check_relative_links` `OK=595`/`WARN=0`/`FAIL=392`;
  `c3_link_gate --mode archive-warn` `OK=595`/`WARN=6`/`FAIL=386` (`live_fail=386`).
- `bash scripts/phase5_verify.sh` → **exit 0** (achieved with `TMPDIR=/home/node/tmp/opencode/pytest-root`;
  no source/test/script changed).
- `plans/README.md` still 0 FAIL/WARN and English-only.

## Files

- Rewritten: `plans/README.md` (lean index of current state).
- Detail: `plans/work-p6-c3-readme-refresh-s39.md` (this file).
- No other files changed; no git operations performed.
