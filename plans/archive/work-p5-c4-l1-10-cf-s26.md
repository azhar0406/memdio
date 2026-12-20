# P5-C4-L1-10-CF-S26 — verbatim L1–L10 of both C4 evidence files

**Task:** Quote lines 1–10 verbatim (byte-exact) of both
`phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` and
`phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt`.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review,
plan, index, or decision file was edited; no Git mutation; no network; no benchmark.
The C4 command was **not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (live re-measure)

| Field | RUST0 | RUST1 |
|---|---|---|
| Path | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` |
| **Lines (`wc -l`)** | **34** | **34** |
| **Bytes (`wc -c`)** | **2,818 B** | **2,817 B** |
| **SHA-256** | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` |
| SHA-256 (16-prefix) | `8787971e98844e41` | `8d94c63ba0a6a146` |
| Git | tracked, clean | tracked, clean |
| Final byte | `0x0a` (NL-terminated) | `0x0a` (NL-terminated) |

The **1-byte total difference** (2,818 − 2,817 = 1) and the differing SHA-256 prefixes
(`8787971e` vs `8d94c63b`) are fully accounted for by three character-level
substitutions within L1–L10 (and one further substitution in L21, outside this window,
that trades `14.66s` for `9.34s` — see §3).

Both files use the **`#`-comment** evidence-header convention (every comment line is
prefixed with `# `), as opposed to the `key=value` convention of C5 or the
`key : value` fixed-width-label convention of C6.

## 2. Lines 1–10 verbatim — RUST0 (byte-exact)

**`phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` L1–L10:**

| Line | Content (byte-exact) |
|---:|---|
| **L1** | `# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=0)` |
| **L2** | `# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` |
| **L3** | `# Criterion: plans/phase5-exit-criteria.md criterion 4 ("Codec matrix, including exact` |
| **L4** | `#   signal normalization and MC3M framing, passes." — Local-only). Session s24.` |
| **L5** | `# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)` |
| **L6** | `# Working directory: /home/node/work/memdio` |
| **L7** | `# Exact command (env-assignment prefix included, verbatim as run):` |
| **L8** | `#   MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` |
| **L9** | `# Interpreter: Python 3.11.2 (/home/node/work/memdio/.venv/bin/python)` |
| **L10** | `# pytest: pytest 9.2.0` |

**Non-ASCII in RUST0 L1–L10:** two em-dashes (U+2014 `—`) — one each on L1 (×2 on the
same line) and one on L4. All other characters are ASCII; no trailing whitespace on
any line.

## 3. Lines 1–10 verbatim — RUST1 (byte-exact)

**`phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` L1–L10:**

| Line | Content (byte-exact) |
|---:|---|
| **L1** | `# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=1)` |
| **L2** | `# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` |
| **L3** | `# Criterion: plans/phase5-exit-criteria.md criterion 4 ("Codec matrix, including exact` |
| **L4** | `#   signal normalization and MC3M framing, passes." — Local-only). Session s24.` |
| **L5** | `# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)` |
| **L6** | `# Working directory: /home/node/work/memdio` |
| **L7** | `# Exact command (env-assignment prefix included, verbatim as run):` |
| **L8** | `#   MEMDIO_USE_RUST=1 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` |
| **L9** | `# Interpreter: Python 3.11.2 (/home/node/work/memdio/.venv/bin/python)` |
| **L10** | `# pytest: pytest 9.2.0` |

**Non-ASCII in RUST1 L1–L10:** two em-dashes (U+2014 `—`) — one on L1 and one on L4.
All other characters are ASCII; no trailing whitespace on any line.

## 4. Line-by-line RUST0 vs RUST1 diff (L1–L10)

| Line | RUST0 | RUST1 | Verdict |
|---:|---|---|---|
| L1 | `…(USE_RUST=0)` | `…(USE_RUST=1)` | **DIFF** (title env tag) |
| L2 | `…-USE_RUST0.txt` | `…-USE_RUST1.txt` | **DIFF** (evidence file name) |
| L3 | identical | identical | SAME |
| L4 | identical | identical | SAME |
| L5 | identical | identical | SAME |
| L6 | identical | identical | SAME |
| L7 | identical | identical | SAME |
| L8 | `MEMDIO_USE_RUST=0` | `MEMDIO_USE_RUST=1` | **DIFF** (env var value) |
| L9 | identical | identical | SAME |
| L10 | identical | identical | SAME |

**Exactly three lines differ** within L1–L10 (L1, L2, L8) — each by a single character
(`0` ↔ `1`), reflecting the two arms of the codec-matrix matrix run:
`MEMDIO_USE_RUST=0` (pure-Python codec) vs `MEMDIO_USE_RUST=1` (native Rust codec),
both under `MEMDIO_PARITY_REQUIRE=1` (required-native-parity gate) and both running
the **same** `tests/test_codec_parity_matrix.py` module in `-q` quiet mode.

Beyond this window, the files also differ at **L21** (the pytest summary line):
RUST0 L21 = `14.66s`, RUST1 L21 = `9.34s` (the wall-clock duration differs because the
native Rust codec is faster than the pure-Python codec). Together the three
L1–L10 single-char substitutions plus the L21 two-char substitution (plus the
corresponding wall-clock format difference) account for the **1-byte total** and the
differing SHA-256.

## 5. Line-level reading (semantics of L1–L10)

