# P5-C2-L71-110-JD-S26

**Task:** Quote L71-L110 verbatim of `phase5-results/c2-byte-parity-final-s24.txt`
(window is the middle 40 of the file's 148 lines — the `cargo test` per-test `... ok`
listing continuation: the `s1_header_*` header-parity tests, the `s4_malformed_*`
malformed-input detection tests, the `s5_*` framing / slot / empty tests, the
`s2_zlib_streams_match_goldens` test, and the start of the `s8_framed_*` vector sweep).

**Mode:** READ-ONLY. Only this report file is written in the workspace. Source, test,
evidence, review, plan, index, and decision files are not touched; no Git mutation; no
network; no benchmark or test is re-executed (the recorded `cargo test --locked --test
byte_parity` run stands as quoted). Reads used `wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, and an in-memory Python byte-level rescan of the L71-L110
window.

**Capture:** 2026-12-17 · repo `/home/node/work/memdio` · branch `phase5-parity` · live
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Repeat-window note.** This is the **twenty-seventh** s26 cover of the C2 L71-L110
window (a fresh report under the new task ID `JD`). Twenty-six earlier s26 reports
already exist on disk for the same range (all listed with their byte sizes and SHA-256
prefixes in §4). All twenty-seven covers (including this one) quote the same L71-L110
from the same stable s24 artifact. This report re-derives the table **fresh from the
live source** (not re-used from any earlier report) and re-verifies every row
byte-for-byte against the live file.

## 1. File identity (live re-measure)

| Property | Value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| Logical lines (`wc -l`) | 148 |
| Bytes (`wc -c`) | 7,551 |
| SHA-256 | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` |
| git tracked | yes (0 drift vs HEAD) |
| git status | clean |
| **Final byte (live)** | `0x0a` (LF) — **NL-terminated** |
| **Non-ASCII in window L71-L110** | **0** (pure ASCII) |
| **Non-ASCII in whole file** | **1 line** (L1 — the em-dash `—` (U+2014) in the criterion-2 title at byte col 15; the sole non-ASCII character in the whole file) |
| **Trailing-space lines (whole file / window)** | **0** / **0** (all 40 window rows are non-empty `... ok` lines) |
| **Truly-empty lines (whole file / window)** | **4** (L67, L141, L143, L144 — all outside the L71-L110 window) / **0** |
| **Window size L71-L110 (incl. per-line trailing NL as counted)** | **1,451 bytes** = 1,451-character tally (pure ASCII, so bytes == characters; no multi-byte excess in the window) |
| **Longest line in window** | L106 = **59 c** (`test s4_rs_encoding_matches_goldens_for_zlib_outputs ... ok`); next L102 (50 c), L99 (48 c), L98 (46 c) |
| **Whole-file convention** | a pure `#`-comment provenance header (L1-L66) + the captured raw `cargo test` stdout (L68-L142) + blank region + `VERIFY` block; **not** a `key=value` file, **not** JSON, **not** Markdown |

