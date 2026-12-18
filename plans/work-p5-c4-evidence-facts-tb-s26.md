# P5 C4 — codec matrix evidence facts (tb, s26)

**Task:** verify live that `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` is 2,818 B /
34 lines and `…-USE_RUST1.txt` is 2,817 B / 34 lines; write `plans/work-p5-c4-evidence-facts-tb-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build and no benchmark. The recorded command was
replayed read-only in both selector variants with `PYTHONDONTWRITEBYTECODE=1 -p no:cacheprovider`; output
went to `/tmp/opencode/`.
**Capture:** 2026-12-18T06:16–06:29Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Tracked modifications present:
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — all from concurrent agents, none mine; both
subject files have empty porcelain status.

**Citations.** `c4f0 :N` = the USE_RUST0 file, `c4f1 :N` = the USE_RUST1 file; criterion 4 =
`plans/phase5-exit-criteria.md:8`; index row = `phase5-results/INDEX.md:14`; work report =
`plans/work-p5-c4-evidence-s24.md`; gate = `tests/_parity_native.py:224–243`; suite =
`tests/test_codec_parity_matrix.py`; final manifest = `phase5-results/source-snapshot-final-s24/manifest.json`.

---

## 0. Verdict

**Both records are exactly as stated — 2,818 B / 34 lines (sha `8787971e…`) and 2,817 B / 34 lines (sha
`8d94c63b…`) — and the runs they contain reproduce: 12 passed, exit 0, 0 skipped, with a six-line output
block that a fresh replay matches line for line after normalising the duration.** The pair differs in
exactly four lines (the two title lines, the command line and the summary line) and therefore in exactly
one byte — `14.66s` is 19 characters and `9.34s` is 18 — which the byte arithmetic confirms to the byte:
2,784 characters + 34 newlines = 2,818, and 2,783 + 34 = 2,817. The header is honest and unusually
careful: it names the true distro, explains the "Ubuntu SMP" kernel string, quotes `uname -a`
byte-identically (double space included), cites the exact interpreter and pytest, and states the
`MEMDIO_PARITY_REQUIRE=1` gate correctly. The twelve required tests match `--collect-only` exactly and in
order. Two things are weaker than they look: **`MEMDIO_USE_RUST` is inert for this suite**, so the two
files are the same run twice rather than two selector legs, and the line "runs executed minutes earlier"
is contradicted by the records' own mtimes (36.4 s and 45.3 s *after* the stamp). Criterion 4 itself is
met by either file, since its proof is the single command the criterion names.

| Property | `…USE_RUST0.txt` | `…USE_RUST1.txt` |
|---|---|---|
| Bytes | **2,818** | **2,817** |
| Lines | **34** (`wc -l`, `awk END{NR}`; LF-terminated) | **34** (same) |
| SHA-256 | **`8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b`** | **`8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246`** |
| Git blob | `46270b042a10f257a6221623ad6e6a1615c42d98` | `0b56d602425c1a3d287835d11d46760c93f09717` |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z (sole commit) | `dfdef82` (sole commit) |
| mtime (UTC) | 2026-12-17 **04:35:42.434967537** | 2026-12-17 **04:35:51.347967962** |
| Porcelain | empty | empty |
| Final manifest | 1 entry, 2,818 B, `8787971e`, mode `0o644`, `origin: untracked` | 1 entry, 2,817 B, `8d94c63b`, mode `0o644`, `origin: untracked` |
| s24 snapshot | absent from tree and manifest (written 1 m 42.4 s after the 04:34:00Z capture) | absent (written 1 m 51.3 s after it) |
| Shape | 14 header lines, `--- BEGIN FULL OUTPUT ---`, 6 output lines (`:16–:21`), `--- END ---`, `Exit code: 0`, blank, 10-line verdict block | identical structure |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 RUST0 is 2,818 B | **VERIFIED** | `stat`, `wc -c` and `git cat-file -s HEAD:` all return 2,818 |
| K2 RUST0 is 34 lines | **VERIFIED** | `wc -l` 34 and `awk END{NR}` 34; last byte `\n` |
| K3 RUST0 sha starts `8787971e` | **VERIFIED** | Full digest `8787971e…d42b748b`; `git hash-object` reproduces blob `46270b04…` |
| K4 RUST1 is 2,817 B | **VERIFIED** | `stat`, `wc -c` and `git cat-file -s HEAD:` all return 2,817 |
| K5 RUST1 is 34 lines | **VERIFIED** | `wc -l` 34 and `awk END{NR}` 34; last byte `\n` |
| K6 RUST1 sha starts `8d94c63b` | **VERIFIED** | Full digest `8d94c63b…3485f246`; `git hash-object` reproduces blob `0b56d602…` |
| K7 Both tracked, committed, clean | **VERIFIED** | Sole commit `dfdef82` for each path; porcelain empty; the final manifest records both as `origin: untracked`, which was true at the 07:51:12Z capture and only later became committed |
| K8 The pair differs by exactly one byte | **VERIFIED** | `diff` yields 8 changed lines = 4 old + 4 new: `:1`, `:2`, `:8`, `:21`. Lines 1, 2 and 8 have equal lengths in both files (88, 81, 109); `:21` is `12 passed in 14.66s` (19) vs `12 passed in 9.34s` (18), so 2,818 − 2,817 = 1 |
| K9 Byte arithmetic is exact | **VERIFIED** | `awk` over the files: RUST0 2,784 characters + 34 newlines = **2,818**; RUST1 2,783 + 34 = **2,817** — no unexplained byte in either |
| K10 The command is criterion 4's proof plus a selector | **VERIFIED** | Criterion: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` exits 0. `c4f0 :8` / `c4f1 :8`: `MEMDIO_USE_RUST=0` / `=1` then `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` — same env assignment and module, explicit interpreter, one extra selector variable |
| K11 Both legs reproduce exit 0, 12 passed, 0 skipped | **VERIFIED (re-execution)** | Replay with the recorded env in each variant: **rc 0**, `12 passed`, no `skipped` string in either output (`grep -c` = 0), matching `Exit code: 0` at `:23` and the verdict block at `:25–:26` |
| K12 The output block is complete and reproducible | **VERIFIED** | Six lines (`:16–:21`) of 185 / 429 / 0 / 76 / 79 / 19 (RUST0) and 185 / 429 / 0 / 76 / 79 / 18 (RUST1) characters = **794** and **793** bytes including newlines. The replay's six lines match after replacing only the duration string (`10.18s` / `10.93s`), including the blank line at `:18` and the full 429-character warning at `:17` |
| K13 The twelve required tests are exactly right | **VERIFIED** | `--collect-only -q` returns the same 12 names in the same order as `c4f0 :27–:32` and `c4f1 :27–:32`: the nine `test_p_*` rows (`test_p_c01_c0_empty`, `test_p_c02_c1_single_byte`, `test_p_c03_c2_block_aligned`, `test_p_c04_c3_random`, `test_p_c05_c4_clean`, `test_p_c06_c4_corruption`, `test_p_c06_c4_malformed_rejected`, `test_p_c07_c5_unicode`, `test_p_c08_c6_1mib`) plus `test_mc3m_framing_byte_identical`, `test_mem3_signal_normalization_pinned` and `test_no_numeric_tolerance_predicates` — 9 + 3 = 12, matching the dot line's 12 dots |
| K14 Versions and host are exact | **VERIFIED** | `Python 3.11.2` and `pytest 9.2.0` match live; `/etc/os-release` gives `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"`; the `uname -a` line at `:12` is **byte-identical** to live output, double space after `Sep` included, and `:13` correctly confines "Ubuntu SMP" to the kernel build string |
| K15 The warning citation is correct | **VERIFIED** | `.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306` is exactly the `warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` call that `:16` cites, in pytest_asyncio 1.5.0; `:17` is the full 429-character paragraph ending `Set it to "fixture-scope" to keep the current behavior.`, and `:18` keeps the blank line before the call site |
| K16 The gate claim is true | **VERIFIED in code** | `tests/_parity_native.py:224–243` `require_native()`: under a truthy `MEMDIO_PARITY_REQUIRE` every absence path re-raises, and `pytest.skip` is reachable only when the flag is unset — so `c4f*:14` ("hard fail, no skip path") is accurate, and the 12-dot run used the native extension |
| K17 Snapshot placement is consistent | **VERIFIED** | The final tree holds both files `cmp`-identically and the final manifest has exactly one 2,818 B and one 2,817 B entry; the s24 tree and manifest hold **no** c4 artifact at all, which is correct because both files were written 1 m 42.4 s / 1 m 51.3 s after the 04:34:00Z capture. `INDEX.md:14` was itself rewritten at 04:36:25, so the s24 snapshot still carries the older 16-cell PENDING row and the final snapshot carries the current PRESENT row — neither snapshot is internally contradictory |
| K18 The recorded test module is the one that ran | **VERIFIED** | `tests/test_codec_parity_matrix.py` is 22,337 B with sha `32f66104…`, matches its final-manifest entry, and is byte-identical in the worktree; its `rust` fixture (`:61–:63`) calls `require_native()`, so the native extension is mandatory in both legs |
| K19 `MEMDIO_USE_RUST` selects different behaviour | **PARTIAL (this is D1)** | The selector is inert for this run: neither the suite nor any `memdio/` production module reads it (0 occurrences in the suite; only `tests/*` touch `memdio_rs._loader`), the suite imports the pure-Python `memdio_rs` package directly plus the native module through `require_native()`, and the two replays are identical apart from wall time (794 B each, 12 passed each). The two files therefore evidence the same run twice, not two selector legs |
| K20 "Recorded … (runs executed minutes earlier)" (`c4f0 :5`) | **PARTIAL (this is D2)** | The stamp `04:35:06Z` precedes both files' mtimes by **36.435 s** and **45.348 s**, and the mtimes are 8.913 s apart — almost exactly the recorded 9.34 s of the second run, which reads as "each file written at the end of its own run". Under that reading both runs happened *after* the stamp, so "minutes earlier" is not merely unsupported, it is reversed; the "same UTC window" half is true |

