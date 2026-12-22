# P5-C12-EVIDENCE-VERIFY-BV-S26 — c12 canonical facts (6,875 B / 107 L / `743c2444`), live

**Capture cutoff: 2026-12-17 18:55:10Z** (identity re-measured 18:54:09Z — eighth byte-identical read today;
prior passes 07:53, 13:5x, 15:2x, 16:2x, 17:33, 17:55, 18:34 all agreed). Read-only: only this file written; no
source/plan/evidence edit, no Git mutation, no benchmark, no re-run of the loop. Repo `phase5-parity` @
`e1b9066412d4…`.

## 1. Requested facts — verified exactly

`phase5-results/c12-rust-verification-loop.txt`:

| Claim | Live at 18:54:09Z | Verdict |
|---|---|---|
| 6,875 B | `stat -c %s` = **6,875** | **VERIFIED** |
| 107 L | `wc -l` = **107** and `awk END{NR}` = **107** → fully newline-terminated | **VERIFIED** |
| sha `743c2444` | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` | **VERIFIED**, 64-hex |
| Git | `git status --porcelain` empty; `git show HEAD:<path> \| sha256sum` = same sha → tracked and byte-identical to HEAD | clean, frozen |
| mtime | 2026-12-17 07:46:33Z | frozen with the s24 freeze |
| Final line | `# C12-VERDICT=PASS` (`tail -1`), 0 occurrences of `FAIL` | PASS record intact |

**RESULTS block re-read line-exact (`:62–69`): all seven steps carry `exit 0`** — fmt, clippy, test, machete,
deny, maturin, pytest, each with its UTC window 07:46:04Z→07:46:11Z. Raw backing agrees:
`c12-raw-final-s24-fix2/results.tsv` = `fmt=0 clippy=0 test=0 machete=0 deny=0 maturin=0 pytest=0`.

## 2. Correction worth recording: INDEX's "(115 tests)" is right

The seven `test result: ok. …` lines at `:75–81` (29, 72, 5, 8, 1, 0, 0 passed; all `0 failed`) sum to **exactly
115 Rust tests** — and the pytest summary at `:93` (`11 passed in 1.38s (exit 0)`) is separate. So
`INDEX.md:22`'s "test PASS (115 tests)" aside **reproduces from the file**; what remains false in that row is its
"**clippy/machete/deny BLOCKED**" clause — the canonical records those three at exit 0 (`:64`, `:66`, `:67`).
(My 18:35Z BQ report flagged the aside as "needing re-derivation"; this pass completes that derivation in the
row's favour.)

## 3. Review state

42 C12-scoped reviews at cutoff: **16 APPROVED / 26 CHANGES_REQUESTED**, 0 BLOCKED. Since the 18:35Z BQ capture
(15/25): **18:36:21 CR `review-work-p5-c12-loop-check-s26.md` (2,517 B) — newest strictly-C12 verdict** — and
**18:48:37 APPROVED `review-work-p5-ev-c12-identity-s26.md` (939 B)** (adjacent identity review). The CR's three
required changes all hit its *source report* (an impossible-capture-time inference, a target-substitution, a
self-matching reference claim); its own Verified block re-confirms the canonical file's size/lines/SHA and the
zero-exit cargo rows. Census 18:52:41→cutoff: quiet. The `INDEX:22` fix is therefore narrowed to one clause plus
the two known documentary defects (manifest `"origin": "untracked"`, the 10,917 B copy mislabelled "pre-toolchain"
in `work-p5-c12-latest-state-s26.md:128–130`).

## 4. Verdict

**All three requested facts verify exactly at 18:54:09Z — 6,875 B, 107 terminated lines, `743c2444…76fe79` —
tracked, clean, byte-identical to HEAD, `# C12-VERDICT=PASS`, seven-step all-zero exit ledger backed by the raw
fix2 tsv.** New nuance from this pass: the INDEX row's test-count aside is corroborated (115 = sum of the seven
Rust test lines), leaving only its stale BLOCKED clause as the row's error. Criterion-12 caveat unchanged: a
recorded local Debian-12 PASS, not CI evidence — criterion 13 remains the open gate.
