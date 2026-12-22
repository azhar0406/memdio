# P5 C4 — codec-matrix twin evidence facts (sk, s26)

**Task:** verify live that `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` is 2,818 B and
`…USE_RUST1.txt` is 2,817 B, both 34 lines; write `plans/work-p5-c4-evidence-facts-sk-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence, decision
or fixture file was edited; no Git mutation; no build or benchmark. Both recorded commands and one
no-override control were replayed read-only with bytecode and pytest caching disabled, so `.pytest_cache` and
the three pre-existing tracked modifications were unchanged before and after.
**Capture:** 2026-12-18T05:37–05:45Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citations.** `c4-0 :N` / `c4-1 :N` = the RUST0 / RUST1 files; criterion 4 =
`plans/phase5-exit-criteria.md:8`; base-run record = `plans/work-p5-c4-evidence-s24.md:26–29`; native gate =
`tests/_parity_native.py:224–243`.

---

## 0. Verdict

**Both files are exactly as stated on every measured property — 2,818 B / 2,817 B, 34 lines each, sha
`8787971e…` / `8d94c63b…` — and both runs reproduce: exit 0, `12 passed`, 0 skipped, with an output block
that matches line-for-line apart from the duration string. The twins differ in exactly four lines (the two
titles, the command's flag and the duration), which is why the 1-byte size gap is just the duration's width
(19 vs 18 characters). Both are tracked and clean in `dfdef82`, both are byte-identical in the final snapshot
tree, and their metadata header matches the live host exactly, including the deliberate "Ubuntu SMP is only
the kernel build string" disclaimer. Caveats: no `HEAD`/snapshot/`output_bytes` pin, the "runs executed
minutes earlier" parenthetical is generous, and `MEMDIO_USE_RUST` is inert for this module — the two legs are
the same native-required run twice, not two backends.**

| Property | RUST0 leg | RUST1 leg |
|---|---|---|
| Path | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | `…-USE_RUST1.txt` |
| Bytes | **2,818** | **2,817** |
| Lines | **34** (`wc -l`, `awk END{NR}`) | **34** (`wc -l`, `awk END{NR}`) |
| SHA-256 | **`8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b`** | **`8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246`** |
| Git blob | `46270b042a10f257a6221623ad6e6a1615c42d98` | `0b56d602425c1a3d287835d11d46760c93f09717` |
| Committed in | `dfdef82` (only commit), porcelain empty | `dfdef82` (only commit), porcelain empty |
| mtime (UTC) | 2026-12-17 **04:35:42.434967537** | 2026-12-17 **04:35:51.347967962** |
| Snapshot | final tree present, `cmp`-identical; **1** manifest entry | final tree present, `cmp`-identical; **1** manifest entry |
| Duration line | `12 passed in 14.66s` (`c4-0 :21`, 19 chars) | `12 passed in 9.34s` (`c4-1 :21`, 18 chars) |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 RUST0 is 2,818 B | **VERIFIED** | `stat`, `wc -c`, `git cat-file -s HEAD:…` and the final-snapshot copy all return 2,818 |
| K2 RUST1 is 2,817 B | **VERIFIED** | Same four readings return 2,817 |
| K3 Both are 34 lines | **VERIFIED** | `wc -l` 34 and `awk END{NR}` 34 for each; both LF-terminated |
| K4 Hashes `8787971e` / `8d94c63b` | **VERIFIED** | Full digests `8787971e…2b748b` and `8d94c63b…485f246` |
| K5 Tracked, committed, clean | **VERIFIED** | Blobs `46270b04…` / `0b56d602…` from `dfdef82`; `git hash-object` reproduces both; porcelain empty for both |
| K6 The twins differ in exactly four lines | **VERIFIED** | `diff` reports lines 1, 2, 8 and 21 only (`1,2c1,2`, `8c8`, `21c21` = 8 changed lines in 4 hunks). Every other line is identical, including the 429-character warning line |
| K7 The 1-byte gap is the duration width | **VERIFIED** | Per-line length table: identical on all 34 lines except line 21, which is 19 chars in RUST0 and 18 in RUST1. Nothing else accounts for the difference; the output blocks are 794 B and 793 B |
| K8 Snapshot placement | **VERIFIED** | Both present in the final tree and `cmp`-identical; the final manifest carries one entry each (2,818 B / `8787971e`, 2,817 B / `8d94c63b`); **absent from the s24 tree and manifest** because both were written 102.4 s and 111.3 s after the 04:34:00Z capture |
| K9 Command vs criterion 4 (`c4-0 :8`, `c4-1 :8`) | **VERIFIED equivalent** | Criterion: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py`. The records keep that env prefix and module, add `MEMDIO_USE_RUST=0` / `=1`, and use the explicit launcher `.venv/bin/python -m`. The two command lines are identical to each other except the flag digit |
| K10 Exit code and result (`:21–23`) | **VERIFIED (re-execution)** | Both legs rc **0**, `12 passed`, 12 dots, no skip marker; `Exit code: 0` is accurate |
| K11 Output block (`:16–21`) | **VERIFIED to the byte** | Six lines, 185 / 429 / 0 / 76 / 79 / duration, i.e. the **complete** merged stdout+stderr (the `pytest_asyncio` deprecation banner is included, not dropped). Replays are byte-identical on lines 1–5 and differ only in the duration (`14.66s` → `15.36s`; `9.34s` → `15.20s`) |
| K12 Nothing was truncated | **VERIFIED** | Line 17 is 429 characters in both files — pytest's full wrapped warning line, not a cut at 200 or 240 characters; line 16 shows the full absolute plugin path |
| K13 The 12-test set (`:27–32`) | **VERIFIED** | `--collect-only -q` returns exactly 12 node ids in the same order: `test_p_c01_c0_empty`, `test_p_c02_c1_single_byte`, `test_p_c03_c2_block_aligned`, `test_p_c04_c3_random`, `test_p_c05_c4_clean`, `test_p_c06_c4_corruption`, `test_p_c06_c4_malformed_rejected`, `test_p_c07_c5_unicode`, `test_p_c08_c6_1mib`, `test_mc3m_framing_byte_identical`, `test_mem3_signal_normalization_pinned`, `test_no_numeric_tolerance_predicates`. Set equality and order both hold |
| K14 Version and host lines (`:9–13`) | **VERIFIED exactly** | Live `.venv/bin/python` is Python 3.11.2, pytest is 9.2.0, `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"`, and `uname -a` matches line 12 character-for-character — including the kernel build's double space after `Sep` and the trailing `GNU/Linux` |
| K15 The "never ubuntu" disclaimer | **VERIFIED** | Line 13 correctly states that "Ubuntu SMP" appears only in the kernel build string; `/etc/os-release` confirms Debian 12 (bookworm), and the file names use `debian`, not `ubuntu` |
| K16 Skip-policy claims (`:25–26`, `:33–34`) | **VERIFIED** | The run output block contains **zero** occurrences of "skipped" (the 12 dots carry no `s`), so the 0-skip verdict holds. The word appears three times in the file's own prose (`0 skipped`, "the string skipped does not appear", "is skipped"), which is the claim, not a contradiction |
| K17 The gate is a hard fail, not a skip (`:14`) | **VERIFIED** | `require_native()` honours `MEMDIO_PARITY_REQUIRE`: when truthy every failure path raises and never calls `pytest.skip` (`tests/_parity_native.py:224–243`), so line 14's "hard fail, no skip path" is accurate |
| K18 INDEX row 4 is accurate | **VERIFIED, positive** | `INDEX.md:14` says **PRESENT (local Debian py3.11)**, "Both legs exit 0, 12/12 passed, 0 skipped; proper evidence header", and records the s24 supervisor decision that criterion 4 is Local-only on the true host OS. Unlike most other rows in that file, this one is correct |

