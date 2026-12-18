# WORK — C10 header field line numbers verified live (session 26, read-only)

**Task:** verify the exact line numbers of the C10 header fields live.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no benchmark. Only this report was written.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File

`phase5-results/c10-no-pymc-grep.txt` — 9 lines, 447 B, sha256 `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`, git-tracked with no local modification (`git status --porcelain` empty). Size matches `plans/work-p5-evidence-fields-leading-check-s24.md:67` (447).

## 2. Exact line numbers (live `cat -n`)

| Line | Field | Exact content |
|---:|---|---|
| L1 | Exact command — label | `Exact command (run from /home/node/work/memdio):` |
| L2 | Exact command — value | `    ! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'` |
| L3 | Tool version | `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| L4 | Host OS | `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| L5 | UTC timestamp | `UTC timestamp: 2026-12-16T18:45:09Z` |
| L6 | (blank) | — |
| L7 | Exit code | `Exit code: 0 (expected: inverted grep found no matches)` |
| L8 | Output label | `Output:` |
| L9 | Output | `    (no output — empty match set)` |

Command = **L1–2**, tool version = **L3**, host OS = **L4**, UTC = **L5**, exit marker = **L7**. All four required header fields occupy the first five lines, before the blank L6.

## 3. Agreement with prior reports

| Citation | Claim | Live |
|---|---|---|
| `plans/work-p5-evidence-fields-leading-check-s24.md:102` | Command L1–2; Tool L3; Host L4; UTC L5; PASS 4/4 | ✅ exact |
| `plans/work-p5-evidence-header-audit-final-fix2-s24.md:77` | Compliant; L1–2, L3, L4, L5; body L7 | ✅ exact |
| `plans/work-p5-evidence-header-audit-final-fix-s24.md:110` | 5/6, missing snapshot identity | ✅ no HEAD/manifest line in the file |

## 4. Defect: stale INDEX entry

`phase5-results/INDEX.md:20` says C10 is **"PRESENT, INCOMPLETE HEADER"**, **untracked**, and **missing tool version/host/UTC**. All three statements are false at this capture: the file is tracked and clean, and L3–L5 carry tool version, host and UTC. The INDEX row is stale (it describes an older revision of the file).

## 5. Result

Header line numbers verified: L1–2 command, L3 tool version, L4 host OS, L5 UTC, L7 exit code. The only defect is the stale `INDEX.md:20` description; the file's header itself is correct.

## 6. Commands used (read-only)

```bash
cat -n phase5-results/c10-no-pymc-grep.txt
wc -l -c phase5-results/c10-no-pymc-grep.txt; sha256sum phase5-results/c10-no-pymc-grep.txt
git ls-files phase5-results/c10-no-pymc-grep.txt; git status --porcelain phase5-results/c10-no-pymc-grep.txt
grep -rn 'c10-no-pymc-grep' plans/work-p5-evidence-*.md
grep -n -E '\| 10 \|' phase5-results/INDEX.md
```

## 7. Files

| Path | Status |
|---|---|
| `plans/work-p5-c10-header-lines-s26.md` | created (this report) |
