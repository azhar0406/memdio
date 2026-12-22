# P5-C9-L1-13-JV-S26

**Task:** Quote all 13 lines (L1-L13) verbatim of
`phase5-results/c9-no-tolerance-grep.txt` (the window is the entire file —
criterion 9's "no tolerance string in the parity tests / golden harness"
inverted-grep capture).

**Mode:** READ-ONLY. Only this report file is written in the workspace. Source, test,
evidence, review, plan, index, and decision files are not touched; no Git mutation; no
network; no benchmark, test, or grep is re-executed (the recorded inverted
`grep -rnE` run stands as quoted). Reads used `wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, and an in-memory Python byte-level rescan of all 13
lines.

**Capture:** 2026-12-17 · repo `/home/node/work/memdio` · branch `phase5-parity` · live
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Repeat-window note.** This is the **fortieth** s26 cover of the C9 L1-L13 window
(a fresh report under the new task ID `JV`). Thirty-nine earlier s26 reports already
exist on disk for the same range (all listed with their byte sizes and SHA-256 prefixes
in §4 — note the range also includes the earlier `facts-az` rollup cover, which is
counted in the rolling series). All forty covers (including this one) quote the same
13 lines from the same stable s24 artifact. This report re-derives the table **fresh
from the live source** (not re-used from any earlier report) and re-verifies every row
byte-for-byte against the live file.

## 1. File identity (live re-measure)

| Property | Value |
|---|---|
| Path | `phase5-results/c9-no-tolerance-grep.txt` |
| Logical lines (`wc -l`) | 13 (the whole file) |
| Bytes (`wc -c`) | 720 |
| SHA-256 | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` |
| git tracked | yes (0 drift vs HEAD) |
| git status | clean |
| **Final byte (live)** | `0x0a` (LF) — **NL-terminated** |
| **Non-ASCII in window L1-L13** | **1 line** (L13 — the em-dash `—` (U+2014) in `(no output — empty match set)`; 3 bytes) |
| **Non-ASCII in whole file** | **1 line** (L13; the only non-ASCII character in the whole file; byte col 22 of L13) |
| **Trailing-space lines (whole file / window)** | **0** / **0** |
| **Truly-empty lines (whole file / window)** | **2** (L6, L10 — both in the window) / **2** |
| **Window size L1-L13 (incl. per-line trailing NL as counted)** | **720 bytes** = 718-character tally + 2 bytes of UTF-8 multi-byte excess from the single 3-byte `—` on L13 |
| **Longest line in window** | L2 = **173 c** (the `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/...` command line; the `!` prefix records the inverted grep — expecting zero matches); next L8 (87 c — the scope-continuation line), L3 (83 c), L7 (78 c), L4 (70 c) |
| **Whole-file convention** | a 13-line `#`-less capture file: an exact-command block (L1-L5, with a 4-space-indented command line L2 and shell/OS/timestamp facts), a scope note (L7-L9, citing `plans/phase5-exit-criteria.md` and the supervisor decision in `decisions.md` (2026-12-13); `tests/test_rust_dsp_cross_language.py` declared out of scope), and an exit-code / output block (L11-L13: `Exit code: 0`, `Output:`, `(no output — empty match set)`); **not** a `key=value` file, **not** JSON, **not** Markdown

| **L1** | `Exact command (run from /home/node/work/memdio):` |
| **L2** | `    ! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` |
| **L3** | `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| **L4** | `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| **L5** | `UTC timestamp: 2026-12-16T18:45:09Z` |
| **L6** | (empty line) |
| **L7** | `Scope: verbatim criterion-9 file set per plans/phase5-exit-criteria.md and the` |
| **L8** | `supervisor decision in decisions.md (2026-12-13). tests/test_rust_dsp_cross_language.py` |
| **L9** | `is out of scope and was not scanned.` |
| **L10** | (empty line) |
| **L11** | `Exit code: 0 (expected: inverted grep found no matches)` |
| **L12** | `Output:` |
| **L13** | `    (no output — empty match set)` |

## 2. L1-L13, verbatim (byte-exact)

Every row below is the exact byte content of the corresponding line of the live file.
The window is all 13 lines of the file (L1-L13); **2 rows are truly empty** (L6, L10)
and the remaining 11 rows are non-empty. The file is pure ASCII except the single
em-dash `—` on L13 (3 bytes); 0 trailing-space lines. Each row's backtick-wrapped span
was re-verified byte-for-byte against the live source (first/last backtick indices
extracted; the span compared to `lines[n-1]`).

## 3. Line-level reading

The file is criterion 9's **inverted-grep capture**: it records the exact command whose
*absence* of output is the evidence (no tolerance string in the parity-test file set).

- **L1** — `Exact command (run from /home/node/work/memdio):` (48 c) — the command-block
  header pinning the repo root from which the command was run.