**Count:** 18 of 18 claims verified, 0 wrong (K6/K7/K11 by byte-level diff and replay, K13 by independent
collection, K17 by source reading, K8 by manifest inspection and `cmp`). Five notes (D1–D5): two Minor, one
positive, two informational; none touches size, lines, hash, exit code or the test set.

## 1. Shape of each record (34 lines)

| Lines | Content |
|---|---|
| 1–2 | Title with the leg's `USE_RUST` value, and the file's own path |
| 3–4 | Criterion 4 quoted (codec matrix, exact signal normalization and MC3M framing, Local-only), session s24 |
| 5 | `Recorded (UTC): 2026-12-17T04:35:06Z` plus the "runs executed minutes earlier" parenthetical (D1) |
| 6–8 | Working directory, the "verbatim as run" command line with the leg's flag |
| 9–10 | Interpreter (Python 3.11.2 with absolute path) and pytest 9.2.0 |
| 11–13 | True distro (Debian 12 bookworm), full `uname -a`, and the "Ubuntu is only the kernel string" note |
| 14 | The `MEMDIO_PARITY_REQUIRE=1` gate semantics (hard fail, no skip) |
| 15–22 | The `--- BEGIN FULL OUTPUT ---` block: warning banner, dots line and duration, then `--- END FULL OUTPUT ---` |
| 23 | `Exit code: 0` |
| 25–26 | Result line (12 passed / 0 failed / 0 skipped / 0 errored) and the "skipped does not appear" check |
| 27–32 | The 12-test required set, with the `--collect-only -q` provenance |
| 33–34 | Skip-policy verdict: with 0 skips the rule does not trigger; the file stands as PASS |

