# P5-C2-EVIDENCE-FACTS-QF-S26 — live verification of the C2 byte-parity final record tail

**Capture:** 2026-12-18T03:20:04Z (UTC, s26) · repo `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**Scope:** read-only. Only this report file was written: no source, plan, review or evidence edit, no
Git-mutating command, no build/test/benchmark, no re-run of the recorded `cargo test`, no network call.
**Baseline tracked changes** (neither touched): ` M memdio-issues.md`, ` M status.md`.

## 1. Requested identity — VERIFIED live

Three `c2-*.txt` candidates exist in `phase5-results/`; the requested triple **148 lines / 7,551 B /
sha `b3edf050…`** uniquely selects `phase5-results/c2-byte-parity-final-s24.txt`:

| Check | Claim | Live at 03:20:04Z | Verdict |
|---|---|---|---|
| bytes | 7,551 B | `stat -c %s` = **7551**; Python `len(read_bytes())` = **7551**; `git cat-file -s HEAD:<path>` = **7551** | **VERIFIED** |
| lines | 148 | `wc -l` = **148**; LF byte count = **148**; Python `splitlines()` = **148**; CR count = **0**; ends with LF | **VERIFIED** |
| sha256 | `b3edf050…` | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` (live file == `git show HEAD:<path>` == HEAD blob) | **VERIFIED** |
| Git state | clean/tracked | `git status --porcelain <path>` empty; index mode **100644**; `git diff --stat HEAD -- <path>` empty | **VERIFIED** |
| mtime | frozen | **2026-12-17 07:52:13Z** (nanoseconds `275746618`) | frozen |

Candidate disambiguation: `c2-byte-parity-s24.txt` is 4,249 B and `c2-byte_parity-ubuntu.txt` is
4,538 B (different sizes); neither matches the requested 7,551 B / 148 L / `b3edf050…` identity.

## 2. Tail of the 148-line artifact — VERIFIED verbatim

`tail -14` numbered from line 135 (exact line numbers in the live file):

```
135  test s8_framed_C4_ALTERNATING ... ok
136  test zlib_roundtrip_works_for_all_vectors ... ok
137  test s8_framed_C3_RAND4096 ... ok
138  test s8_framed_C6_1MIB ... ok
139  test s1_headers_match_goldens_for_all_vectors ... ok
140  test s8_framed_outputs_match_goldens ... ok
141  (blank)
142  test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s
143  (blank)
144  (blank)
145  ================================================================================  (80 '=' chars)
146  VERIFY SUMMARY:
147    run 1: exit code 0; output_bytes=3010
148    C2-VERDICT=PASS
```

Byte-level check of the last four lines (`cat -A`): the separator is exactly 80 `=` characters plus
`$`; line 147 and line 148 each begin with two spaces and end with `$`; the terminal line is
`  C2-VERDICT=PASS`. No trailing content after line 148 (file ends with LF).

## 3. Provenance header (L1–L14) — internally consistent

- L1: `# CRITERION 2 — RUST BYTE-PARITY TEST (cargo test --locked --test byte_parity) (FINAL FREEZE s24)`
- L3–L6: branch `phase5-parity`; HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)`; host
  `a7yr9xquq7` (protected instance, cited as data only); Debian 12.
- L7: `UTC evidence header captured: 2026-12-17T07:52:13Z` — equals the live file mtime.
- L8–L14: frozen snapshot `phase5-results/source-snapshot-final-s24`,
  `snapshot_id p5-final-s24-20261217T075112Z-faa149c6`, `manifest.json sha256: b3944c7e…dc435808`,
  `manifest.sha256 matches: True`, `identity_digest: faa149c6…`, `entries: 1542 (527 tracked, 1014
  untracked, 1 native .so), total_bytes=30602759`, `self-verification: RESULT: PASS`.

## 4. Limits of this verification

This confirms the **artifact as stored** (size, line count, digest, Git identity, tail text, and
self-consistent provenance). It does **not** re-execute the recorded test run and does not extend its
scope: the record is from a single host/toolchain (`a7yr9xquq7`, Debian 12) at HEAD `64fae9b`; the
`c2-byte_parity-ubuntu.txt` companion is a separate artifact.

## Verdict

**VERIFIED.** `phase5-results/c2-byte-parity-final-s24.txt` is live at **7,551 B / 148 LF
lines** (0 CR, fully terminated), sha256 **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`**
(prefix `b3edf050`), equal to its HEAD blob, tracked mode 100644, porcelain-clean, mtime frozen
2026-12-17 07:52:13Z; its tail ends with `run 1: exit code 0; output_bytes=3010` and
`C2-VERDICT=PASS`.

---

*Read-only capture 2026-12-18T03:20:04Z at HEAD `e1b9066`.*
