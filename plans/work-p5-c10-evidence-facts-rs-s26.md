# P5-C10-EVIDENCE-FACTS-RS-S26 — live verification of the C10 no-_PyMC grep evidence

**Capture:** 2026-12-18T04:34:29Z (UTC, s26) · repo `/home/node/work/memdio` · branch `phase5-parity`
· HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**Mode:** read-only — only this report file written; no source/plan/review/evidence edits, no Git
mutation, no build/test/benchmark, no re-execution of the recorded grep, no network call.
**Baseline tracked changes** (untouched): ` M decisions.md`, ` M memdio-issues.md`, ` M status.md`.
**Tooling note:** `memdio search` returned "database is locked" at capture time; checks used
read-only shell tools.

## 1. Requested identity — VERIFIED live

Target: **`phase5-results/c10-no-pymc-grep.txt`**:

| Property | Requested | Live at 04:34:29Z | Verdict |
|---|---|---|---|
| bytes | 447 B | `stat -c %s` = **447**; Python `len(bytes)` = **447**; `git cat-file -s HEAD:<path>` = **447** | **VERIFIED** |
| lines | 9 | `wc -l` = **9**; LF count = **9**; Python `splitlines()` = **9**; CR count = **0**; ends with LF | **VERIFIED** |
| sha256 | `311b2b00…` | **`311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`**; live file == `git show HEAD:<path>` | **VERIFIED** |
| Git | tracked, clean | `git status --porcelain <path>` empty; index mode **100644**; `git diff --stat HEAD -- <path>` empty; index blob `d86eb476…9fd` | **VERIFIED** |
| mtime | frozen | **2026-12-16 18:45:20Z** (`384127561` ns) | frozen |
| snapshot copies | — | 4 identical copies, each 447 B / sha `311b2b00…7a4c`: live file + `source-snapshot-final-s24/tree/phase5-results/…` + `source-snapshot-s24/tree/phase5-results/…` + nested `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/…` | **VERIFIED** |
| manifests | — | final-s24 `manifest.json` L2431–2436 and s24 `manifest.json` L2404–2409 list `size: 447`, `sha256: 311b2b00…7a4c`, `mode: 0o644`, `origin: untracked` | consistent |

## 2. Content — VERIFIED verbatim (9 lines, 0 CR)

```
1  Exact command (run from /home/node/work/memdio):
2      ! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'
3  Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)
4  Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
5  UTC timestamp: 2026-12-16T18:45:09Z
6  (blank)
7  Exit code: 0 (expected: inverted grep found no matches)
8  Output:
9      (no output — empty match set)
```

Byte checks: L6 is the only blank line; L9 starts with four spaces and uses the em dash (`—`);
every line ends LF; no content after L9. L2 is an **inverted** `! grep -rn '_PyMC'` over
`tests/test_*parity*.py`, `tests/test_codec_parity_matrix.py`, and `PARITY.md`, filtered through
`grep -v 'DSP'`; L7 records exit code 0; L8–L9 record empty output. L5 timestamp (18:45:09Z)
precedes mtime (18:45:20Z) by 11 s.

## 3. Adjacent observation (read-only, not edited)

`phase5-results/INDEX.md` L5 says c10 is "untracked"; L20 says **"PRESENT, INCOMPLETE HEADER"**
(missing tool version/host/UTC header); L41/L51/L67/L80 repeat the header/untracked complaint.
Those lines are stale relative to the live artifact: `git ls-files` shows it tracked (mode 100644)
and the 9-line file includes tool version (L3), host OS (L4) and UTC timestamp (L5) in addition to
command and exit code. Flagged only; no file edited.

## 4. Limits

Verifies the stored artifact (identity, Git state, snapshot copies/manifests, verbatim content);
does not re-execute the recorded grep or adjudicate criterion-10 acceptance.

## Verdict

**VERIFIED.** `phase5-results/c10-no-pymc-grep.txt` is live at **447 B / 9 LF lines** (0 CR, fully
terminated), sha256
**`311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`** (prefix `311b2b00`), identical
to its HEAD blob and four snapshot copies, tracked mode 100644 and clean, mtime 2026-12-16
18:45:20Z; content records the inverted grep command, exit code 0 and empty match set.