- **L2** — `    ! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs`
  (173 c — **the longest line in the file**) — the exact command, 4-space indented. The
  `!` prefix records that this is an **inverted** grep: the criterion is *zero* matches.
  The `-rnE` recursive extended-regex alternation scans for `pytest.approx` (the pytest
  floating-point helper), `max_diff *<` (a max-difference threshold literal), or
  `1e-[0-9]` (an absolute/relative tolerance literal) across the criterion-9 file set:
  the Python parity test modules (`tests/test_*parity*.py`,
  `tests/test_codec_parity_matrix.py`, `tests/test_codec_determinism.py`) and the Rust
  golden harness (`memdio-rs/tests/byte_parity.rs`).
- **L3** — `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)`
  (83 c) — the exact toolchain versions at capture time.
- **L4** — `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64`
  (70 c) — the capture host.
- **L5** — `UTC timestamp: 2026-12-16T18:45:09Z` (35 c) — the capture moment (s24 leg).
- **L6** — empty.
- **L7-L9** — the **scope note** (78 + 87 + 36 c):
  - L7 `Scope: verbatim criterion-9 file set per plans/phase5-exit-criteria.md and the`
  - L8 `supervisor decision in decisions.md (2026-12-13). tests/test_rust_dsp_cross_language.py`
  - L9 `is out of scope and was not scanned.`
  (L8, 87 c, is the second-longest line; the note pins the scope to the criterion-9 file
  set as decided in `decisions.md` on 2026-12-13, and explicitly names
  `tests/test_rust_dsp_cross_language.py` as out of scope.)
- **L10** — empty.
- **L11** — `Exit code: 0 (expected: inverted grep found no matches)` (55 c) — the
  recorded exit code with its expectation: 0 matches ⇒ grep exits 0 here because the
  command is inverted via `!`.
- **L12** — `Output:` (7 c).
- **L13** — `    (no output — empty match set)` (33 c) — the 4-space-indented placeholder
  noting the empty match set (the `—` em-dash is the sole non-ASCII character in the
  file, at byte col 22 of this line).

**Window content summary.** All 13 lines form one self-contained criterion-9 evidence
record: command header (L1), exact inverted-grep command over the criterion-9 file set
(L2), tool/host/timestamp facts (L3-L5), scope note naming the out-of-scope DSP cross-
language test (L7-L9), and the result (L11-L13: exit 0, empty match set — i.e. no
`pytest.approx` / `max_diff *<` / `1e-N` tolerance literal anywhere in the parity test
matrix or the Rust golden harness, which is the no-tolerance criterion).

## 4. Cross-check

- **File identity**: 13 L / 720 B /
  `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` — tracked, clean,
  **NL-terminated**, pure ASCII except the single em-dash on L13, 0 trailing-space lines
  file-wide, 2 empty lines file-wide (L6, L10 — both in-window). **0 drift** vs the live
  re-measure (minutes ago). This is the **fortieth** s26 cover of C9 L1-L13
  (thirty-nine earlier covers on disk, listed below).
- **Byte-exactness of the table**: all 13 rows in §2 were re-derived fresh from the live
  file and re-verified byte-for-byte (first/last backtick extraction; **0 mismatches**).
  Window L1-L13 = **the whole file** = 720 bytes (718-character tally + 2 bytes of
  UTF-8 multi-byte excess from the em-dash on L13).
- **Window statistics**: 1 non-ASCII line (L13 em-dash; 3 bytes), 0 trailing-space lines,
  2 truly-empty lines (L6, L10); longest = L2 (173 c; next L8 (87 c), L3 (83 c), L7
  (78 c), L4 (70 c)).
- **The recorded grep output (empty) and exit code 0 are quoted as-recorded and NOT
  re-executed** — this is a read-only quoting task (no `grep` re-run, no test run, no
  benchmark).
- **The scope exclusion of `tests/test_rust_dsp_cross_language.py` (L8-L9) matches the
  earlier recorded CHIMERA audit note** — that file is genuinely part of the repo's DSP
  test family but is declared out of scope for criterion 9 by the 2026-12-13 decisions
  entry quoted at L8; the quote here is as-recorded and is not re-adjudicated.
