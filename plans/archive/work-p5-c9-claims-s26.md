# WORK — P5 C9 claims, live verification (s26)

**Task:** verify the C9 claims in `plans/work-p5-c9-conditional-s26.md` live.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Verification used `grep`,
`cat`, `wc`, `stat`, `sha256sum`, `find`, `git show/ls-files/log` and in-memory Python. No source,
test, plan, decision, index or evidence file was edited; no Git-mutating command; no benchmark or
pytest run.

**Capture:** 2026-12-17T14:23:24Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Verdict

**Every claim in `work-p5-c9-conditional-s26.md` reproduces live — no defect in the report.** The
evidence file is the tracked, header-complete artifact described, the exit marker is corroborated,
the no-tolerance grep command is byte-identical to criterion 9 and exits 0 live with zero hits
across the six in-scope files, and the disclosed INDEX staleness (D1) is real.

## 1. Evidence identity (§2) — all match

`phase5-results/c9-no-tolerance-grep.txt`: **720 B, 13 lines** (`wc -l`, `splitlines` agree, ends
with `\n`), **SHA-256 `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`**, git
blob `b191395581c1384684454a8bb4db1d6709346e85`, mode `0o644`, mtime 2026-12-16T18:45:20Z,
tracked and clean; last (single) touch `dfdef82` 2026-12-17 08:28:07Z; 0 CRLF, 3 non-ASCII bytes
(the em dash at L13). **All match** `:44–51`.

- **4 copies** outside `.git` found, all 720 B / 13 lines / sha `a3e5cb74…` / tracked — live,
  `source-snapshot-s24/tree`, `source-snapshot-final-s24/tree`, nested final-s24 tree (`:52`).
- **Manifests**: s24 manifest **691 entries, 1 hit**; final manifest **1,542 entries, 2 hits**
  (live + nested), every entry `size 720`, `sha a3e5cb74…` (`:53`).

## 2. Header and exit marker (§3) — all match

- L1–5 carry the four required fields: command (byte-identical to criterion 9, **169 chars**),
  tool version (L3 `grep (GNU grep) 3.8`; `GNU bash 5.2.15(1)-release`), host OS (L4 Debian 12 /
  `Linux 7.0.0-38-generic x86_64`), UTC (L5 `2026-12-16T18:45:09Z`, +11 s vs mtime) — `:78–83`.
  L7–9 scope note, L11–13 exit marker block, all verbatim.
- **Live re-run**: inner `grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' <six files>` → exit **1**,
  empty output; recorded full command `! grep -rnE …` → exit **0**, empty output. Reproduces
  `:11–13,69–74`. (Tool versions and host match live values.)

## 3. No-tolerance grep claim (§4) — all match

- Criterion 9 text at `plans/phase5-exit-criteria.md:13` and supervisor decision at
  `decisions.md:161–162` match the quoted scope/out-of-scope statements (the report cites
  `:160–162`; the operative lines are `:161–162`, an immaterial one-line offset).
- The criterion command extracted from `:13` is **byte-identical** to evidence L2 (169 = 169 chars,
  `identical: True`).
- `tests/test_*parity*.py` expands to the 4 expected files; with the two explicitly named files
  (one a duplicate) and the Rust file = **6 unique in-scope files**, all existing with **0 hits**
  each: `test_codec_parity_matrix.py`, `test_loader_pipeline_parity.py`,
  `test_native_python_byte_parity.py`, `test_parity_native_locator.py`,
  `test_codec_determinism.py`, `memdio-rs/tests/byte_parity.rs` (`:90–100`).
- Out-of-scope `tests/test_rust_dsp_cross_language.py`: `fnmatch` against the glob → **False**; it
  does contain one `1e-` hit (`abs(denom) > 1e-10` at line 237) and is not scanned (`:102–106`).
- **Byte-state stability** (`:108–112`): 5 of 6 files have mtimes after the 18:45:09Z run
  (18:55:18, 03:27:39/43, 07:16:48; `test_codec_parity_matrix.py` mtime 12:49:58Z, unchanged
  relative to run). Scanning `git show dfdef82^:<file>` and `git show 64fae9b:<file>` gives
  **0 hits in all 6 files in both revisions**, consistent with the recorded exit 0 and today's
  live exit 0.

## 4. Disclosed INDEX defect (§6, D1) — confirmed

`phase5-results/INDEX.md` is stale exactly as described: `:5` "c9/c10/… untracked", `:19`
"Untracked; its command (`grep -r -v …`) … no inverted `!`, wrong file set", `:40/:51/:55/:79`
"Wrong command … needs rerun", `:66` "No header". Live facts contradict each: the file is tracked
and committed in `dfdef82`, the command is byte-identical to criterion 9 (inverted, correct file
set), the header carries all four fields, and the live exit is 0. Only one `c9*` file exists in
`phase5-results/` (caveat 2). The INDEX row was not edited in this task.

## 5. Limits

Verification was read-only identity/content/grep/ancestry checks. It did not regenerate evidence,
run the broader test suite, or assess criterion acceptance beyond the recorded command and exit
code. The caveats in the source report (no HEAD/per-file hashes in the evidence, local-only scope)
stand and are unchanged.

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p5-c9-claims-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
`M status.md`.
