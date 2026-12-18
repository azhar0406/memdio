# P5 criterion 12 — does the current `work-p5-c12-versions-fix2-s25.md` answer the latest review's RCs?

**Task:** verify live whether the current `plans/work-p5-c12-versions-fix2-s25.md` addresses the
required changes of the latest review, `plans/review-work-p5-c12-versions-fix2-s25.md`
(CHANGES_REQUESTED, 13:54:54Z), and of the preceding fix review it also claims to answer.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, test, evidence,
plan, decision, review or fixture file was edited, created, moved or deleted; no Git mutation; no
network call; no build or benchmark. All hash checks and `git diff` calls below are read-only.
**Capture:** 2026-12-17T14:26–14:27Z. **Repo:** `/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); tracked tree differs from HEAD only by
` M status.md`.

**Citations.** `fix2 :N` = `plans/work-p5-c12-versions-fix2-s25.md`; `rfix2` =
`plans/review-work-p5-c12-versions-fix2-s25.md`; `rfix` =
`plans/review-work-p5-c12-versions-fix-s25.md`; `exit :N` = `plans/phase5-exit-criteria.md`;
`table :N` = `plans/work-p5-exit-table-s26.md`.

---

## 0. Bottom line

**Yes — substantively.** The current fix2 (11,272 B, 139 lines, mtime 14:06:20Z) is a rewrite that
labels the historical probe provenance as **hypothesis**, scopes run-input equivalence to the
**named 12-path subset**, and publishes a **complete command list with explicitly sourced (not
re-executed) probes** plus a time-bound approval census. All three RCs of the 13:54:54Z review are
addressed, and the two RCs of the earlier 13:52:25Z fix review as well. Two residual defects are
documentary: the approval-census **tally does not reproduce** (its own glob set gives 4 APPROVED /
16 CHANGES_REQUESTED, not 3 / 17), and one sentence loosely calls a `deny` retry a "cargo attempt".
No review of the rewritten fix2 exists yet.

| RC (latest review, 13:54:54Z) | Requirement | Where fix2 answers it | Live verification | Status |
|---|---|---|---|---|
| RC1 — historical capture provenance (`rfix2` req. 1) | Stop asserting probe cwd; distinguish record from inference | `fix2` §3 (`:57–77`): "Probe working directory — hypothesis, not record"; §1 keeps recorded fields only; §2 timeline | §3 text read; `phase5-results/c12-raw-versions.txt` 835 B `797ff188…`; the three 1.85.0 files 195/195/678 B `9bfff425…`/`cb763281…` | **ADDRESSED** |
| RC2 — bound run-input and exact-chain assertions (`rfix2` req. 2) | Compare the 12 recorded input hashes to live files; scope claims; do not treat empty `dfdef82..HEAD` as total equivalence | `fix2` §5 (`:95–104`): named-subset scope, 12/12 OK, empty diff; lists the excluded test files; §4 bounds the chain claim | `sha256sum -c input-hashes.txt` → **12× OK, 0 FAILED**; `git diff --name-only HEAD -- <12 paths>` → **0 lines**; the three excluded test files exist and are absent from the hash list | **ADDRESSED** |
| RC3 — audit provenance and approval status (`rfix2` req. 3) | Complete or source-mark the executed-command list; make the approval status precise | `fix2` §0 (`:14–21`) lists every command and states no `rustc`/`cargo`/`rustup` ran at capture (13:07Z probes are sourced); §8 (`:121–131`) time-bounds the census and states none is a C12 approval; §9 disposition | Command list read; census re-counted (see §5) | **ADDRESSED**, with a tally discrepancy |
| RC1 — historical probe provenance (`rfix` req. 1) | Same correction as above | `fix2` §2–§3 | as above | **ADDRESSED** |
| RC2 — qualify historical dating/inventory provenance (`rfix` req. 2) | Treat `c12-raw-versions.txt` mtime as mtime, not run date; INDEX stale | `fix2` §1 explicitly uses mtime labels; §2 dates the timeline by mtime and contemporaneous statements; §7 flags `INDEX :22` stale | `INDEX :22` still reads "PRESENT (fmt/test PASS, clippy/machete/deny BLOCKED)" | **ADDRESSED** |

---

## 1. Document identity and the review's line references

- `fix2` is 11,272 B, 139 lines, mtime 14:06:20Z. Its header (`:1–12`) states it replaces an earlier
  20,547 B fix2 at the same path (13:07:29Z probe run) and answers the union of the fix review's
  RC1–RC2 and the fix2 review's RC1–RC3.
- The 13:54:54Z review's line citations (`rfix2:8–16`) point into the **superseded 20,547 B** file
  (e.g. `:139–149,169–190,275–282`). They cannot map onto the 139-line rewrite, so the check must be
  substantive rather than line-by-line. The review's four "Verified" facts (four version-file hashes
  and snapshot copies; canonical file 6,875 B / 107 lines / `743c2444…`; five zero exits and 115
  tests) still hold, as §3 shows.

---

## 2. RC1 — historical provenance (addressed)

- `fix2` §3 is explicit: the 04:35-era probes' cwd, commands and selection mechanism are **not
  recorded** and "remain a hypothesis"; the recorded values are facts; proposed locations are
  labelled hypotheses. It replaces the old inference with a corrected italicised statement.
- It keeps the evidenced timeline (`fix2` §2): pre-exception 1.79.0 pin; 04:35Z temporary floating
  `stable` (`phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt:7–8` literally
  says "Toolchain: **stable** (rust-toolchain.toml bumped from 1.79.0 to stable …)"; rustfmt
  `1.11.0-stable` in the same file's version block); MSRV exception vote `v1797491336` Decision A at
  `decisions.md:190–206`; exact 1.85.0 pin at `memdio-rs/rust-toolchain.toml:8,13,18`
  (`channel = "1.85.0"` at line 18, verified live); 07:43/07:45/07:46/07:47 captures.
- One wording looseness: `fix2` §2.2 says "L18–19 records the repo-root cargo attempt exiting 1
  ('doesn't contain a Cargo.toml')". The source lines 18–20 describe a **`deny`** invocation from
  the repo root failing with that message and being rerun from `memdio-rs/` — not a generic cargo
  attempt. Immaterial to the RC, but worth correcting if the sentence is ever restated.

---

## 3. RC2 — run-input equivalence and chain status (addressed)

- **12/12 hash check reproduces live:** `sha256sum -c phase5-results/c12-raw-final-s24-fix2/input-hashes.txt`
  prints `OK` for all 12 entries (Cargo.toml, Cargo.lock, build.rs, rust-toolchain.toml,
  src/lib.rs, src/dsp.rs, src/multichannel.rs, tests/byte_parity.rs, tests/dsp_parity_and_ecc.rs,
  deny.toml, `.github/workflows/rust.yml`, `.github/workflows/parity.yml`).
- **Empty diff reproduces:** `git diff --name-only HEAD -- <those 12 paths>` returns 0 lines, so
  the named subset is content-identical at HEAD `e1b9066`.
- **Scope caveat is correct:** the 12 exclude `memdio-rs/tests/codec_roundtrip.rs`,
  `dsp_roundtrip.rs`, `parity_goldens.rs` (all present, none in `input-hashes.txt`), plus the
  environment, advisory DB and installed-tool state — exactly the limitation §5 states.
- **Chain status is bounded correctly (§4):** the 04:35Z pre-toolchain-fix file records the literal
  five-step `&&` chain at 04:35:39–04:35:43Z exit 0; the canonical 07:46 run is seven **sequential**
  zero-exit steps, not a literal chain. Live: `phase5-results/c12-rust-verification-loop.txt` is
  6,875 B, 107 lines, sha256 `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`,
  `C12-VERDICT=PASS` at **line 107**, and `results.tsv` lists seven rows (fmt 07:46:04, clippy
  :05–:07, test :07–:08, machete :08, deny :08–:09, maturin :09–:10, pytest :10–:11 — each exit 0).
- The criterion text (`exit :16`) is the literal `&&` chain the document distinguishes. The
  document does not over-claim that the 07:46 artifact documents the chain.

---

## 4. RC3 — audit provenance and approval status (addressed; one arithmetic defect)

- **Command list (§0):** it enumerates `git rev-parse HEAD`; `git status --porcelain | wc -l`;
  `sha256sum -c …` (12× OK at 14:05:45Z); `git diff --name-only HEAD -- <12 paths>`; `stat`/`wc`/
  `sed`/`grep`/`cat`; `sha256sum` of the four direct `versions.txt`. It states plainly that **no**
  `rustc`/`cargo`/`rustup` execution occurred at this capture and that the 13:07:29Z probe results
  are carried as sourced, not re-measured. That is exactly the RC's "add genuinely executed
  commands or mark such assertions as sourced".
- **Approval status (§8):** "As of 14:04:30Z, over `plans/review-*c12*.md`: 20 files, 3 APPROVED /
  17 CHANGES_REQUESTED", with the three approvals named as narrow and none a criterion-12 approval.
  The substantive statement is correct: no C12 criterion approval exists, and
  `work-p5-c12-status-s25.md` carries its own CR.
- **The tally does not reproduce.** Using the same glob (`plans/review-*c12*.md`) and the same
  cutoff (14:04:30Z), the live set is **20 files, 4 APPROVED / 16 CHANGES_REQUESTED**. The fourth
  approval is `review-work-p5-c123-recheck-s26.md` (13:32:25Z), which matches the `*c12*` glob but
  is a criterion-spanning C1/C2/C3 recheck, not a C12 document. The document's "3 / 17" is
  therefore wrong for its own stated method (either the set should exclude that file and then has 19
  members, or the tally should read 4 / 16 with a scope note). Because the fourth approval is not a
  C12 approval, the conclusion ("none is a criterion-12 approval") still holds.
- Two further C12-named reviews arrived after the cutoff (`review-work-p5-c12-rawlog-facts-s26.md`
  14:08:55 CR; `review-work-p5-c12-files-s26.md` 14:13:44 CR), so the census is time-bound as stated.

---

## 5. Residual issues (none blocks the RCs)

1. **Census arithmetic** (§4 above): 3/17 should be 4/16 for the stated glob+cutoff, with
   `review-work-p5-c123-recheck-s26.md` identified as criterion-spanning and excluded from the C12
   tally.
2. **"cargo attempt" wording** (§2 above) for what the source calls a `deny` invocation from the
   repo root.
3. **Rewritten fix2 is unreviewed.** The only verdicts on the path are the two CHANGES_REQUESTED
   reviews of the superseded versions (13:52:25, 13:54:54); no review exists for the 14:06:20Z
   rewrite, so "addresses the RCs" is verified here, not yet accepted by a reviewer.
4. **Doc-pinned probe results remain sourced, not replayed.** §3/§0 say so; the 13:07:29Z probe
   outputs are not independently reproducible from the current tree state without a new authorized
   probe run.

---

## 6. Read-only statement and caveats

No file other than this report was written; no Git mutation, no network call, no test execution, no
build, no benchmark. The only command executed from the project surface was read-only:
`sha256sum -c` over the recorded 12 input hashes, `git diff --name-only`, `git rev-parse`,
`wc`/`stat`/`sed`/`grep`/`cat`. Sizes and hashes were re-measured with `stat`/`sha256sum`.

Caveats: (a) the review's line references target a superseded 20,547 B file, so this check maps
requirements by substance, not line numbers; (b) approval counts move as other sessions write
reviews; the 20/4/16 figures are the 14:04:30Z-cutoff reproduction; (c) this report does not decide
whether the rewrites should be accepted — it records that the three latest RCs are addressed in the
text and facts, with the two documentary defects above.
