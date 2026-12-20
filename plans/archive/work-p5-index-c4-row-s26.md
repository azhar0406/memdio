# P5-INDEX-C4-ROW-S26 — INDEX row 4 vs live C4 evidence identity

**Task:** compare the `phase5-results/INDEX.md` row for criterion 4 against the live C4 evidence
identity and report mismatches with citations.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, INDEX, plan, decision or
review file was edited; no Git-mutating command; no network, test, build or benchmark.
**Capture:** 2026-12-17T14:44:34Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Verdict: row 4 itself matches the live C4 evidence identity on every checkable claim.** Two
mismatches sit around it in the same INDEX file: (M1) the INDEX presence-check line claims only
`local-evidence.md` and `INDEX.md` are committed and that c9/c10/c11/c12/c14/c15 are untracked — live,
both C4 files are **tracked and committed** at `dfdef82` (as are the named c9–c15 files and 2,310
tracked paths in `phase5-results`); (M2) the "Evidence headers present" checklist omits c4 even
though row 4 says "proper evidence header". One wording nuance: the row's "never 'ubuntu'" is true of
the distro label/filename, but the evidence files do contain the literal string "Ubuntu SMP" inside
the `uname` kernel-build string (explicitly explained as not the distro).

---

## 1. The INDEX row under test

`phase5-results/INDEX.md:14`:

> | 4 | Codec matrix (norm pin + MC3M) | `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` +
> `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` (2) | **PRESENT (local Debian py3.11)** |
> Supervisor decision (s24): criterion 4 is **Local-only**; recorded on the true host OS **Debian**
> (never "ubuntu"). Both legs exit 0, 12/12 passed, 0 skipped; proper evidence header. Supersedes the
> 16-cell `{py}×{os}` matrix plan for c4. See `plans/work-p5-c4-evidence-s24.md`. |

## 2. Live C4 evidence identity

Both expected files exist, and only these two `c4-*` evidence files exist in `phase5-results/`:

| File | Bytes | Lines | SHA-256 | Git |
|---|---:|---:|---|---|
| `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | **2,818** | 34 | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | tracked, clean; last commit `dfdef82` (2026-12-17T08:28:07Z) |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | **2,817** | 34 | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` | tracked, clean; last commit `dfdef82` |

Header/result facts (RUST0 cites shown; RUST1 is byte-identical in shape with its own command/leg):

| Fact | RUST0 | RUST1 |
|---|---|---|
| Criterion line | `:1–4` ("Codec matrix … Local-only", criterion 4) | `:1–4` |
| Recorded UTC | `:5` `2026-12-17T04:35:06Z` (same window noted for both runs) | `:5` |
| Working dir | `:6` `/home/node/work/memdio` | `:6` |
| Exact command (verbatim, env prefix included) | `:8` `MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` | `:8` same with `MEMDIO_USE_RUST=1` |
| Tool versions | `:9–10` Python 3.11.2, pytest 9.2.0 | `:9–10` identical |
| Host OS | `:11` Debian GNU/Linux 12 (bookworm), `/etc/os-release` PRETTY_NAME | `:11` identical |
| Kernel string note | `:12–13` `uname` contains "Ubuntu SMP"; explicitly the kernel build string, host distro Debian, "never 'ubuntu' for this evidence" | `:12–13` identical |
| Run summary | `:21` `12 passed in 14.66s` | `:21` `12 passed in 9.34s` |
| Exit code | `:23` `Exit code: 0` | `:23` `Exit code: 0` |
| Skip/fail statement | `:25–26` "12 passed / 0 failed / 0 skipped / 0 errored"; "the string 'skipped' does not appear anywhere in the run output" | `:25–26` identical |
| Required set | `:27–32` 12 named tests, all executed | `:27–32` identical |

Snapshot copies (in the tracked `source-snapshot-final-s24` tree) are byte-identical: 2,818 B /
`8787971e…748b` and 2,817 B / `8d94c63b…f246`.

## 3. Row 4 claims vs live — all match

