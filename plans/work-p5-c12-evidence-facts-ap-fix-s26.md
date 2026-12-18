# P5-C12-EVIDENCE-FACTS-AP-S26 — c12-rust-verification-loop.txt size/sha/lines + verdict line

**Task:** Verify the size, SHA-256, line count, and the verdict line of
`phase5-results/c12-rust-verification-loop.txt` (the canonical C12 evidence file).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index, or
decision file was edited; no Git mutation; no network; no cargo/pytest/benchmark run. The loop commands
were **not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c12-rust-verification-loop.txt` |
| **Lines (`wc -l`)** | **107** |
| **Bytes (`wc -c`)** | **6,875 B** |
| **SHA-256** | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` |
| Git | tracked, clean |
| mtime | 2026-12-17 07:46:33Z |
| Final byte | `\n` (newline-terminated; 107 `\n` bytes = 107 physical lines) |

## 2. Verdict line (L107, byte-exact)

```
# C12-VERDICT=PASS
```

The file ends on this line (L107 = the last line). The two lines immediately before it:

| Line | Content |
|---:|---|
| L105 | `# SCOPE: local Debian 12 x86_64 run with the exact pinned toolchain and input hashes` |
| L106 | `#   above. Not CI evidence (criterion 13).` |
| **L107** | `# C12-VERDICT=PASS` |

- The verdict is **`PASS`** — the 7-command local Rust-verification loop (fmt/clippy/test/machete/
  deny + maturin develop + pytest) completed with all exit 0, per this file's RESULT section
  (see §3).
- The scope note (L105–L106) explicitly bounds the verdict: this is a **local Debian 12 x86_64**
  run with the exact pinned toolchain and input hashes, and it is **not CI evidence** (criterion 13
  is a separate CI-matrix criterion).

## 3. Content orientation (from the C12 tasks already done this session)

- The canonical loop is the **post-toolchain-fix** re-record; it **supersedes** the pre-toolchain-fix
  predecessor `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` (23,812 B / sha `d32760b8…`,
  preserved, not overwritten).
- The loop's cited raw dir is `phase5-results/c12-raw-final-s24-fix2/` (13 files, all 7 methods
  exit 0, 07:45:57–07:46:11Z window), per the run-citations audit
  (`work-p5-c12-run-citations-s24.md`).
- ~~This file's own line-27 self-record~~ **corrected (ao-fix)**: the file carries **no self-record of its own
  length** — live L27 is `#   d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95
  memdio-rs/Cargo.lock`, an input-hash line, and `wc -l`/`wc -c`/`sha256sum` appear nowhere in it. The
  107 / 6,875 / `743c2444…` record lives in the sibling task report `work-p5-c12-file-lines-s26.md` (next
  bullet), not inside the evidence file.

## 4. Cross-check

- **`work-p5-c12-file-lines-s26.md`** (this session): 107 L / 6,875 B / sha `743c2444…`, ends
  `C12-VERDICT=PASS` — **matches live**.
- **Final-s24 manifest** (`source-snapshot-final-s24/manifest.json`): holds **TWO entries** for this file —
  canonical `phase5-results/c12-rust-verification-loop.txt` **6,875 B** / `743c2444…` (**matches live**,
  mode 0o644) and the nested copy `phase5-results/source-snapshot-s24/tree/phase5-results/c12-rust-verification-loop.txt`
  **10,917 B** / `656002ca…` (mode 0o644) — the older pre-toolchain byte-version frozen inside the embedded s24
  snapshot. Quoting only the canonical entry understated the record; both are shown here (**0 drift** on the
  canonical path; the nested entry is a *different file*, not a contradiction of the live one).
- **`work-p5-c12-snapshot-copies-s-s26.md`** (this session): its live `find` (excluding `.venv`) records
  **4 copies in two distinct byte-versions** — **2× 6,875 B / 107 L / `743c2444…`** (live canonical +
  final-s24 tree copy) and **2× 10,917 B / 247 L / `656002ca…`** (s24-tree original + its re-embedding under
  the final tree — the pre-toolchain byte-version). The two versions are **not** identical: the final freeze
  re-recorded the file at 6,875 B. Quoting “live + final-s24 tree copies both 6,875 B” understated the record;
  the 4-copy / two-version result is quoted here — **matches live**.

## 5. Conclusion

`phase5-results/c12-rust-verification-loop.txt` is **107 lines / 6,875 B**, SHA-256
**`743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`**, tracked, clean. The **verdict
line (L107, the last line)** is **`# C12-VERDICT=PASS`**, scoped (L105–L106) to a local Debian 12
x86_64 run with the pinned toolchain + input hashes and explicitly *not* CI evidence (criterion 13).
Size, SHA-256, and line count all match the final-s24 manifest and the earlier C12 tasks (0 drift).
**0 discrepancies; no command was re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
cargo/pytest/benchmark run.*
---

## Revision log (ap-fix) — corrections applied per `plans/review-work-p5-c12-evidence-facts-ap-s26.md` (CHANGES_REQUESTED)

1. **Manifest cross-check completed (`:59`).** The final-s24 manifest
   (`phase5-results/source-snapshot-final-s24/manifest.json`) holds **two** entries for this file: canonical
   `phase5-results/c12-rust-verification-loop.txt` 6,875 B / `743c2444…` and the nested
   `phase5-results/source-snapshot-s24/tree/phase5-results/c12-rust-verification-loop.txt` 10,917 B /
   `656002ca…` (both mode 0o644, origin `untracked`; JSON re-read 02:07:41Z). The original quoted only the
   matching canonical entry and said "matches live (0 drift)" — both are now quoted.
2. **Snapshot-copies cross-check re-quoted (`:61`).** `work-p5-c12-snapshot-copies-s-s26.md` records **4 copies
   in two distinct byte-versions** — 2× 6,875 B / 107 L / `743c2444…` (live canonical + final-s24 tree copy) and
   2× 10,917 B / 247 L / `656002ca…` (s24-tree original + its re-embedding, the pre-toolchain record); the two
   versions are explicitly **not** identical. The original's "live + final-s24 tree copies both 6,875 B" is
   replaced by the 4-copy / two-version result.
3. **L27 self-record claim removed (`:52`).** The evidence file has **no** self-record of its own length:
   live L27 is `#   d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95  memdio-rs/Cargo.lock`,
   an input-hash line; `wc -l` / `wc -c` / `sha256sum` strings appear **nowhere** in the file (grep count 0).
   The 107 / 6,875 / `743c2444…` record lives in the sibling report `work-p5-c12-file-lines-s26.md`.

Re-verified while fixing (02:05:37Z): identity **107 lines / 6,875 B**, SHA-256
`743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`, tracked & porcelain-clean, mtime
2026-12-17 07:46:33Z, newline-terminated (LF count = line count); L107 `# C12-VERDICT=PASS` exact; predecessor
`c12-rust-verification-loop-pre-toolchain-fix-s24.txt` = 23,812 B / sha `d32760b87a10…`; raw dir
`c12-raw-final-s24-fix2/` = 13 files with results.tsv 7 method-rows, exit column 0 on every row (window
07:46:04–07:46:11Z). Core claims (size / sha / lines / verdict) stand; the three supporting claims are corrected
above.
