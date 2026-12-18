# P5 C4 — codec-matrix evidence facts, both legs (se, s26)

**Task:** verify live that `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` is
2,818 B / 34 lines and `…-USE_RUST1.txt` is 2,817 B / 34 lines, with SHA-256 prefixes `8787971e` and
`8d94c63b`; write `plans/work-p5-c4-evidence-facts-se-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build and no benchmark. The two recorded commands
plus criterion 4's verbatim command were replayed read-only with bytecode and pytest caching disabled, so
`.pytest_cache` and the three pre-existing tracked modifications were unchanged before and after.
**Capture:** 2026-12-18T05:12–05:22Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citations.** `c4r0 :N` = the `USE_RUST0` file, `c4r1 :N` = the `USE_RUST1` file; criterion 4 =
`plans/phase5-exit-criteria.md:8`; run provenance = `plans/work-p5-c4-evidence-s24.md:24–34`.

---

## 0. Verdict

**Both files are exactly as stated — 2,818 B and 2,817 B, 34 lines each, SHA-256 `8787971e…` and
`8d94c63b…` — and both claims reproduce today: `12 passed`, exit 0, 0 skipped, with an output block that
is byte-identical to a live run except for the duration digits. The records are near-identical twins
(diff = 4 lines, 1 byte) and their summary durations match runs 2 and 3 of the s24 run log exactly
(14.66 s and 9.34 s). Both are tracked, clean, committed in `dfdef82`, present in the final snapshot tree
with matching hashes, and absent from the s24 tree because they were written 1 min 42 s after that
capture. Caveats: `MEMDIO_USE_RUST` is inert for this test module, so the two "legs" are the same test
execution under different env values; criterion 4's own verbatim command (no flag) has no stored artefact;
and neither file pins a revision.**

| Property | `…USE_RUST0` | `…USE_RUST1` |
|---|---|---|
| Path | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | `…-USE_RUST1.txt` |
| Bytes | **2,818** (`stat`, `wc -c`, `git cat-file -s HEAD:…`, snapshot copy) | **2,817** (same four readings) |
| Lines | **34** (`wc -l`, `awk END{NR}`; LF-terminated) | **34** (same) |
| SHA-256 | **`8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b`** | **`8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246`** |
| Git blob | `46270b042a10f257a6221623ad6e6a1615c42d98`, tracked, porcelain empty | `0b56d602425c1a3d287835d11d46760c93f09717`, tracked, porcelain empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z (the path's only commit) | same commit |
| mtime (UTC) | 2026-12-17 **04:35:42.434967537** | 2026-12-17 **04:35:51.347967962** (+8.913 s) |
| Snapshot copies | s24 tree **absent**, 0 entries; final tree **present**, sha matches, 1 final-manifest entry | same placement |
| Output block | lines 16–21 = **794 B**; `12 passed in 14.66s` | lines 16–21 = **793 B**; `12 passed in 9.34s` |
| Header | 14 `#` lines, fences on 15/22, `Exit code: 0` on 23, 10 trailing `#` lines | identical structure |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 Sizes 2,818 / 2,817 | **VERIFIED** | Four independent readings per file (stat, `wc -c`, `git cat-file -s`, snapshot copy) |
| K2 34 lines each | **VERIFIED** | `wc -l` 34 and `awk END{NR}` 34 for both; last byte `\n` |
| K3 SHA-256 prefixes | **VERIFIED** | Full digests as in the property table; both reproduced by `sha256sum` today |
| K4 Tracked, committed, clean | **VERIFIED** | `git ls-files` returns both blobs; `git hash-object` reproduces them; porcelain empty; `git log -- <paths>` shows only `dfdef82` |
| K5 Snapshot placement and hash | **VERIFIED** | Both **absent** from the s24 tree and s24 manifest (0 entries) and **present** in the final tree (`p5-final-s24-20261217T075112Z-faa149c6`, 1,542 entries); the final manifest's 2 entries carry sizes 2,818 / 2,817 and sha256 values **equal to the live files**; `cmp` against both tree copies is clean |
| K6 Interpreter/pytest header (`:9–:10`) | **VERIFIED** | Live `sys.executable` is `/home/node/work/memdio/.venv/bin/python` with Python **3.11.2**; `pytest --version` → **pytest 9.2.0** |
| K7 Host header (`:11–:13`) | **VERIFIED, including the Debian/Ubuntu note** | `/etc/os-release` `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"`; `uname -a` is byte-identical to `:12`, and it really does contain `#38-Ubuntu SMP` in the kernel build string while the distro is Debian — exactly what `:13` explains |
| K8 Commands (`:8`) match the s24 run log's runs 2 and 3 | **VERIFIED** | `plans/work-p5-c4-evidence-s24.md:29–32` records run 2 as `MEMDIO_USE_RUST=0 … 12 passed in 14.66s` and run 3 as `MEMDIO_USE_RUST=1 … 12 passed in 9.34s`; the stored files carry exactly those commands and durations |
| K9 Output blocks vs a live run | **VERIFIED to the byte** | Merged stdout+stderr replay: 6 lines, 794 B; lines 1–5 are **byte-identical** to the record (185 / 429 / 0 / 76 / 79 chars) and line 6 differs only in the duration (`14.66s` recorded vs `15.94s` live). The 429-character warning line is *not* truncated — it is pytest's full wrapping of the `pytest_asyncio` deprecation text, tail `… Set it to "fixture-scope" to keep the current behavior.` on both sides |
| K10 The 1-byte size gap is fully explained | **VERIFIED** | `diff` of the two files touches exactly lines 1, 2 (the `USE_RUST` digit and file name), 8 (the flag) and 21 (the duration). `14.66s` is 6 characters and `9.34s` is 5, so RUST1 is one byte shorter — 2,817 vs 2,818, with no other content difference |
| K11 `Exit code: 0` (`:23`) | **VERIFIED (re-execution)** | Replays: rc **0** for `MEMDIO_USE_RUST=0`, `=1` and unset |
| K12 "12 collected via `--collect-only -q`, all executed and passed" (`:27–:32`) | **VERIFIED** | `--collect-only -q` yields **12** node ids whose names are an exact set match to the 12 names printed at `:28–:32` (no missing, no extra) |
| K13 "the string 'skipped' does not appear anywhere in the run output" (`:26`) | **VERIFIED** | `grep -c skipped` over the fenced block (lines 16–21) is **0** in both files, as is `grep -c skipped` over the live captures |
| K14 The gate is hard, no skip path (`:14`) | **VERIFIED** | `tests/_parity_native.py:224–243`: under a truthy `MEMDIO_PARITY_REQUIRE`, `require_native()` **raises** on missing/stale/unloadable native artefacts and never calls `pytest.skip`; the matrix's `rust` fixture is `require_native()` plus a `mc3m_encode_py` presence assert |
| K15 Criterion 4's substance is actually asserted (`:3–:4`) | **VERIFIED** | `test_mem3_signal_normalization_pinned` compares fallback (`memdio_rs._encode_bytes`), production `BinaryEncoder`, the `signals.bin` golden slice **and** the native module, sample-by-sample and as packed `<d` bytes, printing `float.hex()` on first mismatch; `test_mc3m_framing_byte_identical` walks every `MC3M_FRAMED` text vector against golden bytes; `test_no_numeric_tolerance_predicates` scans this file and four siblings for `approx` / `isclose` / `allclose` / `1e-` and fails on any hit |
| K16 The two legs are not backend-distinct (key finding — D2) | **VERIFIED by experiment** | `tests/test_codec_parity_matrix.py` contains **0** occurrences of `MEMDIO_USE_RUST`; the flag=0, flag=1 and flag-unset runs all exit 0 with `12 passed` and identical output after duration normalisation (`14.66` / `9.34` recorded; replays 15.94 / 14.73 / 13.25 s). Both legs exercise native and fallback in one process — the parity is real, the flag just does not switch anything |
| K17 Criterion 4's verbatim command passes | **VERIFIED (re-execution)** | `MEMDIO_PARITY_REQUIRE=1 … pytest -q tests/test_codec_parity_matrix.py` (no flag) → rc 0, `12 passed in 13.25s`, 794 B output identical to the legs after duration normalisation |
| K18 INDEX row 4 is accurate (positive) | **VERIFIED** | `phase5-results/INDEX.md:14` names both files, states "PRESENT (local Debian py3.11)", "both legs exit 0, 12/12 passed, 0 skipped; proper evidence header", and records the s24 supervisor decision that c4 is Local-only and supersedes the 16-cell `{py}×{os}` matrix — all true of the files on disk |

