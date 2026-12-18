# P5-C2-L1-20-BR-S26 — L1–20 of `c2-byte-parity-final-s24.txt`, verbatim

**Task:** quote lines 1–20 verbatim of `c2-byte-parity-final-s24.txt`.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence file was
edited; no Git-mutating command; no benchmark, build or test; no network call. Read-only hashing of the
installed `.so` and of the snapshot manifest was used to test the recorded provenance (§5); nothing was
rebuilt or re-run.
**Capture:** **2026-12-17T18:22Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The assigned name has no root-level file; the **unique** live match is
**`phase5-results/c2-byte-parity-final-s24.txt`** (the criterion-2 final-freeze record): `find` returns only
that one path, with **no `source-snapshot-*` tree copy and no manifest entry in either snapshot** (stable-s24
with 691 entries, final-s24 with 1,542). That is expected: the file was born at
**2026-12-17 07:52:13.274Z**, about 61 seconds *after* the final-s24 freeze it names on L8–L12
(`snapshot_id: p5-final-s24-20261217T075112Z-faa149c6`), so it post-dates the snapshot by construction and the
snapshot can only be the *base* it was captured against. `plans/work-p5-c123-recheck-s26.md:12` lists it at
7,551 B / `b3edf050…7d757`. No file was created, moved or renamed.

## 1. File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| Size | **7,551 bytes** |
| Lines | **148** (148 LF, 0 CR, final `\n` present — `split(b"\n")` gives 149 parts with an empty tail) |
| SHA-256 | **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`** |
| MD5 | `0be6a5df7689bc07d6116e3540d03977` |
| Git | tracked, clean (`git status --porcelain` empty for the path); single add `dfdef82` (2026-12-17T08:28:07Z) |
| HEAD blob | `bf78e7d409387e350768268e9ac3d8dbc4a811c3` |
| birth / mtime / mode | `2026-12-17 07:52:13.274196044Z` / `2026-12-17 07:52:13.275746618Z` / `644` |
| Tabs / CR | 0 / 0 |
| Non-ASCII (whole file) | exactly **1** code point: one `—` U+2014 on **L1** — and it is *inside* this window |
| Non-ASCII in L1–L20 | **1** (that same U+2014); L2–L20 are pure ASCII |

Because the file's only non-ASCII byte sits on L1, this is one of the few windows in which a **chars ≠ bytes**
row appears: L1 is 97 characters and 99 bytes, and every other line of the window has chars = bytes.

## 2. L1–20, verbatim (byte-exact block)

```
# CRITERION 2 — RUST BYTE-PARITY TEST (cargo test --locked --test byte_parity) (FINAL FREEZE s24)
# Repo: /home/node/work/memdio
# Branch: phase5-parity
# HEAD: 64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)
# Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux
# OS: Debian GNU/Linux 12 (bookworm)
# UTC evidence header captured: 2026-12-17T07:52:13Z
# Frozen snapshot: phase5-results/source-snapshot-final-s24
#   snapshot_id: p5-final-s24-20261217T075112Z-faa149c6
#   manifest.json sha256: b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808
#   manifest.sha256 matches: True
#   identity_digest: faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88
#   entries: 1542 (527 tracked, 1014 untracked, 1 native .so), total_bytes=30602759
#   snapshot self-verification: RESULT: PASS
# Native extension / build provenance:
#   path: .venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so
#   sha256: d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5
#   size: 9188200
#   mtime_utc: 2026-12-17T07:47:33Z
#   abi: cpython-311-x86_64-linux-gnu (Python 3.11.2, EXT_SUFFIX=.cpython-311-x86_64-linux-gnu.so; CPython 3.11 extension module (cdylib); CPython symbols left undefined and resolved at dlopen)
```

Line map — the window is the **provenance header** of the C2 record, and it stops in the middle of the
native-extension block:

- **L1** criterion title (carries the file's only em dash and two parenthetical groups).
- **L2–L4** repo, branch and the **capture-time** HEAD `64fae9be…` / `(64fae9b)`.
- **L5–L6** `uname` host line and OS line.
- **L7** the header's own UTC capture stamp `2026-12-17T07:52:13Z` — the same second as the file's mtime.
- **L8–L14** the frozen-snapshot block: snapshot directory, `snapshot_id`, `manifest.json sha256`,
  `manifest.sha256 matches: True`, `identity_digest`, entry counts/`total_bytes`, and
  `snapshot self-verification: RESULT: PASS`.
- **L15–L20** the head of the native-extension / build provenance: the section label, the installed `.so`
  path, its `sha256`, its `size`, its `mtime_utc`, and (L20) its `abi` description. The block **continues at
  L21** with `#   elf_file: …`, so L20 is not the end of a section.

