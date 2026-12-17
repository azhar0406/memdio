# Phase 5 INDEX.md update proposal — FIX3 (session 24)

**Task:** correct `plans/work-p5-index-update-proposal-fix2-s24.md` against the one required change
in `plans/review-index-update-proposal-fix2-s24.md` (CHANGES_REQUESTED): the "final c1/c2/c3 headers"
row of its §0 verified-facts table states `mtime 07:47:33Z`, which is wrong. FIX3 corrects that one
fact and **retains all of FIX2's verified INDEX edits unchanged**.

**Mode:** READ-ONLY. No INDEX.md, evidence, source, config, or Git file was modified; only this report
was written. Read-only.

**CAPTURE:** 2026-12-17T09:17:07Z · HEAD `fba1087`.
INDEX.md: 8,095 B, `phase5-results/INDEX.md`, clean in git (no uncommitted change); untracked (not
committed in `dfdef82`). All facts below re-read live this audit.

---

## A. The one corrected defect (the review's single RC)

**FIX2 §0, row "final c1/c2/c3 headers"** read:
```
| final c1/c2/c3 headers | cite `source-snapshot-final-s24`, `snapshot_id p5-final-s24-…`,
  manifest `b3944c7e…`, `RESULT: PASS`, `mtime 07:47:33Z`; this is **citation**, not proof
  live inputs matched |
```

**The error:** `07:47:33Z` is **not** the mtime of the three evidence files. The live mtimes are:

| file | live mtime (this capture) |
|---|---|
| `phase5-results/c1-goldens-check-final-s24.txt` | `2026-12-17 07:52:11` |
| `phase5-results/c2-byte-parity-final-s24.txt` | `2026-12-17 07:52:13` |
| `phase5-results/c3-native-python-byte-parity-final-s24.txt` | `2026-12-17 07:52:14` |

No file at the top level of `phase5-results/` has mtime `07:47:33Z`. The value `07:47:33Z` **does**
appear, but as **content** inside the three files at line 19 (`#   mtime_utc: 2026-12-17T07:47:33Z`)
and line 27 (`#   build_window_utc: 2026-12-17T07:47:29Z .. 2026-12-17T07:47:33Z`). That is the
**native `.so` binary's recorded mtime** (the C12 toolchain-fix rebuild, which finished at 07:47:33Z),
quoted in the evidence headers — i.e. a *source-attribute literal the files cite*, not the mtime of
the evidence files themselves.

**Corrected §0 row (single change; everything else in §0 is byte-identical to FIX2):**
```
| final c1/c2/c3 headers | cite `source-snapshot-final-s24`, `snapshot_id p5-final-s24-…`,
  manifest `b3944c7e…`, `RESULT: PASS`; evidence-file mtimes are live `07:52:11Z` (c1) /
  `07:52:13Z` (c2) / `07:52:14Z` (c3). The `07:47:33Z` that appears in their content headers is the
  **quoted native `.so` `mtime_utc` / build-window end** (a source attribute the files cite), not the
  mtime of the evidence files. This is **citation**, not proof live inputs matched. |
```

### A.1 Why the review's "one-line fix" is satisfied
The review ("The one defect") asked to "replace the single timestamp (or give the three per-file
mtimes)." FIX3 does the fuller option: it states the three per-file mtimes (07:52:11/13/14Z) and
identifies 07:47:33Z for what it is (the quoted native `.so` mtime in the files' own content), so the
memo no longer contradicts its own §4.4 (which already carried the correct final-header facts).

---

## B. FIX2 verified edits RETAINED (unchanged)

Everything below is carried over from FIX2 **byte-for-byte**; FIX3 makes no change to these sections.

### B.1 §0 verified-facts table (other rows) — unchanged

| fact | live value (re-confirmed this capture where noted) |
|---|---|
| `phase5-results/INDEX.md` | 8,095 B, unmodified (SHA unchanged since FIX2; clean in git, untracked) |
| top-level inventory | **45 entries = 37 files + 8 dirs** (matches FIX §1.1) |
| `c16-divergence-review.md` | **243 lines, 15,496 B; ends mid-line** at `memdia-rs/src/lib.rs:641-735` (`#[`), no trailing newline — D1/D4 headings conflict with later retractions; D3 severe; D4 rescinded pre-H8 |
| c14 fixture JSON | top-level keys `criterion`, `plan`, `cli_subcommand_check`, `fixtures`, `overall` — **no command/tool/host/UTC header** |
| original `c1-goldens-check.txt` | header `UTC 2026-12-17T03:23:47Z–03:23:59Z`, `HEAD 64fae9b`, **WORKTREE DIRTY** (63→72 entries, 13 modified tracked) |
| c3 outputs | original `11 passed in 68.27s` + `0 failed`; final `11 passed in 1.29s`; **neither prints an explicit `0 skipped`** |
| c12 canonical loop | `deny: … (3 non-fatal license-not-encountered warnings for 0BSD/Unlicense/Zlib allowances)` at L83 |
| `source-snapshot-s24/manifest.json` | **691 entries**; 690 `tree/` paths + 1 `native/…so`; sha `dbaf5a1d…` |
| `source-snapshot-final-s24/manifest.json` | **1,542 entries**; 1,541 `tree/` paths + 1 `native/…so`; sha `b3944c7e…` |

(The only §0 row whose verbatim text changes is the "final c1/c2/c3 headers" row — §A above.)

### B.2 RC1 — complete, internally consistent INDEX edits (FIX2 §1, unchanged)

- **§1.1** replace `## Present but needs redo/header` (L37–42): `(none. c2 is local-only Ubuntu …
  c16 is pending completion — see the row and the pending gate below.)`
- **§1.2** replace `## Present but not green / incomplete` (L44–46): `(none. c12's five steps all
  exit 0 on pinned 1.85.0 with # C12-VERDICT=PASS; cargo-deny emits 3 non-fatal
  license-not-encountered warnings (0BSD/Unlicense/Zlib) — recorded, not warning-free.)`
- **§1.3** replace `## Missing / not acceptable (summary)` (L48–55): Entirely missing (1): c13
  (CI-ONLY). Pending (1): c16 (file present, review incomplete, D5 truncated, D1/D4 heading
  conflicts, D3 unresolved; PENDING). CI-ONLY: c13. Local-only satisfied: c4, c5, c6, c7. Historical
  / provenance-limited: original c1 run on a dirty 03:23Z worktree. Stale files retained (6):
  `c12-raw-*.txt`, labeled STALE, never evidence.
- **§1.4** replace the `⚠️ Missing headers` list (L65–70): c9/c10/c11 command+tool/host/UTC present,
  exit 0; c14 has structured JSON keys but **not a full text header** (no command/tool/host/UTC);
  c15 command+tool/host/UTC present, `SET EQUALITY: PASS`. (Also extend `## Evidence headers present`
  L57–63 to include c9/c10/c11/c14/c15; c16 is a Markdown review, not a command capture.)
- **§1.5** replace `## Next steps` (L77–83): 1) c16 completion (D5, D1/D4 reconciliation, D3, re-run
  against HEAD) — presence ≠ acceptance; 2) CI access for c13 via `work-p5-c13-access-s23.md`; 3) do
  not delete stale files without an authorized owner; 4) do not schedule a c2 macOS run as a local
  requirement; 5) prefer the `*-final-s24` captures; retain original c1/c2/c3 as historical.
  The untracked-status wording becomes "were untracked at the 2026-12-17 capture instant; recheck
  `git status` before relying on it."

