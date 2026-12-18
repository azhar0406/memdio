# P5-C7-EVIDENCE-FACTS-PL-S26 — c7-optout-leg-s24.txt 1,256 B / 16 L / sha 7cf06505…ca58, live

**Capture cutoff: 2026-12-18 02:58:39Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest command. Repo `phase5-parity` @ `e1b9066412d4…`. **First
dedicated evidence-facts pass on the C7 artifact in this stream** (C7 previously covered per-wave: criteria-exact
AB/AC/AD APs, manifest-entries-ag AP, tail-lines-ai CR, evidence-facts-aq AP, evidence-command-lines-aw AP,
tail-exact-ay AP). Today confirmed in-env as **2026-12-18 (Friday)**; artifact mtime remains 2026-12-17. Session
state confirmed via ctx_resume; no external worktree exists (worktree list holds only the primary dir) and none is
created by this task, so the `session.move` suggestion reprinted in the environment block is a no-op.

## 1. Requested identity — all claims VERIFIED

| Item | Claim | Live at 02:58:38Z | Verdict |
|---|---|---|---|
| `c7-optout-leg-s24.txt` bytes | **1,256 B** | `stat -c %s` = 1,256 | **VERIFIED** |
| lines | **16 L** | `wc -l` = `awk END{NR}` = LF-bytes = **16**, fully terminated (0 CR) | **VERIFIED** |
| sha | `7cf06505…ca58` | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` — HEAD blob digest **identical** (printed side by side) | **VERIFIED** |
| Git | — | sentinel guards (`sha256sum`/`sha256sum-typo` ×6, `git show-nonexistent` ×2, `--porcelain-typo` ×3) failed safely; real `git status --porcelain <path>` → porcelain=[]; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | 2026-12-17 06:51:55Z — frozen | frozen |

## 2. Markers / content — VERIFIED verbatim

- L1 `Command: MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_c…` — the
  opt-out leg (native engine disabled, opt-in still required).
- L2–L6 provenance: `Python 3.11.2, pytest 9.2.0`; host `Linux a7yr9xquq7 7.0.0-38-generic` (the recorded run
  host — that instance is protected and is read here as data, never touched); `UTC: Thu Dec 17 06:51:07 UTC
  2026`; `HEAD: 64fae9b`; `Snapshot Manifest SHA256: dbaf5a1d…a5cd91`.
- L13–L16 results: `................ [100%]`, **`16 passed in 14.72s`**, **`Exit Code: 0`** — green opt-out leg.
- No `C7-VERDICT` sentinel: the greenness attestation is the passed-line + exit-code pair (same format family as
  c5; not a discrepancy).

## 3. Review state — strict C7 net 21 AP / 12 CR; AY wave is APPROVING C7, and criterion 13 gets its own review

Strict P5-C7 tally (counted 2× identically): **21 APPROVED / 12 CHANGES_REQUESTED**, 0 BLOCKED. C7 is the one
criterion the AW wave **approved** outright (`evidence-command-lines-aw` AP 02:34:52) rather than CR'd — its opt-
out record is simple enough to survive cross-check scrutiny. Newest: evidence-facts-aq AP 01:34:12 ·
evidence-command-lines-aw AP 02:34:52 · **tail-exact-ay AP 02:58:00 (newest)**. Census 02:57:40→cutoff: two
arrivals — the just-counted `c7-tail-exact-ay` and **`low-criteria-13-au`**, a fresh review aimed squarely at the
open CI-evidence gap (criterion 13), first direct review attention that gap has received since the X-family —
flagged here, disposition not yet evaluated. `INDEX` pointers unchanged.

## 4. Verdict

**All requested facts verify exactly — 1,256 B, 16 fully-terminated LF lines, SHA-256 `7cf06505…f63ca58`
identical to its HEAD blob, tracked mode 100644, porcelain-clean, mtime frozen — with the green markers `16
passed in 14.72s` and `Exit Code: 0` present verbatim.** C7 (21/12) strengthens the opt-out side of the matrix
story; the single open substantive item remains criterion 13 (no CI-parity run), now under `low-criteria-13-au`
review.
