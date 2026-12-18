# WORK — P5 C12 status refresh, FIX (session 25)

**Task:** revise `plans/work-p5-c12-status-s25.md` per `plans/review-work-p5-c12-status-s25.md`
(**CHANGES_REQUESTED**): scope the hash/HEAD claims (RC1), fix binary provenance and the
auxiliary parity row (RC2), correct historical attributions and citations (RC3), time-bound the
review census (RC4), and make verification provenance auditable (RC5).
**Mode:** READ-ONLY. No source, evidence, docs or Git metadata modified; no `cargo`, `maturin`,
`pytest` or benchmark run; no git mutation. This file is the only write.
**When:** 2026-12-17 ~13:22–13:26Z (all checks below executed in that window). Every observation
is time-bound; this is not an atomic snapshot and claims are not valid beyond a later commit or
a worktree write.
**Repo:** branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(`git rev-parse HEAD`), committed **10:41:26+00:00** (`git show -s --format='%h %cI' HEAD`).
"**At HEAD**" below means the **committed blob** as of `e1b9066`; live-worktree identity is
stated separately. `git status --porcelain | wc -l` = **222** dirty/untracked entries at 13:25Z
(one tracked modification, `status.md`, plus untracked plan/evidence files — the count grows
under concurrent sessions).

**Commands actually used for measurements** (RC5; all read-only, executed in the stated window):

```bash
git rev-parse-stand-in: git rev-parse HEAD; git show -s --format='%h %cI' HEAD
git status --porcelain: git status --porcelain | wc -l  (via: git status --porcelain | wc -l)
sha256sum -c phase5-results/c12-raw-final-s24-fix2/input-hashes.txt   # 12× OK
git diff --name-only HEAD -- <the 12 hashed paths>                    # empty
stat -c '%s %y' phase5-results/c12-rust-verification-loop.txt; wc -l < phase5-results/c12-rust-verification-loop.txt
sed -n '10,11p;60p' phase5-results/c12-rust-verification-loop.txt
grep -c '1\.79' .github/workflows/{rust,parity}.yml                    # 0 / 0
stat -c '%s %.6y' .venv/lib/python3.11/site-packages/memdio_rs_native/*.so
sha256sum .venv/lib/python3.11/site-packages/memdio_rs_native/*.so
head -c 300 phase5-results/c12-raw-final-s24-fix2/native-provenance.txt
head -c 300 phase5-results/c12-raw-final-s24-toolchain-fix/native-provenance.txt
ls memdio-rs/tests/test_native_python_byte_parity.py                  # absent
ls tests/test_native_python_byte_parity.py                            # present (repo root)
census: for f in plans/review-*c12*.md; stat -c %y; first Verdict marker per file
```

Line/sizes are `stat`/`wc`, mtimes are `stat %y` on the live tree, HEAD facts from `git`.
No cargo/pytest execution is needed for this document correction and none was done; nothing was
replayed.

## 1. Evidence claims vs live state (corrected)

