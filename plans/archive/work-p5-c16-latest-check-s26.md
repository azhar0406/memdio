# P5-C16-LATEST-CHECK-S26 — Path-loading verification of `work-p5-c16-latest-state-s26.md`

**Task:** Verify that `plans/work-p5-c16-latest-state-s26.md` cites/loads only existing paths;
write this check report.
**Mode:** READ-ONLY. Only this report file was written. No source, test, evidence, review, plan,
decision, ledger, index or fixture file was edited; no Git mutation; no test, build, benchmark,
probe or network call. Checks used `python3` (read-only regex/existence/glob/line-count),
`ls`, `find`, `stat`, `wc`, `sha256sum`, `sed`, `nl`, `git rev-parse`.
**Capture:** 2026-12-17T14:25–14:27Z UTC · worktree `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Only tracked change
is the pre-existing ` M status.md`.
**Target checked:** `plans/work-p5-c16-latest-state-s26.md` — 438 lines, 35,429 B, SHA-256
`9f688544e5a4d51d657b7570b16165d1f8b9bfb99adfa3687c151f831af81885`, mtime 2026-12-17T14:04:59Z
(unchanged during this check).

---

## 0. Bottom line

**PASS — the target loads only existing cited paths.** Every concrete repository path cited in
the target exists on disk; all 46 line-anchored file citations are within their files' line
counts; all four path globs match at least one file; all 48 bare basename shorthands resolve
uniquely in context to existing files; and the three paths the target explicitly names as
nonexistent are indeed absent and are labeled as absent in the target. **No broken, stale or
unresolvable path citation was found.**

| Category | Count | Result |
|---|---:|---|
| Concrete repo-root file paths cited (with or without `:lines`) | 50 unique | **50/50 exist as files** |
| Cited directories (`plans/`, `phase5-results/`) | 2 | **2/2 exist** |
| Bare basename shorthands (context-relative) | 48 unique | **48/48 resolve to existing files** |
| Unique resolved files (full + bare, deduplicated) | 62 | **62/62 exist** |
| Line-anchored citation tokens (`path:lines`) | 46 unique | **0 out of range** |
| Path globs (`phase5-results/c16-*`; `plans/*-s26*.md`; `plans/review-*.md`; `plans/review-*c16*.md`) | 4 | **all match** (1 / 375+ / 469 / 27) |
| Explicitly nonexistent path mentions | 3 | **all confirmed absent**; target labels them absent/nonexistent (`:102`, `:107-108`) |
| Non-backticked path-like references missed by extraction | 0 | none |
| Other backticked non-path tokens | — | branch, code symbols, commands, hashes, prose search fragments |

**No required changes to the target for path loading.** Two non-blocking observations are in §5.

---

## 1. Method

1. Extracted all 330 backticked spans from the target (some are code identifiers, line
   suffixes, commands, hashes or prose fragments, not paths).
2. Classified path-like tokens into: concrete full paths (repo-root-relative), context-relative
   bare basenames, globs, explicitly named absent paths, and non-path tokens.
3. Checked existence with `os.path.exists` / `isfile` / `isdir` (live tree). For bare basenames,
   searched the context directories (`plans/`, `memdio-rs/src/`, `memdio_rs/`, `memdio/core/`,
   `phase5-results/`, repo root) and required a unique live match.
4. For every `path:lines` token, resolved the file and checked `max(line number) <= line count`.
   Line count treats a final unterminated line as a line (`\n` count + 1 where applicable).
5. Stripped backticked spans and scanned the remaining text for un-backticked path-like tokens
   (path prefixes or `.md/.py/.rs` filenames with optional `:lines`): **0 unresolved**.
6. Expanded every path glob and confirmed ≥1 match.

---

## 2. Concrete full paths — 50 unique, all exist

**`plans/` (40 files, all `exists`):**

`phase-plan-r5.md`, `phase5-c16-truncation-companion-draft-fix-s24-report.md`,
`phase5-c16-truncation-companion-draft-fix-s24.md`,
`phase5-c16-truncation-companion-draft-s24.md`, `phase5-exception-ledger.md`,
`phase5-exit-criteria.md`, `phase6-execution-plan.md`, `review-p5-c16-decision-options-s24.md`,
`review-phase5-c16-truncation-companion-draft-s24.md`, `review-work-p5-c16-brief-s26.md`,
`review-work-p5-c16-completion-sections-s25.md`,
`review-work-p5-c16-d3ecc-decision-scope-fix-s24.md`,
`review-work-p5-c16-ecc-probe-replay-s26.md`, `review-work-p5-c16-ecc-probe-s25.md`,
`review-work-p5-c16-user-brief-verify-s26.md`, `work-p5-c16-brief-facts-s26.md`,
`work-p5-c16-brief-fix-s26.md`, `work-p5-c16-brief-s26.md`, `work-p5-c16-companion-count-s26.md`,
`work-p5-c16-completion-plan-s24.md`, `work-p5-c16-crosscheck-fix-s24.md`,
`work-p5-c16-d3ecc-decision-scope-fix-s24.md`, `work-p5-c16-decision-needs-s26.md`,
`work-p5-c16-decision-options-s24.md`, `work-p5-c16-deviation-disposition-fix-s24.md`,
`work-p5-c16-ecc-probe-fix-s25.md`, `work-p5-c16-ecc-probe-replay-s26.md`,
`work-p5-c16-latest-state-s26.md` (self-citation `:431,:438`), `work-p5-c16-options-facts-s26.md`,
`work-p5-c16-orig-facts-s26.md`, `work-p5-c16-package-facts-s26.md`,
`work-p5-c16-package-review-check-s26.md`, `work-p5-c16-preservation-verify-s26.md`,
`work-p5-c16-sections-check-s26.md`, `work-p5-c16-status-s25.md`,
`work-p5-c16-truncation-repair-plan-fix2-s24.md`, `work-p5-c16-truncation-s26.md`,
`work-p5-c16-unblock-options-s26.md`, `work-p5-c16-user-brief-status-s25.md`,
`work-p5-exit-table-s26.md` (all `plans/`-prefixed in the target, verified at those paths).

**Other directories (10 files, all `exists`):**

`PARITY.md`, `decisions.md`,
`memdio-rs/src/dsp.rs`, `memdio-rs/src/lib.rs`, `memdio-rs/src/multichannel.rs`,
`memdio/core/multichannel.py`, `memdio_rs/__init__.py`,
`phase5-results/INDEX.md`, `phase5-results/c16-divergence-review.md`,
`tests/test_rust_dsp_cross_language.py`.

**Directories (2, both exist):** `plans/`, `phase5-results/`.

---

## 3. Line-anchored citations — 46 tokens, 0 out of range

All 46 unique `path:lines` tokens parsed and resolved to existing files; every cited line number
is within bounds. Relevant live line counts (final unterminated line counted):

| File | Live lines | Largest cited line | OK |
|---|---:|---:|---|
| `phase5-results/c16-divergence-review.md` | 244 (243 `\n` + unterminated L244; 15,496 B) | 240 (`:178`, `:238-240`) | yes |
| `memdio-rs/src/lib.rs` | 981 (40,567 B) | 812 (`:160-198`, `:452-453,812`, `:665-679`, etc.) | yes |
| `memdio-rs/src/dsp.rs` | 464 (18,188 B) | 176 (`:109`, `:129-136`, `:175-176`) | yes |
| `memdio_rs/__init__.py` | 382 (12,748 B) | 372 (`:163-178`, `:353-372`) | yes |
| `decisions.md` | 206 (30,585 B) | 206 (`:127-156`, `:190-206`) | yes |
| `PARITY.md` | 204 (14,688 B) | 44 (`:42-43`, `:44`) | yes |
| `phase5-results/INDEX.md` | — | 50 (`:26`, `:50`; file exists) | yes |
| `plans/phase5-exit-criteria.md` | — | 20 | yes |
| `plans/phase-plan-r5.md` | — | 259 | yes |
| `plans/phase6-execution-plan.md` | — | 191 | yes |
| `plans/phase5-exception-ledger.md` | — | 19 | yes |
| `plans/work-p5-exit-table-s26.md` | — | 175 | yes |
| `tests/test_rust_dsp_cross_language.py` | — | 521 | yes |

Spot content checks matched at the cited lines: `c16-divergence-review.md:178` is the D4
paragraph (ends mid-sentence, as expected for the truncated file), `:238-240` is the D4
rescission; `memdio-rs/src/dsp.rs:175-176` has the `.cos()`/`.sin()` calls; `lib.rs:670`/`:678`
are `encode_to_signal_py`/`decode_from_signal_py`; `lib.rs:452-453` and `:812` have
`ang.cos()`/`ang.sin()`; `decisions.md` has 206 lines, within bounds for `:190-206`.

---

## 4. Bare basename shorthands — 48 unique, all resolve uniquely in context

The target frequently drops the directory after giving it in prose or in the same table (for
example bare `lib.rs:...` after `memdio-rs/src/lib.rs`, or table rows in §5 naming files in
`plans/`). Checked against live files:

- **44 names resolve in `plans/`** — all exist (e.g., `work-p5-c16-status-s25.md`,
  `phase5-exception-ledger.md`, `phase5-c16-truncation-companion-draft-s24.md`,
  `review-work-p5-c16-user-brief-verify-s26.md`, etc.).
- **`_loader.py`** → `memdio_rs/_loader.py` (exists; only live occurrence outside historical
  `phase5-results/source-snapshot*/` copies).
- **`c16-divergence-review.md`** → `phase5-results/c16-divergence-review.md` (exists).
- **`dsp.rs`** → `memdio-rs/src/dsp.rs` (exists).
- **`lib.rs`** → `memdio-rs/src/lib.rs` (exists).

Each resolves to exactly one live file in the candidate directories (historical snapshot copies
under `phase5-results/source-snapshot*/` are not live source and were excluded). Deduplicating
full + bare forms gives **62 unique existing files**.

---

## 5. Explicitly nonexistent paths, globs and non-path tokens

**Explicitly nonexistent paths (3) — confirmed absent and consistent with the target:**

| Path named in target | Target wording | Live check |
|---|---|---|
| `phase5-results/c16-divergence-review-completion-s24.md` | "recommended path" (`:97`); companion in `phase5-results/` "**Does not exist**" (`:102`) | absent; `phase5-results/` has no `*completion*` or `*companion*` file |
| `plans/phase5-c16-ecosystem.md` | "not on disk and must not be cited" (`:107-108`) | absent |
| `plans/phase5-c16-truncation-companion-draft-report.md` | "not on disk and must not be cited" (`:107-108`) | absent (the existing fix report has `-fix-s24-report` in its name: `plans/phase5-c16-truncation-companion-draft-fix-s24-report.md`) |

**Path globs (4) — all match:**

| Glob | Live matches |
|---|---:|
| `phase5-results/c16-*` | 1 (`phase5-results/c16-divergence-review.md`) — matches the target's "exactly one" claim (`:38`) |
| `plans/*-s26*.md` | 375 at 14:26Z (volatile; 376 at 14:27Z on shared worktree) |
| `plans/review-*.md` | 469 |
| `plans/review-*c16*.md` | 27 |

**Non-path tokens (not citations):**
- `*completion*` / `*companion*` (target `:41`) are prose search fragments in the negative
  statement "no `*completion*`/`*companion*` file"; confirmed no such file exists in
  `phase5-results/`.
- `phase5-parity` (`:9`) is the branch name; `git rev-parse --abbrev-ref HEAD` = `phase5-parity`.
- `M status.md` (`:10`) is a `git status` marker; root `status.md` exists (346,592 B, tracked
  modified as the pre-existing ` M status.md`).
- `/home/node/work/memdio` (`:9`) exists; remaining tokens are commands, Rust/Python symbols,
  line-only references (`:129-136`, etc.), hashes, versions, and short prose shorthands
  (`brief :323-325`, `brief-facts :175-186`, `scope :281-282`) that name prior source documents
  already cited in full elsewhere.

**Non-blocking observations (not defects):**
1. The 48 bare basenames are context-relative shorthands, not standalone repo-root paths; a
   mechanical loader that resolves only from the repository root would need the context rule
   from §4. Every one nonetheless corresponds to an existing file, and no claim depends on a
   missing file.
2. The glob-count references (`plans/*-s26*.md`, `plans/review-*.md`) are volatile on the
   shared worktree; the target time-bounds its counts (`:8-11`), and the globs remain valid.

---

## 6. Read-only statement

Only `plans/work-p5-c16-latest-check-s26.md` was written. No source, test, evidence, review,
plan, decision, ledger, index or fixture file was modified; no Git-mutating command, test,
build, benchmark, probe or network call was performed. The only tracked working-tree change
observed remains the pre-existing ` M status.md`. All checks are point-in-time observations at
2026-12-17T14:25–14:27Z UTC. This report verifies path loading; it approves nothing and does not
re-review the target's technical or verdict claims.