## 3. Per-line measurements (L1–L20)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L1 | 97 | **99** | 0–98 | 0 | 0 |
| L2 | 30 | 30 | 100–129 | 0 | 0 |
| L3 | 23 | 23 | 131–153 | 0 | 0 |
| L4 | 58 | 58 | 155–212 | 0 | 0 |
| L5 | 118 | 118 | 214–331 | 0 | 0 |
| L6 | 36 | 36 | 333–368 | 0 | 0 |
| L7 | 52 | 52 | 370–421 | 0 | 0 |
| L8 | 59 | 59 | 423–481 | 0 | 0 |
| L9 | 55 | 55 | 483–537 | 0 | 0 |
| L10 | 90 | 90 | 539–628 | 0 | 0 |
| L11 | 33 | 33 | 630–662 | 0 | 0 |
| L12 | 85 | 85 | 664–748 | 0 | 0 |
| L13 | 83 | 83 | 750–832 | 0 | 0 |
| L14 | 44 | 44 | 834–877 | 0 | 0 |
| L15 | 38 | 38 | 879–916 | 0 | 0 |
| L16 | 110 | 110 | 918–1,027 | 0 | 0 |
| L17 | 76 | 76 | 1,029–1,104 | 0 | 0 |
| L18 | 17 | 17 | 1,106–1,122 | 0 | 0 |
| L19 | 35 | 35 | 1,124–1,158 | 0 | 0 |
| L20 | 193 | 193 | 1,160–1,352 | 0 | 0 |

Span **bytes 0–1,352 = 1,353 bytes** (the twenty lines joined by nineteen newlines); the L20-terminating
newline is byte **1,353**. The window is **1,334 content bytes + 19 newline bytes = 1,353 bytes**, and
**1,332 characters + 19 newlines = 1,351 characters** (two fewer than the bytes, because of the
three-byte em dash on L1). **No line is empty**, none is whitespace-only, **no line has leading or trailing
whitespace** (every line starts at column 0 with `#`), and indentation is entirely internal — two spaces after
`#` for sub-fields (L9–L14, L16–L20), four for the deeper `#     …` fields further down the file (L34–L41,
outside this window).

## 4. Byte-exactness traps

- **L1 is the only line where chars ≠ bytes** (97 vs 99): the em dash `—` U+2014 costs 3 bytes. It is also the
  only non-ASCII code point anywhere in the file. Replacing it with `-` or `–` changes the length and the bytes.
- **L1's title names the criterion command without its `cd`**: it says `(cargo test --locked --test byte_parity)`,
  while the criterion line (`plans/phase5-exit-criteria.md:6`) and the file's own command restatement on L51 both
  read `cd memdio-rs && cargo test --locked --test byte_parity`. The window's title is a short form — quoting it
  must not "complete" it, and the L1/L51 difference must not be reconciled.
- **L5 contains a `#` in the middle of the line**: `7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4
  09:10:14 UTC 2026 x86_64 GNU/Linux`. The `#38` is part of the kernel build token, **not** a comment marker —
  the line's comment marker is only the leading `# `. L5 also preserves uname's **double space** in
  `Fri Sep  4`, and it names the host as `a7yr9xquq7` (that string is quoted evidence; the instance itself was
  not contacted or touched).
- **L10 and L12 carry full 64-hex digests** (`b3944c7e…435808`, `faa149c6…802e88`); **L4** carries a full 40-hex
  commit plus its 7-char short form. Abbreviating any of them is a *citation* convention, not a quotation.
