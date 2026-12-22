# P5-C12-EVIDENCE-TAIL-R-S26 — Last 10 lines of `phase5-results/c12-rust-verification-loop.txt` (verbatim)

**Task:** Quote the last 10 lines of `phase5-results/c12-rust-verification-loop.txt` verbatim and record
the file identity.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation;
no benchmark. Reads used `wc`, `sha256sum`, `tail`, `nl`, and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The last 10 lines of `phase5-results/c12-rust-verification-loop.txt` were quoted verbatim below. Each
is a `#`-comment line; the file's final line is the verdict marker `# C12-VERDICT=PASS`. The file is
**107 lines** / **6,875 bytes**, SHA-256 `743c2444…`, and **tracked and clean**.

## Identity

| Property | Value |
|---|---|
| Path | `phase5-results/c12-rust-verification-loop.txt` |
| Size (bytes) | 6,875 |
| Lines (`wc -l`) | 107 |
| SHA-256 | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` |
| Git blob | `4bc8a7848e1deeb4cfcd0bd2844f841de187ffee` |
| Tracked / clean | yes / 0 changes |

## Last 10 lines (verbatim)

Numbered by their absolute line position in the file (98–107):

```
#
# RAW LOGS (non-clobber): phase5-results/c12-raw-final-s24-fix2/{fmt,clippy,test,machete,deny,maturin-develop,pytest-native-parity}.log
#   plus results.tsv, versions.txt, input-hashes.txt, native-provenance.txt, start/end UTC.
# PREVIOUS CANONICAL FILE: phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt
#   (23,812 B, generated 2026-12-17T04:36Z on the stable=1.100.1 toolchain; preserved).
#
# Evidence generated: 2026-12-17T07:46:29Z
# SCOPE: local Debian 12 x86_64 run with the exact pinned toolchain and input hashes
#   above. Not CI evidence (criterion 13).
# C12-VERDICT=PASS
```

(Each line begins with `#`; line 107 is the verdict marker `# C12-VERDICT=PASS`.)

## Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No file under `phase5-results` was created, moved, deleted, or
modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

The final 10 lines of `phase5-results/c12-rust-verification-loop.txt` are quoted verbatim above; they
are the file's comment footer, concluding with `# C12-VERDICT=PASS`. The file is **6,875 B / 107 lines**,
SHA-256 `743c2444…`, tracked and clean.
