# P5 criterion 1 — verification of the s26 approval-status report's claims (latest facts)

**Task:** verify the claims in `plans/work-p5-c1-approval-status-s26.md` against the live files and
the final snapshot, and record the corrected facts.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, test, evidence,
plan, decision, review or fixture file was edited, created, moved or deleted; no Git mutation; no
network call; no test, build or benchmark.
**Capture:** 2026-12-17T14:21–14:24Z. **Repo:** `/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); tracked tree differs from HEAD only by
` M status.md`; **526** untracked plan/review files at capture (the C1 report recorded 462 at
14:10–14:16Z — same volatile set).

**Citations.** `exit :N` = `plans/phase5-exit-criteria.md`; `plan :N` =
`plans/phase5-ci-evidence-plan.md`; `INDEX :N` = `phase5-results/INDEX.md`; `map :N` =
`plans/work-p5-evidence-map-s26.md`; `path :N` = `plans/work-p5-exit-path-s26.md`; `c1rep :N` =
`plans/work-p5-c1-approval-status-s26.md`.

---

## 0. Bottom line

**Every file-identity, content and snapshot-pairing claim in `c1rep` reproduces exactly. Two review
claims do not.** The report's central conclusion — "only the C11 inventory names the final file,
therefore the approval is unbound" — is **stale and false**: at least six reviews name
`c1-goldens-check-final-s24.txt`, and **`review-work-p5-c123-recheck-s26.md` (APPROVED, 13:32:25Z)
names it with its 5,093 B size and `0b8f76d4…a6aea` hash**. By the report's own binding definition,
C1 now has a path+size+hash approval; the remaining nuance is that the review's scope is a
criterion-spanning recheck report, not the evidence file alone.

| Claim (`c1rep`) | Live check | Result |
|---|---|---|
| Final evidence `c1-goldens-check-final-s24.txt` 5,093 B, 80 lines, sha256 `0b8f76d4…a6aea`, blob `2232c07`, committed `dfdef82`, mtime 07:52:11Z, tracked | `stat`, `wc`, `sha256sum`, `git ls-files -s`, `git log`, `git diff dfdef82` | **VERIFIED** (exact match) |
| s24 generation `c1-goldens-check-s24.txt` 1,264 B, 22 lines, `17d6f824…4ecbe`, blob `1d18d9d`, mtime 07:45:18Z | same | **VERIFIED** |
| Historical `c1-goldens-check.txt` 3,003 B, 51 lines, `68f5344e…5b739`, blob `4dea9ae`, mtime 03:27:59Z | same | **VERIFIED** |
| All three tracked and unmodified since `dfdef82` (08:28:07Z) | `git diff dfdef82 -- <3 files>` empty; `git status --short` clean for all three | **VERIFIED** |
| Final evidence: two runs, each `exit code: 0`, 21-byte output `--check OK: no drift`, `C1-VERDICT=PASS` | read `:55–80` verbatim | **VERIFIED** |
| Final header: HEAD `64fae9b`, Debian 12 / Linux 7.0.0-38, UTC 07:52:11Z, toolchain pins, snapshot id `p5-final-s24-20261217T075112Z-faa149c6`, manifest `b3944c7e…` | read `:1–20` | **VERIFIED** |
| Snapshot manifest sha256 `b3944c7e…`, identity `faa149c6…`, 1,542 entries (527 tracked, 1,014 untracked, 1 native), 30,602,759 B | `sha256sum` + JSON parse of `source-snapshot-final-s24/manifest.json` | **VERIFIED** |
| 3/3 golden hashes match the final snapshot manifest | re-hashed live and compared manifest rows (3 goldens + generator) | **VERIFIED** (4/4 including the generator) |
| 11/11 C1 input hashes match live files | re-hashed all 7 remaining inputs; prefixes match `work-p5-c1-inputs-verify-s26.md` | **VERIFIED** (abbreviated-hash caveat) |
| Nine C1-scoped reviews, tally 3 APPROVED / 6 CHANGES_REQUESTED, newest 14:03:16Z CR | mtimes/verdict lines of the nine names in `c1rep` §4 | **VERIFIED** (as scoped; see §4) |
| "Only review naming the final file" = `review-p5-c11-evidence-inventory-s24.md:14` | grep of all reviews | **FALSE** — at least six name it; one is APPROVED with size+hash |
| "no C1-scoped review names it" (final file table cell) | `review-work-p5-c1-golden-check-s25.md:29` | **FALSE** — a C1-scoped review names it with size |
| "Newest approval anywhere in the C1 chain is 08:22:05Z" | `review-work-p5-c123-recheck-s26.md:3` | **FALSE** — APPROVED at 13:32:25Z |
| "Nine `work-p5-c1-*-s26.md` reports exist, all unreviewed" | directory listing now | **TIME-SCOPED** — 11 such files now; still no review of any of them |
| INDEX still names `c1-goldens-check.txt` (3,003 B historical) | `INDEX :12` | **VERIFIED** (row is line 12; size is not in the row) |

---

## 1. Method and scope

The target report is `plans/work-p5-c1-approval-status-s26.md` (206 lines, 14,520 B, mtime
14:13:53Z, unreviewed). I re-measured all three evidence files, read the final evidence file end to
end, parsed the snapshot manifest, re-hashed the four golden/generator artifacts and the eleven
declared C1 inputs, enumerated C1-named reviews with `stat` and their verdict lines, and grepped
every review for the final file's name. No command was executed from the parity toolchain: the
`--check` result is quoted from the evidence and the recheck report, not re-run here.

---

## 2. Evidence identity and content (all verified)

- **`phase5-results/c1-goldens-check-final-s24.txt`** — 5,093 B, 80 newline-terminated lines,
  `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea`, tracked blob `2232c07`,
  committed `dfdef82` (2026-12-17 08:28:07Z), mtime 07:52:11.609Z. `git diff dfdef82 -- <files>` is
  empty, so it is unmodified since the freeze commit.
- **`phase5-results/c1-goldens-check-s24.txt`** — 1,264 B, 22 lines, `17d6f824…4ecbe`, blob
  `1d18d9d`, mtime 07:45:18.797Z.
- **`phase5-results/c1-goldens-check.txt`** — 3,003 B, 51 lines, `68f5344e…5b739`, blob `4dea9ae`,
  mtime 03:27:59.405Z.
- **Final content:** RUN 1 (07:52:10–11Z) and RUN 2 (07:52:11–11Z), each `exit code: 0` with
  `--check OK: no drift` (21 output bytes); `VERIFY SUMMARY` gives `run 1: exit code 0;
  output_bytes=21`, `run 2: exit code 0; output_bytes=21`, `C1-VERDICT=PASS` (`:55–80`).
- **Final header:** epoch `64fae9b`, branch `phase5-parity`, Debian GNU/Linux 12, kernel
  7.0.0-38-generic, Python 3.11.2, rustc/cargo 1.85.0, maturin 1.16.0, snapshot
  `p5-final-s24-20261217T075112Z-faa149c6`, manifest sha256 `b3944c7e…`, identity `faa149c6…`,
  entries 1,542 (527 tracked / 1,014 untracked / 1 native `.so`), total 30,602,759 B,
  self-verification `RESULT: PASS` (`:1–20`).

## 3. Snapshot pairing (verified)

- `phase5-results/source-snapshot-final-s24/manifest.json` hashes to
  `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`; its `snapshot_id` and
  `identity_digest` are exactly the values in the final evidence header; `contents.entry_count`
  = 1,542 and `contents.total_bytes` = 30,602,759.
- **Golden/generator rows** (live hash = manifest `sha256`, size equal, `origin=tracked`):
  `tests/parity_vectors/codec_vectors.json` 2,272,381 B `16a46764…`;
  `tests/parity_vectors/signals.bin` 829,440 B `3c2ad100…`;
  `memdio-rs/tests/parity_goldens.rs` 324,897 B `ada1c0a5…`;
  `memdio-rs/tests/gen_parity_goldens.py` 24,047 B `7234676b…`.
- **Eleven C1 inputs:** the seven not already covered were re-hashed live and match the abbreviated
  digests in `work-p5-c1-inputs-verify-s26.md` (`memdio_rs/__init__.py` `3ba5d3b0…`,
  `memdio/core/encoder.py` `d5532650…`, `memdio/core/multichannel.py` `53db6178…`,
  `memdio/core/ecc.py` `a13ee10e…`, `memdio/__init__.py` `3ebbb406…`,
  `memdio/core/__init__.py` `e3b0c442…`, `.venv/.../reedsolo.py` `8cafe0ce…`). The record states
  hashes only in abbreviated form, so this confirms the prefixes, not full 64-hex equality.

---

## 4. Review census (verified as scoped, plus one omission)

The nine reviews in `c1rep` §4 exist with the stated verdicts and mtimes:

| # | Review | mtime (UTC) | Verdict |
|---:|---|---|---|
| 1 | `review-p5-c1-c2-rerun-s23.md` | 03:54:28 | CHANGES_REQUESTED |
| 2 | `review-p5-c1-c2-rerun-fix-s24.md` | 07:15:28 | CHANGES_REQUESTED |
| 3 | `review-p5-c1-c2-rerun-fix2-s24.md` | 07:50:56 | APPROVED |
| 4 | `review-p5-c1-snapshot-evidence-s24.md` | 07:51:10 | CHANGES_REQUESTED |
| 5 | `review-p5-c11-evidence-inventory-s24.md` | 08:20:52 | APPROVED |
| 6 | `review-p5-c1-snapshot-evidence-fix-s24.md` | 08:22:05 | APPROVED |
| 7 | `review-work-p5-c1-inputs-s25.md` | 12:53:24 | CHANGES_REQUESTED |
| 8 | `review-work-p5-c1-golden-check-s25.md` | 13:02:05 | CHANGES_REQUESTED (verdict at `:7`) |
| 9 | `review-work-p5-c1-golden-check-fix-s25.md` | 14:03:16 | CHANGES_REQUESTED |

Tally for these nine: **3 APPROVED, 6 CHANGES_REQUESTED** — as the report states. Their content also
checks: #9's two required changes (check-mode calls `rustfmt_text()`, which writes/invokes/unlinks a
temporary `.rs`; bound the comparison/determinism claims) are present at
`review-work-p5-c1-golden-check-fix-s25.md:8–17,19–24`, and #9's "Verified" section confirms the
03:23:47–03:59Z window and three golden hashes/sizes.

**The omitted review is the one that matters:** `review-work-p5-c123-recheck-s26.md` (13:32:25Z,
APPROVED) is criterion-spanning, so the report's "C1-scoped" filter excludes it — but the report
then makes claims about the whole C1 chain that this review contradicts.

---

## 5. Discrepancies in the C1 report (with citations)

1. **"Only review naming the final file" is false.** `review-p5-c11-evidence-inventory-s24.md:14` is
   not alone. Grepping all reviews finds the final file named in at least six:
   - `review-work-p5-c123-recheck-s26.md:12` — "c1-goldens-check-final-s24.txt 5,093 B
     `0b8f76d4…a6aea`"; **APPROVED** (13:32:25Z).
   - `review-work-p5-c1-golden-check-s25.md:29` — "`c1-goldens-check-final-s24.txt` 5,093 B,
     07:52:11Z, frozen-snapshot header"; C1-scoped, CHANGES_REQUESTED.
   - `review-p5-evidence-file-audit-s24.md:8` — cites its snapshot identity; CHANGES_REQUESTED.
   - `review-p5-final-evidence-citation-check-fix-s24.md:43` — cites it; CHANGES_REQUESTED.
   - `review-p5-index-audit-fix-s24.md:58` — cites its timestamps; CHANGES_REQUESTED.
   - `review-p5-c11-evidence-inventory-s24.md:14` — the one the report names; APPROVED.
2. **"no C1-scoped review names it" is false.** `review-work-p5-c1-golden-check-s25.md` is
   C1-scoped and names it with size at `:29` (though that review is CHANGES_REQUESTED and the row
   is a relation-table entry, not a binding approval).
3. **"Newest approval anywhere in the C1 chain is 08:22:05Z" is false.**
   `review-work-p5-c123-recheck-s26.md:3` is APPROVED at 13:32:25Z. It re-verifies the final
   artifact's size and SHA-256, the four C1 golden/generator hashes, the snapshot of record
   (`manifest b3944c7e…`, identity `faa149c6…`, 30,602,759 B), and records the scope discipline
   that "only C1 `--check` was run, twice, exit 0". Its active verbs are about re-verifying the
   report's claims; it does not say the reviewer re-ran `--check` itself.
4. **Consequence for the bottom line.** By the definition used throughout this series — an APPROVED
   exact-name review that states path, size and hash — C1 is **now bound at the identity level** by
   that 13:32:25Z review. What remains unproven by a *single* review is the pairing of that identity
   with an independent execution of `--check` on the final input set; the execution evidence is the
   final file itself (two exit-0 runs at the frozen state) and the recheck report the review accepts.
   `c1rep`'s "approved chain, unbound final file" is therefore accurate for the pre-13:32 review set
   and stale as a current statement.
5. **Map and path rows are likewise stale.** `map :43` (13:22:55Z) says the final file "is named only
   by `review-p5-c11-evidence-inventory-s24.md:14`"; `path :77` still lists "Obtain a binding review
   naming the 5,093 B final file + hash" as the open action. Both predate or ignore the 13:32:25Z
   approval. A later review of the map (`review-work-p5-evidence-map-s26.md:3`, 14:21:05Z,
   CHANGES_REQUESTED) also demands that path naming be separated from reviewed-byte identity — the
   distinction that makes the 13:32 review an identity binding rather than an execution approval.
6. **Smaller, non-material:**
   - `c1rep` says "row at `INDEX :12`/`:13` region"; the row is exactly `INDEX :12`, and it names
     only the expected file name (no size). Verified.
   - `c1rep` says nine s26 C1 reports; there are now eleven (`work-p5-c1-approval-status-s26.md`
     itself plus `work-p5-c1-review-status-s26.md`, added 14:20:54Z). None has a review; the
     statement's substantive point holds.
   - `c1rep`'s 462 untracked files is a valid point-in-time figure; the live count is 526.

**Everything else reproduces.** In particular the three file identities, the two exit-0 runs and 21-
byte outputs, the `C1-VERDICT=PASS` line, the snapshot manifest digest/identity/counts, the 3/3
golden and 11/11 input hash claims, the historical labelling at
`review-p5-c1-snapshot-evidence-fix-s24.md:9` and `review-p5-c1-c2-rerun-fix2-s24.md:43–47`, and the
nine-review tally.

---

## 6. Corrected status statement

- **Execution:** PASS — the final evidence records two runs at the frozen state, each exit 0 with
  `--check OK: no drift`; the live golden set is byte-identical to the frozen manifest, so the input
  set has not drifted.
- **Approval:** three APPROVED reviews in the C1-scoped set (07:50:56Z, 08:20:52Z, 08:22:05Z) plus
  one criterion-spanning APPROVED review (13:32:25Z) that names the final artifact with its size and
  SHA-256. The binding is **identity-level**; a review that both names the final artifact and
  independently re-executes `--check` on it does not yet exist, and no review has been written for
  `work-p5-c1-approval-status-s26.md` itself.
- **Open items (unchanged in substance):** the s25 golden-check line is still CHANGES_REQUESTED at
  both generations; `work-p5-c1-inputs-fix-s25.md` and all s26 C1 reports are unreviewed;
  `INDEX :12` still names the 3,003 B historical file; the map/path rows need the 13:32:25Z binding
  reflected.

---

## 7. Read-only statement and caveats

No file other than this report was written; no Git mutation, no network call, no test execution, no
build, no benchmark. Sizes, hashes and mtimes came from `stat`, `sha256sum`, `git ls-files`,
`git log`, `git diff`; the manifest was parsed with Python 3.11's `json`; review verdicts and quotes
were read at the cited lines.

Caveats: (a) the worktree is shared and its untracked set grows between captures (462 → 526 during
this check); (b) the 11/11 input claim is confirmed at the level of the abbreviated digests the
source record publishes, not full 64-hex equality for the seven inputs it abbreviates; (c) this
report does not re-run `--check`, does not re-adjudicate criterion 1, and does not decide whether an
identity-level binding from a criterion-spanning recheck review should be treated as sufficient for
exit; it records that the target report's "only one review names it" and "unbound" statements no
longer match the live review set.
