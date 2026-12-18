# WORK — P5 C12 status refresh (session 25)

**Task:** reconcile the current Criterion 12 (Rust verification loop) approval and evidence claims against the live files at HEAD; no cargo/build/test run.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, docs or Git metadata were modified; no `cargo`, `maturin`, `pytest` or benchmark was run.
**When:** 2026-12-17T11:39Z (checks executed between 11:35Z and 11:39Z).
**Repo/HEAD:** `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066`. Working tree dirty with 14 entries (1 modified `status.md`, 13 untracked plan/status files, including `plans/work-p5-c12-replayability-recheck-fix2-s24.md`).
**Checked claims come from:** `phase5-results/c12-rust-verification-loop.txt` and `c12-raw-final-s24-fix2/*`; `plans/work-p5-c12-final-check-s24.md`; `plans/work-p5-c12-final-check-verify-s24.md`; `plans/work-p5-c12-approvals-consolidation{,-fix}-s24.md`; `status.md`; `phase5-results/INDEX.md`; `plans/work-p5-phase5-final-report-draft-s24.md`.

## 1. Commands used (all read-only)

```bash
sha256sum -c phase5-results/c12-raw-final-s24-fix2/input-hashes.txt
sha256sum phase5-results/c12-rust-verification-loop.txt
cat phase5-results/c12-raw-final-s24-fix2/{results.tsv,versions.txt,clippy.log,machete.log,deny.log,pytest-native-parity.log,native-provenance.txt}
grep -E "^test result" phase5-results/c12-raw-final-s24-fix2/test.log
sha256sum .venv/lib/python3.11/site-packages/memdio_rs_native/*.so
grep -n 'name = "pyo3"' -A1 memdio-rs/Cargo.lock; grep -n 'name = "serde_json"' -A1 memdio-rs/Cargo.lock
cat memdio-rs/rust-toolchain.toml; grep -n "toolchain" .github/workflows/{rust,parity}.yml
ls -lt plans/*c12*; grep -m1 -E "APPROVED|CHANGES_REQUESTED" plans/review-*c12*.md
```

## 2. Evidence claims vs live state

| # | Claim | Source | Live verification | Verdict |
|---|---|---|---|---|
| E1 | Canonical loop evidence is 6,875 B, 107 lines, sha256 `743c2444…fe79` | final-check, consolidation, replayability reviews | `ls -l` 6,875 B; `wc -l` 107; sha256 = `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` | ✅ reproduced |
| E2 | `C12-VERDICT=PASS` | loop file L107 | Line 107 literally `# C12-VERDICT=PASS` | ✅ present |
| E3 | Seven steps all exit 0 in 07:46:04–07:46:11Z | results.tsv | 7 rows (fmt, clippy, test, machete, deny, maturin, pytest), every exit column `0`, timestamps inside window | ✅ |
| E4 | `cargo fmt --check` clean | fmt.log | fmt.log 0 bytes | ✅ |
| E5 | clippy 0 warnings / 0 errors | clippy.log, loop comments | clippy.log = compile line + `Finished dev profile`; 0 occurrences of "warning" | ✅ |
| E6 | 115 tests pass (29+72+5+8+1) | final-check, final-check-verify, multiple reviews | 7 `test result: ok` lines; 29+72+5+8+1+0+0 = 115; all 0 failed/ignored; 0 warnings in test.log | ✅ |
| E7 | machete: no unused dependencies | machete.log | "didn't find any unused dependencies … Good job!" | ✅ |
| E8 | deny green: "advisories ok, bans ok, licenses ok, sources ok" | deny.log, loop comments | deny.log final line exactly that; 3 `license-not-encountered` warnings (0BSD, Unlicense, Zlib) | ✅ (green with 3 non-fatal warnings, as recorded) |
| E9 | pyo3 0.29.x and serde_json 1.0.157 in the lock | loop L22–25 | live `Cargo.lock`: pyo3 0.29.3, serde_json 1.0.157 | ✅ |
| E10 | Toolchain pinned exactly `1.85.0`, not `stable` | rust-toolchain.toml | `channel = "1.85.0"`, `profile = "minimal"`, components rustfmt/cargo/clippy | ✅ |
| E11 | Both workflows use 1.85.0; no 1.79 compiler pin remains | loop L12–14 | `rust.yml:42`, `rust.yml:103`, `parity.yml:50` → `toolchain: "1.85.0"`; `dtolnay/rust-toolchain@stable` is the action ref, not the compiler; 1.79 appears only in history comments | ✅ |
| E12 | 12 recorded input hashes reproduce | input-hashes.txt | `sha256sum -c` → 12× `OK`, exit 0 (Cargo.toml, Cargo.lock, build.rs, rust-toolchain.toml, src/lib.rs, src/dsp.rs, src/multichannel.rs, tests/byte_parity.rs, tests/dsp_parity_and_ecc.rs, deny.toml, rust.yml, parity.yml) | ✅ inputs identical at HEAD `e1b9066` |
| E13 | Native binding provenance sha `d70bd1e9…6a5`, 9,188,200 B, mtime Dec 17 07:47 | native-provenance.txt | live `.venv/.../memdio_rs_native.cpython-311-x86_64-linux-gnu.so` sha256 = `d70bd1e9…6a5`, 9,188,200 B, mtime 07:47 | ✅ |
| E14 | Python/native byte parity intact (11 passed) | pytest-native-parity.log | log records `11 passed in 1.38s` (recorded run; not re-executed here) | ✅ recorded, not re-run |
| E15 | Evidence was produced from HEAD `64fae9b` dirty worktree | loop L2–3 | Current HEAD is `e1b9066`; **but** all 12 input hashes still match, so the checked source content is identical to the live tree | ✅ content-equivalent, ⚠ not HEAD-attached |

