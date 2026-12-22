# P5-C12-HEADER-CHECK-AN-S26 — first 5 lines, SHA-256 and size of the C12 evidence file

**Task:** quote the first 5 lines of `phase5-results/c12-rust-verification-loop.txt` verbatim and record
its SHA-256 and size.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan, review or INDEX file was
edited; no Git-mutating command; no benchmark, build or test; no network call.
**Capture:** **2026-12-17T16:47Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 1. Result

| Item | Value |
|---|---|
| File | `phase5-results/c12-rust-verification-loop.txt` |
| **SHA-256** | **`743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`** |
| **Size** | **6,875 bytes** (`wc -c`; `ls -l` agrees) |
| Lines (`wc -l`) | 107 |
| First 5 lines | **L1–L5** (quoted verbatim in §2) |
| First-5 block size | **340 characters / 342 bytes** of content + 5 LFs = **347 bytes**, byte offsets **0–346** |
| Final newline | present (107 `\n`, 0 `\r`) |

## 2. First 5 lines, verbatim (L1–L5, no line-number prefixes)

```text
# CRITERION-12 RUST VERIFICATION LOOP — REFRESHED 2026-12-17 (session 24, toolchain fix)
# Repo: /home/node/work/memdio; branch phase5-parity; HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e
#        (dirty worktree: MSRV pin, lock and test-source edits; no commit/push/tag)
# Working directory for cargo steps: /home/node/work/memdio/memdio-rs
#
```

Notes that matter for byte-exact reproduction:

- **L1** contains one em dash `—` (U+2014, 3 bytes) at character index **38** / byte index **38** — the
  only non-ASCII code point in the entire file.
- **L2** carries the capture-time HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (`64fae9b`), which is
  **historical provenance**, not the live HEAD (`e1b9066`). The file was not re-run for this report.
- **L3** starts with `#` followed by **8 spaces** before `(dirty worktree: …` (an aligned continuation
  line — there is no leading indentation before the `#`).
- **L4** starts with `#` followed by **one space** and `Working directory …` — no indentation and no
  alignment spaces.
- **L5** is a bare comment marker `#` with no trailing text and no trailing whitespace.
- No line in the 5 has trailing whitespace (`rstrip` equals the line).

`head -5 … | cat -A` confirms this transcription: each line ends in `$` (LF) and the em dash appears as
the UTF-8 sequence `M-bM-^@M-^T` (`E2 80 94`).

## 3. Per-line measurements of the first 5 lines

| Line | Characters | Bytes | Indent | Byte offsets (0-based) | Text |
|---:|---:|---:|---:|---|---|
| 1 | 88 | **90** | none (1 space after `#`) | 0–89 (LF at 90) | `# CRITERION-12 RUST VERIFICATION LOOP — REFRESHED 2026-12-17 (session 24, toolchain fix)` |
| 2 | 99 | 99 | none (1 space after `#`) | 91–189 (LF at 190) | `# Repo: /home/node/work/memdio; branch phase5-parity; HEAD 64fae9be…71062e` |
| 3 | 83 | 83 | none (8 spaces after `#`) | 191–273 (LF at 274) | `#        (dirty worktree: MSRV pin, lock and test-source edits; no commit/push/tag)` |
| 4 | 69 | 69 | none (1 space after `#`) | 275–343 (LF at 344) | `# Working directory for cargo steps: /home/node/work/memdio/memdio-rs` |
| 5 | 1 | 1 | none | 345 (LF at 346) | `#` |
| **∑** | **340** | **342** (+5 LF = 347) | | 0–346 | |

L1 is the only byte-expanding line (88 → 90) because of the 3-byte em dash.

## 4. File identity (live, read-only)

