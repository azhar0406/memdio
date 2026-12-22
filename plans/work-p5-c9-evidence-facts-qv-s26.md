# P5-C9-EVIDENCE-FACTS-QV-S26 — c9-no-tolerance-grep.txt 720 B / 13 L / sha a3e5cb74…, live (2nd pass)

**Capture cutoff: 2026-12-18 03:31:06Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded inverted grep. Repo `phase5-parity` @ `e1b9066412d4…`. **Second
dedicated evidence-facts pass on the C9 artifact** (first: PO at 03:03:29Z, same stream) — byte-identical at both.
Today confirmed in-env as **2026-12-18 (Friday)**; artifact mtime remains 2026-12-16. Session state confirmed via
ctx_resume; no external worktree exists (worktree list holds only the primary dir) and none is created by this
task, so the `session.move` suggestion reprinted in the environment block is a no-op.

## 1. Requested identity — all claims VERIFIED (second consecutive time)

| Item | Claim | Live at 03:31:05Z | Verdict |
|---|---|---|---|
| `c9-no-tolerance-grep.txt` bytes | **720 B** | `stat -c %s` = 720 | **VERIFIED** |
| lines | **13 L** | `wc -l` = `awk END{NR}` = LF-bytes = **13**, fully terminated (0 CR) | **VERIFIED** |
| sha | `a3e5cb74…` | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` — full tail `…a4d09e1d`; HEAD blob digest **identical** (printed side by side) | **VERIFIED** |
| Git | — | sentinel guards (`sha256sum`-style ×3, `git show-nonexistent`, `--porcelain-typo`) failed safely; real `git status --porcelain <path>` → porcelain=[]; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | **2026-12-16 18:45:20Z** — pre-freeze batch (same run as c10/c11), frozen | frozen |

## 2. Markers / content — VERIFIED verbatim (2nd time)

- L1–L2 exact command: `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py
  tests/test_codec_parity_ma…` — inverted tolerance-leak gate (matches the harness-verify finding that no
  tolerance assertions exist in the parity suite).
- L7–L9 scope statement present verbatim: `Scope: verbatim criterion-9 file set per plans/phase5-exit-criteria.md
  and the` … `is out of scope and was not scanned.` — `tests/test_rust_dsp_cross_language.py` explicitly excluded
  per the supervisor decision in `decisions.md` (2026-12-13).
- L11 **`Exit code: 0 (expected: inverted grep found no matches)`** (count **1×**); L13 `(no output — empty match
  set)` — zero tolerance constructs in the criterion-9 file set.

## 3. Review state — strict C9 net static at 20 AP / 12 CR; census single arrival, none strict C9

Strict P5-C9 tally (counted 6× identically at 03:31:05Z): **20 APPROVED / 12 CHANGES_REQUESTED**, 0 BLOCKED —
unchanged since PO. Tail: header-check-an AP 00:54:28 · header-exact-au AP 02:14:58 · evidence-command-lines-aw AP
02:42:55 · **tail-exact-ay AP 03:03:00 (newest)** — every review family that has examined this simple grep record
has approved it; the 12 CRs sit on report wording, never the file. Census 03:29:35→cutoff: **one arrival** —
`review-work-p5-c15-l25-41-bb` (the BB wave moving from C5 to C15 L25–41) — **none P5-C9-scoped**. `INDEX` pointers
and the criterion-13 CI gap unchanged.

## 4. Verdict

**All requested facts verify exactly for the second consecutive pass — 720 B, 13 fully-terminated LF lines,
SHA-256 `a3e5cb74…a4d09e1d` identical to its HEAD blob, tracked mode 100644, porcelain-clean, mtime frozen at
2026-12-16 18:45:20Z — with the green marker `Exit code: 0 (expected: inverted grep found no matches)` and the
out-of-scope note present verbatim.** Strict net steady 20/12; C9 remains the criterion with universal reviewer
approval of the evidence itself. Substantive open items unchanged: criterion 13, C16 human gate, C8 gate.