## 3. Approval claims vs live review files

`plans/work-p5-c12-approvals-consolidation-s24.md:29` states: **2 APPROVED, 6 CHANGES_REQUESTED**. `…-consolidation-fix-s24.md` (10:13Z) reduces this to "2 APPROVED and 3 pending CR families" and concludes **C12 Verdict: PENDING**.

Live review inventory (11:39Z), verdict from each file's first verdict line:

| Review file | mtime (UTC) | Verdict |
|---|---|---|
| `review-p5-c12-finish-s24.md` | 06:50 | CHANGES_REQUESTED |
| `review-p5-c12-finish-fix-s24.md` | 06:58 | CHANGES_REQUESTED |
| `review-p5-c12-evidence-header-check-s24.md` | 08:24 | CHANGES_REQUESTED (closed by A1) |
| `review-p5-c12-evidence-header-check-fix-s24.md` | 08:37 | CHANGES_REQUESTED (closed by A1) |
| `review-p5-c12-versions-reconcile-s24.md` | 09:15 | CHANGES_REQUESTED |
| **`review-p5-c12-evidence-header-check-fix2-s24.md`** | **09:16** | **APPROVED** (A1) |
| `review-p5-c12-replayability-check-s24.md` | 09:21 | CHANGES_REQUESTED (superseded by A2) |
| **`review-work-p5-c12-replayability-check-fix-s24.md`** | **09:38** | **APPROVED** (A2) |
| `review-work-p5-c12-doc-link-check-s24.md` | 10:13 | CHANGES_REQUESTED (new, post-consolidation) |
| `review-work-p5-c12-replayability-recheck-s24.md` | 10:16 | CHANGES_REQUESTED (new) |
| `review-work-p5-c12-replayability-recheck-fix-s24.md` | 10:39 | CHANGES_REQUESTED (new) |

Reconciliation:

- **"2 APPROVED" ✅ still exact.** A1 (`…evidence-header-check-fix2…`, 09:16:20Z, APPROVED) and A2 (`review-work-p5-c12-replayability-check-fix…`, 09:38:36Z, APPROVED) remain the only C12 approvals. No newer APPROVED review exists.
- **"6 CHANGES_REQUESTED" ❌ understated.** Live C12 CR review files = **9** (6 at consolidation time + `doc-link-check` 10:13 + `recheck` 10:16 + `recheck-fix` 10:39). Three of the nine are effectively closed (evidence-header pair → A1; replayability-check → A2), six were never superseded by an approval.
- **"3 pending CR families" ❌ now 4 open families:** ① finish (`finish-fix` still CR; only a *proposal* `work-p5-c12-finish-fix2-proposal-s24.md` exists, no fix and no re-review); ② versions-reconcile (`work-p5-c12-versions-reconcile-fix-s24.md` exists but has **no review**); ③ doc-link-check (`work-p5-c12-doc-link-check-fix-s24.md` 10:19Z exists, **no review**); ④ replayability-recheck (`work-p5-c12-replayability-recheck-fix2-s24.md` 11:33Z, **no review**).
- **Approval scope is narrow.** A1 approves evidence headers/inventory; A2 approves a replayability argument document. Neither approves the criterion-12 outcome itself, and A2's own review states a clean checkout is not sufficient.
- **Retraction recorded:** `work-p5-c12-replayability-recheck-fix2-s24.md` withdraws a fabricated `review-p5-c12-replayability-check-fix-s24.md` CHANGES_REQUESTED claim; live check confirms that path does not exist and `review-work-p5-c12-replayability-check-fix-s24.md` (12 lines, APPROVED line 3) is the real one. Earlier C12 fix docs repeating the old claim are superseded by this fix2 note.

