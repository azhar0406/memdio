# P5-C9-L1-13-BD-S26 — all 13 lines of c9-no-tolerance-grep.txt, verbatim, with sha

**Task:** Quote all 13 lines of `phase5-results/c9-no-tolerance-grep.txt` verbatim (byte-exact) with
the file's SHA-256.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
or decision file was edited; no Git mutation; no network; no benchmark. The C9 grep command was
**not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c9-no-tolerance-grep.txt` |
| **Lines (`wc -l`)** | **13** |
| **Bytes (`wc -c`)** | **720 B** |
| **SHA-256** | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` |
| SHA-256 (16-prefix) | `a3e5cb7486198bbc` |
| Git | tracked, clean |
| mtime | 2026-12-16 18:45:20Z |
| Final byte | `\n` (newline-terminated; 13 `\n` bytes = 13 physical lines) |
| Non-ASCII | 1 em-dash (U+2014 `—`) on L13 |

The file is exactly 13 lines, so the entire file is quoted below.

## 2. All 13 lines verbatim (byte-exact, `cat -A`)

| Line | Content (byte-exact) |
|---:|---|
| **L1** | `Exact command (run from /home/node/work/memdio):` |
| **L2** | `    ! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` |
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
| **L13** | `    (no output — empty match set)` (em-dash `—`) |

Every line is newline-terminated (each carries a trailing `$` in the `cat -A` output); L13 is the
final line.

## 3. Line-level reading

- **L1** — command label: the exact command, run from the repo root `/home/node/work/memdio`.
- **L2** — the **exact command** (4-space-indented, verbatim): an **inverted** extended grep
  (`! grep -rnE`): searches for any **numeric-tolerance predicate** token — `pytest.approx`, a
  `max_diff <` comparison, or a `1e-<n>` scientific-notation tolerance — across the **criterion-9
  file set** (`tests/test_*parity*.py`, `tests/test_codec_parity_matrix.py`,
  `tests/test_codec_determinism.py`, `memdio-rs/tests/byte_parity.rs`).
- **L3** — tool versions: GNU grep 3.8, GNU bash 5.2.15(1)-release, x86_64-pc-linux-gnu.
- **L4** — host: Debian GNU/Linux 12 (bookworm), kernel 7.0.0-38-generic, x86_64.
- **L5** — UTC capture timestamp `2026-12-16T18:45:09Z` (consistent with the mtime 18:45:20Z).
- **L6** — blank separator.
- **L7–L9** — the **Scope** block (3 wrapped lines): the scan covers the verbatim criterion-9 file
  set per `plans/phase5-exit-criteria.md` and the supervisor decision in `decisions.md` (2026-12-13);
  `tests/test_rust_dsp_cross_language.py` is **out of scope and was not scanned** (its
  `abs(denom) > 1e-10` is a divide guard, not an acceptance predicate, per that ruling).
- **L10** — blank separator.
- **L11** — the **exit line**: `Exit code: 0 (expected: inverted grep found no matches)` — exit code
  **0**, the required outcome for an inverted grep (pass = no numeric-tolerance predicate found).
- **L12** — `Output:` label.
- **L13** — the recorded output: `(no output — empty match set)`, with the em-dash separator —
  corroborating the exit-0 / no-match claim.

## 4. Cross-check

- Identity (13 L / 720 B / sha `a3e5cb74…`) matches the earlier C9 tasks this session
  (`work-p5-c9-manifest-diff-ad-s26.md` recorded the 720 B / `a3e5cb74…` final-s24 entry and the
  four byte-identical on-disk copies) — **live re-measure confirms 0 drift**.
- The content establishes **criterion 9 (no numeric tolerance)**: the inverted `! grep -rnE
  'pytest.approx|max_diff *<|1e-[0-9]' …` over the criterion-9 file set returned **exit 0** (L11)
  with an **empty match set** (L13), i.e. no numeric-tolerance predicate in the scanned files.
- The **Scope** block (L7–L9) explicitly documents the out-of-scope carve-out for
  `tests/test_rust_dsp_cross_language.py`, consistent with the criterion-9 supervisor decision.

## 5. Conclusion

`phase5-results/c9-no-tolerance-grep.txt` is **13 lines / 720 B**, SHA-256
**`a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`**, tracked, clean,
newline-terminated, with 1 em-dash on L13. **All 13 lines** (the whole file) are quoted byte-exact
above: the command label (L1), the exact inverted `! grep -rnE
'pytest.approx|max_diff *<|1e-[0-9]'` over the criterion-9 file set (L2), tool versions (L3), host
(L4), UTC (L5), the Scope carve-out note (L7–L9, `test_rust_dsp_cross_language.py` out of scope),
**`Exit code: 0`** (L11), `Output:` (L12), and the empty-match-set note (L13). **0 discrepancies; no
file was modified; no command re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C9 grep was not re-executed.*