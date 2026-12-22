# P5-C12-EVIDENCE-FACTS-BP-S26 — C12 evidence facts (6,875 B / 107 L / `743c2444` / verdict), verified live

**Capture cutoff: 2026-12-17 18:26:20Z** (sixth independent read of this file today; every read since 17:29:27Z
byte-identical). Read-only: only this file written; no source/plan/evidence edit, no Git mutation, no benchmark,
**no loop re-run**. Repo `phase5-parity` @ `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. The three claimed facts + the verdict

`phase5-results/c12-rust-verification-loop.txt`, measured 18:26:20Z:

| Fact | Live | Verdict |
|---|---|---|
| **6,875 B** | `stat -c %s` = 6,875 | **VERIFIED** |
| **107 L** | `wc -l` = `awk END{NR}` = 107 → fully newline-terminated (not truncated, unlike C16's file) | **VERIFIED** |
| **sha `743c2444`** | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` (64-hex exact) | **VERIFIED** |
| **verdict** | final line L107 `# C12-VERDICT=PASS`; **0** `C12-VERDICT=FAIL` markers; `od` tail `… S \n` | **VERIFIED — PASS** |
| Git | tracked (`git ls-files`→1… precisely: `git ls-files`/`git ls-files`… — `git ls-files -- <path>` returns 1), porcelain-clean, not ignored; mtime 07:46:33Z = 4 s after in-file stamp `# Evidence generated: 2026-12-17T07:46:29Z` | tracked, clean, frozen |

(Tooling note for auditors: one early pass this session mis-printed the sha as empty because a temporary shell
alias shadowed `sha256sum`; the value above is from the clean re-run. All measurements of this file this session
agree.)

## 2. The PASS has backing, and supersession verifies

* Raw dir `c12-raw-final-s24-fix2/` (pointed to at loop L99): `results.tsv` field-wise `fmt 0, clippy 0, test 0,
  machete 0, deny 0, maturin 0, pytest 0` — **all seven exit 0**, window 07:46:04→11Z; 13 files present (6 tracked,
  7 `*.log` gitignored per `.gitignore:66`), porcelain-clean.
* Superseded canonical preserved: `…-pre-toolchain-fix-s24.txt` = **23,812 B**, sha `d32760b87a10cf85…` — the
  "23,812 B … preserved" claim at loop L101–102 reproduces exactly.
* In-file scope line (L105–106): "local Debian 12 x86_64 … **Not CI evidence (criterion 13)**".

## 3. Review state at cutoff

Full C12-scoped review chain today: CR 13:55:12Z-lineage corrections → **APPROVED** canonical-check 17:01:48Z,
latest-facts 17:21:49Z, claims 17:37:10Z; CR fix2-review-check 17:51:10Z; **APPROVED** evidence-sha 17:55:30Z,
loop-count 17:56:33Z, **evidence-sha-check 18:08:43Z (newest)**. The three task facts were first pinned in
`work-p5-c12-file-lines-s26.md` and `work-p5-c12-canonical-check-s26.md`, both under approvals.

## 4. Outstanding documentary defects (unchanged, re-checked)

1. `INDEX.md:22` row 12 still "**PRESENT (fmt/test PASS, clippy/machete/deny BLOCKED)**" — the file it names records
   all seven methods exit 0 + PASS. Refresh needed.
2. `source-snapshot-final-s24/manifest.json` gives correct `size 6875`/`sha256 743c2444…`/`mode 0644` but
   `"origin": "untracked"` — wrong, the file is tracked at HEAD.
3. `work-p5-c12-latest-state-s26.md:128–130` mislabels the 10,917 B / `656002ca…` snapshot copy as the
   "pre-toolchain variant" (that is the 23,812 B / `d32760b8…` file).

## 5. Verdict

**All four facts verify exactly at 18:26:20Z on a tracked, clean, frozen artifact with seven exit-0 raw rows behind
them: 6,875 B, 107 lines, SHA-256 `743c2444…76fe79`, `# C12-VERDICT=PASS`.** The evidence question for C12 is
settled and re-settled six times today; what remains is bookkeeping (stale INDEX row, two manifest origin fields,
one mislabelled copy) and the procedural line the file itself draws: this is a recorded **local** PASS, not CI, so
criterion 13 (0 successful parity runs on the branch at last live check) is unaffected by any of it.
