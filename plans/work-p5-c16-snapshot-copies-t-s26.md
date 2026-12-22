# P5-C16-SNAPSHOT-COPIES-T-S26 — snapshot copies of `c16-divergence-review.md`

**Task:** locate every snapshot copy of `phase5-results/c16-divergence-review.md` and record sizes and
SHA-256 values.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan or INDEX file was edited;
no Git-mutating command; no benchmark, build or test.
**Capture:** 2026-12-17T15:47:27Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Result

| Measure | Value |
|---|---:|
| Files named `*c16-divergence-review*` in the worktree (excluding `.git/`) | **4** |
| **Snapshot copies of the target** | **3** |
| All four files combined (1 primary + 3 copies) | 15,496 × 4 = **61,984 B** |
| Copies byte-identical to the primary (`cmp`) | **3 of 3** |
| Copies recorded in a manifest | **3 of 3** (final-s24: 2 entries; s24: 1 entry) |

**Three snapshot copies exist**, one per snapshot layer, all 15,496 B with the same SHA-256:

1. `source-snapshot-s24/tree/…` — the first (04:34Z) freeze;
2. `source-snapshot-final-s24/tree/…` — the final (07:51Z) freeze;
3. `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/…` — the final freeze's
   verbatim re-inclusion of the s24 tree (nested layer).

## 2. The four files

