# P5 C5 — claim check of `work-p5-c5-review-status-s26.md` against live files

**Task:** verify the claims in `plans/work-p5-c5-review-status-s26.md` (C5 review verdicts and
required changes) against live files, read-only.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, test, evidence,
plan, decision, review or fixture file was edited, created, moved or deleted; no Git mutation; no
network call; no test, build or benchmark.
**Capture:** 2026-12-17T14:31–14:32Z. **Repo:** `/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); tracked tree differs from HEAD only by
` M status.md`.

**Citations.** `tgt :N` = `plans/work-p5-c5-review-status-s26.md`; `rev :N` =
`plans/review-work-p5-c5-determinism-s25.md`; `s25 :N` = `plans/work-p5-c5-determinism-s25.md`;
`exit :N` = `plans/phase5-exit-criteria.md`; `INDEX :N` = `phase5-results/INDEX.md`.

---

## 0. Bottom line

**Everything material in the target reproduces exactly.** The census is two files; the latest C5
verdict really is CHANGES_REQUESTED at 13:06:44Z on the 11:43Z rerun report; the two required
changes are quoted correctly from `rev :10–19`; the review's "verified" list holds live (criterion
text, 4-passed output, test-source SHA-256 `e572c857…80653e` matching both s24 snapshot copies,
`.pytest_cache` ignored at `.gitignore:59`); no fix document exists; and the surrounding CI context
(`INDEX :15` PENDING 16-cell matrix) is exact. One supporting sentence fails: the "all 13 s26 C5
fact documents" roster does not reproduce — **11** such documents existed at the stated cutoff and
**14** exist now, and one named item (`s24`) does not exist at all.

| Claim (`tgt`) | Live check | Result |
|---|---|---|
| Census `plans/review-*p5-c5*.md` = 2 files | glob | **VERIFIED** — exactly `review-p5-c5-evidence-s24.md` and `review-work-p5-c5-determinism-s25.md` |
| `review-p5-c5-evidence-s24.md` 06:53:07 APPROVED, targets the s24 evidence batch | `stat`, `:3`, `:1–6` | **VERIFIED** (1,177 B; "APPROVED" on the s24 evidence) |
| `review-work-p5-c5-determinism-s25.md` 2,897 B, 13:06:44Z, CHANGES_REQUESTED, targets `work-p5-c5-determinism-s25.md` | `stat`, `:3`, `:1–2` | **VERIFIED** (exact byte count and time) |
| No newer C5 review at cutoff; `ls plans/review-work-p5-c5*` shows the single file | `ls` | **VERIFIED** (one file) |
| No `plans/work-p5-c5-determinism-fix*` exists | `ls plans/work-p5-c5-determinism*` | **VERIFIED** — only `-facts-s26` and `-s25` |
| RC1: warning-provenance overstatement at `s25` §3 line 37 | `rev :12–15`; `sed -n '37p' s25` | **VERIFIED** — line 37 says the warning was "(also present in the s24 evidence run window)" |
| RC2: read-only wording conflict, `s25` lines 4 and 82 vs line 67 | `rev :17–19`; `sed -n '4p;67p;82p' s25` | **VERIFIED** — "No … file was edited … except this report" (L4) and "No files were edited by this task other than this report" (L82) vs the cache note (L67) |
| Review verified `exit :9` criterion text and the venv invocation is equivalent | `sed -n '9p' exit` | **VERIFIED** — `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` |
| s24 record: complete output, `.... [100%]`, `4 passed in 2.42s`, exit 0, no deprecation warning | `cat phase5-results/c5-codec-determinism-s24.txt` | **VERIFIED** (858 B, 19 lines, sha `9e2b1353…c17a41`) |
| Test source SHA-256 `e572c8578353391a…80653e` matches both s24 snapshot copies | `sha256sum` of live file + both snapshot trees | **VERIFIED** — all three `e572c8578353391ada3006e7f6fe93b86ea19baedf2b1a11b9bca9d09a80653e` |
| `.pytest_cache` ignored by `.gitignore:59` | `sed -n '59p' .gitignore` | **VERIFIED** (`.pytest_cache/`) |
| 11:43Z rerun exit 0, "4 passed, 0 skipped, 2.41 s" per `status.md:1289` | `sed -n '1289p' status.md` | **VERIFIED** (verbatim) |
| `INDEX :15` row 5 still expects the 16-cell CI matrix, PENDING | `sed -n '15p' INDEX.md` | **VERIFIED** |
| "All 13 s26 C5 fact documents … are unreviewed" with the roster as listed | `find plans -name 'work-p5-c5-*-s26.md'`; grep reviews | **COUNT/ROSTER FAIL** (§3); the "unreviewed" part is true |
| C5 green twice over at `64fae9b` and `e1b9066` | evidence header `HEAD=64fae9b…`; `status.md:1289` | **VERIFIED** |
| Same C13 blocker (no green Parity run) | `plans/work-p5-c13-latest-state-s26.md` corpus | **VERIFIED** as of the last C13 check (0 green runs) |

---

## 1. Census and review identity

- `ls plans/review-*p5-c5*.md` returns exactly two paths, as the target says. The wider
  `review*s5*`/`phase6-c5*` files are Phase-5 criteria other than 5 or Phase-6 C5 and are correctly
  outside this census.
- `review-work-p5-c5-determinism-s25.md`: 2,897 B, mtime 2026-12-17 13:06:44.029Z, verdict line
  "**Verdict: CHANGES_REQUESTED**", first paragraph reviews
  `plans/work-p5-c5-determinism-s25.md` against `e1b9066` and states "The Criterion 5 citation and
  command are correct."
- `review-p5-c5-evidence-s24.md`: 1,177 B, 06:53:07.823Z, APPROVED.
- `plans/work-p5-c5-determinism-s25.md` is 5,237 B, mtime 11:43:46.084Z, header "session 25, live
  read-only", window 11:43:12→11:43:15Z at `e1b9066` — so "the 11:43Z live rerun report" is right
  (the target's "11:43Z" is the run window; the file mtime is 11:43:46).

## 2. The two required changes (quoted accurately)

- **RC1** (`rev :12–15`): correct/remove "the warning was also present in the s24 evidence run"
  (`s25` §3, line 37). Live `s25 :37`: "The only noise is an environment-level `pytest_asyncio`
  deprecation warning (also present in the s24 evidence run window)…". The cited s24 evidence
  (`c5-codec-determinism-s24.txt`) contains the complete pytest output—`.... [100%]` and
  `4 passed in 2.42s`—with **no** warning line. RC1 is real and exactly quoted.
- **RC2** (`rev :17–19`): the broad "No files were edited…" claim (`s25 :4`, `:82`) conflicts with
  the correct cache note (`s25 :67`). All three lines read as the review describes.
- **Verified list** (`rev :21–28`) reproduces: criterion text (`exit :9`), scratch-output identity
  (review reports 792 B; the evidence file above is the s24 record, not the scratch file — both
  statements are compatible), 4 passed, both snapshot copies of the test source matching the live
  SHA-256, `.gitignore:59`.

## 3. The one failing sentence: the s26 fact-document roster

`tgt :52–54` says "all 13 s26 C5 fact documents (`work-p5-c5-{determinism,evidence}-facts-s26`,
`exit-check`, `test-count`, `test-exist/-file/-lines`, `evidence-ls`, `files`, `hash`, `s24`) are
**unreviewed**".

- **Count:** at the stated cutoff 14:20:33Z, `find plans -maxdepth 1 -name 'work-p5-c5-*-s26.md'`
  with `! -newermt` returns **11** files; live now it is **14**. The roster itself enumerates ten
  distinct existing documents plus one non-existent `s24`, so "13" matches neither the roster nor
  the tree at any observed point.
- **Names:** `test-exist/-file/-lines` can be read as `test-exist`, `test-file`, `test-lines` (all
  three exist) — acceptable slash shorthand; but `s24` has no file (`plans/work-p5-c5-s24*` does
  not exist). The actual set at cutoff was: `approval-status`, `determinism-facts`,
  `evidence-facts`, `evidence-ls`, `exit-check`, `files`, `hash`, `test-count`, `test-exist`,
  `test-file`, `test-lines` (11), with `review-status` (14:21:32), `latest-facts-check` (14:26:47)
  and `evidence-facts-check` (14:29:33) arriving after the cutoff.
- **The substantive half holds:** grepping every `plans/review-*.md` for `work-p5-c5-*-s26` returns
  nothing, so none of these s26 C5 documents has a review. "Unreviewed" is correct even though the
  count and one name are wrong.

## 4. Context claims

- **Criterion green twice:** the s24 artifact's header records `HEAD=64fae9be…` and `exit_code=0`
  with `PASS (4 passed, 0 skipped, 0 failed)`; `status.md:1289` records the 11:43Z rerun at
  `e1b9066` as "exit 0, 4 passed, 0 skipped, 2.41s". Both halves hold (2.42 s in the s24 file vs
  2.41 s in the rerun is a different run, not a contradiction).
- **Not closed:** the open CR queue, no fix document, unreviewed s26 set, and `INDEX :15`
  ("`c5-determinism-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` (16) | **PENDING**") all
  reproduce.
- **CI blocker:** the "no green Parity run" statement matches the last C13 state record
  (`plans/work-p5-c13-latest-state-s26.md`: 31 runs, 0 success) — quoted as context, not re-checked
  against GitHub here.

## 5. Read-only statement and caveats

No file other than this report was written; no Git mutation, no network call, no test run, no
build, no benchmark. Facts came from `stat`, `wc`, `sha256sum`, `sed`, `grep`, `ls`, `find` and
`cat`; review verdicts were read at line 3. Caveats: (a) the worktree is shared and the s26 C5
document set grows (11 at the target's cutoff, 14 now), so its roster is time-bound; (b) the
`review-work-p5-c5-determinism-s25.md` scratch file at
`/home/node/tmp/opencode/c5-determinism-s25.txt` was **not** re-read — the review's byte-identity
claim about it is taken as recorded; (c) this check does not re-adjudicate criterion 5, only the
target report's claims.
