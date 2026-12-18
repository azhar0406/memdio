# P5-C11-L1-9-BD-S26 — all 9 lines of `c11-no-conditional-ecc-grep.txt`, verbatim (with SHA-256)

**Task:** quote all 9 lines verbatim of `c11-no-conditional-ecc-grep.txt`, with the file's SHA-256.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence
file was edited; no Git-mutating command; no benchmark, build or test; no network call.
**Capture:** **2026-12-17T17:35Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

This is an independent re-capture for the "all 9 lines" wording. It reconfirms — byte-for-byte — the
earlier `plans/work-p5-c11-l1-9-bc-s26.md`; nothing in the file changed between the two captures
(`sha256sum` identical).

## 0. Path resolution (stated up front)

The assigned name `c11-no-conditional-ecc-grep.txt` has **no root-level file**; the single file in the
tree with that basename is `phase5-results/c11-no-conditional-ecc-grep.txt`, the canonical C11 evidence
file cited by prior reports (`plans/work-p5-c11-evidence-facts-aq-s26.md:4`,
`plans/work-p5-c11-l1-9-bc-s26.md`). The match is unique, so this report quotes that file and names the
full path in every table. No file was created, moved or renamed.

## 1. File identity (SHA-256 included)

| Property | Value |
|---|---|
| Path | `phase5-results/c11-no-conditional-ecc-grep.txt` |
| Size | **399 bytes** |
| Lines | **9** (9 LF, 0 CR, final `\n` present) — the quote below is the complete file |
| **SHA-256** | **`8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`** |
| MD5 | `5c49a476b86662ec935668f3568a9afa` |
| Git | tracked, clean (`git status --porcelain` empty for the path); single add `dfdef82` (2026-12-17T08:28:07Z) |
| HEAD blob | **`004f8a83f6d800016d71de4d8e8e76616075dcbd`** |
| birth / mtime / mode | `2026-12-16 18:24:28.629067873Z` / `2026-12-16 18:45:20.384127561Z` / `644` |
| Non-ASCII | exactly **1** × `—` U+2014, on L9 (inside this window) |

Snapshot provenance: both the final-s24 manifest (1,542 entries, which also lists the nested stable copy)
and the stable-s24 manifest (691 entries) record this path at 399 B / `8c002f6e9789…` / mode `0o644` /
origin `untracked`; both tree copies are **byte-identical** to the live file (`cmp`). The `untracked`
origin is capture-time state — the file is tracked now (single `dfdef82` add at 08:28Z).

## 2. All 9 lines, verbatim (byte-exact block)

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

That is the whole file: command, tool versions, host, UTC stamp, blank separator, exit line, output label
and the empty match set. Nothing is elided.

## 3. Per-line measurements (L1–L9)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L1 | 48 | 48 | 0–47 | 0 | 0 |
| L2 | 57 | 57 | 49–105 | 4 | 0 |
| L3 | 83 | 83 | 107–189 | 0 | 0 |
| L4 | 70 | 70 | 191–260 | 0 | 0 |
| L5 | 35 | 35 | 262–296 | 0 | 0 |
| L6 | 0 | 0 | 298 (empty) | 0 | 0 |
| L7 | 55 | 55 | 299–353 | 0 | 0 |
| L8 | 7 | 7 | 355–361 | 0 | 0 |
| L9 | 33 | **35** | 363–397 | 4 | 0 |

Span **bytes 0–397 = 398 bytes** (the nine lines joined by eight newlines); the L9-terminating newline is
byte 398, the file's final 399th byte.

Byte-exactness traps:

- **L9 is 35 bytes for 33 characters** because of one `—` (U+2014, 3 bytes); it is the file's only
  non-ASCII code point. The text is `    (no output — empty match set)` with one space either side of the
  dash.
- **L2 and L9 carry a four-space indent**; all seven other lines start at column 0.
- **L6 is empty**; skipping it drops one line and one newline.
- **L2 ends with `m e m d i o / c o r e / e n c o d e r . p y`** and begins with `!` after the indent — the
  exclamation mark is the shell negation that made `Exit code: 0` mean "no matches found", so it must not
  be dropped as punctuation.
- **L3's version string** contains parentheses and semicolons
  (`grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)`); rewriting it in a different
  order or punctuation is not byte-exact.

## 4. What the file is (and what it is not)

The file is a **scope-limited command record**: an inverted grep for `except ImportError` over
`memdio/core/encoder.py`, its tool versions and host, a UTC stamp, and the recorded exit (`0`) with an
empty match set.

It is **not** a full codec-surface sweep: the only path grepped is `memdio/core/encoder.py`. Other
documents record (not re-verified here) that this does not cover `memdio_rs/__init__.py` —
`plans/phase5-c16-truncation-companion-draft-s24.md:340,455`. Quoting the file records what was run; it
does not re-execute the grep.

## 5. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `plans/work-p5-c11-l1-9-bc-s26.md` (earlier capture) | 399 B, 9 L, sha `8c002f6e…`; block 398 B, offsets 0–397; per-line table identical | ✅ same sha/size today; the quoted block matches that report byte-for-byte |
| `plans/work-p5-c11-tail-exact-ay-s26.md` §2 | L5–L9 block, 136 B, offsets 262–397 | ✅ last 5 lines of this quote match exactly |
| `plans/work-p5-c11-evidence-facts-aq-s26.md:15–18,59` | 399 B / 9 L; sha `8c002f6e…`; L3 tool, L4 host, L5 UTC, L7 exit | ✅ |
| `plans/work-p5-c11-evidence-name-s26.md:11–14` | 399 bytes; sha `8c002f6e…` | ✅ |
| `plans/work-p5-evidence-index-stale-rows-verify-s24.md:26` | header present, tracked, 399 B, L3–L5 tool/host/UTC | ✅ |
| `plans/phase5-c16-truncation-companion-draft-s24.md:340,438` | c11 399 B; scope caveat on the grepped path | ✅ size; caveat restated as context (§4) |
| final-s24 (1,542) / stable-s24 (691) manifests | 399 B, `8c002f6e9789…`, mode `0o644`, origin `untracked` | ✅; both tree copies byte-identical (`cmp`) |
| `phase5-results/INDEX.md:21` (row 11) | `PRESENT` | ✅ |

No document states a different size or hash for this path.

## 6. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `sed -n`, `cat -A`, `cmp`,
  `grep -n`, `git ls-files --error-unmatch`, `git status --porcelain`, `git rev-parse HEAD:<path>`,
  `git log -1`, plus independent `hashlib` re-hashing, byte splitting, offset arithmetic and codepoint
  census with `.venv/bin/python`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the live
  nine lines (398 bytes, including the empty L6, the four-space indents and the em dash); it was not
  retyped from memory and was not copied from the earlier report without re-checking.
- No test, build, benchmark or gate was run; the recorded inverted grep and its `Exit code: 0` were **not**
  re-executed.

Only `plans/work-p5-c11-l1-9-bd-s26.md` was written. No source, plan, review, decision or evidence file
was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c11-l1-9-bd-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T17:35Z; sizes, hashes, offsets and Git states are capture-time.*