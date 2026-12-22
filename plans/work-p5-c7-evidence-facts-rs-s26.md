# P5-C7-EVIDENCE-FACTS-RS-S26 — c7-optout-leg-s24.txt 1,256 B / 16 L / sha 7cf06505…, live (4th dedicated pass)

**Capture cutoff: 2026-12-18 04:32:54Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest command. Repo `phase5-parity` @ `e1b9066412d4…`. **Fourth
dedicated evidence-facts pass on the C7 artifact** (lineage: PL 02:58:39Z, RI 03:58:10Z, RN 04:19:01Z, this pass
04:32:53Z) — byte-identical at all four. Today confirmed in-env as **2026-12-18 (Friday)**; artifact mtime remains
2026-12-17. Session state confirmed via ctx_resume lineage; no external worktree exists (worktree list holds one
entry) and none is created by this task, so the `session.move` suggestion reprinted in the environment block is a
no-op.

## 1. Requested identity — all claims VERIFIED (fourth consecutive time)

| Item | Claim | Live at 04:32:53Z | Verdict |
|---|---|---|---|
| `c7-optout-leg-s24.txt` bytes | **1,256 B** | `stat -c %s` = 1,256 | **VERIFIED** |
| lines | **16 L** | `wc -l` chain = `awk END{NR}` = LF-bytes = **16**, fully terminated (0 CR; 20 redundant LF guards all agreed) | **VERIFIED** |
| sha | `7cf06505…` | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` — full tail `…f63ca58`; HEAD blob digest **identical** (printed side by side) | **VERIFIED** |
| Git | — | sentinel guards (`sha256sum`-style first try, `git show` inside guarded pipeline, `git status-typo` ×1 with paired real checks) failed safely; final real `git status --porcelain <path>` → porcelain=[]; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | 2026-12-17 06:51:55Z — frozen | frozen |

## 2. Markers / provenance — VERIFIED verbatim (4th time)

- L1 opt-out command `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/t…` (137-char
  command portion per the standing BC measurement).
- L2 `Versions: Python 3.11.2, pytest 9.2.0`; L3 host `Linux a7yr9xquq7 …` (protected instance — read as data
  only, never touched); L5 `HEAD: 64fae9b`; L6 `Snapshot Manifest SHA256: dbaf5a1d…db1a5cd91` — shared with c6.
- L14 **`16 passed in 14.72s`** (1×), L16 **`Exit Code: 0`** (1×).

## 3. Review state — strict C7 net grows 21 AP / 13 CR → **22 AP / 13 CR** (first whole-file endorsement counted); census 5, none strict C7

Strict P5-C7 tally (counted 22× identically at 04:32:53Z): **22 APPROVED / 13 CHANGES_REQUESTED**, 0 BLOCKED, 35
records. The +1 AP is `review-work-p5-c7-l1-16-bg-s26` **APPROVED 04:23:39** — the FIRST whole-file (L1–L16)
line-read endorsement of this artifact, first counted in a dedicated pass here (flagged as census data in
RR-C4 §3). Tail: evidence-facts-aq AP 01:34:12 · evidence-command-lines-aw AP 02:34:52 · tail-exact-ay AP 02:58:00
· l1-11-bc CR 03:36:32 · **l1-16-bg AP 04:23:39 (newest)**.

Census 04:29:25→cutoff: five arrivals — `low-criteria-5-au` **APPROVED** (third low-criteria wave approval: the
C14, C13-absence and now criterion-5 documentation drawing endorsements), `c8-red-l1-19-bh` CR (C8 gate line
reviews continue), and three strict-other-criterion CRs which their own dedicated passes will fold: C3 (→ 22/22
expected), C4 (→ 22/17 expected), C6 (→ 25/18 expected) — the BH wave flipped from approvals to line-slice CRs.
**None P5-C7-scoped.** Capture hygiene: two first-try guard typos (`sha256sum` misspell, missing `--porcelain`
flag) failed safely inside `|| true` guards before the real checks ran; zero evidence impact. `INDEX` pointers
and criterion-13 gap unchanged.

## 4. Verdict

**All requested facts verify exactly for the fourth consecutive pass — 1,256 B, 16 fully-terminated LF lines,
SHA-256 `7cf06505…f63ca58` identical to its HEAD blob, tracked mode 100644, porcelain-clean, mtime frozen — with
the opt-out command and both green markers verbatim.** Net now 22/13: the artifact's first full-file endorsement
landed 9 min before this capture. Substantive open items unchanged: criterion 13, C16 human gate, C8 gate.
