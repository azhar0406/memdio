# Phase 5 INDEX.md update proposal — FIX2 (session 24)

**Task:** correct `plans/work-p5-index-update-proposal-fix-s24.md` against all four required changes in
`plans/review-p5-index-update-proposal-fix-s24.md` (CHANGES_REQUESTED): supply complete, internally
consistent INDEX edits; correct C16 and retain the pending gate; fix evidence/provenance assertions;
correct snapshot inventory descriptions.

**Mode:** READ-ONLY. No INDEX.md, evidence, source, config, or Git file was modified; only this report
was written. All facts below were re-read live from `phase5-results/` and the manifests. No benchmark.

**Scope note:** FIX2 is a *correction memo* over the 392-line FIX proposal, not a rewrite of every
line. It states the exact replacement text for each affected INDEX section and the corrected row
notes; where FIX's §1–§4 analysis (counts, hashes, inventory) was verified and remains correct, it is
retained by reference. All four RCs are addressed in §1–§4, with a consolidated RC→section map in §5.

---

## 0. Verified source facts (read live this audit)

| fact | live value |
|---|---|
| `phase5-results/INDEX.md` | 8,095 B, unmodified; stale text at L37–55, L65–70, L79–83 confirmed verbatim |
| top-level inventory | **45 entries = 37 files + 8 dirs** (matches FIX §1.1) |
| `c16-divergence-review.md` | **243 lines, 15,496 B; ends mid-line** at `memdia-rs/src/lib.rs:641-735` (`#[`), no trailing newline — D5 is truncated; D1/D4 headings conflict with later retractions; D3 severe; D4 rescinded pre-H8 |
| c14 fixture JSON | top-level keys `criterion`, `plan`, `cli_subcommand_check`, `fixtures`, `overall` — **no command/tool/host/UTC header** |
| original `c1-goldens-check.txt` | header `UTC 2026-12-17T03:23:47Z–03:23:59Z`, `HEAD 64fae9b`, **WORKTREE DIRTY** (63→72 entries, 13 modified tracked) — not a clean final-freeze run |
| final c1/c2/c3 headers | cite `source-snapshot-final-s24`, `snapshot_id p5-final-s24-…`, manifest `b3944c7e…`, `RESULT: PASS`, `mtime 07:47:33Z`; this is **citation**, not proof live inputs matched |
| c3 outputs | original `11 passed in 68.27s` + `0 failed`; final `11 passed in 1.29s`; **neither prints an explicit `0 skipped`** |
| c12 canonical loop | `deny: … (3 non-fatal license-not-encountered warnings for 0BSD/Unlicense/Zlib allowances)` at L83 |
| `source-snapshot-s24/manifest.json` | **691 entries** (527 tracked + 163 untracked + 1 venv-binary); 690 `tree/` paths + 1 `native/…so`; sha `dbaf5a1d…` |
| `source-snapshot-final-s24/manifest.json` | **1,542 entries** (527 tracked + 1,014 untracked + 1 venv-binary); 1,541 `tree/` paths + 1 `native/…so`; sha `b3944c7e…` |

---

## 1. RC1 — complete, internally consistent INDEX edits

FIX §5.1 replaced the 11 criterion rows but left contradictory sections in the live INDEX. Applying
only those rows would leave L37–55, L65–70 and L79–83 asserting the opposite. **The proposal is
incomplete as written; this section supplies the missing exact edits.** The edit must be applied as
one atomic set: rows (FIX §5.1, corrected in §2–§3 of this memo) **plus** the section replacements
below. Only then is it truthful to say all stale statuses are addressed and 45/45 classified.

### 1.1 Replace `## Present but needs redo/header` (current L37–42) with:

```markdown
## Present but needs redo/header

(none. c2 is local-only Ubuntu with macOS covered by c13's CI matrix; c9/c10/c15 have verified
headers and need no rerun. c16 is pending completion — see the row and the pending gate below.)
```

