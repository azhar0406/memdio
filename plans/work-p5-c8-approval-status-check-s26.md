# WORK — P5 C8 approval-status claims, live verification (s26)

**Task:** verify the claims in `plans/work-p5-c8-approval-status-s26.md` against live files.

**Mode:** READ-ONLY. Only this report file was written in the workspace. All checks read files/bytes
(`stat`, `wc`, `sha256sum`, `grep`, `find`, `git status/log/ls-files`, in-memory Python). No source,
test, evidence, review, plan, index, decision or fixture file was edited; no Git-mutating command;
no network call, test, build or benchmark.

**Capture:** 2026-12-17T14:35:39Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`.

**Target:** `plans/work-p5-c8-approval-status-s26.md`, 224 lines / 16,761 B, mtime 14:15:39Z —
unchanged since a prior verification this session.

## 1. Verdict

**Substantively accurate; four minor documentation defects (D1–D4) and two caveats.** Every central
claim reproduces live: evidence identity and result facts, all four governing review verdicts/times,
the 8-review census (3 APPROVED / 5 CR), the criterion/plan/index/map/path citations, and the
review-status boundary. None of the findings changes the criterion's PASS(local)/APPROVED substance.
No test was rerun and no criterion acceptance was re-adjudicated.

## 2. Core claims — all reproduce

**Evidence files** (`:29–30`, `:62–86`):

| File | Live | Claim | Result |
|---|---|---|---|
| `c8-red-leg-scratch-venv.txt` | 35,134 B, 634 lines, sha `c2c29cfbe7b8…97a46`, mtime 03:45:28Z, tracked, clean, `dfdef82`, mode 0644 | same | ✅ |
| `c8-native-green-run.txt` | 1,212 B, 11 lines, sha `49e12730d1c8…057f`, mtime 03:35:21Z, tracked, clean, `dfdef82` | same | ✅ |

- **Red-leg result block `:617–633`** exact: locator_probe_rc=0, `red_full_rc=1`, `red_single_rc=1`,
  `neg_rc=0`, `green_rc=0`; `grep_PASS` on `NativeExtensionRequired`, "compiled memdio_rs_native
  extension not found", `ERROR at setup of test_zlib_stream_c0_c5` (red-full + red-single), neg
  `skipped`, green `11 passed`; `forbidden_ABSENT` for all four logs. No `C8-VERDICT` line (count 0)
  — the report correctly says to cite the block (`:76–77`).
- **Green run `:1–11`**: `#UTC 2026-12-17T03:34:42Z`, `# CMD:` over five parity files with
  `MEMDIO_PARITY_REQUIRE=1`, `81 passed in 38.12s`, `# exit: 0`, UTC+CMD only (no Version/Host) —
  matches `:81–86` and `review-p5-evidence-header-audit-fix-s24.md:18`.
- **Red-leg header facts**: UTC `03:44:22Z`, window `03:39:13–03:44:23Z`, HEAD `64fae9b…`, three
  `M` paths, four source hashes, scratch paths/isolation env — present (`:64–71`).

**Review verdicts / census (`:32–36`, `:100–146`, `:150–164`)** — all 8 reviews exist at line 3 with
the stated verdict and mtime: `ready-check-s23` CR 03:56:07, `rerun-s23` APPROVED 03:59:19,
`ready-check-fix-s23` CR 04:10:23, `fix2-s24` CR 06:48:39, `fix3-s24` CR 07:45:53,
`fix4-s24` APPROVED 07:52:30, `status-s25` CR 13:08:58, `files-s26` APPROVED 14:10:06.
Tally **3 APPROVED / 5 CR**; newest verdict overall #8 (identity), newest status-doc verdict #7 (CR).
The `files-s26` review table lists 1,212 B/`49e12730…` and 35,134 B/`c2c29cfb…` "Match" and states
it verifies "existence/size/hash claims only", not the historical execution — matches `:33`, `:113–117`.

**Citations** reproduce: `exit :12` (criterion, Local-only), `plan :31` (gate-red-leg row),
`INDEX :18` (Red leg PRESENT), `map :49` (both files + sizes/hashes), `path :84` (PASS local),
`fix4 :32` (red-leg path), `fix4 §5` (`not certified` `:51`, pair `observed/partial` `:52`,
transcript `not independently reproduced` `:53`), header audit `fix-s24:18`.
`work-p5-c8-status-fix2-s25.md` is 11,252 B / mtime 14:00Z with no review; `verdict-tally-s26.txt`
is at repo root; `c3-native-python-byte-parity.txt` exists with `11 passed`.

## 3. Defects found (documentation only; substance unaffected)

- **D1 — wrong conclusion line citation.** `:32` and `:107–108` cite
  `"Criterion 8 and review item 7 are fully satisfied by the evidence"` at
  `review-p5-c8-rerun-s23.md:36`; the quote is actually at **`:59`** (Conclusion, lines 57–59).
  Line 36 is `- Result: 1 skipped — missing extension skips only when flag is unset ✓` (negative
  control).
- **D2 — "two required changes" overstates the s25 review.** `:170–173` says
  `review-work-p5-c8-status-s25.md:3` required **two** changes (untracked count **and** line range
  127–155 not 127–154). Live: exactly **one** item under `## Required changes` (`:18–20`, untracked
  count); the 127–155 item sits under `## Minor` (`:22–24`). The factual 127–155 span itself is
  correct (`scripts/phase5_verify.sh` opens at `:127`, closes at `:155`).
- **D3 — over-broad red-leg header line range.** `:64,68` attributes "Python 3.11.2, pytest 9.2.0"
  to header "`:1–20`". Live, those are at `c8-red-leg-scratch-venv.txt:26` (`Python : 3.11.2`) and
  `:28` (`pytest : 9.2.0`); `1–20` holds UTC/commands/scratch setup/isolation/HEAD/M-paths only.
  Values correct, line range wrong.
- **D4 — C8 s26 report count is time-scoped.** `:202–205` says "Twelve `work-p5-c8-*-s26.md`
  reports exist (13:03–14:09Z)". Correct at capture (12 files, 13:03:47–14:09:00Z); live at 14:35Z
  the count is **15** — additions from concurrent work (`approval-status-s26.md` 14:15:39Z,
  `latest-facts-s26.md` 14:24:47Z, `evidence-sha-check-s26.md`). The twelve listed names/times are
  exactly the other reports, and only `files-s26.md` is named by a review. §7 caveat (a) already
  flags count volatility.

## 4. Caveats (not defects of the target)

- **Map/path staleness.** `:33` ties "both files' identity" to `map :49`, but `map :49` (mtime
  13:22:55Z, predating the 14:10:06Z review) says APPROVED via `review-p5-c8-ready-check-fix4-s24.md:3`
  and "**bound for the red-leg file**; the green-run file is named only by a header audit … (APPROVED
  07:45)"; `path :84` likewise "binds the red leg". The target's own both-files claim is live true and
  independently supported by `review-work-p5-c8-files-s26.md`; it is the cited rows that are stale.
- **fix4 review line-range inconsistency.** `review-p5-c8-ready-check-fix4-s24.md:54` says
  `run_criterion8_red` spans "~127–158"; live it is `127–155`. The target's 127–155 (from the s25
  status review) is the accurate figure.

## 5. Scope

Read-only identity/content/review/citation checks. The report did not rerun the red or green legs,
re-derive the criterion, or accept/reject C8, and takes no position on the s23 "fully satisfied" vs
s24 "not certified" chronology tension (`:134–138`) — both recorded as written.

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p5-c8-approval-status-check-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
