# P5-C11-EVIDENCE-FACTS-BX-S26 — c11-no-conditional-ecc-grep.txt (399 B / 9 L / `8c002f6e`), live

**Capture cutoff: 2026-12-17 19:06:36Z** (first C11-scoped verification of this session's BP/BQ/BV run; the
20-file review field below shows it has been heavily reviewed all day). Read-only: only this file written; no
source/plan/evidence edit, no Git mutation, no benchmark, **no re-run of the recorded grep as evidence** (the
live corroboration below is a fresh read-only grep of the source file, not a re-execution of the record). Repo
`phase5-parity` @ `e1b9066412d4…`.

## 1. Requested identity — verified exactly

`phase5-results/c11-no-conditional-ecc-grep.txt`:

| Claim | Live at 19:06:36Z | Verdict |
|---|---|---|
| 399 B | `stat -c %s` = **399** | **VERIFIED** |
| 9 L | `wc -l` = `awk END{NR}` = **9**, fully newline-terminated | **VERIFIED** |
| sha `8c002f6e` | `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e` | **VERIFIED**, 64-hex |
| Git | tracked (1 path), `git status --porcelain` empty, `git show HEAD:<path> \| sha256sum` = same sha | tracked, clean, HEAD-identical |
| mtime | **2026-12-16 18:45:20Z** — same frozen batch as c15 (same second), 11 s after its recorded header time | frozen since yesterday |

## 2. Content, verbatim by line (`cat -A`, 9/9)

`:1` `Exact command (run from /home/node/work/memdio):` → `:2` `! grep -n 'except ImportError' memdio/core/encoder.py`
(inverted grep); `:3` tool versions (GNU grep 3.8; bash 5.2.15); `:4` host (Debian 12 bookworm,
Linux 7.0.0-38-generic x86_64); `:5` `UTC timestamp: 2026-12-16T18:45:09Z`; `:6` blank; `:7` **`Exit code: 0
(expected: inverted grep found no matches)`**; `:8` `Output:`; `:9` `(no output — empty match set)` (UTF-8 em
dash, single "Output:" section). Complete header per the plan's evidence rules — the one that c15's INDEX row
falsely denies. **Live corroboration at cutoff: `grep -c 'except ImportError' memdio/core/encoder.py` = 0**, so
the no-conditional-ECC-fallback claim still holds in the source file today.

## 3. INDEX row and review state

* `INDEX.md:21` row 11: `| 11 | No conditional ECC path | c11-no-conditional-ecc-grep.txt + pointer to c4 |
  **PRESENT** | |` — "PRESENT" correct; **"pointer to c4" is not inside the artifact** (9 lines contain no c4
  pointer). The requirement is satisfiable only via a companion doc; the row itself should say where. Not a
  false claim like `:25`'s, but a pointer with nothing behind it in the named file.
* 20 C11-scoped reviews: **10 APPROVED / 9 CHANGES_REQUESTED / 1 BLOCKED** (the BLOCKED is the 07:54:11Z
  `review-p5-c11-test-evidence-s24.md`, 607 B, early round). The tail is a clean approval run: 16:23:56 AP
  evidence-name · 16:37:55 AP header-facts · 16:44:42 AP evidence-sha · 17:38:15 AP exit-facts · 18:19:47 AP
  evidence-sha-check · **18:43:37 APPROVED `review-work-p5-ev-c11-identity-s26.md` (825 B) — newest C11
  verdict**. One CR after that chain's start: 17:01:04 header-verify (report-level). Census 19:05:18→cutoff:
  `c13-final-approval` and `index-c3-row` landed; nothing C11.

## 4. Verdict

**All three requested facts verify exactly at 19:06:36Z — 399 B, 9 terminated lines, `8c002f6e…3ad11e` —
tracked, porcelain-clean, byte-identical to HEAD, with the inverted-grep exit record (`Exit code: 0 (expected:
inverted grep found no matches)`) and empty-match-set line intact, and the underlying claim still true live
(0 `except ImportError` in `memdio/core/encoder.py` today).** C11 sits in a strong position — 10 approvals,
newest 23 minutes before capture — with two bookkeeping gaps: the `+ pointer to c4` in `INDEX:21` has no
anchor inside the named 9-line artifact, and the morning BLOCKED review remains the only unresolved verdict
marker in the C11 field.
