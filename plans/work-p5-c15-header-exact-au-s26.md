# P5-C15-HEADER-EXACT-AU-S26 — L1–L14 of `c15-parity-doc-set-equality.txt`, verbatim

**Task:** quote lines 1–14 verbatim of `phase5-results/c15-parity-doc-set-equality.txt`.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence
file was edited; no Git-mutating command; no benchmark, build or test; no network call.
**Capture:** **2026-12-17T17:11Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 1. File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c15-parity-doc-set-equality.txt` |
| Size | **2,342 bytes** |
| Lines | **41** (final `\n` present; 41 LF, 0 CR) |
| SHA-256 | **`5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`** |
| MD5 | `62e03dbd7eb4a2488f489b300f186d7e` |
| Git | tracked, clean (`git status --porcelain` empty for the path); last commit `dfdef82` (2026-12-17T08:28:07Z) |
| HEAD blob | **`2adfcc8ea879b99bab1d6a8c6338ffd5a5ff2078`** |
| birth / mtime / mode | `2026-12-16 18:18:52.565051848Z` / `2026-12-16 18:45:20.384127561Z` / `644` |

Both preserved snapshots (`source-snapshot-final-s24` with 1,542 entries, `source-snapshot-s24` with 691)
list this path at size 2,342 and sha `5d62a9689d47…` with origin `untracked`, and both tree copies are
byte-identical to the worktree file (`cmp`).

## 2. L1–L14, verbatim (byte-exact block)

The block below is the file's first fourteen lines exactly as stored — it is the start of the code
listing for “Exact command 1”, so the four-space indents, the opening `"` at the end of L2, and the
literal `\.` in the L6 regex are all part of the bytes.

```
Exact command 1 (set-equality check, run from /home/node/work/memdio):
    .venv/bin/python -c "
    import re, sys, glob, fnmatch
    from pathlib import Path
    md = Path('PARITY.md').read_text()
    listed = set(re.findall(r'tests/test_[A-Za-z0-9_]+\.py', md))
    actual = set(glob.glob('tests/test_*parity*.py'))
    listed_parity = {f for f in listed if fnmatch.fnmatch(f, 'tests/test_*parity*.py')}
    missing = actual - listed
    extra = listed_parity - actual
    print('listed (all tests/test_*.py in PARITY.md):', sorted(listed))
    print('listed ∩ parity-glob:', sorted(listed_parity))
    print('actual (tests/test_*parity*.py on disk):', sorted(actual))
    print('missing (actual - listed):', sorted(missing))
```

## 3. Per-line measurements (L1–L14)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L1 | 70 | 70 | 0–69 | 0 | 0 |
| L2 | 25 | 25 | 71–95 | 4 | 0 |
| L3 | 33 | 33 | 97–129 | 4 | 0 |
| L4 | 28 | 28 | 131–158 | 4 | 0 |
| L5 | 38 | 38 | 160–197 | 4 | 0 |
| L6 | 65 | 65 | 199–263 | 4 | 0 |
| L7 | 53 | 53 | 265–317 | 4 | 0 |
| L8 | 87 | 87 | 319–405 | 4 | 0 |
| L9 | 29 | 29 | 407–435 | 4 | 0 |
| L10 | 34 | 34 | 437–470 | 4 | 0 |
| L11 | 71 | 71 | 472–542 | 4 | 0 |
| L12 | 57 | **59** | 544–602 | 4 | 0 |
| L13 | 69 | 69 | 604–672 | 4 | 0 |
| L14 | 56 | 56 | 674–729 | 4 | 0 |

Span **bytes 0–729 = 730 bytes** (the fourteen lines joined by thirteen newlines); the L14-terminating
newline sits at byte 730. Chars = bytes on every line except **L12**, which is 57 chars / 59 bytes
because it contains one `∩` (U+2229, 3 bytes). No line in L1–L14 carries trailing whitespace; exactly
L2–L14 carry four leading spaces as part of the code indent.

Fidelity notes for anyone re-quoting this block:

- Dropping the `∩` on L12 (e.g. writing “listed / parity-glob”) changes both the characters and the byte
  count — it is not byte-exact.
- Collapsing the four-space indent to a tab or to two spaces changes offsets for every later line.
- L2's line ends with a lone `"` that closes only at L20; quoting L1–L14 necessarily shows an unbalanced
  quote, which is the file's real content, not a transcription error.

## 4. What L1–L14 is (and what it is not)

L1–L14 are the **command block only**: the shell/Python invocation that computes listed-vs-actual test
filenames. They are not the file's provenance header. In this file the provenance fields follow the
second command and the first output section:

| Line | Field |
|---:|---|
| L21–L22 | `Exact command 2 (forbidden wording check):` + the `grep -niE 'approximate[[:space:]]+parity' PARITY.md` line |
| L23 | `Tool version: Python 3.11.2 (.venv/bin/python); grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| L24 | `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| L25 | `UTC timestamp: 2026-12-16T18:45:12Z` |

So the tool/host/UTC header **does** exist in the file (L23–L25), just below the quoted window.

## 5. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `plans/work-p5-c15-evidence-facts-ar-s26.md:12–14` | 2,342 bytes, 41 lines, SHA-256 `5d62a968…f3df` | ✅ identical |
| `plans/work-p5-c15-header-check-an-s26.md` and `plans/work-p5-c15-header-lines-ah-s26.md` | quote L1–L5, 198 B | ✅ their block equals the live L1–L5 byte-for-byte |
| `plans/work-p5-evidence-index-stale-rows-verify-s24.md:27` | 2,342 B, tracked; L33 `SET EQUALITY: PASS`, L34 `Exit code 1: 0` | ✅ |
| `plans/work-p5-evidence-map-s26.md:56` | 2,342 B; `5d62a9689d47` | ✅ |
| `plans/work-p5-exit-path-s26.md:91` / `plans/work-p5-exit-table-s26.md:81` | 2,342 B; note that INDEX row 15 is stale (“says header incomplete; header is complete”) | ✅ confirmed: L23–L25 carry tool/host/UTC |
| `phase5-results/INDEX.md:25` (row 15) | `PRESENT, INCOMPLETE HEADER`; “Untracked”; “Missing tool version/host/UTC header” | ⚠️ **stale on two counts** at live HEAD: the path is **tracked** (clean, added by `dfdef82`) and the header fields exist at **L23–L25**. The row's other requirement (both-direction comm output + forbidden-wording grep) is satisfied by L27–L33 and L36–L38 |
| `plans/work-p5-phase5-final-report-draft-s24.md:50` | “PASS (header incomplete) … add header (host/UTC/tools)” | ⚠️ historical — the header was added later; L23–L25 now exist |

## 6. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `cat -n`, `cmp`, `grep -n`,
  `git ls-files --error-unmatch`, `git status --porcelain`, `git rev-parse HEAD:<path>`, `git log -1`,
  plus independent `hashlib` re-hashing, byte splitting, offset arithmetic and codepoint census with
  `.venv/bin/python`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the
  live L1–L14 (730 bytes, including the `∩` and the four-space indents); it was not retyped from memory.
- No test, build, benchmark or gate was run; the set-equality and grep commands recorded in the file
  were **not** re-executed, so the verdict they record is quoted, not reproduced.

Only `plans/work-p5-c15-header-exact-au-s26.md` was written. No source, plan, review, decision or
evidence file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c15-header-exact-au-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T17:11Z; sizes, hashes, offsets and Git states are capture-time.*