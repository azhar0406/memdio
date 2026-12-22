# P5-C3-L1-10-BZ-S26 — L1–10 of `c3-native-python-byte-parity-final-s24.txt`, verbatim

**Task:** quote lines 1–10 verbatim of `c3-native-python-byte-parity-final-s24.txt` — the title and header block down
to the snapshot manifest digest.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence file was
edited; no Git-mutating command; no benchmark, build or test; no network call, and **no pytest run** — the
native-parity test was not re-executed.
**Capture:** **2026-12-17T18:58Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The assigned basename resolves to exactly one path,
**`phase5-results/c3-native-python-byte-parity-final-s24.txt`** (the criterion-3 final-freeze record). The file has
**no snapshot tree copy and no manifest entry in either snapshot** (stable-s24, 691 entries, captured
`2026-12-17T04:34:00Z`; final-s24, 1,542 entries, captured `2026-12-17T07:51:12Z`): it was born at
**07:52:14.895Z**, about 62 seconds after the final freeze it names on L8–L14. That is expected, not a defect, and
matches `plans/work-p5-c123-recheck-s26.md:36` (5,516 B / `7dbc44e7…` / "post-snapshot evidence, not a manifest
entry").

Two **different** files share the stem and must not be substituted: `c3-native-python-byte-parity.txt`
(71 lines / 4,562 B, with three snapshot copies) and `c3-native-python-byte-parity-s24.txt` (30 lines / 2,919 B).
No file was created, moved or renamed.

## 1. File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| Size | **5,516 bytes** |
| Lines | **73** (73 LF, 0 CR, final `\n` present — `split(b"\n")` gives 74 parts with an empty tail) |
| SHA-256 | **`7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`** |
| MD5 | `1af5cd8a9b120ced37d4ce5dde9810a1` |
| Git | tracked, clean (`git status --porcelain` empty for the path); single add `dfdef82` (2026-12-17T08:28:07Z) |
| HEAD blob | `c26f0384ac698f46b40b2020ae26d190a78fc58f` |
| birth / mtime / mode | `2026-12-17 07:52:14.895196122Z` / `2026-12-17 07:52:14.896806238Z` / `644` |
| Tabs / CR | 0 / 0 |
| Non-ASCII (whole file) | **exactly 1** code point: one `—` U+2014 on **L1** — inside this window, and the only reason any line here has chars ≠ bytes |
| Empty lines | **two**, at L65 and L69 — both far outside the window |

## 2. L1–10, verbatim (byte-exact block)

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
```

Line map — the window is the **title plus the run header and the first two sub-fields of the snapshot block**:

- **L1** the criterion title: `# CRITERION 3 — …` with an em dash, slash-separated subject names and a
  `(FINAL FREEZE s24)` suffix. It is the only line in the file without a `Key: value` shape.
- **L2** `# Repo: /home/node/work/memdio` — the absolute repository root.
- **L3** `# Branch: phase5-parity`.
- **L4** `# HEAD: <40-hex> (64fae9b)` — the capture-time commit in **both** long and short form on one line.
- **L5** `# Host: ` followed by the 110-character `uname -a` string: host token, kernel `7.0.0-38-generic`, the
  mid-line `#38-Ubuntu` build tag, `PREEMPT_DYNAMIC`, a **double space** in `Fri Sep  4`, and the trailing
  `x86_64 GNU/Linux`.
- **L6** `# OS: Debian GNU/Linux 12 (bookworm)`.
- **L7** `# UTC evidence header captured: 2026-12-17T07:52:14Z` — the stamp, to the second.
- **L8** `# Frozen snapshot: phase5-results/source-snapshot-final-s24` — the snapshot directory name.
- **L9** `#   snapshot_id: p5-final-s24-20261217T075112Z-faa149c6` — first sub-field, **three-space** indent.
- **L10** `#   manifest.json sha256: b3944c7e…435808` — second sub-field, same indent; the 64-hex digest.

The window ends **mid-block**: L11 continues the same three-space sub-block as
`#   manifest.sha256 matches: True`, L12–L13 carry the `identity_digest` and entry counts, L14 the snapshot
self-verification result. Everything from L15 down is the native-extension provenance and then the run record
(`RUN 1` at L55, `11 passed in 1.29s` at L68, `output_bytes=793` at L72, `C3-VERDICT=PASS` at L73).

## 3. Per-line measurements (L1–L10)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L1 | 94 | 96 | 0–95 | 0 | 0 |
| L2 | 30 | 30 | 97–126 | 0 | 0 |
| L3 | 23 | 23 | 128–150 | 0 | 0 |
| L4 | 58 | 58 | 152–209 | 0 | 0 |
| L5 | 118 | 118 | 211–328 | 0 | 0 |
| L6 | 36 | 36 | 330–365 | 0 | 0 |
| L7 | 52 | 52 | 367–418 | 0 | 0 |
| L8 | 59 | 59 | 420–478 | 0 | 0 |
| L9 | 55 | 55 | 480–534 | 0 | 0 |
| L10 | 90 | 90 | 536–625 | 0 | 0 |

Span **bytes 0–625 = 626 bytes** (the ten lines joined by nine newlines); the L10-terminating newline is byte
**626**, and L11 begins at byte **627**. The window is **617 content bytes + 9 newline bytes = 626
bytes**, but only **615 characters**, because L1's em dash costs two bytes for one character — every other
line in the window is pure ASCII, so chars = bytes on all of them. **No line in the window is empty**, **no line has
trailing whitespace**, and the indentation changes exactly once: L1–L8 start at column 0, L9–L10 carry three spaces.

## 4. Byte-exactness traps

- **L1's em dash is the only non-ASCII code point in the whole 5,516-byte file.** It is `—` U+2014 (3 UTF-8 bytes),
  so L1 is **94 characters / 96 bytes**. Substituting `-` (1 byte) or `--` (2 bytes) shortens the line, changes the
  file's byte count and moves every following offset. L1 also uses spaced slashes (` / `) between the three subject
  names and capitalises every word — that is the record's style, not emphasis to be normalised.
- **L4 states the commit twice**: the full 40-hex `64fae9be3e4e729893fcbe87dc66d3e42e71062e`, then a space, then the
  parenthesised short form `(64fae9b)`. Expanding the short form, or deleting it as redundant, breaks the line.
- **L5 is `# Host: ` (8 bytes) plus a 110-byte `uname -a` string.** The payload contains a **double space** in
  `Fri Sep  4` (day-of-month padding from the kernel), a mid-line `#` in `#38-Ubuntu` that is kernel-build content
  rather than a comment marker, and single spaces everywhere else. The c7 record carries the same payload with that
  double space collapsed to one; this file must keep both spaces, and c7 must not be "fixed" to match.
- **L7's key is three words**: `UTC evidence header captured:` — not the bare `UTC:` label the c7 record uses, and
  not `Timestamp:`. Its value has no space inside the ISO stamp.
- **The indent changes between L8 and L9.** L1–L8 use `# ` (one space) after the comment marker; L9 and L10 use
  `#   ` (three spaces) because they are sub-fields of the snapshot block. The transition is not marked by a blank
  line or a rule.
- **L9's id embeds a timestamp and a digest tail**: `p5-final-s24-20261217T075112Z-faa149c6`. The `20261217T075112Z`
  part is the freeze time `07:51:12Z` — **62 seconds before** this file was born — and the `faa149c6` tail is also
  the first eight hex characters of the `identity_digest` on L12 (outside the window). Neither part may be
  reordered or case-folded.
- **L10's key has a dot and lower-case hex label**: `manifest.json sha256:` — unlike the c6/c7 records, which write
  `Snapshot Manifest SHA256:` / `snapshot manifest sha256` style variants. The digest itself is 64 lower-case hex
  characters with no separators.
- **The window stops mid-sub-block, not at a structural boundary.** L11 (`#   manifest.sha256 matches: True`) is the
  very next line and belongs to the same block, so the quote ends between a digest and the assertion that the
  snapshot's own hash file agrees with it. Do not "complete" the block.
- **No blank lines and no trailing whitespace anywhere in the window**; the file's only two blank lines are L65 and
  L69, and every line here — including L10 — ends with exactly one `\n`, so the window's last byte is 625 and its
  newline is 626.

## 5. What the window asserts, and which parts reproduce read-only

| Claim (line) | Live read-only check |
|---|---|
| `Repo: /home/node/work/memdio`, `Branch: phase5-parity` (L2, L3) | ✅ the live worktree root is that path and `git branch --show-current` reports `phase5-parity` |
| `HEAD: 64fae9be… (64fae9b)` (L4) | ✅ the capture-time commit used by the c1, c2, c6 and c7 headers; the **live** HEAD is `e1b9066`, so this is a capture-time value, not current state |
| `Host: <uname string>` (L5) | ✅ the live `uname -a` output is **character-for-character identical** to the 110-byte payload after the 8-byte `# Host: ` prefix, including the double space in `Fri Sep  4` |
| `OS: Debian GNU/Linux 12 (bookworm)` (L6) | ✅ `/etc/os-release` gives `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"` |
| `UTC evidence header captured: 2026-12-17T07:52:14Z` (L7) | ✅ it matches the file's own birth (`07:52:14.895Z`) and mtime (`07:52:14.896Z`) to the second — the header was stamped as the record was written |
| `Frozen snapshot: phase5-results/source-snapshot-final-s24` (L8) | ✅ the directory exists and holds `manifest.json`, `manifest.sha256`, `README.md`, `git-info.txt`, `git-status-porcelain.txt`, `native/`, `tree/` and `verify_snapshot.py` |
| `snapshot_id: p5-final-s24-20261217T075112Z-faa149c6` (L9) | ✅ exactly the `snapshot_id` in the live `manifest.json`, whose `captured_at_utc` is `2026-12-17T07:51:12Z` |
| `manifest.json sha256: b3944c7e…435808` (L10) | ✅ exactly the live `sha256sum` of `phase5-results/source-snapshot-final-s24/manifest.json`, and exactly the digest that `manifest.sha256` records for `manifest.json` (the assertion on the next line, L11) |

So the whole header — revision, branch, host, OS, stamp, snapshot identity and manifest digest — still verifies
against the live tree and the snapshot on disk.

## 6. What the window is (and what it is not)

It is the **identity half** of the criterion-3 evidence: which revision, which branch, which machine, which OS,
which instant, and — through the snapshot id and manifest digest — which frozen tree the run belongs to.

It is **not** the run and not the binary. The snapshot sub-block continues at L11–L14; the native-extension
provenance (`path`, `sha256 d70bd1e9…`, `size 9188200`, `mtime_utc 07:47:33Z`, ABI, ELF build id, `dt_needed`,
81 undefined CPython symbols) is L15–L24; the toolchain and eight `build_inputs_sha256` lines are L28–L41; the
versions and command are L42–L52; and the actual pytest output (`11 passed in 1.29s`, `exit code: 0`,
`output_bytes=793`, `C3-VERDICT=PASS`) is L55–L73. The window therefore contains no command, no count, no timing
and no verdict.

Criterion 3 itself is `plans/phase5-exit-criteria.md:7`, tagged **Local-only**:
`MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` exits 0. The window binds that run to a
revision and a snapshot; it does not re-run the gate.

## 7. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c3-l1-10-bh-s26.md:17,41,63,74` | 5,516 B / 73 lines / sha `7dbc44e7…`; L9 holds the snapshot id, which matches the final manifest | ✅ identical content and identity (that report carries no offsets; this one measures them) |
| `work-p5-c3-l1-10-br-s26.md:17,41,70,84` | the same ten lines and identity | ✅ same bytes |
| `work-p5-c3-l1-10-bw-s26.md:17,41,65–66,75` | same; notes `20261217T075112Z` = `2026-12-17T07:51:12Z` with tail `faa149c6` | ✅ decoded the same way here |
| `work-p5-c3-l1-10-bl-s26.md:12,34` | same ten lines as a bare quote; whole file 5,516 B / 73 lines | ✅ |
| `work-p5-c3-l1-20-bu-s26.md`, `-bd-s26.md`, `-bk-s26.md`, `-bo-s26.md` | L1–L20 header quotes | ✅ supersets of this window; no disagreement at L1–L10 |
| `work-p5-c3-l30-54-bx-s26.md` | L30–L54 of the same file; the window's last byte is 4,228 | ✅ non-overlapping: this window ends at byte 625, L11 at 627 |
| `work-p5-c3-l55-73-bn-s26.md:83,103` | L55–L73 = 1,285 B at 4,230–5,514 | ✅ same file, far below this window |
| `review-work-p5-c3-approval-status-check-s26.md:26–27` | 5,516 B / 73 lines / sha `7dbc44e7…` / blob `c26f038…` | ✅ |
| `review-work-p5-c3-native-facts-s26.md:13` | 5,516 B, `11 passed in 1.29s`, `C3-VERDICT=PASS` | ✅ (all below this window) |
| `review-p5-c3-final-evidence-s24.md:10` | sha `7dbc44e7…`, 5,516 B, mtime 07:52:14Z | ✅ and the mtime second is what L7 stamps |
| `review-work-p5-c3-final-approval-s26.md:28` | clean, mtime `07:52:14.896Z`, last commit `dfdef82` | ✅ |
| `work-p5-c123-recheck-s26.md:36` | 5,516 B / `7dbc44e7…`; "post-snapshot evidence, not a manifest entry" | ✅ consistent with the absent manifest entry |
| `phase5-results/INDEX.md:13` (row 3) | names `c3-native-python-byte-parity.txt` (without the `-final-s24` suffix) as `PRESENT`, "Proper evidence header; must pair with c8 red leg" | ⚠️ observation only: the row's basename lacks the `-final-s24` suffix; the "proper header" and "pair with c8" statements hold for this file. No edit made |

No record states a different size, line count or hash for this path, and no prior quote of L1–L10 disagrees with the
bytes above.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `sed -n`, `grep -n`, `git status
  --porcelain`, `git rev-parse HEAD:<path>`, `git branch --show-current`, `uname -a`, `cat /etc/os-release`, plus
  `hashlib` re-hashing, byte splitting (`split(b"\n")` → 74 parts), offset arithmetic, a per-line codepoint census,
  a manifest JSON read, a `manifest.sha256` comparison, and cross-file string comparisons of the host payload
  (c3 L5[8:] vs c6 L13[27:] vs c7 L3[6:]), with `.venv/bin/python` and coreutils.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the live L1–L10
  (626 bytes, including the em dash on L1, the dual HEAD form on L4, the double space on L5 and the two
  three-space sub-fields on L9–L10); it was not retyped.
- No test, build, benchmark or gate was run; `pytest -q tests/test_native_python_byte_parity.py` was **not**
  re-executed, and no native extension was rebuilt.

Only `plans/work-p5-c3-l1-10-bz-s26.md` was written. No source, plan, review, decision or evidence file was edited;
no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c3-l1-10-bz-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T18:58Z; sizes, hashes, offsets and Git states are capture-time.*