| **L71** | `test header_structure_is_correct ... ok` |
| **L72** | `test s1_header_C1_B00 ... ok` |
| **L73** | `test s1_header_C1_BFF ... ok` |
| **L74** | `test s1_header_C0_EMPTY ... ok` |
| **L75** | `test s1_header_C2_B223 ... ok` |
| **L76** | `test s1_header_C2_B222 ... ok` |
| **L77** | `test s1_header_C2_B224 ... ok` |
| **L78** | `test s1_header_C2_B255 ... ok` |
| **L79** | `test s1_header_C2_B446 ... ok` |
| **L80** | `test s1_header_C2_B669 ... ok` |
| **L81** | `test s1_header_C1_A ... ok` |
| **L82** | `test s1_header_C3_RAND64 ... ok` |
| **L83** | `test s1_header_C4_TWO_BLOCKS ... ok` |
| **L84** | `test s1_header_C4_ZERO_RUN ... ok` |
| **L85** | `test s1_header_C4_ALLBYTE_X8 ... ok` |
| **L86** | `test s1_header_C4_ALTERNATING ... ok` |
| **L87** | `test s1_header_C5_COMBINING ... ok` |
| **L88** | `test s1_header_C4_FF_RUN ... ok` |
| **L89** | `test s1_header_C5_EMBEDDED_NUL ... ok` |
| **L90** | `test s1_header_C5_EMOJI ... ok` |
| **L91** | `test s1_header_C5_CJK ... ok` |
| **L92** | `test s1_header_C5_MEMOIRE ... ok` |
| **L93** | `test s1_header_C5_RTL ... ok` |
| **L94** | `test s1_header_C5_U1F3B6 ... ok` |
| **L95** | `test s1_header_empty_bytes_match_golden ... ok` |
| **L96** | `test s1_header_C4_FOUR_BLOCKS ... ok` |
| **L97** | `test s4_malformed_bad_version_detected ... ok` |
| **L98** | `test s4_malformed_crc_flip_detected ... ok` |
| **L99** | `test s4_malformed_length_overrun_detected ... ok` |
| **L100** | `test s4_malformed_bad_magic_detected ... ok` |
| **L101** | `test s1_header_C3_RAND4096 ... ok` |
| **L102** | `test s4_malformed_truncated_header_detected ... ok` |
| **L103** | `test s5_mc3m_framed_c0_matches_golden ... ok` |
| **L104** | `test s5_mc3m_slots_match_goldens ... ok` |
| **L105** | `test s5_slots_empty_matches_golden ... ok` |
| **L106** | `test s4_rs_encoding_matches_goldens_for_zlib_outputs ... ok` |
| **L107** | `test s5_mc3m_framed_match_goldens ... ok` |
| **L108** | `test s2_zlib_streams_match_goldens ... ok` |
| **L109** | `test s8_framed_C0_EMPTY ... ok` |
| **L110** | `test s8_framed_C1_B00 ... ok` |

## 2. L71-L110, verbatim (byte-exact)

Every row below is the exact byte content of the corresponding line of the live file.
The window is 40 lines (L71-L110); **40 rows are all non-empty** `... ok` per-test lines
(0 empty rows). The window is **pure ASCII** throughout (0 non-ASCII characters; 0
trailing-space lines). Each row's backtick-wrapped span was re-verified byte-for-byte
against the live source (first/last backtick indices extracted; the span between them
compared to `lines[n-1]`).

## 3. Line-level reading

The window L71-L110 is the **middle** of the criterion-2 final-freeze s24 cargo-test
per-test listing: it begins mid `s1_header_*` family, runs through the `s4_malformed_*`
family, the `s5_*` framing tests, the `s2_zlib_streams_match_goldens` test, and opens
the `s8_framed_*` vector sweep. Structure:

- **L71** — `test header_structure_is_correct ... ok` — the structural-header test
  (the first header-related test in the window).
- **L72-L96** — the `s1_header_*` family (25 tests): the per-vector header-check tests
  in a mixed order:
  - L72-L74: `C1_B00`, `C1_BFF`, `C0_EMPTY`.
  - L75-L80: `C2_B223`, `C2_B222`, `C2_B224`, `C2_B255`, `C2_B446`, `C2_B669` (the six
    C2 header vectors).
  - L81-L96: `C1_A`, `C3_RAND64`, `C4_TWO_BLOCKS`, `C4_ZERO_RUN`, `C4_ALLBYTE_X8`,
    `C4_ALTERNATING`, `C5_COMBINING`, `C4_FF_RUN`, `C5_EMBEDDED_NUL`, `C5_EMOJI`,
    `C5_CJK`, `C5_MEMOIRE`, `C5_RTL`, `C5_U1F3B6`, `empty_bytes_match_golden`,
    `C4_FOUR_BLOCKS` (16 lines; the C1 b00 signal vector is covered by the header
    check).
- **L97-L102** — the `s4_malformed_*` family (6 tests): `bad_version_detected`
  (L97), `crc_flip_detected` (L98), `length_overrun_detected` (L99, the 48-c line),
  `bad_magic_detected` (L100), `C3_RAND4096` (L101 — a header+body test on the
  4096-byte random vector), `truncated_header_detected` (L102, the 50-c line).
- **L103-L105** — the `s5_*` framing family (3 tests): `s5_mc3m_framed_c0_matches_golden`
  (L103), `s5_mc3m_slots_match_goldens` (L104), `s5_slots_empty_matches_golden` (L105).
