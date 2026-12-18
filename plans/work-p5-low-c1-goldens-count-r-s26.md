# P5-LOW-C1-GOLDENS-COUNT-R-S26 — tests/parity_vectors recursive file count and extensions

**Task:** Count the files in `tests/parity_vectors` recursively and list their extensions.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no
benchmark. Only this report file was written.
**Capture:** 2026-12-17 (UTC), repo `/home/node/work/memdio`, branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Recursive count (live)

`find tests/parity_vectors -type f` (recursive) returns **2 files**:

| File | Bytes | Extension | mtime | Mode |
|---|---|---|---|---|
| `tests/parity_vectors/codec_vectors.json` | 2,272,381 | `.json` | 2026-12-16 12:49:58 (UTC) | 0644 (`-rw-r--r--`) |
| `tests/parity_vectors/signals.bin` | 829,440 | `.bin` | 2026-12-16 12:49:58 (UTC) | 0644 (`-rw-r--r--`) |

- **Total files: 2** (1 `.json`, 1 `.bin`). No other extensions present (no `.md`, `.yaml`, `.yml`, `.toml`, `.txt`, `.json` beyond the one, etc.).
- **No subdirectories** under `tests/parity_vectors`; the directory contains only the two files (`ls -la` confirms: directory size 4096, `.`/`..` only, plus the two regular files).

## 2. Extension summary

| Extension | Count |
|---|---|
| `.json` | 1 (`codec_vectors.json`, 2,272,381 bytes) |
| `.bin` | 1 (`signals.bin`, 829,440 bytes) |
| (other) | 0 |
| **Total** | **2** |

## 3. Integrity / git facts (live)

| Field | Value |
|---|---|
| `git ls-files tests/parity_vectors` | `tests/parity_vectors/codec_vectors.json` and `tests/parity_vectors/signals.bin` (both tracked) |
| `git diff --stat -- tests/parity_vectors` | empty (no unstaged changes) |
| `git status --porcelain -- tests/parity_vectors` | empty (clean) |
| `git log --oneline -1 -- tests/parity_vectors` | `fa28533 test(parity): golden generator, 46 C0-C6 vectors and the Rust byte-parity suite` |
| `md5sum` | `codec_vectors.json` → `d14fc08053b63b330f117be5f3c9af59`; `signals.bin` → `73dfcd4629829644dd922d4b5278ee48` |
| `sha256sum` | `codec_vectors.json` → `16a46764360f0229971e22d0fa2b9181fd0ac833e44489b04c461bc67e251ef1`; `signals.bin` → `3c2ad100d35d050d209950c3bd38bcd8dd99535bc742a2a4529fb8218e82d1b1` |

## 4. Observation (informational, not a fact certification)

`codec_vectors.json` parses as a JSON object with top-level keys `bench`, `metadata`, `signal_refs`, `vectors` (verified live via `python3 -c` json load). This is an ambient content observation only and is **not** a criterion certification; no semantic completeness check was performed.

## 5. Read-only confirmation

No source, plan, decision or evidence file was modified; no Git-mutating command was run. The only
new artifact is this report file.

## 6. Conclusion

`tests/parity_vectors` recursively contains **2 files**: one `.json`
(`codec_vectors.json`, 2,272,381 bytes / 0644 / mtime 2026-12-16 12:49:58Z) and one `.bin`
(`signals.bin`, 829,440 bytes / 0644 / mtime 2026-12-16 12:49:58Z). No subdirectories, no other
extensions, tracked and clean at HEAD `e1b9066`. No source edits, no Git mutations, no benchmarks.

---

**Report file:** `plans/work-p5-low-c1-goldens-count-r-s26.md`
