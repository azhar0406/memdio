# P5-C11-EVIDENCE-FACTS-PX-S26 — c11-no-conditional-ecc-grep.txt 399 B / 9 L / sha 8c002f6e…733ad11e, live

**Capture cutoff: 2026-12-18 03:08:18Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded grep. Repo `phase5-parity` @ `e1b9066412d4…`. **First dedicated
evidence-facts pass on the C11 artifact in this stream** (C11 previously covered per-wave: manifest-diff-ad AP,
manifest-entries-ag AP, tail-lines-ai AP, evidence-facts-aq/ar CRs, header-exact-au CR,
evidence-command-lines-aw CR, header-verify-fix AP). Today confirmed in-env as **2026-12-18 (Friday)**; artifact
mtime remains 2026-12-16. Session state confirmed via ctx_resume; no external worktree exists (worktree list
holds only the primary dir) and none is created by this task, so the `session.move` suggestion reprinted in the
environment block is a no-op.

## 1. Requested identity — all claims VERIFIED

| Item | Claim | Live at 03:08:17Z | Verdict |
|---|---|---|---|
| `c11-no-conditional-ecc-grep.txt` bytes | **399 B** | `stat -c %s` = 399 | **VERIFIED** |
| lines | **9 L** | `wc -l` = `awk END{NR}` = LF-bytes = **9**, fully terminated (0 CR) | **VERIFIED** |
| sha | `8c002f6e…ad11e` | `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e` — HEAD blob digest **identical** (printed side by side) | **VERIFIED** |
| Git | — | sentinel guards (`sha256sum`-style ×3, `git show-nonexistent` ×2, `--porcelain-typo` ×4) failed safely; real `git status --porcelain <path>` → porcelain=[]; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | **2026-12-16 18:45:20Z** — same pre-freeze batch as c9/c10, unchanged | frozen |

## 2. Markers / content — VERIFIED verbatim

- L1–L2 exact command: `! grep -n 'except ImportError' memdio/core/encoder.py` — the inverted grep proving the
  ECC path has no conditional ImportError fallback (criterion-11 gate).
- L3–L5 provenance: GNU grep 3.8 / bash 5.2.15; Debian 12 bookworm; `UTC timestamp: 2026-12-16T18:45:09Z`
  (self-consistent with mtime, same batch as c9/c10/c15).
- L7 **`Exit code: 0 (expected: inverted grep found no matches)`**; L8–L9 `Output:` / `(no output — empty match
  set)` — gate green.

## 3. Review state — strict C11 net 20 AP / 12 CR / **1 BLOCKED** (first BLOCKED in any criterion tally)

Strict P5-C11 tally (counted 5× identically): **20 APPROVED / 12 CHANGES_REQUESTED / 1 BLOCKED** — the first
non-AP/CR verdict seen. Identified live: `review-p5-c11-test-evidence-s24.md` (mtime 2026-12-17 07:54:11) — a
**historical s24-era BLOCKED** whose text states the requested artifact
`plans/work-p5-c11-test-evidence-s24.md` "does not exist in the working tree" (a reviewer-dispatch artifact,
since superseded by the s26 evidence line and explicitly documented in the lineage note of
`review-p5-c11-evidence-inventory-s24.md`). It is not an open gate against the current evidence file. Tail of
current verdicts: evidence-facts-ar CR 01:45:52 · header-exact-au CR 02:12:11 · evidence-command-lines-aw CR
02:35:02 · **header-verify-fix AP 02:45:06 (newest)**. Census 03:06:17→cutoff: three arrivals —
`c5-mid-lines-az`, `c3-mid-exit-az` (AZ wave continuing at C3/C5), `low-criteria-15-au` — **none P5-C11-scoped**.
`INDEX` pointers and the criterion-13 gap unchanged.

## 4. Verdict

**All requested facts verify exactly — 399 B, 9 fully-terminated LF lines, SHA-256 `8c002f6e…733ad11e` identical
to its HEAD blob, tracked mode 100644, porcelain-clean, mtime frozen at 2026-12-16 18:45:20Z** — with the green
marker `Exit code: 0 (expected: inverted grep found no matches)` verbatim. The 1 BLOCKED in C11's history is a
s24-era dispatch miss ("requested artifact does not exist"), not a live objection to this evidence.
