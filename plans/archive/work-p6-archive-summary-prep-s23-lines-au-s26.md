# P6-ARCHIVE-SUMMARY-PREP-S23-LINES-AU-S26 — line count, size, SHA-256 and last 5 lines

**Task:** record the live line count, byte size and SHA-256 of
`plans/phase6-archive-summary-prep-s23.md`, and quote its last 5 lines verbatim.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence
file was edited; no Git-mutating command; no benchmark, build or test; no network call.
**Capture:** **2026-12-17T17:09Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Answer

| Fact | Live value (2026-12-17T17:09Z) |
|---|---|
| Path | `plans/phase6-archive-summary-prep-s23.md` |
| **Byte size** | **2,285** |
| **Line count** | **40** |
| **SHA-256** | **`152012a325f6510ba3f447933eca6dd9cb0807c1943ee593265742bfea2c99ee`** |
| Last 5 lines | **L36–L40** (quoted byte-exactly in §2; L36 is blank) |

Size and line count were measured three ways each and agree (`wc -c` = `stat -c %s` = `len(bytes)`;
`wc -l` = count of `\n` = `len(bytes.split(b"\n"))-1`); the SHA-256 was computed by two independent
implementations (`sha256sum` and `hashlib.sha256`). The file ends with a single `\n` and has no `\r`
(40 LF, 0 CR).

## 1. File identity

| Property | Value |
|---|---|
| Path | `plans/phase6-archive-summary-prep-s23.md` |
| Size | **2,285 bytes** |
| Lines | **40** |
| SHA-256 | **`152012a325f6510ba3f447933eca6dd9cb0807c1943ee593265742bfea2c99ee`** |
| MD5 | `368942a923b05e9326ff49463c76ecd5` |
| Git | tracked, clean (`git status --porcelain` empty for the path); last commit `dfdef82` (2026-12-17T08:28:07Z) |
| HEAD blob | **`5ea43715f689357b783018176a02e91715b4bc31`** |
| birth / mtime / mode | `2026-12-17 03:29:23.722049038Z` / `2026-12-17 04:06:00.868153806Z` / `644` |

Birth 03:29:23Z and mtime 04:06:00Z differ, matching the file's own title “session 23, **revised**”:
it was created and later revised in place. The working-tree bytes hash to the same blob as HEAD, so the
measured content is the committed content.

## 2. Last 5 lines (L36–L40, byte-exact)

Line map: **L36 blank (0 B)** · L37–L40 the four prose lines of §1. The block below is the file's final
five lines exactly as stored, including the empty L36.

```

`plans/archive/CONSOLIDATION-SUMMARY.md` (42 lines, untracked) catalogues 11 planned migration rows
(C1/C2/C3/C4), the Flag 4 flat-path rename and the disjoint-file rule. It is a **planned** record,
not an execution log: no row is evidence that a move happened. Its rows must be preserved, and each
one's actual disposition recorded (done / not done / blocked / superseded), never silently upgraded.
```

| Line | Chars | Bytes | Byte offsets (0-based) | Trailing spaces |
|---:|---:|---:|---|---:|
| L36 | 0 | 0 | 1,884 (empty) | 0 |
| L37 | 99 | 99 | 1,885–1,983 | 0 |
| L38 | 98 | 98 | 1,985–2,082 | 0 |
| L39 | 99 | 99 | 2,084–2,182 | 0 |
| L40 | 100 | 100 | 2,184–2,283 | 0 |

Tail span **1,884–2,283 = 400 bytes**; the file's final `\n` sits at 2,284, so the last five lines plus
the terminating newline are the file's final 401 of 2,285 bytes.

Byte-exactness notes:

- The tail is **pure ASCII**, so chars = bytes on every line and no codepoint expansion applies here;
  dropping the empty L36 would still lose one line of the five-line window.
- No tail line has leading or trailing whitespace.
- The wording matters: L37 says the summary stub is “(42 lines, untracked)” and L40 says rows are
  “never silently upgraded”; both are the draft's own claims about *another* file, not measurements
  made by this report.
- The whole file is not ASCII (it contains 2 `—` U+2014, 3 `–` U+2013, 8 `§` U+00A7 and 1 `·` U+00B7),
  but none of those appears in the quoted tail.

## 3. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `plans/work-p6-archive-prep-candidates-au-s26.md:25,34` | 2,285 B, 40 lines, SHA-256 `152012a3…9ee`, tracked | ✅ identical figures |
| `plans/work-p6-archive-prep-lines-ar-s26.md:15,21` | names this file (2,285 B / 40 L) as the closest existing plan to the absent `plans/phase6-archive-prep.md` | ✅ consistent |
| `plans/work-phase6-plan-gap-check-s23.md:6,283` | cites this prep as a review source (“Live tree reality”) | ✅ path exists, 40 lines |
| `phase5-results/source-snapshot-final-s24/manifest.json` (1,542 entries) and `source-snapshot-s24/manifest.json` (691 entries) | both list `plans/phase6-archive-summary-prep-s23.md`, size 2,285, sha `152012a325f6…`, origin `untracked` | ✅; the final-s24 tree copy is **byte-identical** (`cmp`) |
| `plans/archive/CONSOLIDATION-SUMMARY.md` (the object of the quoted tail) | live: **42 lines**, 2,453 B, **tracked**, clean, added by `dfdef82` | ⚠️ the tail's parenthetical “(42 lines, **untracked**)” matches the line count but **not** the live tracking state — at the time of writing (04:06Z) the stub was untracked and it was committed later at 08:28Z. Not a defect in the 40-line prep's own metrics; recorded so no reader mistakes the parenthetical for live state |

No document states a different size, hash or line count for `plans/phase6-archive-summary-prep-s23.md`.

## 4. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `sed -n`, `grep -n`, `cmp`,
  `git ls-files --error-unmatch`, `git status --porcelain`, `git rev-parse HEAD:<path>`, `git log -1`,
  plus independent `hashlib` re-hashing, byte splitting, offset arithmetic and codepoint census with
  `.venv/bin/python`.
- The quoted tail was extracted from the file's own bytes and checked for exact string equality with
  the five-line block above (including the empty L36); it was not retyped from memory.
- No test, build, benchmark or gate was run; no external archive or backup was consulted.

Only `plans/work-p6-archive-summary-prep-s23-lines-au-s26.md` was written. No source, plan, review,
decision or evidence file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p6-archive-summary-prep-s23-lines-au-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T17:09Z; sizes, hashes, offsets and Git states are capture-time.*