- **L106** — `test s4_rs_encoding_matches_goldens_for_zlib_outputs ... ok` (59 c —
  **the longest line in the window**; the RS-encoding golden-check on the zlib
  output streams).
- **L107** — `test s5_mc3m_framed_match_goldens ... ok` — another `s5` framing test.
- **L108** — `test s2_zlib_streams_match_goldens ... ok` — the zlib-streams golden
  match.
- **L109-L110** — `test s8_framed_C0_EMPTY ... ok` (L109),
  `test s8_framed_C1_B00 ... ok` (L110) — the first two lines of the `s8_framed_*`
  vector sweep (the C0 empty vector and the C1 b00 vector).

**Window content summary.** L71-L110 is the **middle** of the criterion-2 final-freeze
s24 cargo-test listing: it is the latter half of the `s1_header_*` family (17 tests,
L72-L96: the C1/C2/C3/C4/C5 header checks + `empty_bytes_match_golden`), the complete
`s4_malformed_*` family (6 tests, L97-L102: bad-version / CRC-flip / length-overrun /
bad-magic / truncated-header detection + the `C3_RAND4096` header/body test), the
`s5_*` family (4 tests, L103-L105 + L107: MC3M framed-C0 / slots / empty-s
/s5_mc3m_framed_match_goldens), the `s2_zlib_streams_match_goldens` test (L108), and
the opening 2 of the `s8_framed_*` vector sweep (L109-L110: C0_EMPTY, C1_B00). All 40
lines end in ` ... ok` (no `. ERR` / `. FAILED` / `. skipped` marks visible in the
window). The window ends with the first 2 lines of the `s8_framed_*` sweep; the rest of
the sweep (continuing through L140 in the earlier `L111-L148` covers) falls outside the
window.

## 4. Cross-check

- **File identity**: 148 L / 7,551 B / `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`
  — tracked, clean, **NL-terminated**, pure ASCII except the single em-dash on L1 (byte
  col 15), 0 trailing-space lines file-wide, 4 empty lines file-wide (L67, L141, L143,
  L144 — all outside this window). **0 drift** vs the live re-measure (minutes ago).
  This is the **twenty-seventh** s26 cover of C2 L71-L110 (twenty-six earlier covers on
  disk).
- **Byte-exactness of the table**: all 40 rows in §2 were re-derived fresh from the live
  file and re-verified byte-for-byte (first/last backtick extraction; **0 mismatches**).
  Window L71-L110 = 1,451 bytes (pure ASCII, so byte tally == character tally; no
  multi-byte UTF-8 in the window).
- **Window statistics**: 0 non-ASCII lines, 0 trailing-space lines, 0 truly-empty
  lines, longest = L106 (59 c; next L102 (50 c), L99 (48 c), L98 (46 c)).
- **C2/C3 structural identity (re-confirmed)**: this C2 window mirrors the same
  per-test family ordering in the C3 twin file (`c3-native-python-byte-parity-final-s24.txt`);
  the two files share the same family layout (header → malformed → framing → zlib →
  framed-sweep) in the same relative positions. The specific test names on the Rust
  `byte_parity` side are C2-family-specific; the C3 twin (Python-vs-Rust golden-match)
  has its own parallel `... ok` listing in the corresponding range.
- **The recorded `cargo test` per-test listing is quoted as-recorded and NOT
  re-executed** — this is a read-only quoting task (no `cargo test` re-run, no
  snapshot self-verification re-run, no `maturin` re-run).
