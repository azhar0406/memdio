# P5 C6 — loader pipeline parity evidence facts (ss, s26)

**Task:** verify live that `phase5-results/c6-loader-pipeline-parity-s24.txt` is 1,895 B / 24 lines with
SHA-256 prefix `f157e654`; write `plans/work-p5-c6-evidence-facts-ss-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build and no benchmark. The recorded pytest run
was replayed read-only with `PYTHONDONTWRITEBYTECODE=1 -p no:cacheprovider`, merged and split streams kept
under `/tmp/opencode/`; cargo and maturin were not invoked.
**Capture:** 2026-12-18T06:01–06:11Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Tracked modifications present:
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — all from concurrent agents, none mine; the
subject file's porcelain status is empty.

**Citations.** `c6f :N` = `phase5-results/c6-loader-pipeline-parity-s24.txt`; criterion 6 =
`plans/phase5-exit-criteria.md:10`; suite = `tests/test_loader_pipeline_parity.py`; s24 manifest =
`phase5-results/source-snapshot-s24/manifest.json`; final manifest =
`phase5-results/source-snapshot-final-s24/manifest.json`.

---

## 0. Verdict

**The record is exactly as stated — 1,895 bytes, 24 lines, SHA-256 `f157e654…` — its window, versions,
host line, dot count and footer all check out, and its result reproduces: the same command exits 0 with 12
passed, 0 skipped.** It is also present in the final snapshot tree `cmp`-identically and in the final
manifest as a 1,895-byte entry, and citing the **s24** manifest at `:9` was the correct choice at 07:15,
36 minutes before the final snapshot existed. Two substantive problems remain. First, the cited
`HEAD 64fae9b` cannot have produced the run: that commit's suite is 13,639 B with **11** tests, while the
record shows 12 passed, and both manifests pin the 18,049 B / 12-test file — the usual dirty-worktree gap.
Second, the block labelled `FULL TEST OUTPUT` is **not verbatim**: the `pytest_asyncio` paragraph is
reworded (369 chars, ending `… "session".`) instead of the 429-char text this venv emits (and which the c3
and c7 records, captured 21 min and 36 min away, reproduce exactly), and the blank line before the
`warnings.warn(...)` call site is dropped — so the recorded block is 733 B / 5 lines against the replay's
794 B / 6 lines.**

| Property | Value |
|---|---|
| Path | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| Bytes | **1,895** (`stat -c %s`, `wc -c`, `git cat-file -s` agree) |
| Lines | **24** (`wc -l`, `awk END{NR}`; last byte `\n`; longest line 369 chars, `:17`) |
| SHA-256 | **`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`** (prefix `f157e654`) |
| Git blob | `cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z (the path's only commit) |
| mtime (UTC) | 2026-12-17 **07:15:00.089089558** (10.089 s after the recorded `UTC end` `07:14:50Z`) |
| Snapshot copies | final tree **present**, `cmp`-identical, **1** manifest entry; s24 tree **absent** (that capture is 04:34:00Z, 2 h 41 m before the file) |
| Shape | 3-line ruled title, 10 metadata lines, blank, `FULL TEST OUTPUT` banner, 5 output lines, `END` banner, blank, exit line, skip/failure line |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 1,895 B | **VERIFIED** | `stat`, `wc -c` and `git cat-file -s HEAD:` all return 1,895 |
| K2 24 lines | **VERIFIED** | `wc -l` 24, `awk END{NR}` 24; LF-terminated; per-line lengths 80/82/80/117/49/47/47/67/91/40/39/57/137/0/76/185/369/76/79/19/76/0/12/46 |
| K3 SHA-256 starts `f157e654` | **VERIFIED** | Full digest `f157e654…0c08c0`; `git hash-object` reproduces blob `cbcc1814…` |
| K4 Tracked, committed, clean | **VERIFIED** | Sole commit `dfdef82`; porcelain empty |
| K5 It is the only c6 record | **VERIFIED** | `phase5-results/c6-*` matches exactly one file, this one |
| K6 Criterion 6's proof command (`c6f :4`) | **VERIFIED equivalent** | Criterion: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` exits 0. Record: `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py`, `Working directory : /home/node/work/memdio` — same env prefix, same module, explicit launcher |
| K7 `HEAD 64fae9be…` (`c6f :8`) was HEAD at the time | **VERIFIED structurally** | `git rev-list --count 64fae9b..dfdef82` = 1 and `dfdef82` is **1 h 13 m 6.9 s** after the file's mtime, so `64fae9b` (2026-12-16 13:25:25Z) was HEAD at 07:15 — though see D1 for what it contains |
| K8 The cited snapshot digest (`c6f :9`) | **VERIFIED and correctly chosen** | `dbaf5a1d4f64…5cd91` is `source-snapshot-s24/manifest.json` (`p5-stable-s24-20261217T043400Z-07a76158`, captured `04:34:00Z`, 691 entries). At 07:15 no other snapshot existed (the final one was captured 07:51:12Z), so the reference is the only honest one available |
| K9 Environment lines (`c6f :10–13`) | **VERIFIED exactly** | `Python 3.11.2` and `pytest 9.2.0` match; `Debian GNU/Linux 12 (bookworm)` matches `/etc/os-release`; the `uname` line matches `uname -a` character-for-character, **including** the kernel's double space in `Fri Sep  4` |
| K10 Timing arithmetic (`c6f :6–7` + mtime) | **VERIFIED** | Window `07:14:38Z`→`07:14:50Z` is 12.0 s and comfortably contains the reported 11.59 s run; the file was written 10.089 s after the window closed |
| K11 `12 passed`, 12 dots, exit 0, 0 skipped (`c6f :19–20,:23–24`) | **VERIFIED (re-execution)** | `:19` holds exactly **12** dots before `[100%]`; replay of the recorded command: **rc 0**, `12 passed`, `0 skipped`, and a fresh dot line with 12 dots. `--collect-only` returns the 12 test ids listed below |
| K12 The run used the 12-test suite, not `64fae9b`'s | **VERIFIED (this is D1)** | `git show 64fae9b:tests/test_loader_pipeline_parity.py` is **13,639 B / 11 tests** (`91067899…`); `dfdef82`/HEAD/worktree is **18,049 B / 12 tests** (`ce94813c…`). **Both** manifests pin `tests/test_loader_pipeline_parity.py` at `18049 / ce94813c9e`, so even the 04:34 capture had the 12-test file |
| K13 Output block arithmetic (`c6f :16–20`) | **VERIFIED as arithmetic, not as a verbatim copy** | `:16–:20` = **733 B** (185 / 369 / 76 / 79 / 19 plus five newlines); `:16–:21` including the `END` banner = **810 B**. The replay's merged output is **794 B / 6 lines** (185 / 429 / 0 / 76 / 79 / 19), i.e. 61 B more: the paragraph is longer and one blank line is present (D2) |
| K14 Snapshot placement | **VERIFIED** | `source-snapshot-final-s24/tree/…` holds a 24-line / 1,895 B copy, `cmp` identical, sha `f157e654…`; the final manifest carries exactly **one** c6 entry (1,895 B, `f157e6541e`); the s24 tree predates the file by 2 h 41 m and does not contain it |
| K15 The environment prefix on `:4` is inert for this suite | **VERIFIED in source (this is D3)** | `grep -c MEMDIO_PARITY_REQUIRE tests/test_loader_pipeline_parity.py` = **0** and `_parity_native` is never imported; the suite's real subject is `MEMDIO_USE_RUST` (**18** references). Its only `pytest.skip` (`:378`) fires when `memdio_rs_native` is not importable, i.e. an absent extension yields 11 passed + 1 skipped, never a failure |
| K16 The 12 collected tests are the loader contract | **VERIFIED** | `--collect-only` and `grep '^def test_'` agree on 12 names: `test_backend_identity_is_contractual`, `test_using_rust_consistent_with_backend`, `test_fallback_reason_matches_mode`, `test_non_opt_in_values_always_fallback`, `test_opt_in_values_use_native_when_available`, `test_native_present_opt_in_selects_rust_and_frames_match`, `test_opt_in_aliases_share_backend_outcome`, `test_non_opt_in_aliases_share_backend_outcome`, `test_framed_bytes_match_golden_for_every_case_and_payload`, `test_frame_is_a_real_mem3_header`, `test_parent_environment_is_not_polluted`, `test_subprocess_does_not_inherit_parent_opt_in` — backend identity, fallback grammar, opt-in aliases, golden framing, MEM3 header and environment hygiene |

**Count:** 16 of 16 claims verified, 0 wrong (K11/K13 by replaying the recorded command with merged and
split streams, K12 by revision diff, K15/K16 by source inspection and collection). Six notes (D1–D6):
two Moderate, two Minor, two informational.

## 1. Structure of the record (24 lines)

| Lines | Content |
|---|---|
| 1–3 | Ruled banner: "Criterion 6 evidence: loader pipeline parity passes in required native parity mode" |
| 4–5 | `Command` (env prefix, launcher, module) and `Working directory` |
| 6–7 | `UTC start : 2026-12-17T07:14:38Z` and `UTC end : 2026-12-17T07:14:50Z` |
| 8–9 | Full 40-char `HEAD : 64fae9be…` and `Snapshot manifest sha256 : dbaf5a1d…` |
| 10–13 | `Python`, `Pytest`, `Host OS`, `Host/uname` (double space after `Sep` preserved) |
| 14 | Blank |
| 15–21 | `FULL TEST OUTPUT` banner, plugin-path warning line (185), paragraph (369), `warnings.warn(...)` call site (76), 12 dots + `[100%]` (79), `12 passed in 11.59s` (19), `END FULL TEST OUTPUT` banner (76) |
| 22 | Blank |
| 23–24 | `Exit code: 0` and `Skip/failure check       : 0 skipped, 0 failed` |

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Moderate (cited HEAD cannot have produced 12 passes)** | `c6f :8` cites `HEAD 64fae9be…`, but that commit's `tests/test_loader_pipeline_parity.py` is **13,639 B, 11 tests**, sha256 `91067899…` — it can produce at most 11 passes. The run used the **18,049 B / 12-test** file (sha256 `ce94813c…`), which both snapshots pin and which `dfdef82` later committed. So the record was produced from an uncommitted worktree while labelling it `64fae9b`, and nothing in the file says so. This is the same pattern as c2/c3; the c12 record is the only one in the family that discloses its dirty worktree |
| D2 | **Moderate (`FULL TEST OUTPUT` is reworded, and one line is missing)** | The paragraph at `:17` is 369 chars ending `… "package", "session".`, while this venv's `pytest_asyncio` (`1.5.0`, `plugin.py:277–285`) emits the 429-char text ending `… "session". Set it to "fixture-scope" to keep the current behavior.` — and no file in `.venv` or the pip/uv caches contains the 369-char wording. The c3 record (07:52) and the c7 record (06:51), same venv, same day, both carry the 429-char text. The blank line pytest prints between the paragraph and the `warnings.warn(...)` line is also absent (c3, c4 and c7 all keep it). Hence the "full" block is 733 B / 5 lines versus the replay's 794 B / 6 lines: the result is right, the transcript is not a capture |
| D3 | Minor ("required native parity mode" is not what the suite enforces) | The title (`:2`) and the env prefix (`:4`) assert required native parity, but the suite contains **0** references to `MEMDIO_PARITY_REQUIRE`, does not import `tests/_parity_native.py`, and its sole skip (`:378`) is taken when `memdio_rs_native` cannot be imported. An absent extension would therefore yield 11 passed + 1 skipped with exit 0 — not the hard failure the title implies. The recorded footer `0 skipped` shows the extension *was* present, so the evidence is sound for this run; the weakness is in the vocabulary, not the outcome |
| D4 | Minor (the index row points elsewhere) | `phase5-results/INDEX.md:16` marks criterion 6 **PENDING** and names 16 CI artefacts (`c6-loader-contract-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt`) that do not exist on disk. The actual evidence is this single 24-line file with a different name, so the index neither records it as present nor leads to it |
| D5 | Informational (runtime is record-only) | There is no c6 raw capture directory, so `11.59s` cannot be re-derived; my replay took longer (30.66 s under load) while producing the same 12-dot line and `12 passed`. The 12.0 s window and the 10.089 s write delay are consistent with the reported runtime, but the file records no per-test timings |
| D6 | **Informational (positive: the richest header of the compact family)** | Ruled title, exact command, cwd, explicit UTC window, full 40-char HEAD, cited manifest digest, Python/pytest/OS/uname, a merged stdout+stderr block and an explicit exit/skip line — more re-checkable than c5 (stdout only) or c7 (short HEAD, no window). Citing the **s24** manifest at `:9` was correct at 07:15, and the file is in the final tree and manifest byte-identically |

None of the notes changes the fact set: size, line count and hash are exact; the recorded command exits 0
with 12 passed and 0 skipped; the dot line carries exactly 12 dots; the window, mtime, versions and host
line are all consistent; the cited manifest was the right one at capture time; and the record is in the
final snapshot tree and manifest with the same digest. The defects are provenance (D1) and transcript
fidelity (D2), not the result.

## 3. Read-only statement

Only this report file was written inside the repo; no Git mutation, no network call, no build and no
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`,
`git hash-object`, `git log`, `git rev-list`, `git show`, `git rev-parse`, `git status`, `git branch`,
`cmp`, `ls`, `grep`, `awk`, `sed`, `head`, `tail`, `uname`, `cat`, `cat -A`, one read-only replay of the
recorded command (merged plus split streams) and one `--collect-only` run (all with
`PYTHONDONTWRITEBYTECODE=1 -p no:cacheprovider`), inspection of
`.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py`, and `.venv/bin/python` for manifest
parsing, byte arithmetic and block comparison. Caveats: (a) the worktree is shared and volatile, so HEAD,
status and the untracked count (4,695 at capture) are point-in-time; (b) the record is tracked and clean in
`dfdef82`, so a later edit would appear in `git status`; (c) the three pre-existing tracked modifications
were unchanged before and after and `.pytest_cache` was not touched (mtime still 2026-12-16 18:17:44).
