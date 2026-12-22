# P5-C7-EVIDENCE-FACTS-AQ-S26 — size, SHA-256, line count and exit line of `c7-optout-leg-s24.txt`

**Task:** verify the size, SHA-256, line count and exit line of `phase5-results/c7-optout-leg-s24.txt`.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan, review or INDEX file was
edited; no Git-mutating command; no benchmark, build or test; no network call.
**Capture:** **2026-12-17T16:56Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Verdict

**All four facts verified live; the evidence file itself is consistent — no defect.** It is
**1,256 bytes**, **16 lines**, SHA-256
**`7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`**, and its exit line is
**L16 `Exit Code: 0`**, corroborated by the result line **L14 `16 passed in 14.72s`**.

## 1. Facts under test

| Claim | Measured live | Method | Result |
|---|---|---|---|
| Size = 1,256 B | **1,256** | `wc -c`, `stat -c %s`, `len(bytes)` in Python | ✅ |
| Lines = 16 | **16** | `wc -l`, `bytes.count(b"\n")`, `len(bytes.split(b"\n"))-1` | ✅ |
| SHA-256 = `7cf06505…f63ca58` | **`7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`** | `sha256sum` + independent `hashlib.sha256` | ✅ |
| Exit line = `Exit Code: 0` | **L16 `Exit Code: 0`** | `grep -n`, direct line read | ✅ |

## 2. The exit line (verbatim) and its corroboration

| Line | Verbatim text (byte-exact) | Chars / bytes | Byte offsets | Role |
|---:|---|---:|---|---|
| **L16** | `Exit Code: 0` | 12 / 12 | 1243–1254 (LF at 1255) | **the exit line** — final line of the file; capital `C` in `Code` |
| L14 | `16 passed in 14.72s` | 19 / 19 | 1219–1237 | pytest result summary — the substantive basis of the exit 0 |
| L13 | `................                                                         [100%]` | 79 / 79 | 1139–1217 | 16 progress dots, run-column padding, `[100%]`; no skip/fail markers |

Byte-exactness and scope notes:

- L16 is exactly `Exit Code: 0` — **no trailing punctuation, no trailing whitespace**, one space after
  the colon, and a **capital C** in `Code`. (Other Phase-5 evidence files write `Exit code: 0` with a
  lowercase `c`; a citation that changes the case is not byte-exact.)
- L16 is the file's last line and the file ends with `\n`; there is no `VERIFY SUMMARY`, no
  `run 1`/`run 2` block, and no `C7-VERDICT=` marker. The whole verdict evidence is the L14 summary plus
  L16.
- The file is **pure ASCII** (no non-ASCII code point at all), so chars = bytes on every line.
- A scan for `exit|verdict|pass|fail|ok` (case-insensitive) returns exactly two lines — L14 and L16 —
  so no other exit status is recorded or implied.

## 3. File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c7-optout-leg-s24.txt` |
| Size | **1,256 bytes** |
| Lines | **16** (final newline present; 16 `\n`, 0 `\r`) |
| SHA-256 | **`7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`** |
| MD5 | `03b86dec5a2c90996a7b9ac91bf410ce` |
| Git | tracked, clean (`git status --porcelain` empty for the path); last commit `dfdef82` (2026-12-17T08:28:07Z) |
| HEAD blob | **`55287bf8dd8214417537a61932ecf391abeb00d3`** |
| mtime / birth / mode | `2026-12-17 06:51:55.298023526Z` / `2026-12-17 06:51:55.297023526Z` / `644` |

Birth and mtime differ by 1 ms, i.e. the file was written once and never modified after capture; the
working-tree bytes hash to the same blob as HEAD, so the measured content is committed content.

## 4. What the file records about the run (context for the exit line)

| Line | Field | Value |
|---:|---|---|
| 1 | Command | `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` |
| 2 | Versions | `Python 3.11.2, pytest 9.2.0` |
| 3 | Host | `Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep 4 09:10:14 UTC 2026 x86_64 GNU/Linux` |
| 4 | UTC | `Thu Dec 17 06:51:07 UTC 2026` (single **human-formatted** stamp — not `YYYY-MM-DDTHH:MM:SSZ`, and no start/end pair) |
| 5 | HEAD | `64fae9b` (**abbreviated** 7 characters, not a full 40-hex commit id) |
| 6 | Snapshot manifest | `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` (the s24 stable snapshot) |
| 14 | Result | `16 passed in 14.72s` |
| 16 | Exit | `Exit Code: 0` |

