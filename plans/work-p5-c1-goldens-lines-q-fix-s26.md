# WORK — parity_vectors golden files: line counts, sha256, count and C1 evidence match, live (s26-Q)

**Task:** record the line count and SHA-256 of the `tests/parity_vectors` files and their count, and
verify the match with the C1 evidence claims.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `ls`, `find`,
`stat`, `wc`, `sha256sum`, `git status/ls-files/hash-object/log`, `grep` and in-memory Python. No
source, test, evidence, plan, decision or review file was edited; no Git-mutating command; the
generator's `--check` was **not** run (it is a test/check run); no benchmark.

**Capture:** 2026-12-17T15:38:01Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`.

## File count

`tests/parity_vectors/` contains **2 files** (both tracked, both clean, both last committed at
`fa28533`, mtime 2026-12-16T12:49:58Z, mode `0644`); `git ls-files tests/parity_vectors` and
`find tests/parity_vectors -type f` both return exactly these two paths:

1. `tests/parity_vectors/codec_vectors.json`
2. `tests/parity_vectors/signals.bin`

## Live measurements

| File | Size | Line count | SHA-256 | Git blob |
|---|---:|---:|---|---|
| `codec_vectors.json` | 2,272,381 B | **2,214** | `16a46764360f0229971e22d0fa2b9181fd0ac833e44489b04c461bc67e251ef1` | `592649b5f17fb30cfeee1a6c1b20d9d6da732c48` |
| `signals.bin` | 829,440 B | **2,425** (0x0A bytes; see note) | `3c2ad100d35d050d209950c3bd38bcd8dd99535bc742a2a4529fb8218e82d1b1` | `9bdc2c2e717320fe4b04bb1a3a76f013b7978368` |

**Methods:** size via `stat` = `wc -c`; SHA-256 via Python `hashlib` = `sha256sum` (identical for both
files). Both files are newline-terminated except `signals.bin` (see below).

**Line-count caveat for `signals.bin` (binary):** `wc -l` = count of `0x0A` bytes = **2,425**, which is
the conventional line count. Python `bytes.splitlines()` reports **4,961** for this file because it
also splits on `\r`, `\v`, `\f`, `\x1c`–`\x1e`, `\x85` etc. that occur inside binary f64 data; that
figure is an artifact of applying a text-oriented splitter to a binary file and is **not** a
meaningful line count. The file does not end with `\n`. For `codec_vectors.json` (UTF-8 JSON),
`wc -l` and `splitlines()` agree at **2,214** and the file is newline-terminated.

## Match with C1 evidence claims

| Claim source | Recorded | Live | Verdict |
|---|---|---|---|
| `work-p5-c1-golden-hashes-s26.md:29,30,49,50` | codec `16a46764…51ef1` / 2,272,381 B; signals `3c2ad10…2d1b1` / 829,440 B | identical | **MATCH** |
| `review-work-p5-c123-recheck-s26.md:16` | codec `16a46764…` 2,272,381 B; signals `3c2ad100…` 829,440 B | identical | **MATCH** |
| `work-p5-c1-inputs-facts-s26.md:34,35` | both hashes/sizes MATCH | identical | **MATCH** |
| `work-p5-c1-golden-exists-s26.md:22,23` | codec 2,272,381 B `16a46764…`; signals 829,440 B `3c2ad10…`; tracked, clean | identical | **MATCH** |
| `work-p5-c1-check-snapshot-check-s26.md:20,21` / `work-p5-c1-check-snapshot-s26.md:45,46` | manifest sha == snapshot-tree sha == live sha for both | live hashes match recorded | **MATCH** |
| `plans/phase5-golden-consumer-map.md:17,18` | codec 2,272,381 B `16a46764360f0229…`; signals 829,440 B `3c2ad100d35d050d…` | identical (live check: file has 254 lines; `:17,18` rows carry exactly these two rows) | **MATCH** |
| `phase5-results/c1-goldens-check-final-s24.txt:56–77` | `gen_parity_goldens.py --check` exit 0, "--check OK: no drift" twice, `C1-VERDICT=PASS` | live hashes/sizes unchanged → consistent with no drift (check not re-run here) | **CONSISTENT** |

Both SHA-256 values and both sizes match every cited C1 report. **No report states a line count for
either file**, so the line counts recorded here (2,214 and 2,425) are new measurements with no
conflicting claim to check against. The C1 evidence file's "no drift" result is consistent with the
live hashes, though this report did not re-run the generator's `--check`.

## Verdict

`tests/parity_vectors/` holds **2 files**. Live: `codec_vectors.json` = **2,214 lines**, 2,272,381 B,
SHA-256 `16a46764…51ef1`; `signals.bin` = **2,425 newline-delimited lines** (binary; `splitlines()`
gives 4,961), 829,440 B, SHA-256 `3c2ad10…2d1b1`. Both are tracked-clean at `fa28533`. Sizes and
hashes **match all C1 evidence claims**; no line-count claims exist to contradict. This was a
read-only static measurement — no generator check, test or benchmark run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c1-goldens-lines-q-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