- **Prior s26 covers of the same window** (all on disk; byte sizes + SHA-256 prefixes,
  re-measured live in this session):
  - `work-p5-c9-l1-13-bc-s26.md` (5,513 B, `07c3b40b…`)
  - `work-p5-c9-l1-13-bd-s26.md` (5,517 B, `b1108f6b…`)
  - `work-p5-c9-l1-13-bm-s26.md` (6,620 B, `d5904ad1…`)
  - `work-p5-c9-l1-13-bo-s26.md` (12,263 B, `0fbe1296…`)
  - `work-p5-c9-l1-13-bp-s26.md` (1,835 B, `5a3ef4d6…`)
  - `work-p5-c9-l1-13-bu-s26.md` (1,844 B, `06d6330b…`)
  - `work-p5-c9-l1-13-bw-s26.md` (1,116 B, `e2b4ba56…`)
  - `work-p5-c9-l1-13-cb-s26.md` (6,094 B, `8c3faa66…`)
  - `work-p5-c9-l1-13-cc-s26.md` (1,844 B, `1922fd79…`)
  - `work-p5-c9-l1-13-cf-s26.md` (1,116 B, `1dfcefb6…`)
  - `work-p5-c9-l1-13-cw-s26.md` (6,492 B, `5cedbb96…`)
  - `work-p5-c9-l1-13-cz-s26.md` (6,241 B, `5951afc6…`)
  - `work-p5-c9-l1-13-db-s26.md` (6,625 B, `a6f0c358…`)
  - `work-p5-c9-l1-13-de-s26.md` (1,116 B, `ab0994d8…`)
  - `work-p5-c9-l1-13-dh-s26.md` (13,203 B, `f87c4990…`)
  - `work-p5-c9-l1-13-dt-s26.md` (1,954 B, `340cb21d…`)
  - `work-p5-c9-l1-13-ea-s26.md` (13,758 B, `90fc2664…`)
  - `work-p5-c9-l1-13-ee-s26.md` (6,239 B, `09f419ad…`)
  - `work-p5-c9-l1-13-eo-s26.md` (1,954 B, `802a3b8d…`)
  - `work-p5-c9-l1-13-fa-s26.md` (9,459 B, `08820609…`)
  - `work-p5-c9-l1-13-facts-az-s26.md` (1,920 B, `cb633bf7…`)
  - `work-p5-c9-l1-13-ff-s26.md` (1,954 B, `6d96c3c5…`)
  - `work-p5-c9-l1-13-gh-s26.md` (1,954 B, `6b28f19b…`)
  - `work-p5-c9-l1-13-hj-s26.md` (1,954 B, `6fdf9082…`)
  - `work-p5-c9-l1-13-hv-s26.md` (1,115 B, `53db422f…`)
  - `work-p5-c9-l1-13-ib-s26.md` (7,128 B, `1fdd459d…`)
  - `work-p5-c9-l1-13-if-s26.md` (14,248 B, `6737e35c…`)
  - `work-p5-c9-l1-13-ih-s26.md` (4,477 B, `f01ec988…`)
  - `work-p5-c9-l1-13-il-s26.md` (1,116 B, `21dae112…`)
  - `work-p5-c9-l1-13-in-s26.md` (1,116 B, `e2683f6e…`)
  - `work-p5-c9-l1-13-iq-s26.md` (7,158 B, `46be0717…`)
  - `work-p5-c9-l1-13-iu-s26.md` (1,116 B, `f8dd3e44…`)
  - `work-p5-c9-l1-13-ix-s26.md` (4,477 B, `bb9ea21c…`)
  - `work-p5-c9-l1-13-jg-s26.md` (1,116 B, `d9380e06…`)
  - `work-p5-c9-l1-13-jl-s26.md` (14,821 B, `14d8e605…`)
  - `work-p5-c9-l1-13-jn-s26.md` (4,477 B, `e13861f1…`)
  - `work-p5-c9-l1-13-js-s26.md` (1,955 B, `108c6ec0…`)
  - `work-p5-c9-l1-13-jx-s26.md` (1,116 B, `85eb8234…`)
  - `work-p5-c9-l1-13-jz-s26.md` (1,955 B, `1d544e6b…`)

## 5. Conclusion

`phase5-results/c9-no-tolerance-grep.txt` is **13 logical lines / 720 B**, SHA-256
**`a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`**, tracked, clean,
**NL-terminated**, pure ASCII except one em-dash (L13 byte col 22), with 0
trailing-space lines and 2 empty lines (L6, L10). All 13 lines are quoted byte-exact
above (regenerated fresh from the live file, re-verified row-by-row, 0 mismatches).
The file is the complete, self-contained criterion-9 evidence record: the inverted
`grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]'` command over the verbatim criterion-9
parity file set (Python parity tests + `memdio-rs/tests/byte_parity.rs`), with the
tool versions (GNU grep 3.8, GNU bash 5.2.15), host (Debian 12, kernel 7.0.0-38-generic),
UTC capture time (2026-12-16T18:45:09Z), the `decisions.md` (2026-12-13) scope note
(`tests/test_rust_dsp_cross_language.py` out of scope), and the recorded **exit code 0
with empty match set** — i.e. no pytest.approx / max_diff< / 1e-N tolerance literal in
any in-scope parity-test file. **0 drift** vs the live source and the thirty-nine
earlier s26 L1-L13 covers; no `grep`, no test, and no benchmark re-executed.

*Read-only. No source, test, evidence, plan, decision, or review file was edited; no
Git mutation; no network; no grep, benchmark, or recorded command re-executed. Only
static reads (`wc -lc`, `sha256sum`, `git ls-files --error-unmatch`, and an in-memory
Python byte-level rescan for non-ASCII / trailing-space / empty / length over all 13
lines) were used.*