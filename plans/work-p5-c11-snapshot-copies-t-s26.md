# P5-C11-SNAPSHOT-COPIES-T-S26 — snapshot copies of `c11-no-conditional-ecc-grep.txt`

**Task:** locate every snapshot copy of `phase5-results/c11-no-conditional-ecc-grep.txt` and record
sizes and SHA-256 values.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan or INDEX file was edited;
no Git-mutating command; no benchmark, build or test.
**Capture:** 2026-12-17T15:48:49Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Result

| Measure | Value |
|---|---:|
| Files named `*c11-no-conditional-ecc*` in the worktree (excluding `.git/`) | **4** |
| **Snapshot copies of the target** | **3** |
| All four files combined (1 primary + 3 copies) | 399 × 4 = **1,596 B** |
| Copies byte-identical to the primary (`cmp`) | **3 of 3** |
| Copies recorded in a manifest | **3 of 3** (final-s24: 2 entries; s24: 1 entry) |

**Three snapshot copies exist**, one per snapshot layer, all 399 B with the same SHA-256:

1. `source-snapshot-s24/tree/…` — the 04:34Z freeze;
2. `source-snapshot-final-s24/tree/…` — the 07:51Z freeze;
3. `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/…` — the final freeze's
   verbatim re-inclusion of the s24 tree (nested layer).

## 2. The four files

| # | Path | Bytes | `wc -l` | SHA-256 | Role |
|---:|---|---:|---:|---|---|
| 1 | `phase5-results/c11-no-conditional-ecc-grep.txt` | **399** | 9 | `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e` | **primary** |
| 2 | `phase5-results/source-snapshot-s24/tree/phase5-results/c11-no-conditional-ecc-grep.txt` | **399** | 9 | `8c002f6e…3ad11e` | snapshot copy (s24 freeze) |
| 3 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/c11-no-conditional-ecc-grep.txt` | **399** | 9 | `8c002f6e…3ad11e` | snapshot copy (final-s24 freeze) |
| 4 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c11-no-conditional-ecc-grep.txt` | **399** | 9 | `8c002f6e…3ad11e` | snapshot copy (nested s24 tree inside the final freeze) |

All four share MD5 `5c49a476b86662ec935668f3568a9afa`. `cmp primary <each copy>` reports no difference
for all three copies, so every freeze preserved the bytes exactly.

## 3. Primary detail

| Property | Value |
|---|---|
| Path | `phase5-results/c11-no-conditional-ecc-grep.txt` |
| Bytes / `wc -l` | **399** / **9** |
| SHA-256 / MD5 | `8c002f6e…3ad11e` / `5c49a476…8a9afa` |
| Git | tracked, clean (`git status --porcelain` = 0 lines); added by `dfdef82` 2026-12-17T08:28:07Z |
| mtime / birth | `2026-12-16 18:45:20.384127561Z` / `2026-12-16 18:24:28.629067873Z`, mode 644 |
| Ending | **trailing newline present**, LF only, no CR (`newlines = 9`, `ends_nl = True`) — not truncated |

Content (9 lines, 399 B) — recorded, not re-executed:

```
Exact command (run from /home/node/work/memdio):
    ! grep -n 'except ImportError' memdio/core/encoder.py
Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)
Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
UTC timestamp: 2026-12-16T18:45:09Z

Exit code: 0 (expected: inverted grep found no matches)
Output:
    (no output — empty match set)
```

The em dash in line 9 is a multi-byte UTF-8 character (`\xe2\x80\x94`), which is part of why 399 bytes
correspond to only 9 lines.

**Scope caveat (content, not copies).** The recorded command greps **`memdio/core/encoder.py` only**,
so this artifact does not by itself cover the decode paths; this limitation is already documented in
`plans/phase5-c16-truncation-companion-draft-fix-s24.md:184,392,492` and
`plans/phase5-c16-truncation-companion-draft-s24.md:340,455`. The snapshot copies reproduce that same
encoder-only content byte-for-byte — they do not widen the evidence's scope.

## 4. Copy detail (birth = copy time; mtime preserved from the primary)