- **L11 and L14 use capitalised verdict words**: `manifest.sha256 matches: True` (Python-style `True`) and
  `snapshot self-verification: RESULT: PASS` (upper-case `PASS`). Lower-casing either misquotes the record.
- **L18 has no separators or units**: `#   size: 9188200`. Adding commas (`9,188,200`) or `B` changes the bytes;
  the value is bytes.
- **L20 is the longest line of the window (193 B)** and is dense with punctuation: `Python 3.11.2` followed by
  `EXT_SUFFIX=.cpython-311-x86_64-linux-gnu.so` (glued with `=`), two semicolons, and nested parentheses
  (`(Python 3.11.2, … (cdylib); CPython symbols left undefined and resolved at dlopen)`). It is not wrapped in
  the file.
- **L16's path is relative**: `.venv/lib/python3.11/site-packages/…` with no leading `/` and no `~`; the
  `cpython-311-x86_64-linux-gnu.so` suffix repeats the ABI tokens used on L20.
- **L8 names the snapshot directory, not a copy of this file**: `# Frozen snapshot: phase5-results/source-snapshot-final-s24`
  is the base tree this record was captured against; this file has no copy inside it (§0).
- **L4's `HEAD: 64fae9be…` is capture-time provenance**: the live worktree HEAD at this capture is `e1b9066`.
  The two differ by design and a quote must not substitute the live value.
- **The window starts at file byte 0 but ends mid-block**: L20 (`abi:`) is followed by L21 (`elf_file:`). Do not
  present L20 as the end of the provenance section.

## 5. The recorded provenance reproduces against live state

The header is not decorative: four of its claims can be checked read-only without re-running anything, and all
four hold at capture time.