**Count:** 18 of 18 claims verified (K9/K11/K16/K17 by read-only re-execution and byte comparison, K5 by
manifest inspection and `cmp`, K8/K12/K15 by source reading), 0 partial, 0 wrong. Five notes (D1–D5), all
Minor or informational: none touches sizes, hashes, structure, results or exit codes.

## 1. Shape of each record (34 lines)

| Lines | Content |
|---|---|
| 1–2 | Title (criterion 4, norm pin + MC3M, LOCAL, `USE_RUST=0` or `=1`) and the evidence-file path |
| 3–4 | Criterion 4 quoted verbatim from `plans/phase5-exit-criteria.md`, with the "Local-only" clause |
| 5 | `# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)` |
| 6 | Working directory `/home/node/work/memdio` |
| 7–8 | "Exact command (env-assignment prefix included, verbatim as run)" and the flag-specific command |
| 9–10 | Interpreter and pytest versions |
| 11–13 | Debian vs `#38-Ubuntu SMP` distinction, with the "never ubuntu for this evidence" note |
| 14 | Gate note: `MEMDIO_PARITY_REQUIRE=1` makes the native extension mandatory |
| 15, 22 | `--- BEGIN FULL OUTPUT ---` / `--- END FULL OUTPUT ---` fences |
| 16–21 | The merged pytest output: warning first line, the 429-char second line, blank line, `warnings.warn(...)`, the 12 dots with `[100%]`, and `12 passed in Ns` |
| 23–24 | `Exit code: 0` and a blank line |
| 25–26 | Result line (12 passed / 0 failed / 0 skipped / 0 errored) and the "skipped" claim |
| 27–32 | "Required-test set (12 collected via `--collect-only -q`…)" and the 12 names in fixture order |
| 33–34 | Skip-policy verdict and the PASS conclusion |

