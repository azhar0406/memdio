# P5 C12 raw-log audit — corrected (fix, s25)

**Task:** apply every required change in `plans/review-work-p5-c12-raw-log-audit-s25.md`
(CHANGES_REQUESTED) to `plans/work-p5-c12-raw-log-audit-s25.md` (42 lines, 2,418 B) and produce a
corrected evidence audit.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision or evidence file
was edited; no git mutation; no test, build, benchmark or network call. Verification was by reading
the cited files and `ls`/`stat`/`sha256sum`/`wc`/`grep`/`nl`.
**Capture:** 2026-12-17T13:07-13:09Z. **Worktree/HEAD:** `/home/node/work/memdio`, branch
`phase5-parity`, `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.
**Review address:** `plans/review-work-p5-c12-raw-log-audit-s25.md`.

---

## 0. Review-required-change closure map

| RC | Required change | Addressed in |
|---|---|---|
| RC1 | Correct the test-log verdict and cite the full file (tail + exit; 115 passed) | §2.1, §2.2 |
| RC2 | Correct toolchain/execution description (fmt/test 0; clippy 1 on active 1.79.0; machete/deny 101; clippy present on stable) | §3 |
| RC3 | Fix the evidence standard (plan cites, named record, four metadata elements, per-file analysis, `exit: n` vs `[exit code: n]`, capture vs success) | §4 |
| RC4 | Reconcile provenance and the C12 conclusion (INDEX stale list, canonical fix2 link, toolchain-fix is a separate later run, local PASS vs approved criterion) | §5 |
| RC5 | Make the audit reproducible and traceable (citations, read-only scope, inventory boundary, actual commands/exits) | §1, §6 |

---

## 1. Scope and inventory boundary

**This audit covers only the six root `phase5-results/c12-raw-*.txt` files**, not all C12 artifacts.
The full C12 artifact set also includes the raw directories
`c12-raw-final-s23/`, `c12-raw-final-s23-retry2/`, `c12-raw-final-s24/`, `c12-raw-final-s24-fix/`,
`c12-raw-final-s24-fix2/`, `c12-raw-final-s24-toolchain-fix/`, and the canonical record
`c12-rust-verification-loop.txt`; those are referenced in §5, not inventoried here.

| # | Root file | Size (B) | Sub-command(s) recorded | Captured metadata | Capture vs command outcome |
|---:|---|---:|---|---|---|
| 1 | `phase5-results/c12-raw-fmt.txt` | 3,601 | `cargo fmt --check` (`:64-66`) | working dir `/home/node/work/memdio/memdio-rs` (`:2-3`), branch (`:4-5`), toolchains incl. active 1.79.0 (`:6-8`), 1.79.0 components (`:9-13`), `cargo --list` (`:14-62`) | transcript complete; **exit 0** |
| 2 | `phase5-results/c12-raw-clippy.txt` | 299 | `cargo clippy --all-targets -- -D warnings` (`:1-5`) | none beyond command | transcript complete; **exit 1** (toolchain-scoped unavailability) |
| 3 | `phase5-results/c12-raw-test.txt` | 25,155 | `cargo test --locked` (642 lines) | none beyond command | transcript **complete with tail + exit**; **exit 0**, 115 passed |
| 4 | `phase5-results/c12-raw-machete-deny.txt` | 442 | `cargo machete` (`:1-7`), `cargo deny check` (`:9-17`) | none beyond command | transcript complete; **exit 101** for both (command not found) |
| 5 | `phase5-results/c12-raw-versions.txt` | 835 | `rustc/cargo/fmt/clippy/machete/deny --version` (`:1-28`) | tool versions only | transcript complete; **3 of 6 checks fail** (see §4.3) |
| 6 | `phase5-results/c12-raw-extra.txt` | 740 | `rustup component list --installed --toolchain stable…`, `command -v cargo-machete cargo-deny cargo-clippy`, `ls ~/.cargo/bin` | availability evidence | transcript complete; **exit 0** |

Filesystem mtimes are 2026-12-16T18:16-18:20Z, i.e. these are pre-s24 diagnostic captures, consistent
with the `INDEX.md` "stale/deprecated" classification (§5).

---

## 2. RC1 — test transcript is complete

**Corrected verdict: `c12-raw-test.txt` is COMPLETE with respect to its captured tail and exit.**
The original audit's "Incomplete (missing tail/exit code in preview)" was based on a preview, not
the file. The live file has 642 lines and ends:

| Line | Content |
|---:|---|
| 518 | `test result: ok. 29 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; …` |
| 596 | `test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; …` |
| 607 | `test result: ok. 5 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; …` |
| 621 | `test result: ok. 8 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; …` |
| 628 | `test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; …` |
| 634 | `test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; …` |
| 640 | `test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; …` |
| 642 | `[exit code: 0]` |

Sum of passing suites: 29 + 72 + 5 + 8 + 1 + 0 + 0 = **115 passed**, 0 failed. The tail
(lines 634-642) also contains the doc-test summary and the final exit line. "Complete" here means
the transcript ends with the result summaries and the exit code; it does **not** mean the header is
evidence-grade (that is a separate question, §4).

---

## 3. RC2 — what actually happened in the five-command loop

The five commands were **attempted** on the recorded run (active toolchain
`1.79.0-x86_64-unknown-linux-gnu`, per `c12-raw-fmt.txt:6-8`):

| Command | Transcript | Recorded exit | Cause |
|---|---|---:|---|
| `cargo fmt --check` | `c12-raw-fmt.txt:64-66` | **0** | succeeded |
| `cargo test --locked` | `c12-raw-test.txt` (tail `:640-642`) | **0** | succeeded; 115 passed |
| `cargo clippy --all-targets -- -D warnings` | `c12-raw-clippy.txt:1-5` | **1** | `'cargo-clippy' is not installed for the toolchain '1.79.0…'` |
| `cargo machete` | `c12-raw-machete-deny.txt:1-7` | **101** | `no such command: machete` |
| `cargo deny check` | `c12-raw-machete-deny.txt:9-17` | **101** | `no such command: deny` |

Corrected description: **the loop was executed but did not complete successfully at that capture.**
The original audit's "The C12 loop was not actually executed on that host; only `fmt` and `test`
were successful" (`audit:27-31`) is wrong on the first clause and right on the second.

**Do not claim clippy was absent from the host.** `c12-raw-extra.txt` shows:

- `rustup component list --installed --toolchain stable-x86_64-unknown-linux-gnu` includes
  `clippy-x86_64-unknown-linux-gnu` (`:2-12`);
- `command -v cargo-machete cargo-deny cargo-clippy` prints `/root/.cargo/bin/cargo-clippy`
  (`:13-14`);
- `ls ~/.cargo/bin` lists `cargo-clippy` and `clippy-driver` (`:15-30`).

So clippy existed for the **stable** toolchain but was not installed for the **active 1.79.0**
toolchain used by the loop. machete and deny were not on `PATH`/in the cargo bin directory at that
capture. All availability statements are **as of the recorded 2026-12-16T18:16-18:20Z capture**,
not claims about the host today.

---

## 4. RC3 — evidence standard and per-file assessment

### 4.1 What the evidence plan actually requires

`plans/phase5-ci-evidence-plan.md`:

- `:35` (row 12) names the C12 evidence file: **`c12-rust-verification-loop.txt`** — all five
  command outputs; the fallback `c12-{fmt,clippy,test,machete,deny}.txt` split applies only if
  CI gains a lint job.
- `:65` lists `c12-rust-verification-loop.txt` in the evidence-file tree.
- `:73-75` states: "Every evidence file must begin with: the exact command line, the tool version
  (`python --version` / `cargo --version` / `rustc --version`), the host OS, and the UTC
  timestamp — so a later reader can re-run it bit-for-bit."

There is **no five-field literal schema** (`tool`/`command`/`host`/`UTC`/`exit`) in the plan, and
**no requirement that each auxiliary raw transcript be an independent evidence record**. Those were
inventions of the original audit (`audit:18-22`). The plan's four metadata elements are: exact
command, tool version, host OS, UTC timestamp.

### 4.2 Per-file metadata if treated as standalone evidence

| File | Exact command | Tool version | Host OS | UTC | Standalone-evidence status |
|---|:--:|:--:|:--:|:--:|---|
| `c12-raw-fmt.txt` | ✓ (`:64-65`) | partial: toolchain list + `cargo --list`, no `cargo --version` line | ✗ (working dir/branch only) | ✗ | not standalone evidence |
| `c12-raw-clippy.txt` | ✓ (`:2`) | ✗ | ✗ | ✗ | diagnostic only |
| `c12-raw-test.txt` | ✓ (`:1-2`) | ✗ | ✗ | ✗ | diagnostic only |
| `c12-raw-machete-deny.txt` | ✓ (`:2,10`) | ✗ | ✗ | ✗ | diagnostic only |
| `c12-raw-versions.txt` | ✓ | ✓ (versions are its content) | ✗ | ✗ | version reference, not an evidence record |
| `c12-raw-extra.txt` | ✓ | partial (installed-component list) | ✗ | ✗ | availability diagnostic |

None of the six root files begins with the plan's four-element header, so **none is a compliant
standalone evidence record** — but that is expected: the plan designates the canonical
`c12-rust-verification-loop.txt` as the record and treats raw logs as supporting material.

### 4.3 `c12-raw-versions.txt` details

It uses `exit: n` (not `[exit code: n]`) — e.g. `exit: 0` after rustc/cargo/fmt and
`exit: 1`/`exit: 101` after the missing-tool checks — so the original audit's implication that it
follows the `[exit code: n]` format was incorrect. Of its six version checks, **three fail**
(clippy `exit: 1`, machete `exit: 101`, deny `exit: 101`), so the table's unqualified "Complete"
must be read as "the capture is complete", not "all checks passed".

---

## 5. RC4 — provenance and the C12 conclusion

### 5.1 INDEX status

`phase5-results/INDEX.md:28-35` explicitly lists all six root files as
"**Stale / deprecated files (to be removed or ignored)** … not to be used". That classification is
correct and is the reason this audit treats them as historical diagnostics, not evidence.

Separately, `INDEX.md:22` (row 12) still reports
"**PRESENT (fmt/test PASS, clippy/machete/deny BLOCKED)** … tools not installed", which conflicts
with the newer canonical record below. The INDEX row is stale; neither the row nor this audit is a
fresh execution.

### 5.2 Canonical record and its linked raw directory

`phase5-results/c12-rust-verification-loop.txt` is the named C12 evidence record:
6,875 B, 107 lines, SHA-256 `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`.
It records, with the pinned 1.85.0 toolchain and host Debian 12 (`:48-51`):

| Commands (`:53-60`) | Window/exit (`:62-69`) |
|---|---|
| `cargo fmt --check` | 07:46:04-05Z, exit 0 |
| `cargo clippy --all-targets -- -D warnings` | 07:46:05-07Z, exit 0 |
| `cargo test --locked` | 07:46:07-08Z, exit 0 |
| `cargo machete` | 07:46:08Z, exit 0 |
| `cargo deny check` | 07:46:08-09Z, exit 0 |
| `maturin develop --locked` | 07:46:09-10Z, exit 0 |
| pytest native parity | 07:46:10-11Z, exit 0 |

It ends `# C12-VERDICT=PASS` (`:107`) and links its raw logs at `:99-100` to
**`phase5-results/c12-raw-final-s24-fix2/`**, whose `results.tsv` rows are
fmt 07:46:04-05Z, clippy 07:46:05-07Z, test 07:46:07-08Z, machete 07:46:08Z, deny 07:46:08-09Z,
maturin 07:46:09-10Z, pytest 07:46:10-11Z — all exit 0, matching the canonical header.