| Copy | Birth | mtime | Mode | Git |
|---|---|---|---|---|
| s24-tree copy | `2026-12-17 04:34:00.505115543Z` | `2026-12-16 18:45:20.384127561Z` | 644 | tracked, clean |
| final-s24-tree copy | `2026-12-17 07:51:13.120193176Z` | `2026-12-16 18:45:20.384127561Z` | 644 | tracked, clean |
| nested s24 copy (inside final) | `2026-12-17 07:51:13.495285180Z` | `2026-12-16 18:45:20.384127561Z` | 644 | tracked, clean |

Each copy's birth falls inside its freeze — 04:34:00Z for the s24 snapshot
(`captured_at_utc` `2026-12-17T04:34:00Z`) and 07:51:13Z for the final snapshot
(`captured_at_utc` `2026-12-17T07:51:12Z`, drift check 07:51:15Z) — and every copy keeps the
primary's mtime, i.e. metadata-preserving copy semantics. The primary (written 18:45:20Z on
2026-12-16) predates both freezes, so it was snapshot-eligible for both.

## 5. Manifest records

`source-snapshot-final-s24/manifest.json` (1,542 entries, captured 07:51:12Z) — **2** C11 entries:

| `path` | `snapshot_path` | `origin` | `size` | `sha256` |
|---|---|---|---:|---|
| `phase5-results/c11-no-conditional-ecc-grep.txt` | `tree/phase5-results/c11-no-conditional-ecc-grep.txt` | untracked | 399 | `8c002f6e…3ad11e` |
| `phase5-results/source-snapshot-s24/tree/phase5-results/c11-no-conditional-ecc-grep.txt` | `tree/phase5-results/source-snapshot-s24/tree/phase5-results/c11-no-conditional-ecc-grep.txt` | untracked | 399 | `8c002f6e…3ad11e` |

`source-snapshot-s24/manifest.json` (691 entries, captured 04:34:00Z) — **1** C11 entry:

| `path` | `snapshot_path` | `origin` | `size` | `sha256` |
|---|---|---|---:|---|
| `phase5-results/c11-no-conditional-ecc-grep.txt` | `tree/phase5-results/c11-no-conditional-ecc-grep.txt` | untracked | 399 | `8c002f6e…3ad11e` |

All three copies are manifest-backed with matching size and hash. `origin: untracked` is the
**capture-time** classification; primary and copies are tracked today (committed by `dfdef82`), so the
field is historical.

## 6. Corroboration and cautions

- The C16 truncation companion drafts cite this artifact at **399 B** with the encoder-only command
  (`…-draft-fix-s24.md:184,392,492`; `…-draft-s24.md:340,455`), matching the live size and content.
- `plans/phase5-ci-evidence-plan.md:34` names `c11-no-conditional-ecc-grep.txt` as the plan's named
  criterion-11 local artifact; present as the primary in §2.
- **Caution on counting:** `find phase5-results -maxdepth 1 -name 'c11*'` sees only the primary and
  would undercount by three; the copies live under the snapshot trees, and the final freeze contains a
  second, nested copy of the s24 tree — hence **3** copies, **4** files total.
- `phase5-results/INDEX.md` does not list these copies; that is an INDEX-coverage observation only, no
  edit made. Two other INDEX claims about this artifact are stale against live state:
  `INDEX.md:5` says `c9/c10/c11/… are untracked`, while the primary *and* all three copies are
  tracked (clean) at `dfdef82`; and `INDEX.md:68` says `- c11: No header (untracked)`, while `:1–:5`
  do carry the command (`:2`), tool version (`:3`), host OS (`:4`) and UTC timestamp (`:5`) fields.
  Recorded as observations only.

## 7. Scope and method

- Commands (all read-only): `find . -path ./.git -prune -o -name '*c11-no-conditional-ecc*' -print`,
  `ls -l`, `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `cmp`, `nl`, `grep`, `git ls-files
  --error-unmatch -- …`, `git status --porcelain -- …`, `git log`, and in-memory byte/newline analysis
  plus `json` scans of both manifests with `.venv/bin/python`.
- Scope is the live worktree at HEAD `e1b9066`; no external archives or backups were consulted.
- No `pytest`, no `cargo`, no build, no benchmark, no network call; the recorded grep was **not**
  re-executed.

## 8. Read-only statement

Only this report was written. No source, evidence, plan or INDEX file was edited; no Git-mutating
command; the primary and its three copies were read only.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T15:48:49Z; sizes/hashes are capture-time.*