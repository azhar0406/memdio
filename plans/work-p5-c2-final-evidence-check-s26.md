# P5-C2-FINAL-EVIDENCE-CHECK-S26 — verify `work-p5-c2-final-evidence-s26.md` live

**Task:** verify, live and read-only, every factual claim in `plans/work-p5-c2-final-evidence-s26.md`
(14:04Z) about `phase5-results/c2-byte-parity-final-s24.txt`.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan, decision, INDEX or
review file was edited; no Git-mutating command; no network, cargo, pytest or benchmark run. Raw
bytes were re-read with `wc`, `sha256sum`, `stat`, `nl`, `sed`, `grep`, `od`, `git` and in-memory
Python.
**Capture:** 2026-12-17T14:34:32Z (UTC, session 26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Verdict: all claims reproduce exactly; no factual defect found.** The evidence file is 148 lines /
7,551 bytes with SHA-256 `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`,
tracked and clean; the four cited line numbers (L14, L60, L147, L148) and their contents are exact;
the 72-test result line is verbatim; the file contains exactly one `RUN` block, exactly one
`^  run N:` summary line and exactly two `exit code` occurrences, both zero; and it is the only
`c2-byte-parity-final*` file in `phase5-results/` (no copy anywhere else in the worktree).

---

## 1. File-identity claims — all true

| Claim (`work-p5-c2-final-evidence-s26.md` §1) | Live (2026-12-17T14:34Z) | Verdict |
|---|---|:---:|
| Path `phase5-results/c2-byte-parity-final-s24.txt` | same file; mtime `2026-12-17 07:52:13.275746618Z`, mode 644 | ✅ |
| Lines **148** | `wc -l` = **148**; file ends with one LF, no CRLF, `split(b'\n')` = 148 | ✅ |
| Bytes **7,551** | `wc -c` / `ls -l` = **7,551** | ✅ |
| SHA-256 `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` | `sha256sum` identical | ✅ |
| Git tracked (`git ls-files --error-unmatch` clean) | `git ls-files --error-unmatch` succeeds; `git status --porcelain -- <path>` = 0 lines | ✅ |
| Uniqueness: the only `c2-byte-parity-final*` file in `phase5-results/` | `ls phase5-results/ \| grep '^c2-byte-parity-final'` returns exactly that one file; repo-wide `find` finds no other copy (no snapshot copy either) | ✅ |

## 2. Exit-marker claims — line numbers and contents exact

Live `nl -ba` of the file:

| Claimed line | Claimed content | Live content |
|---|---|---|
| L14 | `#   snapshot self-verification: RESULT: PASS` | exact (`:14`), last line of the frozen-snapshot header block |
| L60 | `exit code: 0` | exact (`:60`), inside the `RUN 1` block (`:54`) whose `command:` at `:55` is `cargo test --locked --test byte_parity`, cwd `memdio-rs` (`:56`), window `07:52:11Z–07:52:13Z` (`:58–59`) |
| L147 | `  run 1: exit code 0; output_bytes=3010` | exact (`:147`), under `VERIFY SUMMARY:` (`:146`) |
| L148 | `  C2-VERDICT=PASS` | exact (`:148`), last line of the file |

Additional supporting claims:

| Claim (§2) | Live | Verdict |
|---|---|:---:|
| `test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s` is verbatim in the file | `:142`, byte-for-byte identical | ✅ |
| It is the full `cargo test --locked --test byte_parity` run | `:55` records that command; `:61` says `stdout+stderr (verbatim, merged; complete)`; 72 `test … ok` lines (`:67–138`) precede `:142` | ✅ |
| Exactly **one** run in the VERIFY SUMMARY (`grep -cE '^  run [0-9]+:'` = 1) | live count = **1**; only `run 1:` exists | ✅ |
| Only one `RUN` block, consistent with a single-run final-freeze capture | `grep -E '^RUN [0-9]+'` = 1 (`RUN 1`, `:54`) | ✅ |
| Two `exit code` occurrences total, L60 and L147, both `0` | `grep -c 'exit code'` = **2**; both are `0` | ✅ |

## 3. Verdict-section claims — all true

The §3 restatement adds nothing new beyond §1–§2 and reproduces: `C2-VERDICT=PASS` at `:148`,
`run 1: exit code 0; output_bytes=3010` at `:147`, `exit code: 0` at `:60`, 72 passed / 0 failed at
`:142`, 148 lines / 7,551 bytes / SHA-256 `b3edf050…d757`, tracked, and the only C2 final evidence
artifact (the other two C2 files, `c2-byte-parity-s24.txt` and `c2-byte_parity-ubuntu.txt`, are not
`-final` artifacts).

## 4. Observations (not defects)

- The §2 list places L14 (snapshot self-verification `RESULT: PASS`) among "exit marker" lines. It is
  correctly labelled as snapshot verification, and the actual run exit markers are L60 and L147, so
  the wording is loose but not false.
- The report's capture HEAD `e1b9066` is the live repository HEAD; the evidence file itself records
  its own run-time HEAD `64fae9be…` (line 4, s24). The report does not conflate the two, so no
  correction is needed.
- The file has not changed since the claims were written: mtime 07:52:13Z, sha256 unchanged, and the
  path is clean in `git status`. The shared worktree has 589 untracked files, but that does not
  affect any claim in the report.

## 5. Result

| Question | Answer |
|---|---|
| Line count / byte size | ✅ 148 / 7,551 |
| SHA-256 | ✅ `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` |
| Tracked and clean | ✅ |
| Only `c2-byte-parity-final*` file | ✅ (and no copy elsewhere in the worktree) |
| L14 / L60 / L147 / L148 content | ✅ exact |
| 72-test result line | ✅ exact, 72 `test … ok` lines |
| One run / one `run N:` line / two `exit code` lines | ✅ 1 / 1 / 2, all zero |
| **Claims report** | **✅ all claims reproduce; no defects** |

Read-only respected: only this report was written; no file edited, no Git mutation, no network,
cargo, pytest or benchmark run.

---

*Read-only verification. Values are capture-time facts at HEAD `e1b9066` on the shared worktree.*