| # | Path | Bytes | `wc -l` | SHA-256 | Role |
|---:|---|---:|---:|---|---|
| 1 | `phase5-results/c16-divergence-review.md` | **15,496** | 243 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` | **primary** |
| 2 | `phase5-results/source-snapshot-s24/tree/phase5-results/c16-divergence-review.md` | **15,496** | 243 | `f8c77bdc…b9c1da` | snapshot copy (s24 freeze) |
| 3 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/c16-divergence-review.md` | **15,496** | 243 | `f8c77bdc…b9c1da` | snapshot copy (final-s24 freeze) |
| 4 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c16-divergence-review.md` | **15,496** | 243 | `f8c77bdc…b9c1da` | snapshot copy (nested s24 tree inside the final freeze) |

All four share MD5 `254e44a34d997bb437710ac6a0c842df`. `cmp primary <each copy>` reports no difference
for all three copies, so each freeze preserved the bytes exactly.

## 3. Primary detail

| Property | Value |
|---|---|
| Path | `phase5-results/c16-divergence-review.md` |
| Bytes / `wc -l` | **15,496** / **243** |
| SHA-256 / MD5 | `f8c77bdc…b9c1da` / `254e44a3…42df` |
| Git | tracked, clean (`git status --porcelain` = 0 lines); added by `dfdef82` 2026-12-17T08:28:07Z |
| mtime / birth | `2026-12-17 04:28:24.225946642Z` / `04:24:03.894934228Z`, mode 644 |
| **Ending** | **no trailing newline**: `newlines = 243`, `ends_nl = False`, last 80 bytes end `… (`#[` |

**Truncation caveat (a property of the content, not of the copies).** The primary ends mid-stream at an
unterminated **L244** whose final bytes are `` (`#[ `` — 243 newline-terminated lines plus 1
unterminated line. All three snapshot copies reproduce that same ending byte-for-byte, so the freezes
are faithful copies **of a truncated original**; they are not completions and must not be read as
complete. This is already recorded in
`plans/phase5-c16-truncation-companion-draft-fix-s24.md:50` and
`plans/phase5-c16-truncation-companion-draft-fix-s24-report.md:24` (15,496 B, `wc -l` 243,
unterminated L244 ending `` (`#[ ``, same sha256).

## 4. Copy detail (birth = copy time; mtime preserved from the primary)

| Copy | Birth | mtime | Mode | Git |
|---|---|---|---|---|
| s24-tree copy | `2026-12-17 04:34:00.506349245Z` | `2026-12-17 04:28:24.225946642Z` | 644 | tracked, clean |
| final-s24-tree copy | `2026-12-17 07:51:13.159193178Z` | `2026-12-17 04:28:24.225946642Z` | 644 | tracked, clean |
| nested s24 copy (inside final) | `2026-12-17 07:51:13.498847886Z` | `2026-12-17 04:28:24.225946642Z` | 644 | tracked, clean |

Each copy's birth falls within its freeze — 04:34:00Z for the s24 snapshot
(`captured_at_utc` `2026-12-17T04:34:00Z`) and 07:51:13Z for the final snapshot
(`captured_at_utc` `2026-12-17T07:51:12Z`, drift check 07:51:15Z) — and every copy keeps the
primary's mtime, i.e. metadata-preserving copy semantics. The primary's mtime (04:28:24Z) precedes
both freezes, so the file was snapshot-eligible for both.

## 5. Manifest records

`source-snapshot-final-s24/manifest.json` (1,542 entries, captured 07:51:12Z) — **2** C16 entries:

| `path` | `snapshot_path` | `origin` | `size` | `sha256` |
|---|---|---|---:|---|
| `phase5-results/c16-divergence-review.md` | `tree/phase5-results/c16-divergence-review.md` | untracked | 15,496 | `f8c77bdc…b9c1da` |
| `phase5-results/source-snapshot-s24/tree/phase5-results/c16-divergence-review.md` | `tree/phase5-results/source-snapshot-s24/tree/phase5-results/c16-divergence-review.md` | untracked | 15,496 | `f8c77bdc…b9c1da` |

`source-snapshot-s24/manifest.json` (691 entries, captured 04:34:00Z) — **1** C16 entry:

| `path` | `snapshot_path` | `origin` | `size` | `sha256` |
|---|---|---|---:|---|
| `phase5-results/c16-divergence-review.md` | `tree/phase5-results/c16-divergence-review.md` | untracked | 15,496 | `f8c77bdc…b9c1da` |

So all three copies are manifest-backed, with matching size and hash. `origin: untracked` is the
**capture-time** classification; primary and copies are tracked today (committed by `dfdef82`), so it
must be read as historical.

## 6. Corroboration and one caution

- `plans/phase5-c16-truncation-companion-draft-fix-s24.md:50` and
  `plans/phase5-c16-truncation-companion-draft-fix-s24-report.md:24` both state the live primary is
  15,496 B, `wc -l` 243, sha256 `f8c77bdc…b9c1da`, with an unterminated L244 — live values match
  exactly (§3).
- The truncation companion drafts also record that the original file was **not** edited, appended to
  or padded; the identical hashes of all four files confirm nothing has since been added to it.
- **Caution on counting:** a top-level listing such as `find phase5-results -maxdepth 1 -name 'c16*'`
  returns only the primary, which would undercount by three. The snapshot layers each hold a copy, and
  the final freeze holds a second, nested copy of the s24 tree — hence **3** copies, **4** files total.
- `phase5-results/INDEX.md` does not list these copies; that is an INDEX-coverage observation only, no
  edit made.

## 7. Scope and method

- Commands (all read-only): `find . -path ./.git -prune -o -name '*c16-divergence-review*' -print`,
  `find phase5-results -maxdepth 1 -name 'c16*' -type f`, `ls -l`, `wc -l -c`, `sha256sum`, `md5sum`,
  `stat`, `cmp`, `grep`, `git ls-files --error-unmatch -- …`, `git status --porcelain -- …`,
  `git log`, and in-memory byte/newline analysis plus `json` scans of both manifests with
  `.venv/bin/python`.
- Scope is the live worktree at HEAD `e1b9066`; no external archives or backups were consulted.
- No `pytest`, no `cargo`, no build, no benchmark, no network call.

## 8. Read-only statement

Only this report was written. No source, evidence, plan or INDEX file was edited; no Git-mutating
command; the primary and its three copies were read only.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T15:47:27Z; sizes/hashes are capture-time.*