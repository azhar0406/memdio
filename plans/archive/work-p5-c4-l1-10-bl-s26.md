# P5-C4-L1-10-BL-S26 — L1–L10 of both C4 evidence files, verbatim

**Task:** quote lines 1–10 verbatim of both C4 evidence files.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence
file was edited; no Git-mutating command; no benchmark, build or test; no network call.
**Capture:** **2026-12-17T18:01Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

"Both C4 evidence files" are the two canonical codec-matrix legs, and both live under `phase5-results/`
(neither basename exists at the repository root):

| Leg | Path |
|---|---|
| `USE_RUST=0` (pure-Python leg) | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` |
| `USE_RUST=1` (native leg) | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` |

`find` over the tree returns exactly **four** paths for this basename family: the two worktree files above
and one copy of each inside `phase5-results/source-snapshot-final-s24/tree/phase5-results/…`, both
byte-identical to their worktree originals (`cmp`). No file was created, moved or renamed; the snapshot
copies are read-only provenance and are not quoted as separate sources.

## 1. File identity

| Property | `…USE_RUST0.txt` | `…USE_RUST1.txt` |
|---|---|---|
| Size | **2,818 bytes** | **2,817 bytes** |
| Lines | **34** (34 LF, 0 CR, final `\n` present) | **34** (34 LF, 0 CR, final `\n` present) |
| SHA-256 | **`8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b`** | **`8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246`** |
| MD5 | `295ff40d0709928952272f3dbfa0b1e1` | `1384ea28bd24bb7308cd2c7552d245bc` |
| Git | tracked, clean (`git status --porcelain` empty for the path); single add `dfdef82` (2026-12-17T08:28:07Z) | tracked, clean; single add `dfdef82` |
| HEAD blob | `46270b042a10f257a6221623ad6e6a1615c42d98` | `0b56d602425c1a3d287835d11d46760c93f09717` |
| birth / mtime | `2026-12-17 04:35:34.063967138Z` / `2026-12-17 04:35:42.434967537Z` | `2026-12-17 04:35:51.347967962Z` / same instant |
| Mode / tabs / CR | `644` / 0 / 0 | `644` / 0 / 0 |
| Non-ASCII (whole file) | 6 × `—` U+2014 = 18 bytes, on L1 (two), L4, L11, L13, L25 | identical census |
| Non-ASCII in L1–L10 | **3** × U+2014 (L1 two, L4 one) = 9 UTF-8 bytes, +6 over ASCII | identical |

Snapshot provenance: the final-s24 manifest (1,542 entries) records both paths at 2,818 / 2,817 B with
these exact SHA-256 values, mode `0o644`, origin `untracked`; the older stable-s24 manifest (691 entries)
lists **neither**. The `untracked` origin is capture-time state — both files are tracked now (single
`dfdef82` add), which matches `plans/review-work-p5-c4-evidence-facts-s26.md`.

## 2. `…USE_RUST0.txt` L1–L10, verbatim (byte-exact block)

```
# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=0)
# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt
# Criterion: plans/phase5-exit-criteria.md criterion 4 ("Codec matrix, including exact
#   signal normalization and MC3M framing, passes." — Local-only). Session s24.
# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)
# Working directory: /home/node/work/memdio
# Exact command (env-assignment prefix included, verbatim as run):
#   MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py
# Interpreter: Python 3.11.2 (/home/node/work/memdio/.venv/bin/python)
# pytest: pytest 9.2.0
```

## 3. `…USE_RUST1.txt` L1–L10, verbatim (byte-exact block)

```
# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=1)
# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt
# Criterion: plans/phase5-exit-criteria.md criterion 4 ("Codec matrix, including exact
#   signal normalization and MC3M framing, passes." — Local-only). Session s24.
# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)
# Working directory: /home/node/work/memdio
# Exact command (env-assignment prefix included, verbatim as run):
#   MEMDIO_USE_RUST=1 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py
# Interpreter: Python 3.11.2 (/home/node/work/memdio/.venv/bin/python)
# pytest: pytest 9.2.0
```

Line map for both: L1 title with the leg's `USE_RUST=` value · L2 self-referential evidence path · L3–L4
the criterion-4 sentence, wrapped mid-quote across two lines · L5 UTC stamp · L6 working directory ·
L7 command lead-in · L8 the exact command with the `MEMDIO_USE_RUST=` prefix · L9 interpreter version and
absolute path · L10 pytest version.

## 4. Per-line measurements — `…USE_RUST0.txt` (L1–L10)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L1 | 84 | 88 | 0–87 | 0 | 0 |
| L2 | 81 | 81 | 89–169 | 0 | 0 |
| L3 | 86 | 86 | 171–256 | 0 | 0 |
| L4 | 79 | 81 | 258–338 | 0 | 0 |
| L5 | 87 | 87 | 340–426 | 0 | 0 |
| L6 | 43 | 43 | 428–470 | 0 | 0 |
| L7 | 66 | 66 | 472–537 | 0 | 0 |
| L8 | 109 | 109 | 539–647 | 0 | 0 |
| L9 | 70 | 70 | 649–718 | 0 | 0 |
| L10 | 22 | 22 | 720–741 | 0 | 0 |

