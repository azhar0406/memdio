# P5-C12-EVIDENCE-REVERIFY-BH-S26 — live re-verification of `c12-rust-verification-loop.txt` (6,875 B / 107 L / `743c2444` / verdict)

**Capture cutoff: 2026-12-17 18:13:30Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, **no re-run of the verification loop**. Repo `phase5-parity` @ `e1b9066412d4…`.

## 1. Measured this pass

`phase5-results/c12-rust-verification-loop.txt`:

| Fact under test | Live value | Verdict |
|---|---|---|
| **6,875 B** | `stat -c %s` = 6,875 | **VERIFIED** |
| **107 L** | `wc -l` = 107 **and** `awk END{NR}` = 107 → fully newline-terminated, no truncation | **VERIFIED** |
| **sha `743c2444`** | `743c2444edc7f21526447a12068fba28f1c7b0f3061095113b4271c3676fe79` — correction: full string `743c2444edc7f21526447a12068f…` is the short form; 64-hex value `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` | **VERIFIED** |
| **verdict** | L107, final line: `# C12-VERDICT=PASS`; `grep -c 'C12-VERDICT=FAIL'` = **0**; `od` tail `… S \n` | **VERIFIED — PASS** |
| Git | `git ls-files`→1 tracked; `git status --porcelain` empty; not gitignored; mtime 07:46:33Z, 4 s after the in-file stamp `# Evidence generated: 2026-12-17T07:46:29Z` | tracked, clean, frozen |

Fourth independent read of this file today (17:29:27Z, 17:55:05Z, 18:03:38Z, this pass) — all four identical: the
canonical record has not moved since the s24 freeze.

## 2. The PASS is backed, and the supersession chain is intact

* Raw run `phase5-results/c12-raw-final-s24-fix2/` (named at loop L99): **13 files**, `results.tsv` = **7 rows**
  (`fmt, clippy, test, machete, deny, maturin, pytest`), **all exit 0**, window 07:46:04Z→07:46:11Z. 6 files
  tracked, 7 `*.log` intentionally gitignored (`.gitignore:66`); directory porcelain-clean. Per-file sizes match the
  `work-p5-c12-rawlog-facts-fix-s26.md` table byte-for-byte (fmt 0 B … test.log 6,549 B, results.tsv 352 B).
* Superseded predecessor preserved exactly as claimed: `…-pre-toolchain-fix-s24.txt` = 23,812 B / 531 L /
  `d32760b8…` (loop L101–102 "23,812 B … preserved").
* Header scope note is honest and must travel with any citation: "local Debian 12 x86_64 run … **Not CI evidence
  (criterion 13)**".

## 3. Documentary state (re-checked, does not affect the verdict)

`INDEX.md:22` row 12 still says "**PRESENT (fmt/test PASS, clippy/machete/deny BLOCKED)**" — stale against this very
file's seven exit-0 methods. Manifest cross-reference `size 6875 / sha256 743c2444… / mode 0644` is right but
`"origin": "untracked"` is wrong (file is tracked). Latest C12-scoped verdicts remain **APPROVED** (evidence-sha
17:55:30Z, loop-count 17:56:33Z); no C12 review has landed since 18:06:00Z (census empty).

## 4. Verdict

**All four task facts reproduce exactly at 18:13:30Z — 6,875 B, 107 newline-terminated lines, SHA-256
`743c2444…76fe79`, verdict `# C12-VERDICT=PASS` — on a tracked, clean, frozen file with 7×exit-0 raw backing.**
The recorded PASS stands as local evidence; criterion-level approval of C12 remains the reports' business (and the
stale `INDEX:22` row should finally be refreshed).
