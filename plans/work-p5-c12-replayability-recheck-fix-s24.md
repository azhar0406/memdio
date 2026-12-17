# P5 C12 Replayability Recheck — Fix (s24)

**Task:** correct the three required changes in
`plans/review-work-p5-c12-replayability-recheck-s24.md` (CHANGES_REQUESTED) and replace the
erroneous claims in `plans/work-p5-c12-replayability-recheck-s24.md`.

**Mode:** Read-only correction. No Cargo/test/benchmark/build command or source/evidence/Git
mutation was performed for this fix. Claims below distinguish what is stated in the canonical
historical evidence from what this correction independently inspected.

## RC1 — Correct recount, review mapping, and unrelated assertions

### Actual fix file facts

The cited corrected file is
`plans/work-p5-c12-replayability-check-fix-s24.md`, not the target of the actual review. At this
capture it has **56 newline-terminated lines**, **3** lines matching `^## `, and **6** top-level
`# ` headings. The former recheck mixed these counts: it claimed six `##` headings and presented
whole-document grep totals as if they were relevant review verdicts.

Reproducible checks from repository root:

```sh
wc -l plans/work-p5-c12-replayability-check-fix-s24.md
grep -c '^## ' plans/work-p5-c12-replayability-check-fix-s24.md
grep -c 'APPROVED' plans/work-p5-c12-replayability-check-fix-s24.md
grep -c 'CHANGES_REQUESTED' plans/work-p5-c12-replayability-check-fix-s24.md
grep -c 'BLOCKED' plans/work-p5-c12-replayability-check-fix-s24.md
```

At the correction's read, those commands return respectively `56`, `3`, `0`, `0`, `0`. The
recheck's `68 / 116 / 5` results were not outputs for this fix file; do not carry them forward.
The earlier `plans/work-p5-c12-replayability-recheck-s24.md` itself is 89 lines, not the approved
fix.

### Actual approval target

The actual review is `plans/review-work-p5-c12-replayability-check-fix-s24.md` (12 lines,
**APPROVED**, line 3), and it explicitly reviews
`plans/work-p5-c12-replayability-check-fix-s24.md`. It is not the unrelated
`plans/review-p5-c12-replayability-check-fix-s24.md`. That similarly named report is 12 lines and
CHANGES_REQUESTED (`:3`); it is a distinct review and must not be substituted for the actual
approved review. The approved review confirms the corrected §6 restoration requirement and
specifically says the 12 hashes are an input subset, not proof all possible tool/transitive inputs
are identical (`review-work-p5-c12-replayability-check-fix-s24.md:3,7–10`).

The former recheck's A1/A2 verdict mapping and counts are withdrawn. Its §2–3 do not provide those
review verdict tables, and the cited counts were unrelated to the checked file. Remove the A1/A2
assertions from this recheck; no A1/A2 status is needed to resolve the replayability RCs.

## RC2 — Execution and provenance, with no false new-run claim

### Commands actually run for this correction

This correction executed only read-only inspection and hashing/parsing operations: file reads,
`wc -l`, `grep -c`, Git metadata/history queries where used to inspect already-recorded lineage,
and SHA-256 verification of the recorded evidence/input files. It did **not** execute `cargo fmt`,
`cargo clippy`, `cargo test`, `cargo machete`, `cargo deny`, pytest, maturin, or any benchmark. No
new C12 verification result or replay was produced.

The original recheck contradicted its §5 statement “No cargo, no edit of checked documents, no Git
mutation” (`plans/work-p5-c12-replayability-recheck-s24.md:75`) with §6's assertion that all five
Cargo commands had run “via the shims” (`:81`). The latter has no command transcript, per-command
time, working-directory capture, shim identity, or new raw output cited there. Withdraw that
assertion as **unsupported by the recheck's recorded provenance**. The fix it purports to verify
also says no Cargo/build/test ran (`plans/work-p5-c12-replayability-check-fix-s24.md:4,56`), and
the approved review says no new replay was performed
(`plans/review-work-p5-c12-replayability-check-fix-s24.md:10`).

### Historical evidence is not a new execution

