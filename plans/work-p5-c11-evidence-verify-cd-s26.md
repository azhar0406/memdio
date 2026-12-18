# P5-C11-EVIDENCE-VERIFY-CD-S26 — c11-no-conditional-ecc-grep.txt (399 B / 9 L / `8c002f6e`), live (re-verification)

**Capture cutoff: 2026-12-17 19:29:26Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pipeline. Repo `phase5-parity` @ `e1b9066412d4…`. **11th
byte-identical read today** (previous full pass: BX at 19:07:36Z, reported 19:07Z).

## 1. Requested identity — all three claims VERIFIED

`phase5-results/c11-no-conditional-ecc-grep.txt`:

| Claim | Live at 19:29:26Z | Verdict |
|---|---|---|
| **399 B** | `stat -c %s` = **399** | **VERIFIED** |
| **9 L** | `wc -l` = `awk END{NR}` = `tr -cd '\n' \| wc -c` = **9**, fully terminated (last byte LF) | **VERIFIED** |
| sha `8c002f6e` | `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e` (64-hex) | **VERIFIED** |
| Git | `git ls-files` 1 path; `git status --porcelain` empty; `git show` is not plumbing — `git show HEAD:<path> \| sha256sum` = same sha | tracked, clean, **HEAD-identical** |
| mtime | **2026-12-16 18:45:20Z** — the frozen batch (same second as c9/c10/c15; recorded header time `2026-12-16T18:45:09Z`) | frozen |

## 2. Content, verbatim (`cat -A`, 9/9, identical to the BX capture)

`:1` `Exact command (run from /home/node/work/memdio):` → `:2` `! grep -n 'except ImportError'
memdio/core/encoder.py` — inverted grep proving the encoder has no conditional-ECC fallback branch · `:3` tool
versions (GNU grep 3.8; bash 5.2.15) · `:4` host (Debian 12, Linux 7.0.0-38-generic x86_64) · `:5` `UTC
timestamp: 2026-12-16T18:45:09Z` · `:6` blank · `:7` **`Exit code: 0 (expected: inverted grep found no
matches)`** · `:8` `Output:` · `:9` `(no output — empty match set)` (UTF-8 em dash). **Live corroboration at this
pass: `grep -c 'except ImportError' memdio/core/encoder.py` returns 0** — the underlying claim still holds
against the current tree, read-only.

## 3. INDEX row 11 — the pointer gap persists

`INDEX:21` verbatim: `| 11 | No conditional ECC path | c11-no-conditional-ecc-grep.txt + pointer to c4 |
**PRESENT** | |` — the row's "PRESENT" is true, but the "**pointer to c4**" descriptor has **no anchor inside the
9-line artifact** (nothing in `:1–9` references c4), exactly as documented at the BX pass. The Notes column is
empty. This is a row-wording defect, not an artifact defect; C11's artifact matches its own row otherwise.

## 4. Review state — unchanged at the top

Broad `.*c11` net: **10 APPROVED / 9 CHANGES_REQUESTED / 1 BLOCKED** (20 files — identical tally to the BX pass;
the 07:54:11Z BLOCKED is the early test-evidence review). Strict `review-(p5|work-p5)-c11` pattern: 8 AP / 4 CR /
1 BLOCKED (13 files). Newest C11 verdict remains **18:43:37 APPROVED `review-work-p5-ev-c11-identity-s26.md`
(825 B)**, preceded by 18:19:47 evidence-sha-check AP and 17:38:15 exit-facts AP. Census 19:29:06→cutoff: quiet.

## 5. Verdict

**All three requested facts verify exactly for the second time today (11th read overall) — 399 B, 9
fully-terminated lines, `8c002f6e…3ad11e` — tracked, porcelain-clean, HEAD-blob-identical, mtime-frozen at
2026-12-16 18:45:20Z, exit record and empty-match-set line intact, and the no-conditional-ECC claim still true
live (encoder grep count 0 at this capture).** C11's only open item is documentary: `INDEX:21`'s "pointer to c4"
phrase is not backed by anything inside the artifact, so the row should either cite where the pointer lives (the
status/decisions narrative) or drop the phrase.