`phase5-results/c12-raw-final-s24-toolchain-fix/` is a **separate, later run**: its `results.tsv`
rows are 07:47:44-48Z with an explicit command column and all exit 0, and it is **not** the raw
directory linked by the canonical record. The original audit's claim that "C12 verification depends
entirely on the toolchain-fix artifacts" (`audit:33-42`) is therefore wrong.

### 5.3 Conclusion

- The canonical record documents a **local PASS** for criterion 12 at 07:46Z (all five loop
  commands plus maturin and pytest exit 0; 115 Rust tests).
- That is **not** the same as an approved overall criterion. Criterion-level approval is still
  outstanding: the two approvals of record are partial
  (`plans/review-p5-c12-evidence-header-check-fix2-s24.md`,
  `plans/review-work-p5-c12-replayability-check-fix-s24.md`), and
  `plans/work-p5-c12-status-s25.md` §5 records that the criterion-12 outcome is not approved.
- The six root `c12-raw-*.txt` files are **not** the basis of the PASS and are not acceptance
  evidence; the pre-toolchain-fix canonical file is preserved separately as
  `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` (`:101-102`).

---

## 6. Reproducibility and read-only scope

- Files and line ranges cited above were read directly with `nl`/`sed`/`cat`/`grep`; sizes with
  `stat`/`ls`; the canonical hash with `sha256sum`.
- No cargo command, test, replay, benchmark or git mutation was run for this correction — all
  command outcomes are **historical artifact observations**, not fresh verification.
- Commands used (read-only): `ls`, `stat`, `wc`, `sha256sum`, `nl`, `sed`, `cat`, `grep`.
- The inventory in §1 is the six root `c12-raw-*.txt` files; the C12 raw directories and the
  canonical record are described only as provenance context in §5.

---

## 7. Corrected bottom line

The six root `c12-raw-*.txt` transcripts are complete **as captures** (including the test tail and
`[exit code: 0]`), but they are stale diagnostics: at the 2026-12-16T18:16-18:20Z capture, fmt and
test passed while clippy/machete/deny were unavailable (clippy only for the active 1.79.0
toolchain; machete/deny not installed). They are not evidence records under
`plans/phase5-ci-evidence-plan.md:35,65,73-75`; the named C12 record is
`phase5-results/c12-rust-verification-loop.txt`, which documents a local PASS at 07:46Z on the
pinned 1.85.0 toolchain and links `c12-raw-final-s24-fix2/`. Criterion-level approval remains a
separate, still-open question.

**Files created:** `plans/work-p5-c12-raw-log-audit-fix-s25.md`.