| Recorded on | Claim | Live check |
|---|---|---|
| L10 | `manifest.json sha256: b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` | ✅ `sha256sum phase5-results/source-snapshot-final-s24/manifest.json` returns exactly that digest |
| L12 | `identity_digest: faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88` | ✅ equals the live manifest's own `identity_digest` field |
| L13 | `entries: 1542 (527 tracked, 1014 untracked, 1 native .so)` | ✅ the live manifest has **1,542** `files` entries (the 527/1,014/1 split and `total_bytes=30602759` were not recomputed) |
| L16–L19 | `.so` path, `sha256 d70bd1e9…bfd6a5`, `size 9188200`, `mtime_utc 2026-12-17T07:47:33Z` | ✅ the `.so` exists at that path with **size 9,188,200**, **sha256 `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5`** and **mtime `2026-12-17 07:47:33.473Z`** (truncated to seconds = L19's value) |

L11 (`matches: True`) and L14 (`RESULT: PASS`) are the file's recorded verdicts on that self-check; the
manifest digest above is consistent with them, but the self-verification routine itself was **not** re-run.
Nothing was compiled, hashed against a rebuilt artifact, or executed.

## 6. What the window is (and what it is not)

It is the **provenance header** of the C2 evidence: which criterion, which repository/branch/commit, which host
and OS, when the header was captured, which frozen snapshot it was captured against (with the snapshot's
manifest digest, identity digest, entry count and self-verification result), and which installed native
extension the run used (path, hash, size, mtime, ABI).

It is **not** the run. The recorded execution begins at **L54 `RUN 1`** (L55 `command:`, L56 `cwd:`, L57
`env_extra:`, L58–L59 the UTC start/end stamps `07:52:11Z`/`07:52:13Z`, L60 `exit code: 0`), the merged
`stdout+stderr` follows from L61, and the verdict lines are **L142** (`test result: ok. 72 passed; 0 failed; …`),
**L147** (`  run 1: exit code 0; output_bytes=3010`) and **L148** (`  C2-VERDICT=PASS`). None of those lines is
in this window, so this report verifies *provenance text only* — it is not a re-check of the 72 passing tests.

It is also **not** the versions block (L42 `# Versions:` through L49 `pytest`) nor the `build_inputs_sha256`
table (L33–L41); the window ends 22 lines before the `#`/80-`=` divider (L52/L53) that precedes `RUN 1`.

Criterion 2 itself is `plans/phase5-exit-criteria.md:6`, tagged **Local-only**, proof
`(cd memdio-rs && cargo test --locked --test byte_parity)` exits 0 — matching L51 and, in shortened form, L1.

## 7. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c2-l1-20-bk-s26.md` | the same 20 lines in a `text` fence | ✅ byte-for-byte the same content (that report carries no identity table; this one measures it) |
| `work-p5-c2-l1-19-bg-s26.md` | L1–L19, 1,159 bytes at 0–1,158; L1 97 ch / 99 B; `Fri Sep  4` double space; HEAD/snapshot fields are capture-time | ✅ identical; its 19 rows agree with rows 1–19 here, and this window simply adds **L20** (193 B) |
| `work-p5-c2-l1-10-bl-s26.md` | L1–L10 quote | ✅ same first ten lines |
| `plans/work-p5-c2-evidence-exit-lines-ao-s26.md` | 148 L / 7,551 B / sha `b3edf050…`; exits at L60, run line L147, verdict L148 | ✅ identity matches; live L54/L60/L142/L147/L148 confirm the line assignments |
| `review-work-p5-c2-final-evidence-s26.md:11` | 7,551 B / 148 lines / sha `b3edf050…7d757`, tracked-clean | ✅ |
| `review-work-p5-c2-final-evidence-check-s26.md:8` | same size/lines/sha, one trailing LF, no CRLF | ✅ (148 LF, 0 CR) |
| `review-work-p5-c2-evidence-size-check-s26.md:8` | 7,551 B / 148 lines / same sha / last commit `dfdef82` | ✅ |
| `review-work-p5-c2-hash-s26.md:17–18` | live size is 7,551 B, not 7,521; recorded sha is correct | ✅ 7,551 B confirmed |
| `review-work-p5-c2-parity-facts-s26.md:51–52` | 7,551 B / 148 lines / same sha | ✅ |
| `review-work-p5-c2-prefinal-shas-s26.md:11` | 7,551 B / 148 lines / same sha | ✅ |
| `review-work-p5-c2-unpinned-s26.md:12–13` | 7,551 B, same sha, tracked and clean | ✅ |
| `review-work-p5-c123-recheck-s26.md:12` | 7,551 B / `b3edf050…7d757` | ✅ |
| both snapshot manifests (691 / 1,542) | no entry for this `-final-s24` path | ✅ absent, consistent with the 07:52:13.274Z birth |
| `phase5-results/INDEX.md:12` (row 2) | names `c2-byte_parity-{ubuntu,macos}.txt` (2) + `ci/<run-id>/byte_parity-{os}.log`, `PRESENT (ubuntu)`, macOS `PENDING`, "Ubuntu file has proper evidence header" | ⚠️ observation only: the row spells the basename with an **underscore** (`c2-byte_parity-…`) and lists an ubuntu/macOS **pair**, i.e. it describes an older CI-oriented artifact; it does not name this `-final-s24.txt` file (INDEX rows are known-stale elsewhere). No edit made |

No record states a different size, hash or line count for this path.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `find`, `sed -n`, `cat -A`, `awk`,
  `grep -n`, `git status --porcelain`, `git rev-parse HEAD:<path>`, `git ls-files --error-unmatch`,
  `git log -1`, plus `hashlib` re-hashing, byte splitting (`split(b"\n")` → 149 parts), offset arithmetic, a
  per-line codepoint census, a JSON manifest lookup and read-only `sha256sum`/`stat` of the installed `.so`,
  all with `.venv/bin/python` and coreutils.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the live
  L1–L20 (1,353 bytes, including the em dash on L1, the mid-line `#38` and double space on L5, both 64-hex
  digests, the bare `size: 9188200` and the 193-byte `abi` line); it was not retyped.
- No test, build, benchmark or gate was run; the recorded `cargo test --locked --test byte_parity` (72 passed)
  and the snapshot self-verification were **not** re-executed. No `.so` was loaded or rebuilt.

Only `plans/work-p5-c2-l1-20-br-s26.md` was written. No source, plan, review, decision or evidence file was
edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c2-l1-20-br-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T18:22Z; sizes, hashes, offsets and Git states are capture-time.*