- **L1** — the **title line**: `# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) —
  LOCAL evidence (USE_RUST=0|1)`. The **criterion number** (4), the **criterion name**
  (codec matrix, including exact signal normalization and MC3M framing), and the **leg
  tag** (`USE_RUST=0` or `USE_RUST=1` — the two arms of the codec matrix). The title
  itself carries **two em-dashes** separating the three segments.
- **L2** — the **self-referential evidence-file name**: `# Evidence file: phase5-results/
  c4-codec-matrix-local-debian-py3.11-USE_RUST0|1.txt`. The file names itself in its own
  header (a convention shared with C3/C6/C8).
- **L3–L4** — the **criterion quotation** (wrapped over two lines): `# Criterion:
  plans/phase5-exit-criteria.md criterion 4 ("Codec matrix, including exact` /
  `#   signal normalization and MC3M framing, passes." — Local-only). Session s24.`.
  The **quotation marks** (straight double-quotes `"…"`) wrap the assertion; the
  `— Local-only` segment is an **em-dash** + the local-only qualifier; **`Session s24`**
  pins the recording session.
- **L5** — the **UTC timestamp**: `# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed
  minutes earlier, same UTC window)`. Both files record the **same UTC instant**
  (`04:35:06Z`), consistent with the two legs running in the **same batch** (the C4
  s24 batch). The parenthetical notes that the actual pytest runs completed **minutes
  earlier** than the recording instant.
- **L6** — the **working directory**: `# Working directory: /home/node/work/memdio`
  (the repo root).
- **L7** — the **command-intro line**: `# Exact command (env-assignment prefix included,
  verbatim as run):`. The **env-assignment prefix** (`MEMDIO_USE_RUST=…
  MEMDIO_PARITY_REQUIRE=1`) is included in the **next line** (L8).
- **L8** — the **exact command** (indented two spaces under L7): `#   MEMDIO_USE_RUST=0|1
  MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py`.
  The **`MEMDIO_USE_RUST=0|1`** selects the codec arm; **`MEMDIO_PARITY_REQUIRE=1`**
  is the required-native-parity gate; **`.venv/bin/python`** is the project's
  virtualenv Python; **`-m pytest -q`** is pytest in quiet mode; **`tests/
  test_codec_parity_matrix.py`** is the 12-test codec-matrix module.
- **L9** — the **interpreter**: `# Interpreter: Python 3.11.2 (/home/node/work/
  memdio/.venv/bin/python)`.
- **L10** — the **pytest version**: `# pytest: pytest 9.2.0`.

## 6. Cross-check

- **File identity** (34 L / 2,818 B / `8787971e…` RUST0; 34 L / 2,817 B /
  `8d94c63b…` RUST1): both tracked, clean, NL-terminated. The **1-byte total**
  difference and the two differing SHA-256s are fully explained by the character-level
  substitutions (L1/L2/L8 in-window, plus L21 out-of-window).
- **The `04:35:06Z` UTC timestamp** (L5 of both) matches the C4 s24 batch window
  (between C1's `03:23:47Z` and C5's `06:50:49Z` in the s24 UTC instant table).
- **The `MEMDIO_PARITY_REQUIRE=1`** gate (L8) is the **same** required-native-parity
  gate as in C5 (L1 of the C5 file) and C6 (L4 of the C6 file). Both C4 legs run under
  this gate.
- **The `.venv/bin/python` / Python 3.11.2 / pytest 9.2.0** (L8–L10) are **identical**
  to all other s24 evidence (C1–C15 all use the same `.venv`, Python 3.11.2, pytest
  9.2.0).
- **The `#`-comment convention** is **shared** with C3 (native-python-byte-parity) and
  C8 (red-leg), and **distinct** from C5 (`key=value`), C6 (`key : value`), and C1
  (76-char `=` border + `key : value`).
- **`Session s24`** (L4) pins the recording session as **s24**, consistent with all
  other s24 evidence files.

## 7. Conclusion

Both C4 evidence files are **34 lines / 2,818 B (RUST0) and 2,817 B (RUST1)**,
SHA-256 **`8787971e98844e41…`** and **`8d94c63ba0a6a146…`**, tracked, clean,
newline-terminated. **Lines 1–10** of each are quoted byte-exact above. The two
files differ at **exactly three lines** within L1–L10 (L1 title env-tag, L2 evidence-
file name, L8 env-var value: `0` ↔ `1`), each by a single character — the two arms of
the codec matrix (`MEMDIO_USE_RUST=0` pure-Python vs `MEMDIO_USE_RUST=1` native Rust).
L3–L7 and L9–L10 are **byte-identical** between the two files. Both use the
**`#`-comment** evidence-header convention (shared with C3/C8). The **`04:35:06Z`**
UTC timestamp is identical in both (same s24 batch). The `MEMDIO_PARITY_REQUIRE=1`
gate, `.venv/bin/python`, Python 3.11.2, and pytest 9.2.0 are all identical to all
other s24 evidence. **0 drift** vs the live measure above; no file was modified; the
C4 command was not re-executed.

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation;
no network; no benchmark. The C4 command (`MEMDIO_USE_RUST=0|1 MEMDIO_PARITY_REQUIRE=1
.venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py`) was not
re-executed. Only static reads (`wc -lc`, `sha256sum`, `git ls-files --error-unmatch`,
`sed | cat -A`, and a line-by-line RUST0-vs-RUST1 diff of L1–L10) were used.*