There is no `HEAD`, no snapshot id and no `output_bytes` field (D3); identity rests on the file names, the
flag in line 8 and the mtimes.

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | Minor (the timing parenthetical is loose) | Line 5 stamps `04:35:06Z` and says the runs happened "minutes earlier, same UTC window". The plan's own window is 04:34–04:35Z, so the runs were at most about a minute before the stamp, and the files were then written **36.4 s** (RUST0) and **45.3 s** (RUST1) *after* it. The stamp is therefore a header-write time; nothing in either file carries a per-run timestamp |
| D2 | Minor (the two legs are the same backend twice) | `tests/test_codec_parity_matrix.py` contains **zero** `MEMDIO_USE_RUST` occurrences — the variable is read only by `memdio_rs/_loader.py`, which this module never imports. A third control run with the variable unset also gives rc 0 and 12 passed, and the three runs are identical apart from the duration. So the twin pair does not evidence two backends; it evidences the same native-required run recorded under both flag values. Criterion 4 asks only for the single-module run, so this is a labelling caveat, not a gap |
| D3 | Minor (no revision or byte accounting) | 34 lines, no `HEAD`, no branch, no snapshot digest, no `output_bytes`. Identification is by file name and flag; the metadata header (versions, distro, `uname -a`) is otherwise the fullest in this family |
| D4 | **Positive, not a defect** | The twins are the cleanest pair in the evidence set: identical on 30 of 34 lines, both tracked and clean in `dfdef82`, both byte-identical in the final snapshot, a 429-character line proving the warning was captured in full rather than truncated, and an explicit "Ubuntu appears only in the kernel build string" disclaimer that prevents the common host-OS misreading |
| D5 | Informational (the criterion-verbatim base leg has no artefact) | The plan records a third, no-override base run — `12 passed in 9.57s`, exit 0 — at `plans/work-p5-c4-evidence-s24.md:26–29`, but the raw captures it names (`/tmp/opencode/p5c4/{base,rust0,rust1}.out`) no longer exist, and no third evidence file was created. The base leg is reproducible today (rc 0, 12 passed), so the criterion's literal command is satisfied; it is simply not stored as a c4 artefact |

None of the notes changes the fact set: both files are byte-exact against the stated sizes, line count and
hashes; both commands are criterion 4's invocation with an explicit flag and launcher; both runs reproduce
exit 0 with 12 passed and 0 skipped; the output blocks are complete and reproduce to the character apart from
the duration; and the metadata header matches the live host.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build and no benchmark.
Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`, `git hash-object`,
`git log`, `git rev-parse`, `git status`, `diff`, `cmp`, `paste`, `ls`, `grep`, `awk`, `od`, `sed`, `uname`,
`cat /etc/os-release`, `python --version` and `pytest --version`, four read-only pytest runs (both recorded
legs, one no-override control and one `--collect-only`; all with `PYTHONDONTWRITEBYTECODE=1` and
`-p no:cacheprovider`, output under `/tmp/opencode/`), and `python3` / `.venv/bin/python` for manifest
parsing, line-length and byte arithmetic, set comparison and time arithmetic. Caveats: (a) the worktree is
shared and volatile, so HEAD, status and the untracked count (4,571 at capture) are point-in-time; (b) both
records are tracked and clean in `dfdef82`, so any later edit would appear in `git status`; (c)
`.pytest_cache` was not touched (mtime 2026-12-16 18:17:44) and the three pre-existing tracked modifications
were unchanged before and after.
