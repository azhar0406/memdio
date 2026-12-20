# P5-C9-CLAIMS-CHECK-FIX-S26 — work-p5-c9-claims-s26.md claims vs. live files (corrected)

**Task (fix):** Correct `plans/work-p5-c9-claims-check-s26.md` per the review
`plans/review-work-p5-c9-claims-check-s26.md` (verdict CHANGES_REQUESTED, 2 required changes). This
file is the **corrected sibling**; the original is preserved unchanged. No other file is edited.
**Mode:** READ-ONLY. Only this file is written. No source edits, no Git mutations, no network, no
benchmark. Verification = static re-reads, live grep re-runs (read, no-write), blob identity,
`git show` historical-blob reads (both read-only), and 120-s `timeout`.
**Changes applied (2):**
- **(1)** Correct the six-file expansion and out-of-scope wording: row 12 (`:24`) now states the
  correct expansion; conclusion item 3 (`:41`) no longer calls the DSP file "1-of-6".
- **(2)** Replace the unsupported “content unchanged” / byte-identity inference in row 14 (`:26`)
  with the zero-match-stability property, add the historical-scan evidence, and not equate it with
  unchanged bytes.
All other facts (rows 1–11, 13, 15–17; conclusions 1, 2, 4, 5) are **unchanged and reproduce live**.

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
| 12 | **FILE SET (corrected).** The C9 command's file set expands to **6 unique files**. The `tests/test_*parity*.py` glob matches **4** files — `test_codec_parity_matrix.py`, `test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py`, `test_parity_native_locator.py` — and `test_codec_parity_matrix.py` is additionally named explicitly in the command, so it appears **twice (once as a glob match, once explicitly = one duplicate)**. The command's other two explicitly named paths, `test_codec_determinism.py` and `memdio-rs/tests/byte_parity.rs`, are the **two new** files. So the calculation is **4 glob matches + 2 new explicit paths = 6 unique files**. (`test_codec_determinism.py` is **not** a `tests/test_*parity*.py` glob match — it is one of the two new explicit paths; the original draft's phrase "already in the 4" was wrong.) | Live `ls tests/test_*parity*.py` ⇒ exactly the **4** files above; plus the explicit `test_codec_parity_matrix.py` (duplicate) + `test_codec_determinism.py` + `memdio-rs/tests/byte_parity.rs` = the 6 unique files in the scan set | ✓ (now correct) |
| 13 | `tests/test_rust_dsp_cross_language.py:237` has the only `1e-10` hit; file is **not** in the grep set | `grep -n '1e-10'` ⇒ **L237** (only match); file is **not** in the 6-file scan set (out of scope, correctly) | ✓ |
| 14 | **Zero-match stability across examined states (corrected).** The scanned sources show **zero criterion-tolerance-pattern hits (zero matches) in every examined state** — live (the inner `grep -rnE` returns no matches, exit 1) and at both historical trees. **This is a zero-match property, not a byte-identity claim.** Live mtimes: only `test_codec_parity_matrix.py` (2026-12-16 12:49:58Z) has an mtime **before** the 18:45:09Z evidence run; the other five — `test_codec_determinism.py` (18:55:15Z), `test_native_python_byte_parity.py` (18:55:18Z), `test_loader_pipeline_parity.py` (2026-12-17 03:27:39Z), `test_parity_native_locator.py` (2026-12-17 03:27:43Z), `byte_parity.rs` (2026-12-17 07:16:48Z) — all post-date the run. **Five later mtimes do not show the content is unchanged**, and a live grep returning no matches proves **only the pattern's absence, not byte identity.** The full historical scans corroborate zero matches in all six files at both refs: `git show dfdef82^:<file>` ⇒ **0 hits** in each of the 6; `git show 64fae9b:<file>` ⇒ **0 hits** in each of the 6. **This is the zero-match-stability property across the examined states; it is not equated with unchanged bytes.** | Live mtimes confirm 1 file precedes the run (5 after); `git show dfdef82^:` (blob tree `03c16fc7…`) and `git show 64fae9b:` each yield **0 criterion-pattern hits** in all 6 files; live inner grep exit 1 (no hits). Property = zero-match stability, **not** unchanged content | ✓ (now supported) |
| 15 | **4 copies** of `c9-no-tolerance-grep.txt` exist outside `.git`; all **720 B / 13 L / sha `/a3e5cb74…`/tracked** | `find . -name 'c9-no-tolerance-grep.txt'` (minus `.git`, `.venv`) ⇒ 4 paths (live + 3 in two nested snapshot trees). Live re-measure of each: **720 B / 13 L / sha `a3e5cb74…` / tracked** (all 4) | ✓ |
| 16 | **`INDEX.md` is stale**: `:5` claims c9/c10/c11/c12/c14/c15 are **untracked**; `:19` claims c9 uses wrong command (`grep -r -v`, no inverted `!`); `:40` repeats "Needs rerun" | `INDEX.md:5` verbatim ⇒ c9/c10/c11/c12/c14/c15 untracked (**false** — c9 is now tracked); `INDEX.md:19` verbatim ⇒ "**Untracked;** its command (`grep -r -v ...`)… (no inverted `!`, wrong file set). Re-run needed." (**false** — the file IS tracked and its command IS the correct C9 proof, which exits 0); `:40` ⇒ "c9: Wrong command (no inverted `!`, wrong file set). Needs rerun after source fixes land." (**false** — command is now correct) ⇒ **INDEX is stale on c9** | ✓ (INDEX genuinely stale, as claimed) |
| 17 | The file is **tracked, header-complete** — the earlier "not yet tracked" claim in the older draft is **wrong** | Live: `git ls-files --error-unmatch` succeeds (tracked); all 4 required header fields (command, tool version, host, UTC) present at L1–L5 | ✓ |

**All 17 claims reproduce live. No defect in the source report's underlying facts.** The two
corrected rows (12 and 14) now state the **correct file-set expansion** and the **supported
zero-match-stability property** (replacing the unsupported "content unchanged" inference). The
evidence file is the tracked, header-complete artifact described; the exit marker is corroborated by
the live re-run; the no-tolerance grep is byte-identical to criterion 9 and exits 0 live with zero
hits across all 6 in-scope files; the disclosed INDEX staleness is real (the INDEX row still calls
c9 "untracked / wrong command / needs rerun" though it is now tracked and correct).

## 2. Conclusions (reproduced as claimed, with the two corrections applied)

1. **Evidence identity** (§2): 720 B / 13 L / tracked / blob `b191395581c1384684454a8bb4db1d6709346e85` / mtime 2026-12-16T18:45:20Z. All 4 required header fields (L2 command, L3 tool, L4 host, L5 UTC) present and byte-correct.
2. **Exit marker** (§3): `Exit code: 0 (no matches)` + live inner grep exit **1** + full command exit **0** (6 files scanned) ⇒ no-tolerance property holds on live file set.
3. **Criteria cross-reference (corrected).** criterion-9 command byte-identical to L2 (169=169); supervisor decision `decisions.md:161–162` (scoping note) re-quoted. The **`tests/test_rust_dsp_cross_language.py` file is the separate out-of-scope file** — it is **not one of the six in-scope files** (it does not match the `tests/test_*parity*.py` glob and is not one of the two explicitly named in-scope paths); its only `1e-10` at L237 is the documented divide-by-zero guard. *(The original draft called it "1-of-6 out-of-scope"; corrected to "the separate out-of-scope file, not one of the six.")*
4. **Coverage and 4-copy stability** (§4): the 6-file scan set is fully enumerated (4 glob matches + 2 explicit new paths, one duplicate); the 4 copies all byte-identical (720 B / 13 L / sha `a3e5cb74…`); the INDEX row at `:19` (and `:40`) calling c9 "untracked / wrong command" is **stale** — the file is tracked and correct now.
5. **No new defects.** The only source of failure (c9 recorded as red) is the INDEX editorial staleness, which the report itself discloses (D1). The evidence file is green and tracked.

## 3. What changed vs. the original (work-p5-c9-claims-check-s26.md) and why

- **Change 1 — row 12 (file set) + conclusion 3 (out-of-scope naming).** Original: row 12 said the
  expansion was "4 + test_codec_parity_matrix.py + test_codec_determinism.py (already in the 4) +
  memdio-rs/tests/byte_parity.rs = 6" — i.e. it incorrectly placed `test_codec_determinism.py` as "already
  in" the 2-glob-4 files it is not in. That file does **not** match the `tests/test_*parity*.py` glob; it is
  one of the **two new explicit paths** added to the 2-glob. Corrected: **4 glob matches** (with
  `test_codec_parity_matrix.py` **repeated once = 1 duplicate)** **+ 2 new explicit paths**
  (`test_codec_determinism.py`, `memdio-rs/tests/byte_parity.rs`) = **6 unique files**:
  **4 + 2 = 6**. Conclusion 3 originally called `test_rust_dsp_cross_language.py` "1-of-6
  out-of-scope"; corrected: it is the **separate out-of-scope file**, **not one of the six in-scope files**.
- **Change 2 — row 14 (stability claim).** Original: row 14 asserted "5 of 6 files have mtimes
  after the 18:45:09Z run (**content unchanged**)" and concluded the live inner-grep exit 1 "re-checked
  clean" as evidence of unchanged content. Corrected: the **supported property is zero-match-stability
  across the examined states** — the scanned sources show zero criterion-pattern hits **in every
  examined state** (live + `git show dfdef82^:` + `git show 64fae9b:`, each yielding **0 hits** in all 6
  files). A live grep returning no matches proves **only the pattern's absence, not that bytes are unchanged**,
  and the five later mtimes **do not show content is unchanged**. Only `test_codec_parity_matrix.py`
  has an mtime **before** the 18:45:09Z run; the other five post-date it. The corrected row explicitly
  states this is the **zero-match-stability property**, **not equated with unchanged bytes**.

No other line was altered. All verified facts (rows 1–11, 13, 15–17; conclusions 1, 2, 4, 5; the
evidence identity; the exit marker; the INDEX staleness; the 4-copy stability) are **unchanged and
reproduce live** (re-verified this session).

## 4. Conclusion

Both required changes are applied; the corrected report preserves every unchanged, live-reproducing
fact and corrects (1) the **6-file expansion** (4 glob matches + 2 new explicit paths = 6; the DSP file
is the **separate out-of-scope file**, not "1 of 6") and (2) the **stability claim** (replaces the
unsupported "content unchanged" / byte-identity inference with the **zero-match-stability property
across the examined states**, supported by the live exit-1 and the two historical `git show` scans
yielding **0 hits in all 6 files** at both `dfdef82^` and `64fae9b`, and **not equated with
unchanged bytes**). **0 residual unsupported claims; no other file was modified; no source, plan,
decision, or evidence file edited; no Git mutation; no benchmark; the C9 command and the live greps
were read-only and re-runs were no-write.**

*Read-only. No test body, benchmark, or criterion re-execution performed; the live grep re-runs and
`git show` historical-blob reads are read (no file modified). No source, plan, decision, or evidence file
was edited; no Git mutation; only this corrected report was written.*