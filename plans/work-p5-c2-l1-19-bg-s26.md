# P5-C2-L1-19-BG-S26 — L1–L19 of `c2-byte-parity-final-s24.txt`, verbatim

**Task:** quote lines 1–19 verbatim of `c2-byte-parity-final-s24.txt`.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence
file was edited; no Git-mutating command; no benchmark, build or test; no network call.
**Capture:** **2026-12-17T17:42Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The assigned name `c2-byte-parity-final-s24.txt` has **no root-level file**; the single file in the tree
with that basename is `phase5-results/c2-byte-parity-final-s24.txt`, the canonical C2 evidence file cited
by prior reports (`plans/work-p5-c2-evidence-exit-lines-ao-s26.md`,
`plans/work-p5-c2-l101-129-bf-s26.md`). The match is unique, so this report quotes that file and names the
full path in every table. No file was created, moved or renamed.

## 1. File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| Size | **7,551 bytes** |
| Lines | **148** (148 LF, 0 CR, final `\n` present) |
| SHA-256 | **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`** |
| MD5 | `0be6a5df7689bc07d6116e3540d03977` |
| Git | tracked, clean (`git status --porcelain` empty for the path); single add `dfdef82` (2026-12-17T08:28:07Z) |
| HEAD blob | **`bf78e7d409387e350768268e9ac3d8dbc4a811c3`** |
| birth / mtime / mode | `2026-12-17 07:52:13.274196044Z` / `2026-12-17 07:52:13.275746618Z` / `644` |
| Non-ASCII | exactly **1** × `—` U+2014, on L1 (inside this window) |

Written at **07:52:13Z**, i.e. after the final-s24 freeze (07:51:12Z), so there is **no manifest entry and
no snapshot-tree copy** for this `-final-s24` file — the frozen snapshot overlaps it only in name (it
references `source-snapshot-final-s24` as the snapshot it was captured against).

## 2. L1–L19, verbatim (byte-exact block)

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
```

Line map: L1 criterion title · L2–L4 repo/branch/HEAD · L5–L6 host/OS · L7 capture UTC · L8–L14 frozen
snapshot block (id, manifest sha, matches flag, identity digest, entry counts, self-verification PASS) ·
L15–L19 start of the native-extension build provenance (path, sha256, size, mtime).

## 3. Per-line measurements (L1–L19)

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

Span **bytes 0–1,158 = 1,159 bytes** (the nineteen lines joined by eighteen newlines); the
L19-terminating newline is byte 1,159. No line has leading or trailing whitespace.

Byte-exactness traps:

- **L1 is 99 bytes for 97 characters** because of one `—` (U+2014, 3 bytes); it is the file's only
  non-ASCII code point. L1 also nests parentheses: `(cargo test --locked --test byte_parity)` inside the
  title, then `(FINAL FREEZE s24)`.
- **L5 preserves uname's double space** in `Fri Sep  4` (two spaces between `Sep` and `4`).
- **L10 and L12 carry full 64-hex digests** (`b3944c7e…435808`, `faa149c6…802e88`); abbreviating them is a
  citation, not a quotation.
- **L16** is the full 110-byte `.so` path ending `.cpython-311-x86_64-linux-gnu.so`.
- The `# HEAD: 64fae9b` (L4) and the snapshot/capture fields are **capture-time provenance**; the live
  worktree HEAD at this capture is `e1b9066`.

## 4. What L1–L19 is (and what it is not)

L1–L19 are the **provenance header**: criterion title, repo/branch/HEAD, host and OS, capture UTC, the
frozen-snapshot block (manifest sha, `manifest.sha256 matches: True`, identity digest, 1,542 entries /
30,602,759 bytes, self-verification PASS), and the start of the native-extension build provenance.

They are **not** the run section. The recorded `cargo test --locked --test byte_parity` output starts below
L19; the exit/verdict evidence is **L60 `exit code: 0`**, **L142** the `72 passed; 0 failed` summary,
**L147 `  run 1: exit code 0; output_bytes=3010`**, **L148 `  C2-VERDICT=PASS`** (covered by
`plans/work-p5-c2-evidence-exit-lines-ao-s26.md`). Quoting L1–L19 documents provenance and the L14
snapshot self-check; it does not re-verify the snapshot or re-run cargo.

## 5. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `plans/work-p5-c2-evidence-exit-lines-ao-s26.md` | 148 L / 7,551 B / sha `b3edf050…2a47d757`; exit L60, run line L147, verdict L148 | ✅ identical identity; the provenance header above those lines matches |
| `plans/work-p5-c2-l101-129-bf-s26.md` | 7,551 B, sha `b3edf050…`, blob `bf78e7d4…`; 29-line pass slice | ✅ same file, non-overlapping window |
| final-s24 / stable-s24 manifests | no entry for this `-final-s24` path (written 07:52:13Z, after the 07:51:12Z freeze) | ✅ no entry / no tree copy |
| `phase5-results/INDEX.md` row 2 | C2 evidence present | ✅ (rows can lag; the file is the source of truth) |

No document states a different size or hash for this path. The L10/L12 digests and L13 counts are the
file's own recorded values; they were **not** recomputed here.

## 6. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `sed -n`, `grep -n`,
  `git ls-files --error-unmatch`, `git status --porcelain`, `git rev-parse HEAD:<path>`, `git log -1`,
  plus independent `hashlib` re-hashing, byte splitting, offset arithmetic and codepoint census with
  `.venv/bin/python`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the live
  L1–L19 (1,159 bytes, including the em dash and the uname double space); it was not retyped from memory.
- No test, build, benchmark or gate was run; the snapshot self-verification and the recorded `cargo test`
  run were **not** re-executed.

Only `plans/work-p5-c2-l1-19-bg-s26.md` was written. No source, plan, review, decision or evidence file
was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c2-l1-19-bg-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T17:42Z; sizes, hashes, offsets and Git states are capture-time.*