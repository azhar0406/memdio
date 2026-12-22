# P5-C11-EVIDENCE-FACTS-RH-S26 — live verification of the C11 no-conditional-ECC grep evidence

**Capture:** 2026-12-18T03:54:20Z (UTC, s26) · repo `/home/node/work/memdio` · branch `phase5-parity`
· HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**Mode:** read-only — only this report file written; no source/plan/review/evidence edits, no Git
mutation, no build/test/benchmark, no re-execution of the recorded grep, no network call.
**Baseline tracked changes** (untouched): ` M memdio-issues.md`, ` M status.md`.

## 1. Requested identity — VERIFIED live

Target: **`phase5-results/c11-no-conditional-ecc-grep.txt`**:

| Property | Requested | Live at 03:54:20Z | Verdict |
|---|---|---|---|
| bytes | 399 B | `stat -c %s` = **399**; Python `len(bytes)` = **399**; `git cat-file -s HEAD:<path>` = **399** | **VERIFIED** |
| lines | 9 | `wc -l` = **9**; LF count = **9**; Python `splitlines()` = **9**; CR count = **0**; ends with LF | **VERIFIED** |
| sha256 | `8c002f6e…` | **`8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`**; live file == `git show HEAD:<path>` | **VERIFIED** |
| Git | tracked, clean | `git status --porcelain <path>` empty; index mode **100644**; `git diff --stat HEAD -- <path>` empty | **VERIFIED** |
| mtime | frozen | **2026-12-16 18:45:20Z** (`384127561` ns) | frozen |
| snapshot copies | — | 4 identical copies, each 399 B / sha `8c002f6e…ad11e`: live file + `source-snapshot-final-s24/tree/phase5-results/…` + `source-snapshot-s24/tree/phase5-results/…` + nested `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/…` | **VERIFIED** |
| manifests | — | final-s24 `manifest.json` L2439–2444 and s24 `manifest.json` L2412–2417 list `size: 399`, `sha256: 8c002f6e…ad11e`, `mode: 0o644`, `origin: untracked` | consistent |

## 2. Content — VERIFIED verbatim (9 lines, 0 CR)

```
1  Exact command (run from /home/node/work/memdio):
2      ! grep -n 'except ImportError' memdio/core/encoder.py
3  Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)
4  Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
5  UTC timestamp: 2026-12-16T18:45:09Z
6  (blank)
7  Exit code: 0 (expected: inverted grep found no matches)
8  Output:
9      (no output — empty match set)
```

Byte-level: only line 6 is blank; line 9 starts with four spaces and uses the em dash (`—`); every
line ends in LF; no bytes after line 9. Recorded L2 is an inverted grep over
`memdio/core/encoder.py`; L7 gives exit code 0; L8–L9 record empty output. L5 timestamp
(18:45:09Z) precedes file mtime (18:45:20Z) by 11 s.

## 3. Adjacent observation (read-only, not edited)

`phase5-results/INDEX.md` (mtime 2026-12-17 04:36Z, 8,095 B) L5 says c11 is "untracked" and L68 says
`c11: No header (untracked)`, both stale relative to the live tracked artifact (mode 100644, 9 lines
with command/tool/host/UTC/exit header); its L21 criterion-11 row is PRESENT. Flagged only; no file
edited.

## 4. Limits

This verifies the stored artifact (identity, Git state, snapshot copies/manifests, verbatim content).
It does not re-execute the grep and does not adjudicate criterion-11 acceptance.

## Verdict

**VERIFIED.** `phase5-results/c11-no-conditional-ecc-grep.txt` is live at **399 B / 9 LF lines**
(0 CR, fully terminated), sha256
**`8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`** (prefix `8c002f6e`), identical
to its HEAD blob and four snapshot copies, tracked mode 100644 and clean, mtime 2026-12-16 18:45:20Z;
content records `! grep -n 'except ImportError' memdio/core/encoder.py`, exit code 0, empty match set.