## 4. Downstream documents that assert a C12 status

| Document | Assertion | Live verdict |
|---|---|---|
| `status.md:898` | "Phase 5 C12 green: fmt/clippy/test --locked/machete/deny check all exit 0; 115 tests pass, byte parity intact … C12-VERDICT=PASS" | **Evidence ✅, label ⚠.** All numbers reproduce from the 07:46Z evidence, but "green" conflicts with the six open CR reviews and with the consolidation-fix verdict PENDING. It also cites detail `work-p5-c12-finish-s24.md`, which is itself CHANGES_REQUESTED. |
| `status.md:887` | "Criterion 12 is still NOT green: … clippy 101 with 30 lints, cargo deny 1 with 5 advisories" | **Stale** (pre-07:46Z; dated earlier bullet, superseded). |
| `phase5-results/INDEX.md` row 12 (tracked file, mtime 04:36Z) | "PRESENT (fmt/test PASS, **clippy/machete/deny BLOCKED (tools not installed)**) … c12 … not green" | **Stale and internally contradictory** with the canonical 07:46Z PASS evidence; INDEX.md was not refreshed after the fix2 run. Highest-value cleanup target. |
| `plans/work-p5-phase5-final-report-draft-s24.md:47,53,61` | C12 "PASS (local) pending review", tally "12(?)", cites `review-p5-c12-finish-fix-s24.md` CR | **Accurate at 08:35Z**, but predates the 3 later CR reviews; "pending review" remains true, so the row is not wrong, just incomplete. |
| `plans/work-c12-audit.md:17` (18:20 Dec 16) | "115 tests … with 3 lib warnings + 53 test warnings" | **Stale** pre-fix baseline; current `test.log`/`clippy.log` contain 0 warnings. |
| `work-p5-c12-final-check-s24.md` / `…-final-check-verify-s24.md` | canonical 6,875 B/`743c2444…`, 13 raw files, 7 zero exits, 115 tests, 12/12 hashes, deny 3 warnings | **All reproduce** (see §2); verify doc itself notes the pytest aux line mixes cwds and the 07:47 toolchain-fix run is omitted. |

## 5. What is evidence-backed vs what is only claimed

- **Evidence-backed at HEAD `e1b9066`:** the source/lock/toolchain/CI state is byte-identical to what the 07:46Z run checked (12/12 hashes), the 7-step run recorded exit 0, the raw logs support every count (115 tests, 0 clippy warnings, machete clean, deny green with 3 non-fatal license warnings), and the installed native binding is the one that run built.
- **Not verifiable without running cargo (and deliberately not run here):** that the checks would pass *now* at this instant (advisory DB freshness, rustup state), and whether CI (`C13`) reproduces it. The evidence remains a local, single-run record.
- **Not approved:** the criterion-12 *outcome*. No reviewer has signed off the overall criterion; 6 CR reviews remain live and 3 deliverables (versions-reconcile-fix, doc-link-check-fix, replayability-recheck-fix2) are unreviewed; the finish family has only a proposal.

## 6. Disposition

- C12 stays **PASS (local, evidence-backed) / PENDING approval** — exactly the final-report-draft wording; the `status.md:898` "green" phrasing and `phase5-results/INDEX.md` row 12 should be corrected in a separate edit task (not done here, read-only).
- Highest-value next actions: (1) refresh `phase5-results/INDEX.md` row 12 to the 07:46Z PASS evidence; (2) submit the three unreviewed fix deliverables for review; (3) convert the finish fix2 proposal into an actual fix; (4) soften `status.md:898` to "PASS (local) pending review".
- No files besides this report were written; no repo file was edited.

## 7. Files

| Path | Status |
|---|---|
| `plans/work-p5-c12-status-s25.md` | created (this report) |