# P5-C1-REVIEW-STATUS-S26 — Latest C1 review verdicts and required changes

**Task:** Summarize the latest C1 review verdicts and required changes, with citations.
**Mode:** READ-ONLY. Only this report file was written. No source, test, evidence, review, plan,
index, decision or fixture file was edited; no Git mutation; no test, build, benchmark or network
call. Reads used `cat`, `nl`, `sed`, `grep`, `head`, `ls`, `find`, `stat`, `wc`, `sha256sum`,
`git status`, `git log`.
**Capture:** 2026-12-17T14:19–14:21Z UTC · worktree `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). The only tracked
working-tree change is the pre-existing ` M status.md`. Untracked `plans/*-s2*.md` files are
concurrent session output. All facts are point-in-time observations.

---

## 0. Bottom line

**Latest C1-scoped review verdict: `CHANGES_REQUESTED`**
(`plans/review-work-p5-c1-golden-check-fix-s25.md`, 14:03:16Z), with **two required changes** on
`plans/work-p5-c1-golden-check-fix-s25.md`. The two preceding s25 C1 reviews are also
`CHANGES_REQUESTED` (`review-work-p5-c1-golden-check-s25.md` 13:02:05Z, one required change;
`review-work-p5-c1-inputs-s25.md` 12:53:24Z, two required changes).

**The latest APPROVED C1 reviews are from s24** — `review-p5-c1-snapshot-evidence-fix-s24.md`
(08:22:05Z) and `review-p5-c1-c2-rerun-fix2-s24.md` (07:50:56Z). **No C1-scoped review exists after
14:03:16Z**; the two s25 fix reports (`work-p5-c1-inputs-fix-s25.md` 13:04Z, and the correction the
14:03 review asks for) and all s26 C1 reports are **unreviewed**.

| Question | Answer | Citation |
|---|---|---|
| Criterion 1 text | "**Golden vectors are stable.** Proof: `python memdio-rs/tests/gen_parity_goldens.py --check` exits 0. **Local-only.**" | `plans/phase5-exit-criteria.md:5` |
| Latest C1 review | `review-work-p5-c1-golden-check-fix-s25.md`, 14:03:16Z — **CHANGES_REQUESTED**, 2 required changes | `plans/review-work-p5-c1-golden-check-fix-s25.md:3,5-8` |
| Prior s25 reviews | `review-work-p5-c1-golden-check-s25.md` 13:02:05Z **CHANGES_REQUESTED** (1 change); `review-work-p5-c1-inputs-s25.md` 12:53:24Z **CHANGES_REQUESTED** (2 changes) | `plans/review-work-p5-c1-golden-check-s25.md:6,12`; `plans/review-work-p5-c1-inputs-s25.md:3,9-11` |
| Latest APPROVED | `review-p5-c1-snapshot-evidence-fix-s24.md` 08:22:05Z; `review-p5-c1-c2-rerun-fix2-s24.md` 07:50:56Z | `plans/review-p5-c1-snapshot-evidence-fix-s24.md:3`; `plans/review-p5-c1-c2-rerun-fix2-s24.md:3` |
| Review after 14:03 for C1 | None on disk at 14:20Z | §5 |
| Unreviewed follow-ups | `work-p5-c1-inputs-fix-s25.md` (13:04Z); nine s26 C1 reports (13:31–14:05Z; plus `work-p5-c1-approval-status-s26.md` 14:13Z) | §5 |
| Latest evidence file | `phase5-results/c1-goldens-check-final-s24.txt` 5,093 B, 80 L, sha `0b8f76d4…` (tracked/clean, `dfdef82`); not named with binding by any C1-scoped approval | §4 |

---

## 1. C1-scoped review census (8 reviews on disk)

| # | Review file | Time (UTC) | Target | Verdict |
|---:|---|---|---|---|
| 1 | `plans/review-p5-c1-c2-rerun-s23.md` | 03:54:28 | `work-p5-c1-c2-rerun-s23.md` | **CHANGES_REQUESTED** (`:3`) |
| 2 | `plans/review-p5-c1-c2-rerun-fix-s24.md` | 07:15:28 | `work-p5-c1-c2-rerun-fix-s24.md` | **CHANGES_REQUESTED** (`:3`) |
| 3 | `plans/review-p5-c1-c2-rerun-fix2-s24.md` | 07:50:56 | `work-p5-c1-c2-rerun-fix2-s24.md` | **APPROVED** (`:3-7`) |
| 4 | `plans/review-p5-c1-snapshot-evidence-s24.md` | 07:51:10 | `work-p5-c1-snapshot-evidence-s24.md` | **CHANGES_REQUESTED** (`:3`) |
| 5 | `plans/review-p5-c1-snapshot-evidence-fix-s24.md` | 08:22:05 | `work-p5-c1-snapshot-evidence-fix-s24.md` | **APPROVED** (`:3`) |
| 6 | `plans/review-work-p5-c1-inputs-s25.md` | 12:53:24 | `work-p5-c1-inputs-s25.md` | **CHANGES_REQUESTED** (`:3`) |
| 7 | `plans/review-work-p5-c1-golden-check-s25.md` | 13:02:05 | `work-p5-c1-golden-check-s25.md` | **CHANGES_REQUESTED** (`:6`) |
| 8 | `plans/review-work-p5-c1-golden-check-fix-s25.md` | 14:03:16 | `work-p5-c1-golden-check-fix-s25.md` | **CHANGES_REQUESTED** (`:3`) |

**Tally: 2 APPROVED, 6 CHANGES_REQUESTED.** The two approvals are both s24 report fixes:
`review-p5-c1-c2-rerun-fix2-s24.md` (complete rerun against the C12 frozen state; 1,264 B C1
evidence file named as line 45-48 of the review) and `review-p5-c1-snapshot-evidence-fix-s24.md`
(the earlier 07:45Z check labelled HISTORICAL; approved 07:47:58Z frozen-state run cited as current
evidence, `:3-12`). Separately, `plans/review-p5-c11-evidence-inventory-s24.md:10-14` (APPROVED
08:20:52Z, C11-scoped) references `c1-goldens-check-final-s24.txt` lines for environment fields; it
is not a C1 criterion approval and states no size/hash binding.

---

## 2. Latest review (#8, 14:03:16Z) — required changes in full

`plans/review-work-p5-c1-golden-check-fix-s25.md` (12 lines), **CHANGES_REQUESTED**:

1. **Correct the check-mode write claim** (`plans/review-work-p5-c1-golden-check-fix-s25.md:23-25,44,68`).
   `check()` calls `rustfmt_text()` (`memdio-rs/tests/gen_parity_goldens.py:578-582`), which when
   rustfmt is available writes a temporary `.rs` file, invokes rustfmt on it, reads it and unlinks
   it (`:352-374`). It does not write the three committed golden outputs, but it is **not entirely
   in memory** and does not "call no writer" or perform no write. Unchanged hashes establish
   unchanged final golden bytes, not absence of all writes. The review says to correct the inherited
   statement even though the prior review accepted it (`plans/review-work-p5-c1-golden-check-fix-s25.md:7`).
2. **Bound comparison and determinism claims** (`plans/work-p5-c1-golden-check-fix-s25.md:34,48-51`).
   `stable_document()` also retains the three metadata keys `generator`, `signal_sidecar` and
   `signals_sha256`; only host-dependent metadata is excluded. JSON is compared in that projection
   and Rust as normalized tokens, so an exit-0 result is not a byte-exact equality claim for every
   checked-in artifact. Two matching runs establish those two observed results, not general or
   cross-host determinism. State those limits while retaining the recorded C1 local PASS
   (`plans/review-work-p5-c1-golden-check-fix-s25.md:8`).

**Verified by that review (no change requested):** the corrected 03:23:47–03:23:59Z evidence window
matches the prior review and the evidence header; all three golden sizes and SHA-256 values, the two
21-byte scratch outputs, historical evidence details (`plans/review-work-p5-c1-golden-check-fix-s25.md:10-12`).

---

## 3. Earlier s25 C1 reviews — required changes

### #7 `review-work-p5-c1-golden-check-s25.md` (13:02:05Z) — CHANGES_REQUESTED

- **Required change (1):** §5 relation table, row 1 — wrong time range. The plan recorded
  `phase5-results/c1-goldens-check.txt` as "03:23–03:27Z", but the evidence file's own header states
  the run window `2026-12-17T03:23:47Z (start) – 2026-12-17T03:23:59Z (end)`; 03:27Z is only the
  file mtime. Correct the row to `03:23:47–03:23:59Z`
  (`plans/review-work-p5-c1-golden-check-s25.md:6-12`).
- **Verified:** all commands re-executed read-only; HEAD/host/interpreter, the exact `--check`
  command run twice (exit 0, 21 B stdout `--check OK: no drift`, 0 B stderr), the scratch run files,
  before/after golden hashes, sizes/mtimes, `stable_document()`/`check()` source reads, s24
  evidence facts and the historical s23 failure (`:14-33`). Non-blocking observations: porcelain
  entry counts are point-in-time; read range `578-614` omits `return drift` at `:615` (`:35-38`).
- **Follow-up:** the fix `plans/work-p5-c1-golden-check-fix-s25.md` applied this single item, and was
  then reviewed as #8 (14:03Z) with the two required changes above.

### #6 `review-work-p5-c1-inputs-s25.md` (12:53:24Z) — CHANGES_REQUESTED

1. **Correct comparison semantics and the resulting cross-version explanation** (plan §5
   lines 67–73 and §6 line 79). `stable_document()` at
   `memdio-rs/tests/gen_parity_goldens.py:457-468` retains and compares metadata keys `generator`,
   `signal_sidecar`, `signals_sha256`; it excludes `platform`, `python_version`, `zlib_version`, not
   the whole metadata block. The live successful check shows this particular
   Debian/Python/NumPy/zlib environment agrees with the checked-in stable content generated on the
   recorded macOS environment; it does not establish general version-independence. Also correct the
   recorded platform literal: live JSON says `macOS-27.2.1-arm-64bit-Mach-O`, not
   `macOS-27.2.1-arm64` (`plans/review-work-p5-c1-inputs-s25.md:9`).
2. **Fix the import-introspection reproduction command** (plan §8 line 92): it invokes system
   `python3`, which fails here with `ModuleNotFoundError: No module named 'numpy'`; use
   `.venv/bin/python` (keeping `PYTHONDONTWRITEBYTECODE=1`)
   (`plans/review-work-p5-c1-inputs-s25.md:11`).
- **Verified:** generator/reference-module/golden hashes and sizes match; import introspection via
  `.venv/bin/python` loads six repo modules and no `memdio_rs_native`; generator output has 46
  vectors, 2 signal refs, 4 bench keys; snapshot capture time/HEAD agree; no live working-tree
  changes on scoped paths (`plans/review-work-p5-c1-inputs-s25.md:13-17`).
- **Follow-up:** `plans/work-p5-c1-inputs-fix-s25.md` (13:04:17Z) addresses both items (its §0
  table) and notes a discrepancy in the review's quoted platform literal vs live JSON
  (`macOS-27.2.1-arm64-arm-64bit-Mach-O`). **No review of this fix exists**
  (`grep -rl 'inputs-fix-s25' plans/review-*.md` → none). `plans/work-p5-c1-inputs-facts-s26.md:14-16`
  (unreviewed) says all 11 hashes/sizes/facts reproduce.

---

## 4. Earlier s23–s24 C1 required changes (history of the approval chain)

- **#1 `review-p5-c1-c2-rerun-s23.md` (03:54:28Z, CHANGES_REQUESTED):** (1) prove one recoverable,
  stable source state (headers list 13 modified paths and a full HEAD SHA but not contents, relevant
  untracked inputs, or changes during/between runs); (2) preserve full faithful command output and
  clarify host (`c2-byte_parity-ubuntu.txt` elides test lines); (3) distinguish local criterion 2
  from missing macOS/CI evidence (`:5-9`). Verified basics: exact commands, Debian host, UTC
  start/end, tool versions, full 40-char SHA, dirty-state list, exit 0, superseded-previous note
  (`:11-13`).
- **#2 `review-p5-c1-c2-rerun-fix-s24.md` (07:15:28Z, CHANGES_REQUESTED):** (1) complete the report
  (it ended after §2 although lines referred to §§3–5); (2) close the original C1/C2 acceptance
  blocker, not merely plan it — select the authorized final input/toolchain state, preserve bytes,
  rerun both criteria against the same state; (3) reconcile the newer
  `c2-byte-parity-s24.txt` rather than asserting all evidence remains S23 (`:5-9`).
- **#3 `review-p5-c1-c2-rerun-fix2-s24.md` (07:50:56Z, APPROVED):** all three changes closed; C1
  exact command, `EXIT CODE: 0`, complete output `--check OK: no drift` in raw capture; C2 all 72
  `... ok` lines; versions cargo/rustc 1.85.0; C12 before/after hashes match live; 06:51Z file kept
  as historical/unattributed (`:3-31`). Independent reruns reproduced C1/C2 (`:42-44`).
- **#4 `review-p5-c1-snapshot-evidence-s24.md` (07:51:10Z, CHANGES_REQUESTED):** required correction
  of evidence attribution and final-acceptance status — label `c1-goldens-check-s24.txt` and
  `work-p5-c1-snapshot-evidence-s24.md` as historical live-tree checks, reconcile with the
  approved 07:47:58Z frozen-state run (`:5-10`).
- **#5 `review-p5-c1-snapshot-evidence-fix-s24.md` (08:22:05Z, APPROVED):** fix labels the earlier
  07:45Z check/report HISTORICAL, cites the approved 07:47:58Z frozen-state run, and proves 9/9
  snapshot-manifest path matches (`:3-12`); independent verification confirmed `MATCH` on all nine
  paths and manifest digest `dbaf5a1d…` (`:11-18`).

**Binding nuance:** both APPROVED C1-scoped reviews name the earlier file
`phase5-results/c1-goldens-check-s24.txt` (1,264 B, 07:45:18Z, sha `17d6f824…`) as
historical/current citation; the final 5,093 B frozen-snapshot file
(`phase5-results/c1-goldens-check-final-s24.txt`, 80 L, sha
`0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea`; tracked/clean, committed
`dfdef82`, mtime 07:52:11Z) is not bound with size/hash by any C1-scoped review. A C11 inventory review references it
(`plans/review-p5-c11-evidence-inventory-s24.md:10-14`). This is the binding gap recorded in
`plans/work-p5-c1-approval-status-s26.md:24-36` and `plans/work-p5-exit-table-s26.md:90-104`.

---

## 5. Reviews after 14:03:16Z and unreviewed follow-up reports

- **No C1-scoped review exists after 14:03:16Z.** `find plans -name 'review-*' -newer
  plans/review-work-p5-c1-golden-check-fix-s25.md` lists only non-C1 reviews (C16, C9–C15, C7, C4,
  C12, C8, C13); a grep of recent reviews for C1 golden/input names finds none beyond the three s25
  C1 reviews.
- **Unreviewed C1 reports on disk:**
  - `plans/work-p5-c1-inputs-fix-s25.md` (13:04:17Z) — fixes #6; **no review**.
  - `plans/work-p5-c1-golden-check-fix-s25.md` (11:41Z, reviewed #8 at 14:03Z) — the two #8 changes
    are **not yet applied** (no fix2 file exists; lines 23-25 still say "in memory … calls no writer",
    line 44 "performed no write", line 34 "demonstrate the determinism the criterion asks for",
    lines 48-51 "host-provenance metadata … excluded").
  - Nine s26 reports, 13:31–14:05Z: `work-p5-c1-inputs-facts-s26.md`, `-golden-hashes-s26.md`,
    `-check-mode-s26.md`, `-golden-exists-s26.md`, `-check-exit-s26.md`, `-inputs-verify-s26.md`,
    `-golden-names-s26.md`, `-check-snapshot-s26.md`, `-golden-sizes-s26.md`; plus
    `work-p5-c1-approval-status-s26.md` (14:13:53Z) — **all unreviewed**.
- **Evidence files live (14:20Z, all tracked/clean, committed `dfdef82`):**
  `c1-goldens-check.txt` 3,003 B / 51 L (03:27:59Z, sha `68f5344e…`);
  `c1-goldens-check-s24.txt` 1,264 B / 22 L (07:45:18Z, sha `17d6f824…`);
  `c1-goldens-check-final-s24.txt` 5,093 B / 80 L (07:52:11Z, sha `0b8f76d4…`; header HEAD
  `64fae9b`, snapshot `p5-final-s24-20261217T075112Z-faa149c6`, manifest `b3944c7e…`, identity
  `faa149c6…`).

---

## 6. What is needed to close the review chain (no user action)

1. A corrected report applying the two #8 required changes (bounded write claim and bounded
   comparison/determinism claims), then a reviewer verdict on it.
2. A review of `work-p5-c1-inputs-fix-s25.md` (responses to #6 already on disk).
3. Any criterion-level binding of the final 5,093 B evidence file, if acceptance requires a review
   naming its path/size/hash; the existing C1-scoped approvals name the 1,264 B file as historical
   (see §4). No user decision is recorded as open for C1 in
   `plans/work-p5-gate-decision-needs-s26.md`.

---

## 7. Read-only statement

Only `plans/work-p5-c1-review-status-s26.md` was written. No source, test, evidence, review, plan,
index, decision or fixture file was modified; no Git-mutating command, test, build, benchmark or
network call was performed. The only tracked working-tree change observed remains the pre-existing
` M status.md`. All states are point-in-time observations at 2026-12-17T14:19–14:21Z UTC. This
report records review status; it approves nothing.