These are the characteristics the C4–C7 recheck calls the **thinnest C7 header**
(`plans/work-p5-c4567-recheck-s26.md:89–91`): no working directory, no separate interpreter/pytest paths,
a single human-formatted UTC stamp, an abbreviated HEAD. That is a header-strength observation, **not** a
defect in the four facts verified here. `HEAD 64fae9b` is capture-time provenance; live HEAD is
`e1b9066`, and the pytest run was **not** re-executed, so exit 0 is a quoted recorded value.

## 5. Cross-document consistency

| Document | Claim | Live check |
|---|---|---|
| `plans/work-p5-c7-optout-exit-s26.md:16,18,28–29,35,58` | SHA-256, 1,256 bytes, L14 `16 passed in 14.72s`, L16 `Exit Code: 0` | ✅ |
| `plans/work-p5-c7-evidence-check-s26.md:23–28,74–76` | SHA-256 exact, **1,256 bytes** (live `:18`/`:58`), 16 lines, L13/L14/L16 exact | ✅ |
| `plans/work-p5-c7-status-live-s26.md:23,25–26` | 1,256 B / same SHA-256 / 16 tests / exit 0 at L16 | ✅ |
| `plans/work-p5-c7-optout-claims-s26.md:18–20,27–28` | same hash, 1,256 B, 16 lines, L14 and L16 exact | ✅ |
| `plans/work-p5-exit-path-s26.md:40–42,83` | 1,256 B / 16 lines / same SHA-256 / L14 / L16; flags the 1,312 B error elsewhere | ✅ (and its flag reproduces — see next row) |
| **`plans/work-p5-c7-evidence-lines-s26.md`** (`:33,61,72,74,99,120,126` — 7 occurrences) | **“File Size: 1,312 bytes (1.3K)”**, one instance asserted as `✅ VERIFIED` at `:61` | ❌ **wrong — live is 1,256 B (56 bytes fewer)**. Its `:32`, `:34`–`:36` (hash, 16 lines, mtime, mode) are correct. Re-counted independently here (7 hits for `1,312`/`1312`); already recorded as D1 in `plans/work-p5-c7-evidence-check-s26.md:51–56`; not edited by this task |
| `plans/work-p5-evidence-index-stale-rows-verify-s24.md:23` | 1,256 B, tracked; L14 `16 passed`, L16 `Exit Code: 0` | ✅ |
| `plans/work-p5-index-update-proposal-fix-s24.md:129,199,250` | 1,256 B, same hash; `16 passed in 14.72s`, exit 0 | ✅ |
| `phase5-results/INDEX.md:17` (row 7) | **PENDING**; expects an 8-cell `c7-optout-leg-USE_RUST0-py3{11,12,13,14}-{ubuntu,macos}.txt` matrix | ❌ **stale** — the file exists and passes locally; criterion 7 is Local-only, so the 8-cell matrix is not required. The proposed replacement row is `plans/work-p5-index-update-proposal-fix-s24.md:250` |

No document gives a *different* SHA-256 or line count; the only numeric conflict is the 1,312-byte size in
`work-p5-c7-evidence-lines-s26.md`, and the only status conflict is the INDEX row.

## 6. Scope and method

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `cat -n`, `grep -n`, `grep -niE`,
  `grep -c`, `cut`, `sed -n`, `git ls-files --error-unmatch`, `git status --porcelain`,
  `git rev-parse HEAD:<path>`, `git log -1`, plus independent `hashlib` re-hashing, ASCII test, byte
  splitting and offset arithmetic with `.venv/bin/python`.
- `pytest` was **not** run; the recorded `16 passed in 14.72s` and `Exit Code: 0` are quoted, not
  reproduced.
- No external archives or backups consulted.

## 7. Read-only statement

Only `plans/work-p5-c7-evidence-facts-aq-s26.md` was written. No source, evidence, plan, review or INDEX
file was edited; no Git-mutating command was run; no test, build or benchmark was executed.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T16:56Z; sizes, hashes and Git states are capture-time.*