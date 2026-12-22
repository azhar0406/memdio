# P5-C9-EVIDENCE-FACTS-PO-S26 — c9-no-tolerance-grep.txt 720 B / 13 L / sha a3e5cb74…4d09e1d, live

**Capture cutoff: 2026-12-18 03:03:29Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded grep. Repo `phase5-parity` @ `e1b9066412d4…`. **First dedicated
evidence-facts pass on the C9 artifact in this stream** (C9 previously covered per-wave: criteria-exact AD/AD,
manifest-entries-ag, header-lines-ah, header-check-an, header-exact-au, evidence-command-lines-aw,
tail-exact-ay — mostly APPROVED). Today confirmed in-env as **2026-12-18 (Friday)**; artifact mtime remains
2026-12-16. Session state confirmed via ctx_resume; no external worktree exists (worktree list holds only the
primary dir) and none is created by this task, so the `session.move` suggestion reprinted in the environment block
is a no-op.

## 1. Requested identity — all claims VERIFIED

| Item | Claim | Live at 03:03:28Z | Verdict |
|---|---|---|---|
| `c9-no-tolerance-grep.txt` bytes | **720 B** | `stat -c %s` = 720 | **VERIFIED** |
| lines | **13 L** | `wc -l` = `awk END{NR}` = LF-bytes = **13**, fully terminated (0 CR) | **VERIFIED** |
| sha | `a3e5cb74…e1d` | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` — full tail `…a4d09e1d`, HEAD blob digest **identical** (printed side by side) | **VERIFIED** |
| Git | — | sentinel guards (`sha256sum`/`sha256sum-guard` ×4, `git show-nonexistent`, `--porcelain-typo` ×4) failed safely; real `git status --porcelain <path>` → porcelain=[]; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | **2026-12-16 18:45:20Z** — same pre-freeze batch as c10, unchanged | frozen |

## 2. Markers / content — VERIFIED verbatim

- L1–L2 exact command: `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py
  tests/test_codec_parity_ma…` — the inverted tolerance-leak gate (matches the harness-verify finding that no
  tolerance assertions exist).
- L7–L9 scope statement: verbatim criterion-9 file set per `plans/phase5-exit-criteria.md` + the supervisor
  decision in `decisions.md` (2026-12-13); `tests/test_rust_dsp_cross_language.py` **explicitly out of scope**.
- L3–L5 provenance: GNU grep 3.8 / bash 5.2.15; Debian 12 bookworm; `UTC timestamp: 2026-12-16T18:45:09Z`.
- L11 **`Exit code: 0 (expected: inverted grep found no matches)`**; L12–L13 `Output:` / `(no output — empty
  match set)` — zero tolerance constructs in scope.

## 3. Review state — strict C9 net 20 AP / 12 CR; AY approved C9 seconds before capture; AZ wave starts at c1/c2

Strict P5-C9 tally (counted 5× identically): **20 APPROVED / 12 CHANGES_REQUESTED**, 0 BLOCKED. Tail:
header-check-an AP 00:54:28 · header-exact-au AP 02:14:58 · evidence-command-lines-aw AP 02:42:55 ·
**tail-exact-ay AP 03:03:00 (newest — landed 28 s before this capture)**. The AY/AW families APPROVE c9 (simple
grep evidence), same as c7. Census 03:00:38→cutoff: `c9-tail-exact-ay` (counted) plus **`c1-evidence-check-az`
and `c2-mid-tail-az` — a new AZ wave starting at C1/C2**, the first AZ-family arrivals; expected to be the same
report-surface family. `INDEX` pointers and the criterion-13 gap unchanged.

## 4. Verdict

**All requested facts verify exactly — 720 B, 13 fully-terminated LF lines, SHA-256 `a3e5cb74…a4d09e1d` identical
to its HEAD blob, tracked mode 100644, porcelain-clean, mtime frozen at 2026-12-16 18:45:20Z** — with the green
marker `Exit code: 0 (expected: inverted grep found no matches)` verbatim and an explicit out-of-scope note that
matches how the harness-verify document treats the same file. C9 (20/12) is now approved by every review family
that has looked at it.