### B.3 RC2 — C16 file present, review incomplete, criterion still PENDING (FIX2 §2, unchanged)

Corrected row 16: `c16-divergence-review.md` **PRESENT, INCOMPLETE → criterion PENDING** — file
present (243 lines) but the manual review is truncated mid-D5; D1/D4 headings conflict with later
retractions, D3 unresolved. Pending-gate wording (replaces FIX §7.2): c16 is **PENDING**, not
"PRESENT (older HEAD)"; the gate is the incomplete review plus source-fix re-run, not merely an
older-HEAD refresh.

### B.4 RC3 — evidence and provenance assertions (FIX2 §3, unchanged)

- **Row 1 (C1)** — historical vs final, no false canonical claim (original 03:23Z run on a dirty
  worktree; final cites the snapshot; citation alone ≠ proof live inputs matched).
- **Row 3 (C3)** — no invented `0 skipped`; neither original nor final prints an explicit skip
  counter; green control 81 passed, exit 0.
- **Row 14 (C14)** — no full header; JSON is structured evidence but has no command/tool/host/UTC.
- **Row 12 (C12)** — retain the deny warnings (3 non-fatal license-not-encountered warnings).
- FIX rows 2,5,6,7,9,10,11,15 remain valid, with the row-3 provenance caveat applied to c2/c1 final
  variants where noted.

### B.5 RC4 — snapshot inventory descriptions (FIX2 §4, unchanged)

- `source-snapshot-s24/` manifest: **691 entries** (690 `tree/` + 1 `native/…so`), sha
  `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`.
- `source-snapshot-final-s24/` manifest: **1,542 entries** (1,541 `tree/` + 1 `native/…so`), sha
  `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`.
- Corrected snapshot section (top level only). The "cannot enumerate 2,231" blanket rule (FIX §7.6)
  is a scope choice, not an approved no-indexing policy. U24 697 / U25 1,548 top-level filesystem
  counts differ from manifest entry counts (691 / 1,542) only because they include support files
  (`verify_snapshot.py`, `manifest.sha256`, `git-info.txt`).

### B.6 RC → section map (FIX2 §5, unchanged)

| RC | required change | section |
|---|---|---|
| 1 | Complete, consistent INDEX edits (L37–55, L65–70, L79–83, tracking statement) | §1.1–§1.5 |
| 2 | C16 incomplete + pending gate; no presence=acceptance | §2 |
| 3 | Fix C1/C3/C14/C12 evidence-provenance assertions | §3 |
| 4 | Snapshot entry counts/paths, per-snapshot digests, no blanket no-index policy | §4 |

The FIX proposal's verified sections (count reconciliation, inventory/hashes, §4.1 stale files,
§6 no-hallucination script) remain valid and are retained by reference.

---

## C. Read-only assertion

No INDEX.md, evidence, source, config, or Git file was modified; only this report was written.
`phase5-results/INDEX.md` is unchanged, untracked, and clean in git at capture. No benchmark or
build was run. The single factual correction (§A) and the retained verified edits (§B) together
resolve the review's sole CHANGES_REQUESTED item.