Span **bytes 0–741 = 742 bytes** (the ten lines joined by nine newlines); the L10-terminating newline is
byte 742. Chars differ from bytes on **L1** (84/88, two em dashes) and **L4** (79/81, one em dash) only.
The window is **727 code points + 9 newline bytes + 6 extra em-dash bytes = 742 bytes**. No line is empty
or whitespace-only, and no line has leading or trailing whitespace.

## 5. Per-line measurements — `…USE_RUST1.txt` (L1–L10)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L1 | 84 | 88 | 0–87 | 0 | 0 |
| L2 | 81 | 81 | 89–169 | 0 | 0 |
| L3 | 86 | 86 | 171–256 | 0 | 0 |
| L4 | 79 | 81 | 258–338 | 0 | 0 |
| L5 | 87 | 87 | 340–426 | 0 | 0 |
| L6 | 43 | 43 | 428–470 | 0 | 0 |
| L7 | 66 | 66 | 472–537 | 0 | 0 |
| L8 | 109 | 109 | 539–647 | 0 | 0 |
| L9 | 70 | 70 | 649–718 | 0 | 0 |
| L10 | 22 | 22 | 720–741 | 0 | 0 |

Identical geometry: **742 bytes at 0–741, newline at 742**, 727 code points, same two non-ASCII lines.

## 6. The two windows differ in exactly three bytes

A byte comparison of the two 742-byte windows finds the **longest common prefix = 86 bytes** and exactly
three differing positions, all the `USE_RUST` digit `0` → `1`:

| Line | In-line byte index | File offset | RUST0 | RUST1 |
|---|---:|---:|---|---|
| L1 | 86 | 86 | `(USE_RUST=0)` | `(USE_RUST=1)` |
| L2 | 76 | 165 | `…USE_RUST0.txt` | `…USE_RUST1.txt` |
| L8 | 20 | 559 | `MEMDIO_USE_RUST=0 …` | `MEMDIO_USE_RUST=1 …` |

All three are **equal-length substitutions**, so L1–L10 of both files is the same 742 bytes. The whole-file
1-byte size difference (2,818 vs 2,817) therefore **cannot** come from this window: `diff` shows the files
differ at exactly four lines — L1, L2, L8 (above, inside the window) and **L21** (outside it), where
`12 passed in 14.66s` (19 B) becomes `12 passed in 9.34s` (18 B). That single duration token is the entire
size delta; the earlier note in `plans/work-p5-c4-l1-10-bh-s26.md` that the difference comes from "an
earlier timing line" is imprecise about *where* (it is the **result** line L21, below the window), though
its substantive point — not caused by L1–L10 — is correct and confirmed here.

## 7. Byte-exactness traps

- **L3 ends mid-quotation.** It contains an **unclosing** literal `("Codec matrix, including exact` with no
  closing quote or parenthesis; L4 supplies them (`passes." — Local-only). Session s24.`). Quoting L3 without
  L4, or "fixing" the dangling quote, is not byte-exact.
- **L4 opens with `#   `** — hash then three spaces before `signal normalization`, because it continues the
  criterion sentence. The three spaces are content, and the line carries the file's third em dash.
- **L8 also opens with `#   `** (hash + three spaces) before `MEMDIO_USE_RUST=`, and the leading `#` is part
  of the record. The environment-assignment prefix is two variables (`MEMDIO_USE_RUST=…` then
  `MEMDIO_PARITY_REQUIRE=1`), then the relative interpreter `.venv/bin/python`, then `-m pytest -q`, then the
  test module `tests/test_codec_parity_matrix.py` — no absolute path on this line.
- **L1 carries the leg's value in parentheses** at the very end (`(USE_RUST=0)` / `(USE_RUST=1)`), and the two
  em dashes flank `codec matrix (norm pin + MC3M)`: `# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) —
  LOCAL evidence (USE_RUST=n)`. Both dashes are U+2014, not `-` or `–`; retyping either adds/removes 2 bytes.
- **L2 repeats the leg-specific filename** (`…USE_RUST0.txt` / `…USE_RUST1.txt`), so the window is
  self-referential: copying file A's header into file B would make L2 name the wrong file.
- **L9 nests parentheses and holds an absolute path**:
  `# Interpreter: Python 3.11.2 (/home/node/work/memdio/.venv/bin/python)` — 70 bytes, and the version inside
  the parentheses is the same 3.11.2 recorded in the `uname`/tool block below the window.
