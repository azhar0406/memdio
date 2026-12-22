# P6-ARCHIVE-PREP-CANDIDATES-FIX-S27 — corrected, capture-scoped archive-prep candidate inventory

**Task:** resolve both required changes in
`plans/review-work-p6-archive-prep-candidates-au-s26.md` (CHANGES_REQUESTED) for
`plans/work-p6-archive-prep-candidates-au-s26.md`.
**Mode:** PLANNING ONLY, READ-ONLY. No file moved/deleted, no source, doc, plan, decision, evidence or
fixture edit, no Git mutation, no benchmark, no network call. Only this report was created.
**Capture:** 2026-12-18T09:04:56Z, branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Required-change resolution (both applied below)

| Review requirement | Resolution in this report |
|---|---|
| **1 — rewrite `:47–52` read-only confirmation** | §4 now scopes `git status --porcelain` to **tracked** changes (`--untracked-files=no`), notes that raw status also lists 4,919 untracked lines (including the two work reports, the review, and this report), and states that **no pre-existing file was modified by this task; only this report was created** — removing the "shows only", "No file was created" and "only new artifact" contradictions. |
| **2 — make the four-file census explicitly capture-scoped and self-excluding at `:12–13` and `:56–60`** | §1 and §5 now say the census covers **four pre-existing input files as of the original report's capture (mtime 2026-12-17T17:09:45Z), excluding the output report itself**; §1 lists the later-created matches with their mtimes as non-omissions. |

## 1. Scope definition (corrected)

"archive-prep related" is scoped to files under `plans/` whose **basename** contains **both** `archive`
and `prep` (case-insensitive). The census is **as-of the original report's capture** (original report
mtime `2026-12-17T17:09:45Z`) and is **self-excluding**: it covers the **four pre-existing input files**
that existed at that moment, not the output report itself and not any later-created match.

The four inputs' mtimes (03:53:57Z, 04:06:00Z, 15:17:34Z, 17:01:32Z) all precede the original report's
17:09:45Z mtime. Matches created **after** that capture are not original omissions:

| Later-created match (live mtime) | Postdates original report |
|---|---|
| `plans/work-p6-archive-summary-prep-s23-lines-au-s26.md` — 2026-12-17T17:10:58Z | yes (+73 s) |
| `plans/review-work-p6-archive-prep-lines-ar-s26.md` — 2026-12-18T01:44:16Z | yes |
| `plans/review-work-p6-archive-summary-prep-s23-lines-au-s26.md` — 2026-12-18T02:08:16Z | yes |
| `plans/review-work-p6-archive-prep-candidates-au-s26.md` — 2026-12-18T02:09:12Z | yes (the review itself) |
| `plans/phase6-archive-summary-prep-fix-s27.md` — 2026-12-18T08:58:57Z | yes |

Because the output report's own filename contains both tokens, an unqualified "all live files" filter
would also match these later files and this report; the explicit as-of/self-exclusion keeps the census
stable instead of demanding an endlessly changing list.

**Excluded by the basename-token rule (verified):**

- The `c3-archive-pairing-*` family (10 files: `work-p6-c3-archive-pairing-s25.md`,
  `…-audit-24.md`, `…-fix-s25.md`, `…-fix2-s25.md`, `…-audit-fix-s24.md`, `…-s26.md`, and their four
  `review-*` counterparts) — they contain `archive` but **no `prep`** token, and concern the distinct
  Phase 6 C3 pairing task.
- `plans/archive/CONSOLIDATION-SUMMARY.md` (exists) — under `archive/` but no `prep` token in its basename.

## 2. Archive-prep inputs (four, capture-scoped)

| File | Bytes | LF = physical lines | SHA-256 | Git state |
|---|---:|---:|---|---|
| `plans/phase6-archive-summary-prep-s23.md` | 2,285 | 40 = 40 | `152012a325f6510ba3f447933eca6dd9cb0807c1943ee593265742bfea2c99ee` | tracked, clean |
| `plans/review-phase6-archive-summary-prep-s23.md` | 5,709 | 29 = 29 | `fffbd0293dfdaf9ecd9bb113a942f125393d50330ffc2ca37a5b086a30839353` | tracked, clean |
| `plans/work-p6-archive-prep-check-f-s26.md` | 11,259 | 98 = 98 | `ed754b8d73fd5c7017276fde1349b1ee1d7af07fb4afe7f464e62eadb684f046` | untracked (`??`) |
| `plans/work-p6-archive-prep-lines-ar-s26.md` | 1,252 | 27 = 27 | `eac9e527a0d5c329bca195e5ba9ff9c48f3701cc82b4f339f242061909cacd59` | untracked (`??`) |

All four are LF-terminated (LF count equals physical line count). Every size, line count, hash and Git
state above reproduces live at this capture and matches both the original report and the review's
independent verification.

## 3. Notes on the results

- `phase6-archive-summary-prep-s23.md` is the Phase 6 archive-summary preparation document; its review
  is `review-phase6-archive-summary-prep-s23.md`. Both are tracked and clean.
- The two `work-p6-archive-prep-*.md` files are agent task reports about the archive-prep work; they
  are untracked, so a per-file `git status --porcelain` shows a single `?? <file>` line for each.

## 4. Read-only confirmation (corrected)

Raw `git status --porcelain` at capture contains **4,925 lines: 6 tracked-change lines and 4,919
untracked lines**. The untracked set includes the two work reports above, the reviewed report, the
review file itself, and this new report — so the raw output does **not** show "only" the tracked
baseline modifications. Scoped to tracked files, the six modified entries are:

```
 M decisions.md
 M memdio-issues.md
 M memdio-rs/README.md
 M memdio_rs/__init__.py
 M plans/phase5-exception-ledger.md
 M status.md
```

**This task modified none of them.** No pre-existing file was created, moved, deleted or modified by
this task; no Git-mutating command was run; no benchmark was executed. **Only this report was created.**

## 5. Conclusion (corrected)

As of the original report's capture (2026-12-17T17:09:45Z), **four pre-existing files** under `plans/`
matched the archive-prep scope — names containing both `archive` and `prep`, **excluding the output
report itself** — listed in §2 with byte size, LF/physical line count and SHA-256. Two are tracked and
clean; two are untracked agent reports. The `c3-archive-pairing-*` family and
`plans/archive/CONSOLIDATION-SUMMARY.md` fall outside the scope because they lack the `prep` token.
Matches created after that capture are listed in §1 and are not omissions from the original census.