| # | Claim (corrected wording) | Source | Verification at 13:2xZ | Verdict |
|---|---|---|---|---|
| E1 | Canonical loop evidence 6,875 B / 107 lines / sha256 `743c2444…fe79` | final-check, consolidation | `stat` 6,875 B; `wc -l` 107; sha256 `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` | ✅ reproduced |
| E2 | `C12-VERDICT=PASS` at line 107 | loop L107 | literal line present | ✅ present |
| E3–E8 | Seven recorded steps, all exit 0 (07:46:04–07:46:11Z ledger): fmt 0 B log; clippy 0 warnings; **recorded** 115 tests pass (29+72+5+8+1, 0 failed/ignored); machete no-unused; deny green with 3 non-fatal `license-not-encountered` warnings (0BSD, Unlicense, Zlib) | `c12-raw-final-s24-fix2/*` | contents reproduced as recorded (read, not re-executed) | ✅ recorded |
| E9 | pyo3 0.29.3 / serde_json 1.0.157 in lock | loop L22–25 | live `Cargo.lock` matches | ✅ |
| E10 | Toolchain pinned `1.85.0`, minimal, rustfmt+clippy components | `memdio-rs/rust-toolchain.toml` | as recorded | ✅ |
| E11 | Both workflows pin 1.85.0 (`rust.yml:42`, `rust.yml:103`, `parity.yml:50`); the loop's L10–11 record the `1.79.0 → 1.85.0` **change** (`dtolnay/rust-toolchain@stable` at those lines is the action ref, not a compiler pin). **Corrected:** the current workflow files contain **zero** occurrences of `1.79` — the earlier "appears only in history comments" line is withdrawn; the history lives in the loop's own annotation, L10–11 (not L12–14). | loop L10–11; workflows | `grep -c '1\.79'` = 0 and 0 | ✅ corrected |
| E12 | **The 12 files named in `input-hashes.txt`** (Cargo.toml, Cargo.lock, build.rs, rust-toolchain.toml, src/lib.rs, src/dsp.rs, src/multichannel.rs, tests/byte_parity.rs, tests/dsp_parity_and_ecc.rs, deny.toml, rust.yml, parity.yml) hash-match the live worktree (`sha256sum -c`, 12× OK) **and** equal their committed blobs at `e1b9066` (`git diff --name-only HEAD -- <paths>` empty). **Scope:** this is not proof about the whole source tree, the environment, or external advisory data: tracked `memdio-rs/tests/codec_roundtrip.rs`, `dsp_roundtrip.rs`, `parity_goldens.rs` are **not** in the 12; the advisory DB, rustup state and installed tool availability are likewise uncovered; the capture is non-atomic (single 7 s window) — per `work-p5-c12-final-check-s24.md:70–78` and `…-verify-s24.md:71–74` | input-hashes.txt | 12× OK + empty diff | ✅ within the named-subset scope |
| E13 | **Corrected provenance.** The 07:46 fix2 capture records the built `.so`: sha `d70bd1e9…6a5`, 9,188,200 B, `mtime=Dec 17 07:46`. The **live** file (9,188,200 B, sha `d70bd1e9…6a5`) has mtime **07:47:33.473**, which the **later** `c12-raw-final-s24-toolchain-fix/native-provenance.txt` (`utc=2026-12-17T07:47:38Z`, same sha/size) records — a **rebuilt** file. SHA+size identity across both captures proves **identical content**, not that the present file is the 07:46 build instance; the live mtime matches the rebuild record. | both provenance files + live stat | as stated | ✅ corrected |
| E14 | **Auxiliary byte-parity step, qualified.** Loop L60 records `MEMDIO_PARITY_REQUIRE=1 ../.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` run "from `memdio-rs/`". **Surfaced explicitly:** `tests/test_native_python_byte_parity.py` exists at the **repository root** (`tests/`), **not** under `memdio-rs/tests/` — as written from `memdio-rs/` the relative path does not resolve (verified: absent there, present at root). The recorded `pytest-native-parity.log` shows `11 passed in 1.38s`, exit 0, but the log does **not** establish the command ran exactly as displayed (cwd/path mismatch). Historical record only — **not** a present-tense parity claim. The five Rust commands (fmt/clippy/test/machete/deny) remain distinct from this auxiliary step. | loop L59–60, pytest log, filesystem | as stated | ✅ recorded, qualified |
| E15 | Evidence was produced from the `64fae9b` dirty worktree; HEAD is now `e1b9066` (10:41:26Z). The 12 **named inputs** are content-identical at HEAD (E12) — a statement about that subset only, not about the run environment. | loop L2–3 | as stated | ✅ content-equivalent (named subset), ⚠ not HEAD-attached |

## 2. Review census — time-bound (RC4)

**Census scope:** `plans/review-*c12*.md` (glob over `plans/` only; excludes snapshot copies
under `phase5-results/source-snapshot*/`), verdict = first `Verdict` marker per file.
**As of 13:22:27Z:** 16 files matched — **2 APPROVED, 14 CHANGES_REQUESTED**. Of these,
15 are s24/s25 C12-family reviews (2 A / 13 CR); `review-p5-evidence-c123-s23.md` (Dec 16,
18:52Z, CR) matches the glob but is a pre-s24 evidence-batch review, listed and excluded from
family counts. Two of the 15 close previously-open reviews (the evidence-header pair → A1;
replayability-check → A2); three CR reviews **postdate the original 11:39Z snapshot** and are
classified, not omitted: `review-work-p5-c12-replayability-recheck-fix-prep-s24.md` (11:50:50Z,
CR, reviews the fix2 review-prep note → belongs to the replayability-recheck family ④, **not**
a new family), `review-work-p5-c12-raw-log-audit-s25.md` (12:52:14Z, CR of
`work-p5-c12-raw-log-audit-s25.md` → new family ⑤), `review-work-p5-c12-status-s25.md`
(12:54:47Z, CR of the document this file replaces → family ⑥, answered here) and
`review-work-p5-c12-versions-s25.md` (12:55:17Z, CR of `work-p5-c12-versions-s25.md` → family ②
extension).