- **L10 is the shortest line (22 bytes)**: `# pytest: pytest 9.2.0` — the tool name appears twice.
- **No blank line separates the header from the body here.** L10 is followed directly by L11 (`# Host OS …`),
  so a quote of "the first ten lines" ends mid-header, not at a blank separator.
- **Two typographic traps sit just outside the window** and must not be imported into it: the double space in
  `Fri Sep  4` on the `uname` line (L12), and the `—` in the host-OS line (L11) and its note (L13).

## 8. What the window is (and what it is not)

The ten lines are the **provenance header** of each leg: title with the leg value, self-referential path, the
criterion-4 sentence split across L3–L4, UTC stamp (`2026-12-17T04:35:06Z`), working directory, the exact
command, interpreter and pytest versions. They are **not** the run and **not** the result:

- L11 host OS (`Debian GNU/Linux 12 (bookworm)`, `— /etc/os-release PRETTY_NAME=…`), L12 `uname -a`
  (kernel string containing `#38-Ubuntu SMP … Fri Sep  4 09:10:14 UTC 2026`), L13 the note that the distro is
  Debian and never "ubuntu", L14 the `MEMDIO_PARITY_REQUIRE=1` hard-fail gate note.
- L15 `--- BEGIN FULL OUTPUT ---`, L16–L20 the pytest session, **L21 the result line**
  (`12 passed in 14.66s` / `12 passed in 9.34s`), L22 `--- END FULL OUTPUT ---`.
- L23 the recorded `Exit code: 0` (capital `E`, no leading `#`), L24 blank, L25–L32 the
  `Result: PASS. 12 passed / 0 failed / 0 skipped / 0 errored` verdict and the twelve required test names,
  L33–L34 the skip-policy verdict.

Criterion 4 itself is `plans/phase5-exit-criteria.md:8`, tagged **Local-only**; these two files are its local
Debian py3.11 evidence, and `phase5-results/INDEX.md:14` (row 4) records them as `PRESENT (local Debian
py3.11)` with both legs `exit 0, 12/12 passed, 0 skipped`.

## 9. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `plans/review-work-p5-c4-evidence-facts-s26.md:8` | USE_RUST0 2,818 B / `8787971e…`, USE_RUST1 2,817 B / `8d94c63b…`, both tracked-clean | ✅ identical |
| `plans/review-work-p5-c4-evidence-facts-s26.md` (header fields) | command L7–8; tool L9 `Interpreter: Python 3.11.2` / L10 `pytest 9.2.0`; host L11–12; UTC L5; exit L23 | ✅ every assignment matches this window's structure |
| `plans/review-work-p5-c4-approval-status-s26.md:7` | both files 34 lines, `12 passed`, exit 0, zero skipped | ✅ (result lines L21/L23 are below the window) |
| `plans/work-p5-c4-l1-10-bh-s26.md` | prior quote of the same L1–L10 for both files | ✅ same text line for line; see §6 on its size-delta wording |
| `plans/work-p5-c4-l1-14-bc-s26.md:33,40,52,59` | L1/L8 quotes for both legs; em dashes on L1/L4/L11/L13 | ✅ identical strings; the file's sixth em dash is on L25, outside its window |
| `plans/work-p5-c4-evidence-mid-lines-ax-s26.md:44,59,65` | L21 `12 passed in 14.66s` (RUST0) vs `12 passed in 9.34s` (RUST1), one changed line | ✅ confirmed here as the sole source of the 1-byte size difference |
| final-s24 manifest (1,542) | both paths at 2,818 / 2,817 B, same SHA-256, `0o644`, `untracked` | ✅ |
| stable-s24 manifest (691) | neither file present | ✅ absent |
| `phase5-results/INDEX.md:14` (row 4) | `PRESENT (local Debian py3.11)`; both legs exit 0, 12/12, 0 skipped | ✅ |

No record states a different size, hash or line count for either path.

## 10. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `find`, `cmp`, `sed -n`, `diff`,
  `grep -n`, `git status --porcelain`, `git rev-parse HEAD:<path>`, `git ls-files --error-unmatch`,
  `git log -1`, plus independent `hashlib` re-hashing, byte splitting, offset arithmetic, byte-level
  window diffing and a per-line codepoint census with `.venv/bin/python`.
- Both quoted blocks were extracted from the files' own bytes and compared for exact equality with the live
  L1–L10 (742 bytes each, including the mid-quote L3/L4 split, the three `#   ` indent continuations, the
  three U+2014 em dashes and the two `USE_RUST` digits); nothing was retyped from memory.
- The two 742-byte windows were compared byte by byte: exactly three differing bytes (offsets 86, 165, 559).
- No test, build, benchmark or gate was run; the recorded runs (`12 passed`, `exit: 0`) were **not**
  re-executed.

Only `plans/work-p5-c4-l1-10-bl-s26.md` was written. No source, plan, review, decision or evidence file was
edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c4-l1-10-bl-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T18:01Z; sizes, hashes, offsets and Git states are capture-time.*
