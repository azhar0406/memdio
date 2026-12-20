# REVIEW — work-p5-c11-conditional-check-s25.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only against the live tree on 2026-12-17. No source, plan or evidence files were edited; this review file is the only write.

## Verified correct (no change needed)

- **Evidence content** (`phase5-results/c11-no-conditional-ecc-grep.txt`): contains exact command `! grep -n 'except ImportError' memdio/core/encoder.py`, grep/bash versions, host OS, UTC `2026-12-16T18:45:09Z`, exit code 0, empty output. Confirmed.
- **Command re-run**: `grep -n 'except ImportError' memdio/core/encoder.py` → exit 1 (no matches); negated → exit 0. Confirmed.
- **Tool versions**: GNU grep 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu). Confirmed.
- **Host OS**: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64. Confirmed via /etc/os-release and uname -r.
- **Commit dfdef82**: message and date `2026-12-17 08:28:07 +0000` match; the file was added in dfdef82 (git log --follow). File is tracked (`git ls-files` returns it).
- **No `except ImportError` clause** really exists in encoder.py; only a comment at line 217 mentions a typed `ImportError`. Flag 2 is correct.
- **Stale list**: INDEX.md stale section lists only `c12-raw-*` files; c11 is not stale. Confirmed.
- **INDEX.md missing-headers**: line 68 does list `c11: No header (untracked)`. The plan reports this accurately.

## Required changes

1. **HEAD is wrong.** Line 3 and the timestamp section say "HEAD 64fae9b". Live HEAD is `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Commit 64fae9b exists but is an older commit ("docs(status): session 13 stop point …"), not HEAD. Correct the HEAD reference (or state that 64fae9b is the provenance HEAD cited by the s24 recheck, not current HEAD).

2. **Evidence-file mtime is wrong.** Line 41 states "File mtime: `2026-12-16 12:49:57`". Actual mtime of `c11-no-conditional-ecc-grep.txt` is `2026-12-16 18:45:20 +0000`. The figure 12:49:57 is `encoder.py`'s mtime (per the s24 recheck, line 176), not the evidence file's. Correct it; note the timestamp 18:45:09Z is consistent with the real mtime.

3. **"Working tree clean" claim is false.** Lines 22–23 say "Working tree clean → committed" and that `?? phase5-results/c11-no-conditional-ecc-grep.txt` "appears only as untracked in some views … overall clean". Live `git status --porcelain` shows ` M status.md` plus many untracked `plans/…` files, so the tree is NOT clean; and the c11 file is tracked with no status entry (never `??`). Restate: the c11 file itself is committed/clean, while the overall working tree is dirty.

4. **Mis-cited INDEX.md disposition.** Flag 3 (line 66) says c11 is "marked 'Present but needs redo/header'". INDEX.md's "Present but needs redo/header" section (line 51) lists c2, c9, c10, c15 — not c11. c11 appears only in the "Missing headers" list (line 68), while row 11 in the table says `PRESENT` with empty notes. Correct the claim to match INDEX.md exactly (and note the internal inconsistency in INDEX.md).

5. **Wrong section for the §6 citation.** Line 56 attributes "C11 full criterion — still CONDITIONAL / UNVERIFIED …" to §6 of `work-p5-c10-c11-status-recheck-s24.md`. That sentence is in §5 "Remaining open item" (line 186). §6 (Verdict) says "No status drift detected …". Fix the section citation. (The §1 quote on line 55 matches §1 lines 19–21 correctly.)

6. **Header-completeness wording.** The plan says the header block is "incomplete/absent". The evidence file actually contains tool version, host OS, UTC timestamp, exact command, and exit code; only the working directory is absent (working dir is implied by "run from /home/node/work/memdio" text, so it is arguably present too). INDEX.md's "No header" is itself inaccurate. State precisely what is missing rather than "absent".

## Minor

- Line 44 attributes the c11 entry to "§Evidence headers present"; the c11 entry is under the "Missing headers" sub-list that follows that section. Acceptable but could be phrased more precisely.