### 1.2 Replace `## Present but not green / incomplete` (current L44–46) with:

```markdown
## Present but not green / incomplete

(none. c12's five steps all exit 0 on pinned 1.85.0 with `# C12-VERDICT=PASS`; cargo-deny emits 3
non-fatal license-not-encountered warnings (0BSD/Unlicense/Zlib) — recorded, not warning-free.)
```

### 1.3 Replace `## Missing / not acceptable (summary)` (current L48–55) with:

```markdown
## Missing / not acceptable (summary)

- **Entirely missing (1):** c13 (CI-ONLY; `c13-parity-ci-run.json` is absent locally by design).
- **Pending (1):** c16 — file present but the manual divergence review is incomplete (D5 truncated,
  D1/D4 heading conflicts, D3 unresolved); criterion 16 stays PENDING until completion/reconciliation.
- **CI-ONLY:** c13 (needs `gh` on a machine that can run parity.yml).
- **Local-only satisfied:** c4, c5, c6, c7 (Debian local evidence per supervisor decision; no
  matrix cells required).
- **Historical / provenance-limited:** original c1 run was on a dirty 03:23Z worktree; final
  c1/c2/c3 cite the frozen snapshot but citation alone does not prove the live-run input state.
- **Stale files retained (6):** `c12-raw-*.txt`, labeled STALE, never evidence.
```

### 1.4 Replace the `⚠️ Missing headers` list (current L65–70) with:

```markdown
✅ **c9:** command + tool/host/UTC header present; exit 0, empty match set.
✅ **c10:** command + tool/host/UTC header present; exit 0.
✅ **c11:** command + tool/host/UTC header present; exit 0.
✅ **c14:** JSON carries `criterion`/`plan`/`cli_subcommand_check`/`fixtures`/`overall` with fixture
   paths, checks and verdicts — sufficient structured evidence, **but it is not a full text header**:
   no command / tool version / host / UTC field. Do not describe it as having a complete header.
✅ **c15:** command + tool/host/UTC header present; `SET EQUALITY: PASS`.
```

(Also update the `## Evidence headers present` list at L57–63 to include c9/c10/c11/c14/c15 and note
that c16 is a Markdown review, not a command capture.)

### 1.5 Replace `## Next steps` (current L77–83) with:

```markdown
## Next steps

1. **c16:** complete the truncated D5 analysis, reconcile the D1/D4 headings with their retractions,
   resolve D3, and re-run the review against the current HEAD `64fae9b` before acceptance. Presence of
   the file does not close criterion 16.
2. **CI access for c13:** use `work-p5-c13-access-s23.md` on a machine with GitHub CLI/curl access.
3. **Do not delete stale files** without a separately authorized owner (`c12-raw-*.txt` remain
   labeled STALE).
4. **Do not schedule a c2 macOS run as a local requirement** — c2 is Local-only; macOS is covered by
   c13's CI matrix only.
5. **Canonical evidence:** prefer the `*-final-s24` captures for the frozen snapshot; retain the
   original c1/c2/c3 runs as historical, provenance-limited evidence (see rows).
```

The earlier instruction to "add evidence headers to c10 and c15" (old step 2) is removed — those
headers already exist. The historical tracking-status statement at the INDEX presence line
(`git ls-files … shows only local-evidence.md and INDEX.md committed; c9/c10/c11/c12/c14/c15 are
untracked`) is a capture-time observation, not a live invariant: replace "are untracked" with
"were untracked at the 2026-12-17 capture instant; recheck `git status` before relying on it".

**After this edit** it is truthful to state: all 16 criterion rows current at their stated status,
6 stale files retained, 45/45 top-level entries classified, 0 unlisted, 0 unexpected missing.

---

## 2. RC2 — C16: file present, review incomplete, criterion still PENDING

