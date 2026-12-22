# P5-C9-L1-13-BM-S26 — all 13 lines of c9-no-tolerance-grep.txt, verbatim

**Task:** Quote all 13 lines of `phase5-results/c9-no-tolerance-grep.txt` verbatim (byte-exact).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
or decision file was edited; no Git mutation; no network; no benchmark. The C9 grep was **not**
re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c9-no-tolerance-grep.txt` |
| **Lines (`wc -l`)** | **13** |
| **Bytes (`wc -c`)** | **720 B** |
| **SHA-256** | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` |
| Git | tracked, clean |
| mtime | 2026-12-16 18:45:20Z |
| Final byte | `\n` (newline-terminated; 13 `\n` bytes = 13 physical lines) |
| Non-ASCII | **1 em-dash** (U+2014 `—`) on **L13**; L1–L12 are pure ASCII |

The file is exactly 13 lines, so the whole file is quoted below.

## 2. All 13 lines verbatim (byte-exact)

| Line | Content (byte-exact) |
|---:|---|
| **L1** | `Exact command (run from /home/node/work/memdio):` |
| **L2** | `    ! grep -rnE 'pytest\.approx\|max_diff *<\|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` |
| **L3** | `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| **L4** | `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| **L5** | `UTC timestamp: 2026-12-16T18:45:09Z` |
| **L6** | *(empty line)* |
| **L7** | `Scope: verbatim criterion-9 file set per plans/phase5-exit-criteria.md and the` |
| **L8** | `supervisor decision in decisions.md (2026-12-13). tests/test_rust_dsp_cross_language.py` |
| **L9** | `is out of scope and was not scanned.` |
| **L10** | *(empty line)* |
| **L11** | `Exit code: 0 (expected: inverted grep found no matches)` |
| **L12** | `Output:` |
| **L13** | `    (no output — empty match set)` (1 em-dash `—`) |

Every line is newline-terminated (each carries a trailing `$` in the `cat -A` capture); L13 is the
file's final line. L6 and L10 are empty lines. L13 is the only non-ASCII line (1 em-dash U+2014).

## 3. Line-level reading

- **L1** — the command label: **exact command, run from** the repo root `/home/node/work/memdio`
  (the working-directory header field).
- **L2** — the **exact command** (4-space-indented, verbatim): the **inverted** extended grep
  `! grep -rnE 'pytest\.approx\|max_diff *<\|1e-[0-9]'` over the **criterion-9 file set**:
  `tests/test_*parity*.py`, `tests/test_codec_parity_matrix.py`, `tests/test_codec_determinism.py`,
  `memdio-rs/tests/byte_parity.rs`. (These four tokens resolve to the 6 in-scope files — 4
  `*parity*.py` glob matches, `test_codec_parity_matrix.py` repeated explicitly = one duplicate,
  plus the 2 new explicit paths `test_codec_determinism.py` and `memdio-rs/tests/byte_parity.rs`.)
- **L3** — tool versions: **GNU grep 3.8**, **GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)**
  (the tool-version header field).
- **L4** — host OS: **Debian GNU/Linux 12 (bookworm)**, Linux 7.0.0-38-generic x86_64 (the
  host-OS header field).
- **L5** — UTC timestamp: **2026-12-16T18:45:09Z** (the UTC header field; +11 s before the mtime
  18:45:20Z).
- **L6** — blank separator.
- **L7–L9** — the **Scope** block (3 wrapped lines): the scan covers the **verbatim criterion-9 file
  set** per `plans/phase5-exit-criteria.md` **and the supervisor decision in `decisions.md`
  (2026-12-13)**; `tests/test_rust_dsp_cross_language.py` is **out of scope and was not scanned**
  (its sole `1e-10` at L237 is a documented divide-by-zero guard, not an acceptance predicate).
- **L10** — blank separator.
- **L11** — the **exit line**: `Exit code: 0 (expected: inverted grep found no matches)` — exit
  code **0** is the required outcome for an inverted grep (pass = no numeric-tolerance predicate
  found).
- **L12** — `Output:` label.
- **L13** — the recorded output: `(no output — empty match set)` — the em-dash separator (U+2014);
  corroborates the exit-0 / no-match conclusion.

## 4. Cross-check

- Identity (13 L / 720 B / sha `a3e5cb74…`) is **identical** to the earlier C9 tasks this session
  (`work-p5-c9-l1-13-bd-s26.md`, `work-p5-c9-manifest-diff-ad-s26.md`, and the
  `work-p5-c9-evidence-sha-check-fix-s26.md` corrected report, all of which recorded 720 B / 13 L /
  sha `a3e5cb74…`) — **live re-measure confirms 0 drift**.
- L2 is the exact 169-char criterion-9 proof command, byte-identical to
  `plans/phase5-exit-criteria.md:13` (verified in the C9 evidence-sha-check tasks).
- The **Scope** block (L7–L9) records the `test_rust_dsp_cross_language.py` out-of-scope carve-out,
  consistent with the 2026-12-13 supervisor decision and with the separate-out-of-scope-file wording
  used elsewhere.
- **L11 `Exit code: 0`** + **L13 empty-match set** together are the criterion-9 no-numeric-tolerance
  proof: zero tolerance predicates (`pytest.approx` / `max_diff <` / `1e-<n>`) found in the six
  in-scope files.
- The **four required header fields** are all present in the first 5 lines (L1 working directory,
  L3 tool version, L4 host OS, L5 UTC) — the same header-completeness fact established in the
  `work-p5-c9-evidence-sha-check-fix-s26.md` corrected report (the source report's old "INCOMPLETE"
  claim was itself wrong).

## 5. Conclusion

`phase5-results/c9-no-tolerance-grep.txt` is **13 lines / 720 B**, SHA-256
**`a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`**, tracked, clean, mtime
2026-12-16 18:45:20Z, newline-terminated, with **1 em-dash on L13** (L1–L12 pure ASCII). **All 13
lines** (the whole file) are quoted byte-exact above: the command label (L1), the exact inverted
`! grep -rnE 'pytest\.approx\|max_diff *<\|1e-[0-9]'` over the criterion-9 file set (L2), tool
versions (L3), host (L4), UTC (L5), the blanks (L6, L10), the Scope carve-out block
(`test_rust_dsp_cross_language.py` out of scope per the 2026-12-13 supervisor decision, L7–L9),
**`Exit code: 0`** (L11), `Output:` (L12), and the empty-match-set note (L13). The record captures
the criterion-9 no-numeric-tolerance proof: exit 0, zero hits, six in-scope files, all four required
header fields present. **0 discrepancies; no file was modified; no command re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C9 grep was not re-executed.*