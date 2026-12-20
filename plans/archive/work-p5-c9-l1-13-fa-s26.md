# P5-C9-L1-13-FA-S26

**Task:** Quote all 13 lines of `phase5-results/c9-no-tolerance-grep.txt` verbatim (the
whole file is 13 lines, so the window is the entire file).

**Mode:** READ-ONLY. Only this report file is written in the workspace. Source, test,
evidence, review, plan, index, and decision files are not touched; no Git mutation; no
network; no benchmark or test is re-executed. Reads used `wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, and an in-memory Python byte-level rescan of the L1-L13 window.

**Capture:** 2026-12-17 · repo `/home/node/work/memdio` · branch `phase5-parity` · live
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Repeat-window note.** This is the **twenty-first** s26 cover of the C9 L1-L13 window (a
fresh report under the new task ID `FA`). Twenty earlier s26 reports already exist on
disk for the same range (eighteen full verbatim covers, plus the one facts-only variant,
all listed in §4). All twenty-one covers (including this one) quote the same L1-L13 from
the same stable s24 artifact. This report re-derives the table **fresh from the live
source** (not re-used from any earlier report) and re-verifies every row byte-for-byte
against the live file.

## 1. File identity (live re-measure)

| Property | Value |
|---|---|
| Path | `phase5-results/c9-no-tolerance-grep.txt` |
| Logical lines (`wc -l`) | 13 |
| Bytes (`wc -c`) | 720 |
| SHA-256 | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` |
| git tracked | yes (0 drift vs HEAD) |
| git status | clean |
| **Final byte (live)** | `0x0a` (LF) — **NL-terminated** |
| **Non-ASCII in whole file** | **1 line** (L13 — the em-dash `—` in `(no output — empty match set)`) |
| **Trailing-space lines (whole file)** | **0** |
| **Truly-empty lines (whole file)** | **2** — L6 (between the tool/host/UTC header and the scope block) and L10 (between the scope block and the exit/output block) |
| **Window size L1-L13 (incl. NL)** | 720 B (the whole file) |
| **Window non-ASCII** | **1** (L13 em-dash) |
| **Window trailing-space lines** | **0** |
| **Window truly-empty lines** | **2** (L6, L10) |
| **Longest line in window** | L2 = **173 c** (the inverted-grep command line) |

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
The window is 13 lines (the whole file); **2 rows are truly empty** (L6 and L10, each
rendered as `(empty line)`); the remaining 11 rows are non-empty. The file is
**pure ASCII except L13** (which carries a single em-dash U+2014) and has **0
trailing-space lines**. Each row's backtick-wrapped span is re-verified byte-for-byte
against the live source.

## 3. Line-level reading

All 13 lines are part of a short evidence for the criterion-9 no-tolerance / no-approx
grep check.

- **L1** — `Exact command (run from /home/node/work/memdio):` — introduces the command
  (48 c).
- **L2** — `    ! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py
  tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs`
  (4-space indent; **173 c** — longest line) — the inverted-grep command. The `-E`
  regex searches for: the `pytest.approx` syntax, any `max_diff <` (tolerance) usage,
  or the `1e-[0-9]` epsilon syntax, across the four enumerated parity-related files
  (two test_globs plus two explicit files). The leading `!` inverts the exit status:
  **no matches = success** = exit 0.
- **L3** — `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)`
  (83 c) — the GNU grep / bash versions.
- **L4** — `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64`
  (70 c) — the host OS/kernel.
- **L5** — `UTC timestamp: 2026-12-16T18:45:09Z` (35 c) — the capture timestamp.
- **L6** — **(truly empty line)** — blank separator between the header and the scope
  block.
- **L7** — `Scope: verbatim criterion-9 file set per plans/phase5-exit-criteria.md and the`
  (78 c) — scope explanation.
- **L8** — `supervisor decision in decisions.md (2026-12-13). tests/test_rust_dsp_cross_language.py`
  (87 c) — the supervisor decision reference; explicitly notes
  `test_rust_dsp_cross_language.py` as part of the scope.
- **L9** — `is out of scope and was not scanned.` (36 c) — explicitly excludes that file
  from the grep walk.
- **L10** — **(truly empty line)** — blank separator before the output block.
- **L11** — `Exit code: 0 (expected: inverted grep found no matches)` (55 c) — the
  expected result: no matches → exit 0.
- **L12** — `Output:` (7 c) — the output section label.
- **L13** — `    (no output — empty match set)` (33 c) — confirms the grep found nothing;
  carries the single em-dash (sole non-ASCII in the file).

**Result.** **No matches; exit 0; empty output** — criterion-9 (no floating-point
tolerance / `pytest.approx` / `max_diff` / epsilon syntax in the parity evidence file
set) is corroborated.

## 4. Cross-check

- **File identity**: 13 L / 720 B / `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`
  — tracked, clean, **NL-terminated**. **0 drift** vs the live re-measure (several
  minutes ago). This is the **twenty-first** s26 cover of C9 L1-L13 (twenty earlier
  covers already on disk).
- **Byte-exactness of the table**: all 13 rows in §2 were re-derived fresh from the live
  file and re-verified byte-for-byte (first/last backtick extraction; **0 mismatches**).
  Window = 720 B (the whole file).
- **Window statistics**: 1 non-ASCII line (L13 em-dash), 0 trailing-space lines, 2
  truly-empty lines (L6, L10), longest = L2 (173 c).
- **Consistency**: the `!`-inverted grep found no matches (exit 0, empty output) —
  corroborating that **none** of the four parity-evidence files contain `pytest.approx`,
  `max_diff <`, or an explicit `1e-[0-9]` epsilon syntax.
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
  - `work-p5-c9-l1-13-facts-az-s26.md` (1,920 B, `cb633bf7…`)

## 5. Conclusion

`phase5-results/c9-no-tolerance-grep.txt` is **13 logical lines / 720 B**, SHA-256
**`a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`**, tracked, clean,
**NL-terminated**, **pure ASCII except the single em-dash on L13** (the only
non-ASCII character in the file), **0 trailing-space lines**, **2 truly-empty lines**
(L6, L10). All 13 lines are quoted byte-exact above. The file records an inverted-regex
grep for `pytest.approx` / `max_diff <` / `1e-[0-9]` over the four parity-evidence files
(`tests/test_*parity*.py` glib, `tests/test_codec_parity_matrix.py`,
`tests/test_codec_determinism.py`, `memdio-rs/tests/byte_parity.rs`), with the
tool/host/OS block, scope note (with explicit exclusion of
`test_rust_dsp_cross_language.py`), **exit 0** (no matches), and the **empty output**
confirmation. **0 drift** vs the live source and the twenty earlier s26 covers of this
window; the grep command was **not** re-executed.

*Read-only. No source, test, evidence, plan, decision, or review file was edited; no
Git mutation; no network; no benchmark. Only static reads (`wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, and an in-memory Python byte-level rescan for
non-ASCII / trailing-space / leading-space / length over the L1-L13 window) were used.*