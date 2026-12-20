# P5-C11-EVIDENCE-FACTS-SD-S26 — live verification of the C11 no-conditional-ECC grep evidence

**Capture:** 2026-12-18T05:06:38Z (UTC, s26) · repo `/home/node/work/memdio` · branch `phase5-parity`
· HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**Mode:** read-only — only this report file written; no source/plan/review/evidence edits, no Git
mutation, no build/test/benchmark, no re-execution of the recorded grep, no network call.
**Baseline tracked changes** (untouched): ` M decisions.md`, ` M memdio-issues.md`, ` M status.md`.
**Tooling note:** `memdio search` returned "database is locked" at capture time; checks used
read-only shell tools.

## 1. Requested identity — VERIFIED live

Target: **`phase5-results/c11-no-conditional-ecc-grep.txt`**:

| Property | Requested | Live at 05:06:38Z | Verdict |
|---|---|---|---|
| bytes | 399 B | `stat -c %s` = **399**; Python `len(bytes)` = **399**; `git cat-file -s HEAD:<path>` = **399** | **VERIFIED** |
| lines | 9 | `wc -l` = **9**; LF count = **9**; Python `splitlines()` = **9**; CR count = **0**; ends with LF | **VERIFIED** |
| sha256 | `8c002f6e…` | **`8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`**; live file == `git show HEAD:<path>` | **VERIFIED** |
| Git | tracked, clean | `git status --porcelain <path>` empty; index mode **100644** (blob `004f8a83…cbd`); `git diff --stat HEAD -- <path>` empty; last touching commit `dfdef82` | **VERIFIED** |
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

Byte checks: L6 is the only blank line; L9 starts with four spaces and uses the em dash (`—`);
every line ends LF; nothing follows L9. L2 is an **inverted** `! grep -n 'except ImportError'
memdio/core/encoder.py`; L7 records exit code 0; L8–L9 record empty output. L5 timestamp (18:45:09Z)
precedes mtime (18:45:20Z) by 11 s.

## 3. Adjacent observation (read-only, not edited)

`phase5-results/INDEX.md` L5 says c11 is "untracked" and L68 says "c11: No header (untracked)"; L21
lists c11 as **PRESENT** with an empty note. The untracked/no-header lines are stale relative to the
live artifact: `git ls-files` shows it tracked (mode 100644, commit `dfdef82`), and the 9-line file
carries tool version (L3), host OS (L4) and UTC timestamp (L5) in addition to the command and exit
code. Flagged only; no file edited.

## 4. Limits

Verifies the stored artifact (identity, Git state, snapshot copies/manifests, verbatim content); does
not re-execute the recorded grep or adjudicate criterion-11 acceptance.

## Verdict

**VERIFIED.** `phase5-results/c11-no-conditional-ecc-grep.txt` is live at **399 B / 9 LF lines** (0 CR,
fully terminated), sha256
**`8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`** (prefix `8c002f6e`), identical
to its HEAD blob and four snapshot copies, tracked mode 100644 and clean, mtime 2026-12-16
18:45:20Z; content records the inverted grep command, exit code 0 and empty match set.
