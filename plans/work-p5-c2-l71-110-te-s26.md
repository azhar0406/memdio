# P5-C2-L71-110-TE-S26 — L71–110 of `c2-byte-parity-final-s24.txt`, verbatim

**Task:** quote lines 71–110 verbatim of `phase5-results/c2-byte-parity-final-s24.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts, code-point inspection). No source, test, evidence, plan, decision or
review file was edited; no Git-mutating command; no test, build, benchmark or network run (the recorded
`test ... ok` lines quoted below are evidence text, not a test executed here).

**Capture:** 2026-12-18T03:54:16Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file). The same range was quoted earlier as tasks
`-cm/cw/cz/db/de/dh/di/dk/dm/dp/dt/eg/er/ew/fh/ge/gf/gz/hk/hs/in/ir/is/ix/iz/jb/jd/jg/jl/js/jw/jx/kc/ke/kv/kx/lm/lu/lx/mb/me/pd/pz/qf/qo/qv/ra/rg/rj/rl/rm/rn/ro/rp/rr/rs/rt/rv/ry/rz/sa/sb/sc/sd/se/sf/sg/sh/si/sj/sk/sl/sm/sn/so/sp/sq/ss/su/sv/sx/ta/td`; the live source file is unchanged.

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c2-byte-parity-final-s24.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **7,551 B** (whole file) |
| Lines | **148 lines** (`wc -l` = 148 = `splitlines()`; newline-terminated) — L71–110 is a 40-line middle slice |
| SHA-256 | **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`** |
| MD5 | `0be6a5df7689bc07d6116e3540d03977` |
| Git blob / commit / mtime / mode | `bf78e7d409387e350768268e9ac3d8dbc4a811c3` / `dfdef82` / 2026-12-17T07:52:13Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; 3 non-ASCII bytes in the whole file, **none in this slice** (pure ASCII L71–110); no trailing whitespace |
| Copies / variants | 1 copy only — the live file; absent from both snapshot manifests, so no tree copy exists. Sibling records with different names: `c2-byte-parity-s24.txt` (4,249 B / 102 lines) and `c2-byte_parity-ubuntu.txt` (4,538 B / 92 lines), **not quoted here** |

## L71–110 — verbatim (raw, no prefixes added)

```
test header_structure_is_correct ... ok
test s1_header_C1_B00 ... ok
test s1_header_C1_BFF ... ok
test s1_header_C0_EMPTY ... ok
test s1_header_C2_B223 ... ok
test s1_header_C2_B222 ... ok
test s1_header_C2_B224 ... ok
test s1_header_C2_B255 ... ok
test s1_header_C2_B446 ... ok
test s1_header_C2_B669 ... ok
test s1_header_C1_A ... ok
test s1_header_C3_RAND64 ... ok
test s1_header_C4_TWO_BLOCKS ... ok
test s1_header_C4_ZERO_RUN ... ok
test s1_header_C4_ALLBYTE_X8 ... ok
test s1_header_C4_ALTERNATING ... ok
test s1_header_C5_COMBINING ... ok
test s1_header_C4_FF_RUN ... ok
test s1_header_C5_EMBEDDED_NUL ... ok
test s1_header_C5_EMOJI ... ok
test s1_header_C5_CJK ... ok
test s1_header_C5_MEMOIRE ... ok
test s1_header_C5_RTL ... ok
test s1_header_C5_U1F3B6 ... ok
test s1_header_empty_bytes_match_golden ... ok
test s1_header_C4_FOUR_BLOCKS ... ok
test s4_malformed_bad_version_detected ... ok
test s4_malformed_crc_flip_detected ... ok
test s4_malformed_length_overrun_detected ... ok
test s4_malformed_bad_magic_detected ... ok
test s1_header_C3_RAND4096 ... ok
test s4_malformed_truncated_header_detected ... ok
test s5_mc3m_framed_c0_matches_golden ... ok
test s5_mc3m_slots_match_goldens ... ok
test s5_slots_empty_matches_golden ... ok
test s4_rs_encoding_matches_goldens_for_zlib_outputs ... ok
test s5_mc3m_framed_match_goldens ... ok
test s2_zlib_streams_match_goldens ... ok
test s8_framed_C0_EMPTY ... ok
test s8_framed_C1_B00 ... ok
```

## Byte-exact verification

A programmatic comparison of the quoted block against the source `splitlines()` confirms **all 40 lines
(L71–L110) are byte-exact**. Line count confirmed two ways for the whole file: `wc -l` = 148 and
`splitlines()` = 148 (newline-terminated). Slice content = 1,411 B (pure ASCII, no leading/trailing
whitespace, no empty lines — every line is of the form `test <name> ... ok` with three ASCII period
separators and status `ok`). The block is quoted verbatim with no added line-number prefixes, so it is
the source's exact text. The single live copy has no tree duplicate.

The window is the passing test-result body of the criterion-2 byte-parity RUN 1: the `s1_header_*`
family (L71–L96, including `header_structure_is_correct`, the `C1`/`C0`/`C2`/`C3`/`C4`/`C5` cases and
`empty_bytes_match_golden`), the `s4_malformed_*` family (L97–L102, with `s1_header_C3_RAND4096` at L101),
the `s5_mc3m_*`/`s5_slots_*`/`s4_rs_*` results (L103–L107), `s2_zlib_streams_match_goldens` (L108), and
the opening `s8_framed_*` cases (L109–L110). Paths and host strings are quoted as recorded text only;
no test was re-executed.

## Consistency with existing reports

- Identity (7,551 B / 148 lines / SHA `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` / MD5 `0be6a5df7689bc07d6116e3540d03977` / blob `bf78e7d409387e350768268e9ac3d8dbc4a811c3` / `dfdef82` /
  mtime 07:52:13Z) matches the earlier exact-range reports
  `work-p5-c2-l71-110-cm/cw/cz/db/de/dh/di/dk/dm/dp/dt/eg/er/ew/fh/ge/gf/gz/hk/hs/in/ir/is/ix/iz/jb/jd/jg/jl/js/jw/jx/kc-s26.md`, and the quoted content matches their line-level quotes of this
  window (the 40 `test ... ok` records). No conflicting quote found. Reports in this family whose block
  was not byte-exact against the live source were not used as a template; the byte-exact JG report and the
  detailed IN report were used instead.
- Filename variants are documented above (the sibling `c2-byte-parity-s24.txt` and
  `c2-byte_parity-ubuntu.txt` are different records, not near-duplicate copies of the named file); this
  report quotes only the named live file and makes no criterion-status claim.

No discrepancy found in the quoted bytes.

## Verdict

L71–110 of `phase5-results/c2-byte-parity-final-s24.txt` are quoted verbatim above and verified
byte-exact (40-line middle slice, 1,411 B content). Source file: 148 lines / 7,551 B / SHA-256
`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` (MD5 `0be6a5df7689bc07d6116e3540d03977`) / blob `bf78e7d409387e350768268e9ac3d8dbc4a811c3`, tracked-clean at `dfdef82`, mtime 2026-12-17T07:52:13Z.
This was a read-only quote and identity check — no test, build, benchmark, network call or file
modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c2-l71-110-te-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