| Family (target artifact chain) | Newest state at 13:22Z | Open? |
|---|---|---|
| ① finish → finish-fix | finish-fix CR (06:58); only `work-p5-c12-finish-fix2-proposal-s24.md` exists | **open** |
| ② versions-reconcile (+ s25 versions doc) | reconcile-fix exists **unreviewed**; `versions-s25` review CR (12:55) | **open** |
| ③ doc-link-check | fix (10:19) **unreviewed** | **open** |
| ④ replayability-recheck → fix → fix2 → fix-prep | recheck-fix-prep CR (11:50); fix2 (11:33) still **unreviewed** | **open** |
| ⑤ raw-log-audit (s25) | CR (12:52); no fix delivered | **open** |
| ⑥ status-s25 | CR (12:54) → this fix document, awaiting re-review | in repair |

- Approvals remain exactly **A1** (`review-p5-c12-evidence-header-check-fix2-s24.md`, 09:16:20Z)
  and **A2** (`review-work-p5-c12-replayability-check-fix-s24.md`, 09:38:36Z), *as of 13:22:27Z*;
  both are narrow (evidence headers/inventory; a replayability argument, whose own review states
  a clean checkout is not sufficient). **Neither approves the criterion-12 outcome**, and a
  recorded local PASS remains distinct from approval of the overall criterion.
- The retraction note stands: the fabricated `review-p5-c12-replayability-check-fix-s24.md`
  path does not exist; the real file is the 12-line APPROVED `review-work-…` variant.

## 3. Downstream documents (corrected attributions, RC3)

| Document | Assertion | Corrected verdict |
|---|---|---|
| `status.md:898` (entry dated **04:36**, citing `plans/work-p5-c12-finish-s24.md`) | "C12 green … 115 tests … C12-VERDICT=PASS" | **Historical report of the earlier stable-toolchain run**, not of the 07:46 pinned-toolchain run. Agreeing numbers do not permit re-attribution; keep it as history. Any "green" phrasing also conflicts with 5 open CR families (§2) and the consolidation-fix **PENDING** verdict. |
| `status.md:887` | pre-fix NOT-green numbers | Stale, superseded by the 07:46Z evidence. |
| `phase5-results/INDEX.md` row 12 (tracked, mtime 04:36Z) | "clippy/machete/deny BLOCKED … not green" | **Stale — conflicts with the newer canonical 07:46Z record**; the row is not internally contradictory, it is simply outdated. Refresh is the top cleanup item. |
| `plans/work-p5-phase5-final-report-draft-s24.md:47,53,61` | "PASS (local) pending review" | Accurate as of 08:35Z and still directionally right; predates four later CR reviews. |
| `plans/work-c12-audit.md:17` | 115 tests with warnings | Stale pre-fix baseline (0 warnings in current logs). |
| final-check / final-check-verify s24 | all figures | Reproduce; the verify doc already flags the cwd mismatch and the omitted 07:47 run — this fix aligns with it. |

## 4. Evidence-backed vs claimed (scope-limited)

- **Evidence-backed (named subset, time-bound):** the 12 named input files are byte-identical
  at HEAD `e1b9066` and in the worktree; the 07:46Z ledger records seven zero exits; logs
  support every count as **recorded**; the installed `.so` is content-identical to the recorded
  artifact (identity of build instance: the 07:47 rebuild record, §E13).
- **Not verifiable without execution (not run here):** that checks pass at this instant
  (advisory DB, rustup state); whether CI reproduces (C13 still blocked — see
  `plans/work-p5-c13-blockers-s26.md`).
- **Not approved:** the C12 outcome; 5 open CR families (§2) with unreviewed deliverables
  (reconcile-fix, doc-link-check-fix, recheck-fix2) and one undelivered fix (raw-log-audit).

## 5. Disposition

C12 remains **PASS (local, evidence-backed, named-subset scope) / PENDING approval**.
Next actions (owner = a later writer task, none executed here): (1) refresh `INDEX.md` row 12;
(2) submit reconcile-fix, doc-link-check-fix, recheck-fix2 for review; (3) turn the finish
proposal into a fix; (4) deliver the raw-log-audit fix; (5) soften `status.md:898` and mark it
historical. Only this file was written.