FIX row 16 ("PRESENT (older HEAD) … refresh before acceptance") and FIX §7.2 understate the defect.
The review is correct: `c16-divergence-review.md` is **not** a complete D1–D5 analysis with verdicts.

- It ends **mid-line** at the start of D5 (243 lines, 15,496 B, no trailing newline): the last line
  is `` `memdia-rs/src/lib.rs:641-735` (`#[' `` — the D5 analysis and verdict are absent.
- The D1 and D4 headings label them `UNDOCUMENTED-DEVIATION`, yet later text rescinds/qualifies them
  (D4 rescinded pre-H8 at L239; D1′ at L76 notes "NOT a real divergence"). D3 remains
  `UNDOCUMENTED-DEVIATION (severe)` and requires resolution (L110, L238).
- Per-deviation verdicts exist for D2 (`APPROVED (N1)`, L80) and the D3/D4 discussion, but not a
  completed, self-consistent D5 verdict. Presence must not be mistaken for acceptance.

**Corrected row 16** (replaces FIX §5.1 row 16):

```markdown
| 16 | No divergent shipped path / exception | `c16-divergence-review.md` | **PRESENT, INCOMPLETE → criterion PENDING** | File present (243 lines) but the manual review is truncated mid-D5; D1/D4 headings conflict with later retractions and D3 is unresolved. Not accepted; complete D5, reconcile headings with retractions, resolve D3, and re-run against HEAD 64fae9b. Presence ≠ acceptance. |
```

**Corrected pending-gate wording** (replaces FIX §7.2): c16 is **PENDING**, not "PRESENT (older HEAD)"
— the gate is the incomplete review plus source-fix rerun, not merely an older-HEAD refresh. Mark the
summary line "Pending (1): c16" (§1.3), not "Entirely missing".

---

## 3. RC3 — evidence and provenance assertions in the proposed rows

Three FIX rows overstate what the evidence proves. Corrected notes:

**Row 1 (C1) — historical vs final, no false canonical claim:**
```markdown
| 1 | Golden vectors stable | `c1-goldens-check.txt` (original 03:23Z run); `c1-goldens-check-s24.txt` (s24 live-tree); `c1-goldens-check-final-s24.txt` (final-s24) | **PRESENT** | Original run 2026-12-17T03:23:47Z–03:23:59Z on a **dirty worktree** (63→72 entries, 13 modified tracked) — historical, not a demonstrated clean final-freeze run. Final-s24 file cites the frozen snapshot; citation alone does not prove the live-run input state matched it. Both report exit 0 / `--check OK: no drift`. |
```

**Row 3 (C3) — no invented `0 skipped`:**
```markdown
| 3 | Native/Python byte parity + guards | `c3-native-python-byte-parity.txt`; `c3-native-python-byte-parity-s24.txt`; `c3-native-python-byte-parity-final-s24.txt`; green control `c8-native-green-run.txt` | **PRESENT** | Both original and final C3 outputs report `11 passed` (0 failed) but **do not print an explicit `0 skipped` counter** — do not attribute `0 skipped` to every run. Final-s24 `C3-VERDICT=PASS` cites the snapshot (provenance-limit as row 1). Green control 81 passed, exit 0. |
```
(FIX §5.1 row 3's "11 passed / 0 skipped per criterion run" is withdrawn; so is any such claim in §4.2.)

**Row 14 (C14) — no full header:**
```markdown
| 14 | Phase 4 schema compatible | `c14-phase4-schema-fixture.json` | **PRESENT** | JSON has fixture paths, checks and verdicts (4 fixtures × 7 checks all PASS; `cli_subcommand_check` PASS) — sufficient structured evidence, **but no command/tool/host/UTC header**; the earlier "proper evidence header" claim is withdrawn. |
```

**Row 12 (C12) — retain the deny warnings:**
```markdown
| 12 | Rust verification loop | `c12-rust-verification-loop.txt` (canonical); `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` (historical, 1.100.1) | **PRESENT** | Refreshed 07:46:29Z on pinned 1.85.0; five steps all exit 0, `# C12-VERDICT=PASS`. **Caveat:** `cargo deny check` exits 0 with **3 non-fatal license-not-encountered warnings** (0BSD/Unlicense/Zlib) — green with warnings, not warning-free. |
```

FIX rows 2, 5, 6, 7, 9, 10, 11, 15 remain valid (their underlying file facts were verified), with the
row 3 provenance caveat applied to c2/c1 final variants as noted in §1.5. Recorded results are kept as
historical; provenance limits are stated rather than concealed.

---

## 4. RC4 — snapshot inventory descriptions

FIX §3.4, §5.2 and §7.6 assert the non-binary manifest entries "are files physically under `tree/`".
Live enumeration shows the truth is exact but must be stated by snapshot path, not assumed:

| snapshot | manifest entries | `tree/`-prefixed | other | manifest sha256 |
|---|---:|---:|---|---|
| `source-snapshot-s24/` | **691** | 690 (`tree/…`) | 1 `native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` | `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` |
| `source-snapshot-final-s24/` | **1,542** | 1,541 (`tree/…`) | 1 `native/…so` | `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` |

**Corrected snapshot section** (replaces FIX §3.4 and the §5.2 snapshot block):

```markdown
## Snapshot archives (top level only; contents are not indexed)

| Directory | Manifest entries | tree/ paths | native binary | manifest sha256 | Note |
|---|---:|---:|---|---|---|
| `source-snapshot-s24/` | 691 | 690 | 1 (`native/…so`) | `dbaf5a1d…` | stable snapshot |
| `source-snapshot-final-s24/` | 1,542 | 1,541 | 1 (`native/…so`) | `b3944c7e…` | final freeze |

Counts are **capture-time** and include support files; the remaining 690 / 1,541 entries are exactly
the `snapshot_path`s beginning `tree/` (enumerated from each manifest), and each snapshot has one
`native/` binary. INDEX records only the two top-level directories plus the stable manifest (S1) as
supporting files; it does not index the `tree/` copies. This is a scope choice for this evidence
index, **not an approved policy prohibiting future indexing** of source copies — that decision is
not made here.
```

Also correct FIX §7.6: replace "INDEX cannot enumerate 2,231 archived files" as a blanket rule with
"FIX2 does not enumerate them here; doing so is a separate decision, not prohibited by this proposal."
The §3.2 directory digests (U24 697 files / U25 1,548 files) are top-level filesystem counts and
legitimately differ from manifest entry counts (691 / 1,542) because they include support files such
as `verify_snapshot.py`, `manifest.sha256`, `git-info.txt` — state both with their definitions rather
than treating them as interchangeable.

---

## 5. RC → section map and conclusion

| RC | required change | addressed |
|---|---|---|
| 1 | Complete, consistent INDEX edits (L37–55, L65–70, L79–83, tracking statement) | §1.1–§1.5 |
| 2 | C16 incomplete + pending gate; no presence=acceptance | §2 |
| 3 | Fix C1 historical/final provenance, C3 skip counters, C14 header, C12 warnings | §3 |
| 4 | Snapshot entry counts/paths, per-snapshot digests, no blanket no-index policy | §4 |

The FIX proposal's verified sections (§1 count reconciliation, §2–§3 inventory/hashes, §4.1 stale
files, §6 no-hallucination script) remain valid and are retained by reference; this FIX2 supplies the
four corrections. After applying §1–§4 together, the proposal is internally consistent: no stale
section contradicts a corrected row, C16 is PENDING (not accepted), provenance limits are explicit,
and snapshot descriptions match the live manifests. Read-only: `phase5-results/INDEX.md` and all
evidence remain unmodified; no benchmark was run.

---

*Prepared for P5-INDEX-UPDATE-PROPOSAL-FIX2 (s24). Read-only; no INDEX/evidence/Git mutation.*
