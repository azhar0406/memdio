# P5-C2-EVIDENCE-REVERIFY-BH-FIX-S26 (FIX of `work-p5-c2-evidence-reverify-bh-s26.md`) — live re-verification of the C2 final evidence

**Applies the three changes of `plans/review-work-p5-c2-evidence-reverify-bh-s26.md`:** corrected stale-pair attribution,
qualified immutability/truncation wording, and a scoped CI claim. The independently verified facts (7,551 B, 148
newline-terminated lines, SHA-256, four result lines, three-file total, ancestry) reproduce.

**Capture cutoff: 2026-12-17 18:12:05Z; fix re-check 2026-12-18T06:20Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of `byte_parity`. Repo `phase5-parity` @ `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. Measured this pass (`phase5-results/c2-byte-parity-final-s24.txt`)

| Fact under test | Live at 18:12:05Z | Verdict |
|---|---|---|
| **7,551 B** | `stat -c %s` = 7,551 | **VERIFIED** |
| **148 L** | `wc -l` = 148, `awk END{NR}` = 148 → every line is newline-terminated (newline termination alone does not prove absence of truncation; the recorded footer does) | **VERIFIED** |
| **sha `b3edf050`** | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` (full 64 hex) | **VERIFIED** |
| Git state | `git ls-files`→1 tracked; `git status --porcelain --` empty; not gitignored; mtime 07:52:13Z at observation | tracked **+ clean at observation** |

Across five observations today (17:50:34Z, 18:00:14Z, 18:07:15Z, 18:10:30Z ancestry check, 18:12:05Z) the
size, line count, SHA-256 and mtime matched. That shows the file was identical at each observation; it does not
prove it was immutable continuously between them. The evidence header records capture at
`2026-12-17T07:52:13Z`, the same timestamp as the current mtime, and the file's recorded footer
(`C2-VERDICT=PASS` at L148) is the basis for the no-truncation statement.

## 2. Exit lines (verbatim, with line numbers)

```
 60|exit code: 0
142|test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s
147|  run 1: exit code 0; output_bytes=3010
148|  C2-VERDICT=PASS
```

All four markers present, mutually consistent, and `C2-VERDICT=FAIL` occurs **0** times. Supporting context: the run
block at `:55–59` pins command `cargo test --locked --test byte_parity`, cwd `memdio-rs`, window
07:52:11Z→07:52:13Z, `env_extra: <none>`; the header pins HEAD `64fae9be…` (confirmed **ancestor** of live HEAD
`e1b9066` at 18:10:30Z), snapshot `p5-final-s24-20261217T075112Z-faa149c6` (manifest `b3944c7e…`, 1,542 entries,
30,602,759 B) and native `.so` `d70bd1e9…` @ 9,188,200 B; host `a7yr9xquq7` (Debian 12).

## 3. Notes

* The stale sibling figures **7,521 B / 16,308 B** are asserted in `work-p5-c2-hash-s26.md:59,112`; a correction
  was requested by `review-work-p5-c2-hash-s26.md:17–20` (CR, 13:55:12Z) - the review requested corrections, it
  did not edit the report. `work-p5-c2-evidence-command-y-s26.md` gives **7,551 bytes** and explicitly calls
  7,521 wrong (`:67`). Live three-file total re-measures **16,338 B** (7,551 + 4,538 + 4,249). The earlier
  provenance of the smaller numbers is not established here - this report makes no claim that they were an
  earlier capture.
* No `macos` C2 artifact exists in `phase5-results` (grep count 0); the set is final + s24 + ubuntu.
* Newest C2-scoped review verdicts remain **APPROVED** (`…parity-facts-s26` 18:07:22Z, `…prefinal-shas-s26`
  17:55:01Z); no review has landed since 18:11:00Z (census empty at cutoff).
* Review file naming footnote for auditors: this task's shorthand "`git ls-files`/`git status`" was executed here as
  the path-scoped porcelain forms; a bare invocation floods 0.5–3.6 MB on this repo.

## 4. Verdict

**All five claimed facts reproduce exactly on a fifth independent measurement at 18:12:05Z: 7,551 B, 148
newline-terminated lines, SHA-256 `b3edf050087cbc7a…2a47d757`, tracked, porcelain-clean, and the four exit/verdict
lines at `:60/:142/:147/:148` present and consistent (`exit code: 0`, `72 passed; 0 failed`,
`run 1: exit code 0; output_bytes=3010`, `C2-VERDICT=PASS`).** The recorded C2 PASS is stable evidence as
observed; the residual defects are documentary (the stale 7,521/16,308 pair in `work-p5-c2-hash-s26.md:59,112`)
and procedural: `C2-VERDICT=PASS` is a local freeze, not CI. The CI statement is scoped to the C2 evidence
capture's header/footer (a local run on host `a7yr9xquq7`); the INDEX capture read here lists criterion 13 as
**CI-ONLY** with no `c13` artifact present - that is the index's recorded state, not an independently checked
current branch state.