The canonical file `phase5-results/c12-rust-verification-loop.txt` records a historical run at
HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e`, branch `phase5-parity`, with a dirty worktree
(`:2–4`). It records the working directory for Cargo steps as
`/home/node/work/memdio/memdio-rs` (`:4`), and five Cargo command outcomes with exit 0 at
`07:46:04–07:46:09Z` (`:53–68`). Separately it records maturin and pytest exit 0
(`:59–69`). The raw `phase5-results/c12-raw-final-s24-fix2/results.tsv` has seven recorded
zero-exit rows spanning `07:46:04–07:46:11Z`; its `start_utc.txt` is `07:45:57Z` and `end_utc.txt`
is `07:46:11Z`. These are **recorded historical results**, not commands this recheck reran.

The later 07:47 toolchain-fix capture is a different invocation. It cannot be used to repair the
07:46 record or prove a replay. Likewise, the canonical loop header's claim that pytest ran from
`memdio-rs/` conflicts with its command argument
`tests/test_native_python_byte_parity.py`: from that directory the path resolves to the absent
`memdio-rs/tests/test_native_python_byte_parity.py`; the test exists at repository-root
`tests/test_native_python_byte_parity.py`. This working-directory/path inconsistency is documented
at `plans/work-p5-c12-run-citations-s24.md:113–117,235` and
`plans/work-p5-c12-evidence-header-check-fix2-s24.md:149–165`. The recorded exit 0 alone does not
establish which path pytest actually opened. The 07:47 capture records a separate root-relative
invocation with `pwd=/home/node/work/memdio`; it remains distinct evidence.

### Capture boundary and HEAD lineage

The approved fix is dated `2026-12-17T09:35:45Z` and records branch `phase5-parity` at that
capture (`plans/work-p5-c12-replayability-check-fix-s24.md:5`). Its own recheck and the cited
review are later reads. Do not assign `4563094` or `0aee456` as the fix's 09:35 HEAD: those are
different later lineage points; the 09:35 capture corresponds to the then-current `6a8e587`
lineage cited by the review. Any read across a concurrently changing worktree is a time-bounded,
non-atomic observation; record the actual HEAD and UTC for each new check rather than retroactively
rewriting the fix's capture identity.

No claim is made here that the old fix's command lines, all evidence headers, or every result were
newly replayed. The present check verified the text and the recorded files/metadata described
above; it did not run the original toolchain commands.

## RC3 — Limits of the 12 hashes and outcome language

`phase5-results/c12-raw-final-s24-fix2/input-hashes.txt` records 12 files: Cargo manifest/lock,
build script, Rust toolchain file, three Rust source files, two Rust test files, root `deny.toml`,
and two workflow YAMLs. The canonical loop repeats these 12 hashes before and after the checks
(`phase5-results/c12-rust-verification-loop.txt:25–38` and later recheck section). The approved
fix says the live worktree matched those entries at its check time
(`plans/work-p5-c12-replayability-check-fix-s24.md:53–58`); the approved review calls them the
“recorded input subset” and explicitly disclaims all possible tool/transitive input identity
(`plans/review-work-p5-c12-replayability-check-fix-s24.md:8–10`).

Therefore 12 matching hashes are necessary identity evidence for those named files, but are not
proof of the complete dirty worktree or every input affecting replay. They do not by themselves
bind unlisted tracked/untracked/ignored files, environment variables, executable/shim versions or
contents, Python environment, installed extension, caches, system libraries, external state, or
the exact pytest file that was opened. The evidence itself calls the worktree dirty and states
“no commit/push/tag”; a clean checkout of HEAD `64fae9b` alone is not equivalent. The fix's safe
replay condition is **HEAD `64fae9b` plus the complete recorded dirty input state and documented
environment**, or another tree/environment whose relevant inputs are independently demonstrated;
the 12-file manifest alone is not a complete identity certificate.

Replace “replayable: yes” with the source-bounded statement:

> The approved fix provides a conditional replay recipe and records historical zero exits. This
> recheck did not execute it. Matching the 12 listed hashes is a time-bound subset check, not proof
> that a future environment reproduces the full dirty tree and all transitive/tool inputs. The
> 07:46 pytest command/cwd inconsistency remains a provenance limitation. Replayability is
> **specified conditionally, not independently demonstrated by this recheck**.

Do not claim “no stale citations/paths”: the 07:46 recorded pytest path/cwd inconsistency is a
known defect, while a correct negative citation to the absent nested path is not itself a broken
link. The later 07:47 root-relative run is a separate invocation and does not cure the earlier
record.

Do not import the earlier recheck's assertion about “three pending CHANGES_REQUESTED reviews and
discrepant approvals.” It gives no exact review paths/findings there and that claim is not needed
to establish this replayability boundary. The actual review of the corrected fix is
`review-work-p5-c12-replayability-check-fix-s24.md` and its verdict is APPROVED; that approval
concerns the fix document's correction, not a new C12 execution or overall Criterion 12 status.
The distinct `review-p5-c12-replayability-check-fix-s24.md` has a separate CHANGES_REQUESTED
verdict and must not be conflated with it.

## Corrected disposition

The underlying replayability-check fix remains APPROVED by its actual review, with conditions and
limitations explicitly stated. This correction retracts the false recount/review mapping, the
unsupported claim that this recheck ran Cargo/tests, and any implication that 12 hashes prove the
entire dirty tree or a successful replay. It records the known pytest path/cwd mismatch and makes
no claim about overall C12 completion.

**Read-only close:** only this correction note was written. No Cargo/test/benchmark/build command,
Git mutation, source/evidence edit, or replay was performed.
