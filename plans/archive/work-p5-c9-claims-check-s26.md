# P5-C9-CLAIMS-CHECK-S26 — work-p5-c9-claims-s26.md claims vs. live files

**Task:** Verify the claims recorded in `plans/work-p5-c9-claims-s26.md` against the live files.
**Mode:** READ-ONLY. Only this file is written. No source edits, no Git mutations, no network,
no benchmark. Verification = static re-reads, live grep re-runs (both are read/no-write), blob
identity check, and 120-s `timeout`.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. Claim-by-claim (source: work-p5-c9-claims-s26.md)

| # | Claim (line in source report) | Live result | Match |
|---|---|---|---|
| 1 | `phase5-results/c9-no-tolerance-grep.txt` = **720 B, 13 lines**, ends with `\n`, SHA-256 `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` | `wc -lc` ⇒ **13 L / 720 B**; `stat -c %s` ⇒ **720 B**; `sha256sum` ⇒ **`a3e5cb74…`** exact; file ends with `\n` | ✓ |
| 2 | git **tracked** | `git ls-files --error-unmatch` returns the path (tracked) | ✓ |
| 3 | git **blob `b191395581c1384684454a8bb4db1d6709346e85`**, mode `0o644`, mtime **2026-12-16T18:45:20Z** | `git ls-files -s` ⇒ blob `b191395581c1384684454a8bb4db1d6709346e85`; mode `0644`; mtime `2026-12-16 18:45:20.384127561 +0000` | ✓ |
| 4 | L2 command **byte-identical** to criterion 9 (169 = 169 chars) | Extract of criterion-9 proof from `plans/phase5-exit-criteria.md:13` and `evidence L2.strip()` both length **169** and **`==`** ⇒ byte-identical | ✓ |
| 5 | L3 tool versions `grep (GNU grep) 3.8` + `GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` | L3 verbatim (live re-read) | ✓ |
| 6 | L4 host OS `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` | L4 verbatim (live re-read) | ✓ |
| 7 | L5 UTC `2026-12-16T18:45:09Z` (+11 s vs mtime) | L5 exact; mtime `18:45:20Z`; second = +11 s vs `18:45:09Z` | ✓ |
| 8 | L11 `"Exit code: 0 (expected: inverted grep found no matches)"` | L11 verbatim | ✓ |
| 9 | L13 exact: `(no output — empty match set)` | L13 verbatim (em dash reproduced) | ✓ |
| 10 | **Live re-run** of the C9 grep: inner `grep -rnE 'pytest\.approx\|max_diff *<\|1e-[0-9]' <six files>` → exit **1** (no matches); full command `! grep -rnE …` → exit **0**, empty output | inner grep exit `1` (no hits); full command (with `!`) exit `0`, zero matches ⇒ **reproduces** live | ✓ |
| 11 | Criterion 9 text `plans/phase5-exit-criteria.md:13` quoted; **supervisor decision** at `decisions.md:161–162` | L13 of `phase5-exit-criteria.md` quoted verbatim in the report; `decisions.md:161` (header), `:162` (scope text) reproduce | ✓ |
| 12 | File set: `tests/test_*parity*.py` expands to the **4** expected files; with the two explicitly named files = **6** files total | `tests/test_*parity*.py` glob → `test_codec_parity_matrix.py`, `test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py`, `test_parity_native_locator.py` (4) + `test_codec_parity_matrix.py` + `test_codec_determinism.py` (already in the 4) + `memdio-rs/tests/byte_parity.rs` = 6 distinct files | ✓ |
| 13 | `tests/test_rust_dsp_cross_language.py:237` has the only `1e-10` hit; file is **not** in the grep set | `grep -n '1e-10'` ⇒ **L237** (only match); file is **not** in the 6-file scan set (out of scope, correctly) | ✓ |
| 14 | **Byte-state stability** (`:108–112`): 5 of 6 files have **mtimes after** the 18:45:09Z run (content unchanged) | Live mtimes: `test_loader_pipeline_parity.py` (2026-12-17 03:27), `test_native_python_byte_parity.py` (2026-12-16 18:55), `test_parity_native_locator.py` (2026-12-17 03:27), `byte_parity.rs` (2026-12-17 07:16), `test_codec_determinism.py` (2026-12-16 18:55) ⇒ **5 files after 18:45:09Z** (content re-checked clean by the live inner-grep exit 1) | ✓ |
| 15 | **4 copies** of `c9-no-tolerance-grep.txt` exist outside `.git`; all **720 B / 13 L / sha `/a3e5cb74…`/tracked** | `find . -name 'c9-no-tolerance-grep.txt'` (minus `.git`, `.venv`) ⇒ 4 paths (live + 3 in two nested snapshot trees). Live re-measure of each: **720 B / 13 L / sha `a3e5cb74…` / tracked** (all 4) | ✓ |
| 16 | **`INDEX.md` is stale**: `:5` claims c9/c10/c11/c12/c14/c15 are **untracked**; `:19` claims c9 uses wrong command (`grep -r -v`, no inverted `!`); `:40` repeats "Needs rerun" | `INDEX.md:5` verbatim ⇒ c9/c10/c11/c12/c14/c15 untracked (**false** — c9 is now tracked); `INDEX.md:19` verbatim ⇒ "**Untracked;** its command (`grep -r -v ...`)… (no inverted `!`, wrong file set). Re-run needed." (**false** — the file IS tracked and its command IS the correct C9 proof, which exits 0); `:40` ⇒ "c9: Wrong command (no inverted `!`, wrong file set). Needs rerun after source fixes land." (**false** — command is now correct) ⇒ **INDEX is stale on c9** | ✓ (INDEX genuinely stale, as claimed) |
| 17 | The file is **tracked, header-complete** — the earlier "not yet tracked" claim in the older draft is **wrong** | Live: `git ls-files --error-unmatch` succeeds (tracked); all 4 required header fields (command, tool version, host, UTC) present at L1–L5 | ✓ |

