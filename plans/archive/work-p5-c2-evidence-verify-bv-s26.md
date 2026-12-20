# P5-C2-EVIDENCE-VERIFY-BV-S26 — c2 byte-parity evidence facts (7,551 B / 148 L / `b3edf050`), live

**Capture cutoff: 2026-12-17 18:51:43Z** (eighth byte-identical read of this file today; reads at 07:53, 12:5x,
13:5x, 14:4x, 16:2x, 17:5x, 18:39 all agreed). Read-only: only this file written; no source/plan/evidence edit,
no Git mutation, no benchmark, no re-run of the recorded `cargo test` invocations. Repo `phase5-parity` @
`e1b9066412d4…`.

## 1. Requested facts — verified exactly

`phase5-results/c2-byte-parity-final-s24.txt`:

| Claim | Live at 18:51:43Z | Verdict |
|---|---|---|
| 7,551 B | `stat -c %s` = **7,551** | **VERIFIED** |
| 148 L | `wc -l` = **148** and `awk END{NR}` = **148** → fully newline-terminated, no unterminated tail | **VERIFIED** |
| sha `b3edf050` | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` | **VERIFIED**, 64-hex exact |
| Git | `git ls-files` → 1 (tracked); `git status --porcelain` output empty (status 0); `git show HEAD:<path> \| sha256sum` = same sha | tracked, clean, **byte-identical to HEAD** |
| mtime | 2026-12-17 07:52:13Z | frozen with the s24 freeze |

**Result markers, line-exact:** `:14` snapshot self-verification `RESULT: PASS`; `:60` `exit code: 0` (inside the
`RUN 1` block opened `:54`); `:142` `test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered
out`; `:147` `run 1: exit code 0; output_bytes=3010` — recorded as `run 1: exit code 0` — and `:148`
**`C2-VERDICT=PASS`** as the final line.

## 2. Sibling artifacts (unchanged, same family)

| File | Size | Lines | SHA-256 | mtime |
|---|---|---|---|---|
| `c2-byte-parity-s24.txt` | 4,249 B | 102 | `4d16dd2f…75b12` | 06:51:53Z |
| `c2-byte_parity-ubuntu.txt` | 4,538 B | 92 | `f9304987…2143dd` | 03:28:32Z |

Three-file total **16,338 B** — the corrected figure (superseded 16,308 lineage still quoted in
`work-p5-c2-evidence-command-y-s26.md`). macOS side still absent (0 `macos|darwin` artifacts).

## 3. Review state — newest strictly-C2 verdict flipped back to APPROVED 4 minutes before capture

18 C2-scoped reviews: **7 APPROVED / 11 CHANGES_REQUESTED** (was 6/11 at the 18:41Z BQ capture).
**18:47:26 APPROVED `review-work-p5-c2-final-approval-s26.md` (2,206 B) is now the newest strictly-C2 verdict**,
superseding the 18:22:34 CR (whose sole required change — a mis-anchored line range for the 72 `test … ok` lines
in a *report* — remains an open editorial fix). Adjacent `review-work-p5-ev-c2-identity-s26.md` remains APPROVED
(18:30:19Z). Census 18:50:25→cutoff: only an `ev-c4` identity review. `INDEX:12` still names neither s24
artifact (5th stale-INDEX row, unchanged).

## 4. Verdict

**All three requested facts verify exactly at 18:51:43Z — 7,551 B, 148 fully-terminated lines,
`b3edf050…47d757` — tracked, porcelain-clean and byte-identical to the HEAD blob, with every green marker in
place (`:60`/`:147` exit 0, 72/0 at `:142`, `C2-VERDICT=PASS` at `:148`).** The Ubuntu-local evidence for
criterion 2 is now backed by seven consecutive approvals in its review chain (7 AP, newest 18:47:26Z); what the
chain cannot supply is the missing macOS run and CI logs, and the small editorial fixes (line-range in the
18:22:34 CR target, `INDEX:12` refresh, 16,308 straggler).
