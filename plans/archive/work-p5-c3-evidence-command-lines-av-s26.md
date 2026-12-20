# P5-C3-EVIDENCE-COMMAND-LINES-AV-S26 — L1–L20 of `c3-native-python-byte-parity-final-s24.txt`, verbatim

**Task:** quote lines 1–20 verbatim of
`phase5-results/c3-native-python-byte-parity-final-s24.txt`.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence
file was edited; no Git-mutating command; no benchmark, build or test; no network call.
**Capture:** **2026-12-17T17:13Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 1. File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| Size | **5,516 bytes** |
| Lines | **73** (final `\n` present; 73 LF, 0 CR) |
| SHA-256 | **`7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`** |
| MD5 | `1af5cd8a9b120ced37d4ce5dde9810a1` |
| Git | tracked, clean (`git status --porcelain` empty for the path); last commit `dfdef82` (2026-12-17T08:28:07Z) |
| HEAD blob | **`c26f0384ac698f46b40b2020ae26d190a78fc58f`** |
| birth / mtime / mode | `2026-12-17 07:52:14.895196122Z` / `2026-12-17 07:52:14.896806238Z` / `644` |

The file was written at 07:52:14Z, i.e. **after** the `p5-final-s24` snapshot was created (07:51:12Z), so
neither snapshot contains it: the final-s24 manifest (1,542 entries) and the stable-s24 manifest
(691 entries) have **no entry**, and there is **no snapshot-tree copy** (matches
`plans/work-p5-c3-snapshot-copies-s-s26.md:38`: “0 snapshot copies” of this `-final-s24` file). Its two
older siblings (`…-s24.txt` 2,919 B and the plain 4,562 B file) are the versions preserved in snapshots.

## 2. L1–L20, verbatim (byte-exact block)

The block below is the file's first twenty lines exactly as stored.

```
# CRITERION 3 — NATIVE-REQUIRED PYTHON BYTE-PARITY / AUTHORITY / ECC PYTEST (FINAL FREEZE s24)
# Repo: /home/node/work/memdio
# Branch: phase5-parity
# HEAD: 64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)
# Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux
# OS: Debian GNU/Linux 12 (bookworm)
# UTC evidence header captured: 2026-12-17T07:52:14Z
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

## 3. Per-line measurements (L1–L20)

| Line | Chars | Bytes | Byte offsets (0-based) | Trailing spaces |
|---:|---:|---:|---|---:|
| L1 | 94 | **96** | 0–95 | 0 |
| L2 | 30 | 30 | 97–126 | 0 |
| L3 | 23 | 23 | 128–150 | 0 |
| L4 | 58 | 58 | 152–209 | 0 |
| L5 | 118 | 118 | 211–328 | 0 |
| L6 | 36 | 36 | 330–365 | 0 |
| L7 | 52 | 52 | 367–418 | 0 |
| L8 | 59 | 59 | 420–478 | 0 |
| L9 | 55 | 55 | 480–534 | 0 |
| L10 | 90 | 90 | 536–625 | 0 |
| L11 | 33 | 33 | 627–659 | 0 |
| L12 | 85 | 85 | 661–745 | 0 |
| L13 | 83 | 83 | 747–829 | 0 |
| L14 | 44 | 44 | 831–874 | 0 |
| L15 | 38 | 38 | 876–913 | 0 |
| L16 | 110 | 110 | 915–1,024 | 0 |
| L17 | 76 | 76 | 1,026–1,101 | 0 |
| L18 | 17 | 17 | 1,103–1,119 | 0 |
| L19 | 35 | 35 | 1,121–1,155 | 0 |
| L20 | 193 | 193 | 1,157–1,349 | 0 |

Span **bytes 0–1,349 = 1,350 bytes** (the twenty lines joined by nineteen newlines); the L20-terminating
newline sits at byte 1,350. No line has leading or trailing whitespace.

Byte-exactness notes:

- **L1** is 96 bytes for 94 characters because it contains one em dash `—` (U+2014, 3 bytes). It is also
  the file's only non-ASCII code point.
- **L5** preserves uname's double space in `Fri Sep  4` (two spaces between `Sep` and `4`). Normalising
  it to one space keeps the line readable but is no longer byte-exact.
- **L10/L12** carry full 64-hex manifest and identity digests; shortening them (as in
  `b3944c7e…`/`faa149c6…`) is a citation, not a quotation.
- The em dash and the double space are the only two places in this window where a careless retype
  silently changes the byte count.

## 4. What L1–L20 is (and what it is not)

L1–L20 are the **provenance header**: criterion title (L1), repo/branch/HEAD (L2–L4), host and OS
(L5–L6), capture UTC (L7), frozen-snapshot provenance (L8–L13, including `manifest.json sha256`,
`manifest.sha256 matches: True`, `identity_digest`, 1,542 entries / 30,602,759 bytes), the snapshot
self-verification result (L14), and the start of the native-extension build provenance (L15–L20: path,
sha256 `d70bd1e9…`, size 9,188,200 B, mtime, ABI line).

They are **not** the command/exit section. In this 73-line file the run’s command and its results appear
further down, and the exit/verdict evidence is:

| Line | Content (context only — not part of the quoted window) |
|---:|---|
| L61 | `exit code: 0` |
| L72 | `  run 1: exit code 0; output_bytes=793` |
| L73 | `  C3-VERDICT=PASS` |

So quoting L1–L20 documents the file’s provenance (and its snapshot self-check at L14), not a re-run of
the byte-parity test.

## 5. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `plans/work-p5-c3-snapshot-copies-s-s26.md:13,34,38` | 5,516 B, SHA-256 `7dbc44e7…6ce75`; 0 snapshot copies; older versions 2,919 B / 4,562 B | ✅ identical; no manifest entry and no tree copy exist for the `-final-s24` file |
| `plans/review-work-p5-c123-recheck-s26.md:12` | c3 final file 5,516 B `7dbc44e7…6ce75` | ✅ |
| `plans/work-p5-evidence-map-s26.md:44` | 5,516 B; `7dbc44e7dc1d`; **APPROVED**, bound (path, size, hash named) | ✅ |
| `plans/work-p5-phase5-final-report-draft-s24.md:38` | “11 passed, exit 0, C3-VERDICT=PASS” | ✅ consistent with L72–L73 (quoted only as context here) |
| `plans/work-p5-c6-evidence-command-lines-av-s26.md` | sibling AV report (lines 1–24 of the C6 file) using the same layout | ✅ same method, independent file |

No document states a different size or hash for this path. Note that the header’s own `HEAD 64fae9b`
(L4) and the snapshot fields are **capture-time provenance**; the live worktree HEAD is `e1b9066`.

## 6. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `sed -n`, `cat -n`, `grep -n`,
  `git ls-files --error-unmatch`, `git status --porcelain`, `git rev-parse HEAD:<path>`, `git log -1`,
  plus independent `hashlib` re-hashing, byte splitting, offset arithmetic and codepoint census with
  `.venv/bin/python`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the
  live L1–L20 (1,350 bytes, including the em dash and the uname double space).
- No test, build, benchmark or gate was run; the recorded `cargo`/`pytest` run and its exit 0 were **not**
  re-executed, and no snapshot was re-verified.

Only `plans/work-p5-c3-evidence-command-lines-av-s26.md` was written. No source, plan, review, decision or
evidence file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c3-evidence-command-lines-av-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T17:13Z; sizes, hashes, offsets and Git states are capture-time.*