| Property | Value |
|---|---|
| Path | `phase5-results/c12-rust-verification-loop.txt` |
| Size / lines | **6,875 B** / **107** |
| SHA-256 | **`743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`** |
| MD5 | `b70f664bf3cf2c37de01940512f64cd2` |
| Git | tracked, clean (`git status --porcelain` empty for the path); last commit **`dfdef82`** (2026-12-17T08:28:07Z) |
| HEAD blob | `4bc8a7848e1deeb4cfcd0bd2844f841de187ffee` |
| mtime / birth / mode | `2026-12-17 07:46:33.457714646Z` / `2026-12-17 03:35:54.301067662Z` / `644` |

The mtime (07:46:33Z) matches the header's own statement that the record was refreshed in session 24 and
that the run is stamped `2026-12-17T07:46:29Z` (see the file's later header/UTC lines).

## 5. Snapshot-manifest context (why a sibling entry differs)

The final-s24 manifest lists three paths whose name contains `c12-rust-verification-loop`:

| Manifest path | Size | SHA-256 | Relation to live |
|---|---:|---|---|
| `phase5-results/c12-rust-verification-loop.txt` | 6,875 | `743c2444…36fe79` | ✅ **matches live exactly** |
| `phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt` | 23,812 | `d32760b8…0946e0` | different file (an older, pre-fix record still on disk) |
| `phase5-results/source-snapshot-s24/tree/phase5-results/c12-rust-verification-loop.txt` | 10,917 | `656002ca…76dc2` | **different revision**, not drift: it is the 04:34Z s24 snapshot of this path, taken **before** the 07:46Z refresh; it begins `# FINAL RETRY — 2026-12-17 …` |

The final-s24 snapshot's own tree copy
(`phase5-results/source-snapshot-final-s24/tree/phase5-results/c12-rust-verification-loop.txt`) is
byte-identical to the live file (`cmp` exit 0, same 6,875 B / `743c2444…`). So the live file matches the
07:51Z freeze; only the earlier 04:34Z freeze preserves the previous 10,917 B revision, which is expected
for a file rewritten between the two captures.

## 6. Cross-checks against prior documents

| Document | Claim | Agreement |
|---|---|---|
| `plans/work-p5-c12-header-lines-ah-s26.md:19–31` | first 5 lines with `N:` prefixes, 107 lines / 6,875 B, SHA-256 `743c2444…`, blob `4bc8a784…` | ✅ identical text (prefixes aside) and identical measurements |
| `plans/work-p5-c12-tail-lines-am-s26.md:18` | 107 lines | ✅ |
| `plans/work-p5-c12-manifest-entries-u-s26.md:9` | 6,875 B, 107 lines, SHA-256 `743c2444…`, tracked clean | ✅ |
| `plans/work-p5-c12-final-check-s24.md:34` | 6,875 B, SHA-256 `743c2444…`, header records HEAD `64fae9b` **dirty worktree** | ✅ |
| `plans/work-p5-evidence-map-s26.md:53` | 6,875 B, `743c2444edc7…` | ✅ |
| `plans/work-p5-evidence-index-stale-rows-verify-s24.md:28` | 6,875 B, tracked | ✅ |

No document quotes a contradictory first-5-line text or a different size/hash for this path. The only
value that differs anywhere is the embedded **s24** tree copy (10,917 B), explained in §5 as an earlier
revision rather than a mismatch.

## 7. Scope and method

- Read-only commands: `head -5`, `cat -A`, `cut`, `ls -l`, `wc -l -c`, `sha256sum`, `md5sum`, `stat`,
  `grep`, `cmp`, `git status --porcelain`, `git rev-parse HEAD:<path>`, `git ls-files --error-unmatch`,
  `git log -1 -- <path>`, plus byte-level `split(b'\n')`, per-line character/byte counts, codepoint
  census and offset arithmetic with `.venv/bin/python`, and JSON reads of the final-s24 manifest.
- The file was read statically; none of its recorded commands was re-executed.
- No external archives or backups consulted.

## 8. Read-only statement

Only `plans/work-p5-c12-header-check-an-s26.md` was written. No source, evidence, plan, review or INDEX
file was edited; no Git-mutating command was run; no test, build or benchmark was executed.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T16:47Z; sizes, hashes, offsets and Git states are capture-time.*