There is no `HEAD`/branch line, no snapshot pin and no `output_bytes` field (D3).

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | Minor (criterion 4's own command has no stored artefact) | Criterion 4's verbatim proof is `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` — no `MEMDIO_USE_RUST`. The two stored files are runs 2 and 3, each adding the flag and the explicit `.venv/bin/python -m` launcher; the base run (run 1, `9.57s`) is described only in `plans/work-p5-c4-evidence-s24.md:26–28`, and its output was not preserved as a file. A read-only replay of the verbatim command passes and produces the same block, so the evidence covers the criterion — the strict command string simply has no one-to-one file |
| D2 | Minor (the two "legs" do not switch a backend) | `tests/test_codec_parity_matrix.py` never reads `MEMDIO_USE_RUST` (0 occurrences) and `memdio_rs` is the pure-Python module, so `=0`, `=1` and unset all yield `12 passed` with identical output; the recorded 14.66 s vs 9.34 s gap is machine load (replays 15.94 / 14.73 / 13.25 s). The files are honest about what they ran — they quote the flag and the result — but a reader could take the pair for an A/B backend comparison. Criterion 4 does not ask for a switched backend, and the genuine native↔fallback comparison happens inside `test_mem3_signal_normalization_pinned`, so this is a labelling nuance only |
| D3 | Minor (no revision or snapshot pin, no byte accounting) | Neither file names a `HEAD`, a snapshot manifest or an `output_bytes` value; identification rests on the file name and the 04:35:06Z stamp. At that moment the branch head was `64fae9b` (`dfdef82` is 3 h 53 m later), so a pin was possible but was not recorded |
| D4 | Minor (timestamp wording is loose) | `:5` says the runs were "executed minutes earlier, same UTC window"; the files were in fact written **36.4 s** and **45.3 s** after that stamp, and the s24 run log dates the window `2026-12-17T04:34–04:35Z` with metadata captured at 04:35:06Z. The stamp itself is consistent and both files sit after the 04:34:00Z snapshot capture, which is why they are absent from the s24 tree |
| D5 | Informational (the pair is internally consistent; the fence is genuinely "full") | The diff between the two files is exactly lines 1, 2, 8 and 21, and the single byte of size difference is the duration width — so the pair is a clean twin, not independently drifted text. The `--- BEGIN FULL OUTPUT ---` fence really is the merged stdout+stderr stream (the 694-byte `pytest_asyncio` warning included), unlike the c5 record, and the 429-character second line matches live byte-for-byte, so the block is not truncated |

None of the notes changes the fact set: both files are byte-exact against the stated sizes, line counts and
hashes; their headers match the live interpreter, pytest, distro and kernel strings; their commands are the
s24 run log's runs 2 and 3; their output blocks match a live run except for the duration digits; their
12 test names match `--collect-only -q` exactly; and `12 passed`, 0 skipped, exit 0 reproduce read-only.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build and no benchmark.
Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`, `git hash-object`,
`git log`, `git status`, `find`, `ls`, `grep`, `awk`, `od`, `sed`, `diff`, `cmp`, `uname`,
`cat /etc/os-release`, `.venv/bin/python -V`, `pytest --version`, one `--collect-only -q` run and three
read-only pytest replays (`MEMDIO_USE_RUST` = `0`, `1`, unset; `PYTHONDONTWRITEBYTECODE=1`,
`-p no:cacheprovider`; output under `/tmp/opencode/`), plus `python3` / `.venv/bin/python` for manifest
parsing, hash and size arithmetic and block byte comparison. Caveats: (a) the worktree is shared and
volatile, so HEAD, status and untracked counts are point-in-time; (b) both records are tracked and clean in
`dfdef82`, so any later edit would appear in `git status`; (c) `.pytest_cache` was not touched and the
three pre-existing tracked modifications were unchanged before and after.