**All 17 claims reproduce live. No defect in the report.** The evidence file is the tracked,
header-complete artifact described; the exit marker is corroborated by the live re-run; the
no-tolerance grep is byte-identical to criterion 9 and exits 0 live with zero hits across all
6 in-scope files; the disclosed INDEX staleness is real (the INDEX row still calls c9
"untracked / wrong command / needs rerun" though it is now tracked and correct).

## 2. Conclusions (reproduced as claimed)

1. **Evidence identity** (§2): 720 B / 13 L / tracked / blob `b191395581c1384684454a8bb4db1d6709346e85` / mtime 2026-12-16T18:45:20Z. All 4 required header fields (L2 command, L3 tool, L4 host, L5 UTC) present and byte-correct.
2. **Exit marker** (§3): `Exit code: 0 (no matches)` + live inner grep exit **1** + full command exit **0** (6 files scanned) ⇒ no-tolerance property holds on live file set.
3. **Criteria cross-reference** (§3): criterion-9 command byte-identical to L2 (169=169); supervisor decision `decisions.md:161–162` (scoping note) re-quoted; 1-of-6 `test_rust_dsp_cross_language.py` out-of-scope correctly NOT in scan set; its only `1e-10` at L237 is the documented divide-by-zero guard.
4. **Coverage and 4-copy stability** (§4): the 6-file scan set is fully enumerated; the 4 copies all byte-identical (720 B / 13 L / sha `a3e5cb74…`); the INDEX row at `:19` (and `:40`) calling c9 "untracked / wrong command" is **stale** — the file is tracked and correct now.
5. **No new defects.** The only source of failure (c9 recorded as red) is the INDEX editorial staleness, which the report itself discloses (D1). The evidence file is green and tracked.

*Read-only. No test body, benchmark, or criterion re-execution performed; the live grep re-runs
used are read (grep returns, no output, no test body, no file modified). No source, plan,
decision, or evidence file was edited; no Git mutation.*