**Count:** 20 claims — **18 verified, 2 partial (K19, K20), 0 wrong**. Six notes (D1–D6): three Minor, three
informational (D6 positive).

## 1. Structure (34 lines, identical in both files)

| Lines | Content |
|---|---|
| 1–2 | Title with the selector (`USE_RUST=0` / `=1`) and the evidence file's own path |
| 3–4 | Criterion 4 quoted and marked Local-only, session s24 |
| 5 | Recording stamp `2026-12-17T04:35:06Z` plus the "runs executed minutes earlier" parenthetical (D2) |
| 6–8 | Working directory, the exact command with both env assignments |
| 9–10 | Interpreter `Python 3.11.2` and `pytest 9.2.0` |
| 11–13 | True distro, `uname -a`, and the "Ubuntu SMP is only the kernel string" caveat |
| 14 | Gate statement (`MEMDIO_PARITY_REQUIRE=1`, hard fail, no skip path) |
| 15–22 | Output fences with the 6-line transcript (`:16–:21`) |
| 23 | `Exit code: 0` |
| 25–34 | Verdict block: 12 passed / 0 failed / 0 skipped, the twelve required names, skip-policy reasoning, PASS |

Neither file carries a snapshot id, a HEAD, a branch or a `sha256`/`manifest` field (all four counts are 0
in both), and neither computes `output_bytes` (D4).

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | Minor (the selector is inert, so the pair is one run duplicated) | `MEMDIO_USE_RUST` changes only `memdio_rs._loader`'s choice of implementation, and nothing on this code path imports that loader: no `memdio/` module imports it (only five `tests/` modules do), the suite imports the pure-Python `memdio_rs` package by name (`:36`) and the native module through `require_native()` (`:63`), and `memdio.core.encoder` / `memdio.core.multichannel` import their dependencies directly. Consequently the `USE_RUST0` leg is **not** an opt-out or fallback leg, and the work report's suggestion that run 2 "covers that half of c7" does not hold — c7 asks for an opt-out leg, while this run keeps the native extension mandatory under `MEMDIO_PARITY_REQUIRE=1`. Criterion 4 itself is unaffected: it names a single command, and both files show it exiting 0 |
| D2 | Minor (the timing parenthetical contradicts the files' own timestamps) | `c4f0 :5` / `c4f1 :5` say "Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)". The mtimes are 04:35:42.435 and 04:35:51.348, i.e. **+36.435 s** and **+45.348 s** after that stamp, and the two mtimes are 8.913 s apart against a second-run duration of 9.34 s. That pattern fits "file written when its run ended", which places the runs *after* 04:35:06 and the writes 36–45 s later — the opposite of "minutes earlier". The `04:34–04:35Z` window in the work report is compatible with either reading, but the evidence files should have said "stamp taken before the runs" or given per-run times |
| D3 | Minor (the s24 capture cannot hold this evidence) | Both files were written 1 m 42.4 s and 1 m 51.3 s after the 04:34:00Z s24 capture, so the s24 tree and s24 manifest contain **no** c4 evidence, and `INDEX.md` itself was rewritten at 04:36:25 — after the capture — so the s24 snapshot still carries the superseded 16-cell PENDING row. Both snapshots are internally consistent, but a reader who expects c4 evidence in the s24 snapshot will find none; the pair exists only in the final snapshot (07:51:12Z) and in `dfdef82` (08:28:07Z) |
| D4 | Informational (no raw capture survives, so durations are record-only) | The work report says the raw runs were kept at `/tmp/opencode/p5c4/{base,rust0,rust1}.out`; that directory no longer exists, so the 14.66 s / 9.34 s figures cannot be re-derived from a second artefact. My replays confirm the shape (rc 0, 12 passed, 794 B, 12 dots) at 10.18 s and 10.93 s. No HEAD, branch, snapshot id or `output_bytes` appears in either file, which is consistent with the 34-line template but leaves the record fixable only by content |
| D5 | Informational (header-heavy template) | Fourteen of the 34 lines (41%) are header, and the whole file is 2.8 KB for a 14-second run; the full 429-character pytest-asyncio warning and the "Ubuntu SMP" explanation are kept rather than trimmed, which costs bytes but removes two of the recurring misreadings in this family. The only structural omission is `output_bytes` and an explicit run start/end line |
| D6 | **Informational (positive: the pair is byte-exactly explained)** | The two files are the same record with a one-byte difference, and the difference is exactly the character count of the duration string: the arithmetic closes (2,784 + 34 = 2,818; 2,783 + 34 = 2,817), `diff` names precisely the four changed lines, `uname -a` is byte-identical to live including the double space, the pytest-asyncio citation points at the real `warnings.warn` line (`plugin.py:306`), the 429-character paragraph is complete with its blank line, the twelve test names match collection order, and a fresh replay reproduces every line except the duration |

None of the notes changes the fact set: both sizes and line counts are exact, both hashes and blobs match,
both files are tracked and clean with a sole commit, both sit byte-identically in the final snapshot with
one manifest entry each, and both recorded runs reproduce 12 passed / exit 0 / 0 skipped with a complete,
replayable transcript. The substantive criticism is interpretive: the selector in the filenames does not
select anything in this suite, and the timing parenthetical is the reverse of what the mtimes show.

## 3. Read-only statement

Only this report file was written inside the repo; no Git mutation, no network call, no build and no
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`,
`git hash-object`, `git log`, `git show`, `git grep`, `git rev-parse`, `git status`, `git branch`, `cmp`,
`diff`, `ls`, `grep`, `awk`, `sed`, `nl`, `head`, `tail`, `cat`, `cat -A`, `uname`, `grep --version`,
`.venv/bin/python -VV` and `pytest --version`, two read-only replays of the recorded command (one per
selector) plus one `--collect-only` run (all with `PYTHONDONTWRITEBYTECODE=1 -p no:cacheprovider`), and
`.venv/bin/python` for manifest parsing, block comparison and timing arithmetic. Caveats: (a) the worktree
is shared and volatile, so HEAD, status and the untracked count (4,774 at capture) are point-in-time;
(b) both records are tracked and clean in `dfdef82`, so a later edit would appear in `git status`;
(c) the three pre-existing tracked modifications were unchanged before and after and `.pytest_cache` was
not touched (mtime still 2026-12-16 18:17:44).
