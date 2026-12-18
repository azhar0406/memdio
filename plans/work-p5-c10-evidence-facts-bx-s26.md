# P5-C10-EVIDENCE-FACTS-BX-S26 — c10-no-pymc-grep.txt (447 B / 9 L / `311b…`), live

**Capture cutoff: 2026-12-17 19:09:06Z** (identity at 19:09:05Z; live corroboration below). Read-only: only this
file written; no source/plan/evidence edit, no Git mutation, no benchmark. The recorded pipeline was **not**
re-executed as evidence; the corroboration line below is a fresh read-only observation, like the C11/C15 passes.
Repo `phase5-parity` @ `e1b9066412d4…`.

## 1. Requested identity — verified exactly

`phase5-results/c10-no-pymc-grep.txt`:

| Claim | Live at 19:09:05Z | Verdict |
|---|---|---|
| 447 B | `stat -c %s` = **447** | **VERIFIED** |
| 9 L | `wc -l` = `awk END{NR}` = **9**, fully newline-terminated | **VERIFIED** |
| sha `311b` | `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` (64-hex) | **VERIFIED** |
| Git | `git ls-files` 1 path; `git status --porcelain` empty; `git show HEAD:<path> \| sha256sum` = same sha | tracked, clean, HEAD-identical |
| mtime | **2026-12-16 18:45:20Z** — the same frozen batch as c11/c15 (same second, yesterday) | frozen |

## 2. Content, verbatim by line (`cat -A`, 9/9)

`:1` `Exact command (run from /home/node/work/memdio):` → `:2` `! grep -rn '_PyMC' tests/test_*parity*.py
tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` — inverted grep with a documented DSP carve-out;
`:3` tool versions (GNU grep 3.8; bash 5.2.15) · `:4` host (Debian 12, Linux 7.0.0-38-generic x86_64) ·
`:5` `UTC timestamp: 2026-12-16T18:45:09Z` · `:6` blank · `:7` **`Exit code: 0 (expected: inverted grep found no
matches)`** · `:8` `Output:` · `:9` `(no output — empty match set)` (UTF-8 em dash). **Live corroboration:
re-running the exact pipeline read-only at 19:10Z gives rc=0** — the no-`_PyMC`-authority claim still holds
across the same target set today.

## 3. INDEX row 10 and review state

* `INDEX.md:20` row 10: `**PRESENT, INCOMPLETE HEADER** | Untracked; has command, empty output, exit 0. Missing
  tool version/host/UTC header…` — **both governing descriptors false live**: the header the row demands is at
  `:3–5`, and the file is tracked with its content in HEAD. This is the exact same defect as `:25` (c15) — now
  documented false at this capture — making the stale-INDEX family: `:20` and `:25` (false "Untracked/INCOMPLETE"),
  `:11`/`:12` (missing newer artifacts), `:22` (stale BLOCKED clause), `:26`-vs-`:50` (contradiction).
* 20 C10-scoped reviews: **8 APPROVED / 12 CHANGES_REQUESTED**, 0 BLOCKED. Tail (UTC): 16:59:42 AP header-verify ·
  17:19:32 CR exit-facts · 17:35:31 AP claims · 18:33:09 CR proof-check · 18:40:39 AP ev-c10-identity ·
  **19:02:10 APPROVED `review-work-p5-c10-final-approval-s26.md` (2,375 B) — newest C10 verdict, 7.5 minutes
  before capture.** Census 19:07:36→cutoff: empty.

## 4. Verdict

**All three requested facts verify exactly at 19:09:05Z — 447 B, 9 terminated lines, `311b2b00…e07a4c` —
tracked, porcelain-clean and HEAD-identical, with the inverted-grep exit record and empty-match-set line intact,
and the underlying no-`_PyMC` claim still true live (rc=0 on a read-only re-run of the exact pipeline).** C10
closes the session's evidence-verification sweep in a strong position: an APPROVED final-approval review minutes
old. Its one true defect is `INDEX:20` itself — "INCOMPLETE HEADER / Untracked" are demonstrably false, and the
row should be rewritten alongside the identical `:25` fix.
