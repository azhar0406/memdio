# P5 C2 — final approval bindings and latest review verdicts (s26)

**Task:** summarize criterion 2's final approval bindings and its latest review verdicts, with
citations.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, decision,
evidence, review or fixture file was edited, created, moved or deleted; no Git mutation; no build,
test or benchmark; no network.
**Capture:** 2026-12-17T14:39–14:41Z (UTC from `date -u`). **Repo:** `/home/node/work/memdio`,
branch `phase5-parity`, `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); tracked tree
differs from HEAD only by ` M status.md`.

**Citations.** `exit :N` = `plans/phase5-exit-criteria.md`; `fin` =
`phase5-results/c2-byte-parity-final-s24.txt`; `s24` = `phase5-results/c2-byte-parity-s24.txt`;
`ub` = `phase5-results/c2-byte_parity-ubuntu.txt`; `idx :N` = `phase5-results/INDEX.md`.

---

## 0. Bottom line

**Criterion 2 is locally PASS with a complete, clean evidence artifact, but no single review
binds both the artifact's identity and its execution.** The final artifact `fin` is bound by
*path, size and SHA-256* inside one APPROVED review
(`review-work-p5-c123-recheck-s26.md:12`, 13:32:25Z) and its execution is APPROVED separately
(`review-work-p5-c2-byte-parity-s25.md:3`, 13:04:23Z, an independent re-run). Neither approval is
a criterion-closure verdict, and the newest criterion-2 verdict at capture is
**CHANGES_REQUESTED** (`review-work-p5-c2-parity-facts-s26.md:3`, 14:37:49Z). Two earlier
artifacts (`s24`, `ub`) are historical; `INDEX :12` still expects a `macos` file that does not
exist.

| Question | Answer | Citation |
|---|---|---|
| Criterion text | "Rust byte parity passes. Proof: `(cd memdio-rs && cargo test --locked --test byte_parity)` exits 0. **Local-only.**" | `exit :6` |
| Final artifact | `fin` — 7,551 B, 148 lines, sha256 `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`, tracked, committed `dfdef82`, mtime 07:52:13Z; `C2-VERDICT=PASS` at `fin :148` | live `stat`/`sha256sum`/`git log` |
| Execution approval | **APPROVED** `review-work-p5-c2-byte-parity-s25.md:3` (13:04:23Z, 1,436 B) — independent re-run, exit 0, 72 passed, no required changes | §3.1 |
| Identity binding | **APPROVED** `review-work-p5-c123-recheck-s26.md:3` (13:32:25Z, 2,656 B) — `:12` names `fin` at 7,551 B and `b3edf050…7d757`; verified bytes, **not** re-execution | §3.2 |
| Criterion closure verdict | **NONE** — no review certifies criterion 2 itself | §6 |
| Newest C2 verdict | **CHANGES_REQUESTED** `review-work-p5-c2-parity-facts-s26.md:3` (14:37:49Z) | §4 |
| C2-scoped verdict count | 10 reviews: **4 APPROVED, 6 CHANGES_REQUESTED, 0 BLOCKED** | §4 |
| Open CR obligations on C2 records | 4 (hash, inventory, inventory-verify, parity-facts) | §5 |
| macOS cell | absent; `INDEX :12` says "macOS file **PENDING** (needs macOS run)" | `idx :12` |

---

## 1. The criterion and what a binding requires

`exit :6` defines criterion 2 as the Rust byte-parity integration test exiting 0, explicitly
"**Local-only**". A *binding* here means a review whose verdict line is APPROVED and whose body
names the exact final artifact (path plus, for a true identity binding, size and hash) — the same
standard used for the sibling criteria in this session. A review that approves a *report* about a
run, without naming any `phase5-results/` artifact, approves the run record only.

`idx :12` is a different, older contract: it expects `c2-byte_parity-{ubuntu,macos}.txt` plus
`ci/<run-id>/byte_parity-{os}.log`, marks ubuntu "PRESENT", macOS "PENDING", and does not know the
name `c2-byte-parity-final-s24.txt`. The final artifact therefore satisfies criterion 2's own
proof clause but not the INDEX naming/matrix contract.

## 2. Evidence artifacts (all live-verified)

| Artifact | Bytes | Lines | SHA-256 | mtime (UTC) | Git | Role |
|---|---|---|---|---|---|---|
| `fin` (`phase5-results/c2-byte-parity-final-s24.txt`) | 7,551 | 148 | `b3edf050…2a47d757` | 07:52:13 | tracked, commit `dfdef82` (08:28:07) | final freeze; header HEAD `64fae9b`, snapshot `p5-final-s24-…faa149c6`, rustc/cargo 1.85.0, `fin :142` "72 passed; 0 failed", `fin :148` `C2-VERDICT=PASS` |
| `s24` (`phase5-results/c2-byte-parity-s24.txt`) | 4,249 | 102 | `4d16dd2f…2f75b12` | 06:51:53 | tracked, commit `dfdef82` | historical/unattributed 06:51Z run (`s24 :5–6` UTC, `:11` HEAD `64fae9b`, `:99` 72 passed, `:102` `EXIT CODE: 0`) |
| `ub` (`phase5-results/c2-byte_parity-ubuntu.txt`) | 4,538 | 92 | `f9304987…812143dd` | 03:28:32 | tracked | historical Debian host labelled `UBUNTU`; the INDEX-expected ubuntu name |

Three distinct hashes, three distinct artifacts — none is a byte duplicate of another.

## 3. Approval bindings

### 3.1 Execution approval (run record)

`review-work-p5-c2-byte-parity-s25.md` — **APPROVED** at `:3`, mtime 13:04:23Z, 1,436 B. It
reviews `plans/work-p5-c2-byte-parity-s25.md` (1,119 B, 11:42:17Z) and its verified block records
an independent re-run of `cd memdio-rs && cargo test --locked --test byte_parity`: exit 0,
`test result: ok. 72 passed; 0 failed; 0 ignored…`, `--list` count 72, every cited suite present,
HEAD/branch `e1b9066`/`phase5-parity`, no required changes.

**What it binds:** the command and its 72/72 result at the s25 run. **What it does not bind:** the
target report names no evidence file and no UTC window, so no artifact identity is approved by it.

### 3.2 Identity binding (artifact name, size, hash)

`review-work-p5-c123-recheck-s26.md` — **APPROVED** at `:3`, mtime 13:32:25Z, 2,656 B. Its
verified list at `:12` states: "`c2-byte-parity-final-s24.txt` 7,551 B `b3edf050…7d757`", and it
approves `plans/work-p5-c123-recheck-s26.md`, whose C2 section (`:118–130`) records the same size
and hash, the header facts (HEAD `64fae9b`, UTC 07:52:13Z, toolchain 1.85.0,
`source_matches_build_inputs: True`), the 72-pass summary and `C2-VERDICT=PASS`, and whose table
row `:35` marks the file "yes / clean", "post-snapshot evidence, not a manifest entry".

**What it binds:** `fin`'s identity — path, exact byte count and full SHA-256 — as of HEAD
`e1b9066`. **What it does not bind:** execution. The review itself notes the report distinguishes
"verified-bytes from re-executed tests (only C1 `--check` was run, twice, exit 0)". The two
approvals together give identity plus an earlier independent execution, but of two different
objects (artifact vs. s25 run).

### 3.3 Earlier artifacts and the rerun lineage

- `review-p5-c2-snapshot-evidence-s24.md` — **APPROVED** at `:3`, 06:53:24Z, 2,108 B. Binds `s24`
  ("Evidence file `phase5-results/c2-byte-parity-s24.txt` (untracked, new)"), re-verifies
  `phase5-results/source-snapshot-s24/manifest.json` sha `dbaf5a1d…a5cd91` (live: identical), and
  reproduces 72 passed by independent rerun. The "untracked" descriptor was true at 06:53Z; `s24` and `fin`
  were committed in `dfdef82` at 08:28Z, so it is now stale on that point only.
- `review-p5-c1-c2-rerun-fix2-s24.md` — **APPROVED** at `:3`, 07:50:56Z, 4,349 B. Closes all
  three changes of the earlier CR and approves `work-p5-c1-c2-rerun-fix2-s24.md` (16,128 B,
  07:49:03Z), which records "C1 PASS; C2 Linux local cell PASS" against the C12 frozen state
  (`:6`), a C2 frozen-state rerun at 07:48:11–07:48:15Z with exit 0 and 72 tests (`:21`), and
  reconciles `s24` as historical/unattributed rather than retro-attributing it. It binds the
  frozen-state execution, not `fin`'s bytes.

### 3.4 Near-miss citations

Two other reviews name `fin`, both **CHANGES_REQUESTED**, so neither binds it:
`review-work-p5-c2-hash-s26.md:17–20` (correcting 7,521 → 7,551 B and 16,308 → 16,338 B in the
C2 hash report) and `review-p5-index-audit-fix-s24.md:59` (noting `fin`'s mtime 07:52:13Z versus
a claimed 07:45Z).

## 4. Latest review verdicts (criterion-2 scoped, chronological)

Ten reviews qualify: their subject is a C2 deliverable or the C1–C2 rerun lineage. Verdicts and
mtimes are from the verdict line and `stat`; sizes are live.

| # | mtime (UTC) | Verdict | Review | Size | Subject bound |
|---|---|---|---|---|---|
| 1 | 03:54:28 | CHANGES_REQUESTED | `review-p5-c1-c2-rerun-s23.md:3` | 3,144 B | C1–C2 rerun s23 — source-identity/complete-output blockers |
| 2 | 06:53:24 | **APPROVED** | `review-p5-c2-snapshot-evidence-s24.md:3` | 2,108 B | `s24` evidence + snapshot manifest |
| 3 | 07:15:28 | CHANGES_REQUESTED | `review-p5-c1-c2-rerun-fix-s24.md:3` | 2,318 B | rerun fix — report ended after §2 |
| 4 | 07:50:56 | **APPROVED** | `review-p5-c1-c2-rerun-fix2-s24.md:3` | 4,349 B | C1–C2 frozen-state rerun (fix2) |
| 5 | 13:04:23 | **APPROVED** | `review-work-p5-c2-byte-parity-s25.md:3` | 1,436 B | s25 byte-parity run record (72/72, exit 0) |
| 6 | 13:05:19 | CHANGES_REQUESTED | `review-work-p5-c2-inventory-s25.md:6` | 4,945 B | C2 inventory — HEAD block says `df4d6f9`, live HEAD `e1b9066` |
| 7 | 13:32:25 | **APPROVED** | `review-work-p5-c123-recheck-s26.md:3` | 2,656 B | C1/C2/C3 recheck — binds `fin` identity |
| 8 | 13:38:33 | CHANGES_REQUESTED | `review-work-p5-c2-inventory-verify-s26.md:3` | 2,924 B | inventory verify — 3 required changes |
| 9 | 13:55:12 | CHANGES_REQUESTED | `review-work-p5-c2-hash-s26.md:3` | 2,971 B | C2 hash/size record — 7,551 B and artifact-role corrections |
| 10 | 14:37:49 | CHANGES_REQUESTED | `review-work-p5-c2-parity-facts-s26.md:3` | 1,202 B | s26 parity facts — per-suite counts and evidence line refs |

**Counts: 4 APPROVED, 6 CHANGES_REQUESTED, 0 BLOCKED.** The newest C2 verdict is #10; the newest
APPROVED is #7. Note that the name glob `plans/review-*c2*.md` matches 37 files at capture because
it also catches `phase6-c2` (question Q1/Q2/Q5) and `c2`-substring documents; it is not a
criterion-2 census.

## 5. Open CR obligations that touch C2 records

| Review | Verdict | Target | Open at capture? |
|---|---|---|---|
| `review-work-p5-c2-hash-s26.md` | CR 13:55:12 | `work-p5-c2-hash-s26.md` (7,606 B, mtime 13:06:44) | **yes** — `:59,90,110,112,191` still say 7,521 B / 16,308 B total; the target predates the review and is unchanged |
| `review-work-p5-c2-parity-facts-s26.md` | CR 14:37:49 | `work-p5-c2-parity-facts-s26.md` (8,142 B, mtime 14:36:44) | **yes** — per-suite counts (`s1_header_*` 28 not 29) and evidence line references (`:32–39,61–64`) still to correct |
| `review-work-p5-c2-inventory-verify-s26.md` | CR 13:38:33 | `work-p5-c2-inventory-verify-s26.md` | **yes** — 3 required changes |
| `review-work-p5-c2-inventory-s25.md` | CR 13:05:19 | `work-p5-c2-inventory-s25.md` | **yes** — HEAD/status/history block wrong |

None of these CRs disputes the 72/72 result or `fin`'s hash and size; they are bookkeeping
defects in derived records. They do, however, mean the derived C2 documentation set is not in an
approved state.

## 6. What is bound, what is not, and what closure would need

**Bound:** (a) `fin`'s path, 7,551 B and `b3edf050…7d757` at HEAD `e1b9066`
(`review-work-p5-c123-recheck-s26.md:12`); (b) the criterion-2 command passing 72/72 with exit 0
(`review-work-p5-c2-byte-parity-s25.md`, independent re-run); (c) `s24`'s snapshot-evidence
handling and `dbaf5a1d…` manifest identity (`review-p5-c2-snapshot-evidence-s24.md`); (d) the C1–C2
frozen-state rerun (`review-p5-c1-c2-rerun-fix2-s24.md`).

**Not bound:** (e) any single review that names the final artifact *and* certifies its execution;
(f) any criterion-2 closure verdict; (g) the INDEX evidence contract (`idx :12` expects
`c2-byte_parity-{ubuntu,macos}.txt` + CI logs; macOS absent); (h) the derived C2 records, four of
which carry open CRs.

**Closure would need** a review of *this* summary (or of a criterion-level statement) that (1)
names `fin` with its size and hash, (2) records or accepts a green execution of the criterion
command, and (3) resolves or explicitly waives the macOS/CI cell of `idx :12` — plus fixes for the
four open CR targets above. Nothing in this report closes criterion 2, and no verdict was created
here; every verdict quoted is read from the review's own verdict line.

## 7. Read-only statement

No file other than this report was written; no Git mutation, no network call, no build, test or
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git log -1 --format`, `git ls-files`,
`git status`, `sed`, `nl`, `grep`, `ls` and `date -u`. Caveats: (a) the worktree is shared, so
mtimes and untracked counts are capture-bound; (b) the approval and verdict facts are
capture-bound at 14:39–14:41Z; (c) the s25 review's re-run is accepted as recorded — no `cargo`
invocation was made here.
