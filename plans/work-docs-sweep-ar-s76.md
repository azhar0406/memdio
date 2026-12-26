# Task AR (s76) — docs-drift sweep + dependabot.yml

Date: 2026-12-25. Local commit only, no push, no version change (pyproject stays 0.3.2).

## 1. doc_drift_sweep.py run

`scripts/doc_drift_sweep.py` (run with `.venv/bin/python`, no `python` on PATH):
census_ok=True, scan_complete=True, 14 files scanned, **89 stale-claim findings**
(exit 2 = "complete scan, findings listed"; the tool flags claim-like lines for
human re-verification, it does not judge them).
By rule: DRIFT-STATUS 49, DRIFT-BENCH 27, DRIFT-COUNT 8, DRIFT-HASH-PIN 5, DRIFT-VERSION-PIN 0.
By file: NEEDS_USER.md 20, README.md 18, docs/releases/v0.3.0/release-notes.md 17,
docs/history/legacy-plans/* 23, docs/releases/phase0/* 6, docs/releases/v0.3.0/correction.md 1, docs/README.md 1.
Re-run after the edits below: identical totals (89, same per-rule split).

## 2. Hand-check: docs vs code (verified, NO drift — no change needed)

- **MEMDIO_USE_RUST wiring**: README.md:75-85 matches code — truthy set
  `("1","true","yes","on")` at `memdio_rs/_loader.py:41` and
  `memdio/core/multichannel.py:56`; warning line text in README:81-84 and
  CHANGELOG.md:23-24 equals `memdio_rs/_loader.py:147-150` exactly
  (`memdio: MEMDIO_USE_RUST=1 but the Rust extension is not installed; using pure Python`,
  old "NOT wired yet" suffix dropped). Unset => never imports `memdio_rs*` — matches.
- **First-run ~67 MB notice**: notice string
  `memdio: downloading embedding model (~67 MB), first run only` at
  `memdio/core/storage.py:286`; README.md:44-52 numbers (5 files / 67,179,163 B
  downloaded / 67,181,387 B on disk / 18 files + 6 symlinks / ~64.1 MiB) match
  CHANGELOG.md:72-74 and `bench-results/cold-start-0.3.0.md` (3.267 s cold,
  1.557 s warm — README "~3.3 s / ~1.6 s" is consistent).
  `_embed_model_is_cached` silent-on-error (`storage.py:289-295`) matches CHANGELOG.md:9.
- **CLI fast exit**: `os._exit` fast path in `memdio/cli/main.py:39-112`; verified
  `mcp`/`serve` call `_disable_fast_exit()` (`main.py:353,376`) — see drift fix #2.
- **Performance numbers**: README table (README.md:22-30) carries the
  `UNVERIFIED` banner (README.md:20) and points at `phase4-results/mac2/results/`
  and `phase4-results/composed2/` — both exist. LongMemEval tables match
  `phase5-results`-era docs; Limits table matches code: 1 MB / 1,000 / 500
  (`memdio/core/validators.py:5-7`), 384 dims (`storage.py:48`), contradiction
  0.85 / extends 0.50 (`storage.py:49-51` region, `SIMILARITY_THRESHOLD_*`),
  mmap 64 MB (`PRAGMA mmap_size=67108864`, `storage.py:366`), default 10 results
  (`memdio/mcp/server.py:152`), API keys SHA-256 (`memdio/api/auth.py:29`).
- **Python/Rust versions**: `requires-python = ">=3.11"` in both pyprojects = the
  parity matrix floor; Rust pinned **1.92.0** in `memdio-rs/rust-toolchain.toml`,
  `rust.yml` (5 pin sites incl. the verify step at rust.yml:287-299),
  `parity.yml:66`, `native-wheels.yml:54,146`; `memdio-rs/Cargo.toml`
  `rust-version = "1.92"`. No stale 1.79/1.85 claims anywhere in README/CHANGELOG/docs
  outside `docs/history/` (frozen). README defers to the toolchain file, no hard-coded version.
- **CI setup**: CHANGELOG.md:113-114 "parity.yml matrix: 2 OS x 4 Python x rust=0/1"
  matches `parity.yml:49-51` (`["ubuntu-latest","macos-latest"]`,
  `["3.11","3.12","3.13","3.14"]`, `["0","1"]`). README "no `--version` flag"
  correct (no `--version` in `memdio/cli/`).
- **README link targets** all exist (`docs/releases/v0.3.0/*.md`, `bench-results/cold-start-0.3.0*.md`,
  `phase4-results/*`).

## 3. Drift found + fixes applied (exact lines)

1. **CHANGELOG.md line 7** (Unreleased, fast-exit bullet): claimed all "memdio
   commands" exit via `os._exit`; `mcp`/`serve` intentionally opt out
   (`memdio/cli/main.py:353,376`, guarded by `tests/test_cli_fast_exit_ak_s70.py`).
   Fix: appended an explicit exception sentence on the same line (line 7, single line).
2. **CHANGELOG.md line 12** (NEW bullet): the s73 native-wheel build workflow
   (commits 1f11ab0/892df4b) had zero mention in README/CHANGELOG/docs. Added an
   Unreleased bullet describing `.github/workflows/native-wheels.yml`
   (tag/dispatch only, manylinux_2_28 via zig no-Docker, macOS arm64, py3.11-3.14,
   Rust 1.92.0, artifacts only, no PyPI publish).
3. **README.md lines 56-60** (inserted sentences inside the existing wheel
   paragraph, which grew from lines 52-57 to lines 52-61): README told readers to
   build the wheel by hand but never mentioned the reproducible CI builder.
4. **docs/releases/v0.3.0/correction.md lines 41-48** (NEW paragraph after the
   pre-existing Status section, which ends at line 40): the Status section said
   the opt-in "remains documented as not wired yet" — true for shipped 0.3.x but
   stale against the current code line. Addendum states the wiring landed on the
   post-0.3.2 Unreleased line and points at CHANGELOG.
5. **docs/releases/phase0/provenance.md line 32**: already amended in the working
   tree when this task started (pre-existing uncommitted fix from earlier in this
   task's run): a 2026-12-25 addendum marking the "opt-in not wired" statement as
   describing the 2026-12-22 benchmark run set only. Verified correct and kept;
   included in this commit.
6. **docs/releases/v0.3.0/release-notes.md line 3** ("not yet tagged, not yet on
   PyPI") — drift-flagged, **deliberately NOT edited**: correction.md states the
   original release notes are "left unchanged as the historical record", and the
   README links the correction right next to it.

NEEDS_USER.md (20 findings) is in the sweep corpus but outside this task's
allowed-file list; left untouched (its claims match decisions.md D-023 records).

## 4. .github/dependabot.yml (verified; committed; fixed after review s76-r1)

File existed untracked. The initial version was kept as-is on the strength of a
YAML parse alone — review `plans/review-docs-sweep-ar-s76.md` §1 correctly
pointed out the group definition was invalid: a top-level `groups` block
(old lines 11-14) plus a scalar reference `groups: all-github-actions`
(old line 22). Dependabot v2 has no top-level `groups` key, and the update's
`groups:` must be a mapping, not a name reference. Fix applied (review fix
task, 2026-12-25): removed the top-level block and nested the group inside
`updates[0]` — file is now 21 lines: `version: 2`; one `github-actions` entry,
`directory: "/"`, `schedule.interval: monthly`,
`open-pull-requests-limit: 1`, and `groups: all-github-actions: patterns: ["*"]`
nested at lines 18-21. No pip/cargo entries. => every Actions bump lands in ONE
grouped PR per month. **Schema validation after the fix:** the file validates
with **zero errors** against `https://json.schemastore.org/dependabot-2.0.json`
(`dependabot-2.0.json`) using `jsonschema.Draft7Validator` (network fetch of the
schema succeeded; structure re-checked: top keys `['updates','version']`, 1
update, nested groups dict `{'all-github-actions': {'patterns': ['*']}}`).

**Dependabot PR note (exact wording for the user):**
Every Dependabot PR runs the FULL CI matrix, including the paid macOS builder
jobs (~$0.70 per run), so each PR has a real cost; the user reviews each PR
manually before merging. The monthly schedule + `open-pull-requests-limit: 1` +
the single catch-all group cap this at one grouped PR per month.

## 5. Pinned-line comment audit

Every third-party `uses:` line in all four workflows already carries a trailing
version comment (`# v4` / `# v5` / `# stable`); `toolchain: "1.92.0"` inputs are
exact versions. **No `# vX.Y.Z` comments were missing; no workflow lines were
touched** (workflows absent from `git diff --name-only`).

## 6. zizmor

`zizmor --no-online-audits .github/workflows` (v1.33.1): "No findings to report.
Good job! (7 suppressed)" — **0 findings**. Run as verification even though no
workflow was modified.

## 7. Files touched by this task (exact)

- `README.md`: lines 56-60 inserted (paragraph now spans 52-61).
- `CHANGELOG.md`: line 7 extended; line 12 added.
- `docs/releases/v0.3.0/correction.md`: lines 41-48 added.
- `docs/releases/phase0/provenance.md`: line 32 amended (pre-existing fix kept).
- `.github/dependabot.yml`: committed in e498f29 (was untracked); rewritten in
  the s76-r1 review fix to nest the group inside `updates[0]` (now 21 lines; see
  section 4).
- `plans/work-docs-sweep-ar-s76.md`: this note.
Not staged/untouched: `memdio-issues.md`, `status.md` (pre-existing unrelated edits).