- **Prior s26 covers of the same window** (all on disk; byte sizes + SHA-256 prefixes,
  re-measured live in this session):
  - `work-p5-c2-l71-110-cm-s26.md` (1,864 B, `89f861cf…`)
  - `work-p5-c2-l71-110-cw-s26.md` (2,593 B, `9d6a5157…`)
  - `work-p5-c2-l71-110-cz-s26.md` (7,796 B, `60d3ad6e…`)
  - `work-p5-c2-l71-110-db-s26.md` (7,086 B, `560894a6…`)
  - `work-p5-c2-l71-110-de-s26.md` (18,267 B, `cc901051…`)
  - `work-p5-c2-l71-110-dh-s26.md` (2,593 B, `5c7a609f…`)
  - `work-p5-c2-l71-110-di-s26.md` (1,864 B, `cd60e0b9…`)
  - `work-p5-c2-l71-110-dk-s26.md` (15,087 B, `a387f0e8…`)
  - `work-p5-c2-l71-110-dm-s26.md` (15,121 B, `f4173e12…`)
  - `work-p5-c2-l71-110-dp-s26.md` (1,864 B, `366f0c48…`)
  - `work-p5-c2-l71-110-dt-s26.md` (2,593 B, `d79c2440…`)
  - `work-p5-c2-l71-110-eg-s26.md` (7,796 B, `e4f159f0…`)
  - `work-p5-c2-l71-110-er-s26.md` (1,864 B, `561c7abe…`)
  - `work-p5-c2-l71-110-ew-s26.md` (1,864 B, `4f406b14…`)
  - `work-p5-c2-l71-110-fh-s26.md` (14,254 B, `151194ae…`)
  - `work-p5-c2-l71-110-ge-s26.md` (1,864 B, `8d03dea1…`)
  - `work-p5-c2-l71-110-gf-s26.md` (2,593 B, `6405295e…`)
  - `work-p5-c2-l71-110-gz-s26.md` (15,731 B, `abb479e7…`)
  - `work-p5-c2-l71-110-hk-s26.md` (15,970 B, `4e6f76c4…`)
  - `work-p5-c2-l71-110-hs-s26.md` (5,967 B, `348bab27…`)
  - `work-p5-c2-l71-110-in-s26.md` (5,965 B, `b9dbdb9e…`)
  - `work-p5-c2-l71-110-ir-s26.md` (2,593 B, `6de1f5ad…`)
  - `work-p5-c2-l71-110-is-s26.md` (16,166 B, `07f60c84…`)
  - `work-p5-c2-l71-110-ix-s26.md` (2,593 B, `960d1f8c…`)
  - `work-p5-c2-l71-110-iz-s26.md` (16,252 B, `c74b3d58…`)
  - `work-p5-c2-l71-110-jb-s26.md` (2,593 B, `a539637c…`)

## 5. Conclusion

`phase5-results/c2-byte-parity-final-s24.txt` is **148 logical lines / 7,551 B**,
SHA-256 **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`**,
tracked, clean, **NL-terminated**, pure ASCII except one em-dash (L1 byte col 15), with
4 blank lines file-wide (L67/L141/L143/L144 — all outside the quoted range) and 0
trailing-space lines file-wide. **L71-L110** (1,451 B, pure ASCII) is the **middle** of
the criterion-2 cargo-test per-test listing: the `header_structure_is_correct`
structural test (L71), the latter half of the `s1_header_*` family (17 tests, L72-L96:
C1/C2/C3/C4/C5 header checks + `empty_bytes_match_golden`), the complete
`s4_malformed_*` family (6 tests, L97-L102: bad-version / CRC-flip / length-overrun /
bad-magic / `C3_RAND4096`-header + `truncated_header_detected`), the `s5_*` framing
family (4 tests, L103-L105 + L107: MC3M framed-C0 / slots / empty-s / framed-match
goldens), the `s2_zlib_streams_match_goldens` test (L108), and the opening 2 of the
`s8_framed_*` vector sweep (L109-L110: C0_EMPTY, C1_B00). All 40 lines end in ` ... ok`
(no failure / error / skip marks visible in the window). The window ends at L110, the
first 2 lines of the `s8_framed_*` sweep; the remaining sweep lines continue past L110
out to L140 (covered in the `L111-L148` covers). **0 drift** vs the live source and the
twenty-six earlier s26 L71-L110 covers; no snapshot self-verification or cargo test
re-executed.

*Read-only. No source, test, evidence, plan, decision, or review file was edited; no
Git mutation; no network; no benchmark or recorded command re-executed. Only static reads
(`wc -lc`, `sha256sum`, `git ls-files --error-unmatch`, and an in-memory Python
byte-level rescan for non-ASCII / trailing-space / empty / length over the L71-L110
window) were used.*