| Row 4 claim | Live check | Result |
|---|---|:---:|
| Expected files exactly the two `c4-codec-matrix-local-debian-py3.11-USE_RUST{0,1}.txt` | `ls phase5-results` matches both names exactly; no other `c4-*` file | ✅ |
| Presence **PRESENT (local Debian py3.11)** | both files on disk, headers and results present | ✅ |
| Criterion 4 is Local-only (supervisor decision s24) | `plans/phase5-exit-criteria.md:8` says Local-only; `decisions.md:175–188` vote `v1797482345` Decision A (9 of 10 voters) records local-only Debian naming; also `v1797482289` at `:164–170` | ✅ |
| Recorded on the true host OS Debian, never "ubuntu" | filenames and `:11` use Debian 12; `:12–13` explicitly disqualify "Ubuntu" as the distro (literal "Ubuntu SMP" is the kernel string only — see M3) | ✅ (with nuance) |
| Both legs exit 0 | `:23` `Exit code: 0` in both files | ✅ |
| 12/12 passed, 0 skipped | `:21` `12 passed` in both; `:25–26` records 0 failed / 0 skipped / 0 errored and the skip-policy verdict | ✅ |
| Proper evidence header | command, tool versions, host OS, UTC, working dir, exit code all present (`:5–14`, `:21–26`) — the plan S3 fields | ✅ |
| Supersedes the 16-cell `{py}×{os}` matrix plan for c4 | `plans/phase5-ci-evidence-plan.md:27` and `:57` still define the 16-cell `c4-codec-matrix-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` plan; `decisions.md:175–188` Decision A replaces it with the two local Debian files; INDEX:14 records the supersession | ✅ |
| See `plans/work-p5-c4-evidence-s24.md` | file exists (4,835 B) and documents the s24 evidence | ✅ |

Independent corroboration of the row: `review-p5-c4-evidence-s24.md:3` (APPROVED) says "both
USE_RUST legs exit 0 with 12/12 passed and 0 skipped; INDEX.md c4 row updated consistently"
(`:5`, `:19`), and `review-work-p5-c4-files-s26.md:3` (APPROVED) re-verifies the exact sizes/hashes,
tracked/clean status, header and result lines and concludes the INDEX row-4 match claim is accurate.

## 4. Mismatches and nuances

### M1 — INDEX presence-check line is false live (medium)

`phase5-results/INDEX.md:5` says: "`git ls-files phase5-results` shows only `local-evidence.md` and
`INDEX.md` committed; c9/c10/c11/c12/c14/c15 are untracked."

Live (HEAD `e1b9066`): `git ls-files phase5-results` lists **2,310** tracked paths, including
**both C4 evidence files** (committed in `dfdef82`) and c9/c10/c11/c12/c14/c15 (e.g.
`c9-no-tolerance-grep.txt`, `c10-no-pymc-grep.txt`, `c11-no-conditional-ecc-grep.txt`,
`c12-rust-verification-loop.txt`, `c14-phase4-schema-fixture.json`,
`c15-parity-doc-set-equality.txt`). The line was accurate when INDEX.md was authored at 04:36 and
before the s24 commit at 08:28, but it now contradicts the live C4 identity (tracked, committed).
Row 4 does not repeat the untracked claim; the stale line should be corrected or time-scoped.

### M2 — "Evidence headers present" checklist omits c4 (low)

`INDEX.md:59–63` lists ✅ headers for c1, c2, c3, c8 and c12 only. Row 4 (`:14`) says the C4 evidence
has a "proper evidence header", and the live files do (`:5–14`, `:21–26`). The checklist is therefore
internally inconsistent with its own row 4. `review-p5-c4-evidence-s24.md:26` already recorded this
as an optional consistency follow-up.

### M3 — "never 'ubuntu'" is a labeling claim, not an absence claim (note)

Row 4 says "never 'ubuntu'". The evidence files do contain the literal text "Ubuntu SMP" at `:12`
(the `uname` kernel build string) and immediately explain at `:13` that the host distro is Debian and
"never 'ubuntu' for this evidence". The row is correct about the host/distro label and filename token
(`debian`), but a strict string test for "ubuntu" would match. Phrase as "Debian-labelled (kernel
build string mentions Ubuntu SMP)" if absolute precision is wanted.

### Not a mismatch

- The evidence records a single UTC window (`2026-12-17T04:35:06Z`) for both files while the file
  mtimes are 04:35:42Z and 04:35:51Z; row 4 makes no per-run timing claim.
- The s24 capture was taken at HEAD `64fae9b`, not `e1b9066`; row 4 makes no HEAD claim, and the
  approved file-check review notes the rerun gap separately (`review-work-p5-c4-files-s26.md`,
  Note section).

## 5. Read-only statement

No file other than this report was written; no Git mutation, no network call, no `pytest`, `cargo`,
test, build or benchmark. Facts came from `ls`, `wc`, `sha256sum`, `stat`, `nl`, `grep`,
`git ls-files`, `git status`, `git log` and `git show --stat`.

---

*Read-only comparison at HEAD `e1b9066`; INDEX and tracked-state facts are capture-time.*