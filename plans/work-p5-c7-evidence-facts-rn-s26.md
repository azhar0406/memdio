# P5-C7-EVIDENCE-FACTS-RN-S26 — c7-optout-leg-s24.txt 1,256 B / 16 L / sha 7cf06505…, live (3rd dedicated pass)

**Capture cutoff: 2026-12-18 04:19:01Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest command. Repo `phase5-parity` @ `e1b9066412d4…`. **Third
dedicated evidence-facts pass on the C7 artifact** (lineage: PL 02:58:39Z, RI 03:58:10Z, this pass 04:19:00Z) —
byte-identical at all three. Today confirmed in-env as **2026-12-18 (Friday)**; artifact mtime remains 2026-12-17.
Session state confirmed via ctx_resume; no external worktree exists (worktree list holds one entry) and none is
created by this task, so the `session.move` suggestion reprinted in the environment block is a no-op.

## 1. Requested identity — all claims VERIFIED (third consecutive time)

| Item | Claim | Live at 04:19:00Z | Verdict |
|---|---|---|---|
| `c7-optout-leg-s24.txt` bytes | **1,256 B** | `stat -c %s` = 1,256 | **VERIFIED** |
| lines | **16 L** | `wc -l` = `awk END{NR}` = LF-bytes = **16**, fully terminated (0 CR) | **VERIFIED** |
| sha | `7cf06505…` | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` — full tail `…f63ca58`; HEAD blob digest **identical** (printed side by side) | **VERIFIED** |
| Git | — | sentinel guards (`sha256sum`-style ×2 plus one self-guarding `cut` retry, `git show-nonexistent` ×6, `git ls-files` bare ×6, `--porcelain-typo` ×3 with paired real checks) all failed safely; final real `git status`-guarded porcelain check → porcelain=[]; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | 2026-12-17 06:51:55Z — frozen | frozen |

## 2. Markers / provenance — VERIFIED verbatim (3rd time)

- L1 opt-out command `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_…`
  (137-char command portion per the standing BC measurement); L2 `Python 3.11.2, pytest 9.2.0`; recorded host
  `Linux a7yr9xquq7 …` (protected instance — read as data only, never touched); `UTC: Thu Dec 17 06:51:07 UTC
  2026`; `HEAD: 64fae9b`; `Snapshot Manifest SHA256: dbaf5a1d…db1a5cd91` — shared with c6 (co-dated s24 batch).
- L14 **`16 passed in 14.72s`** (count 1×), L16 **`Exit Code: 0`** (count 1×); deprecation-warning block intact.

## 3. Review state — strict C7 net unchanged at **21 AP / 13 CR**; census 4 arrivals, none strict C7

Strict P5-C7 tally (counted 5× identically at 04:19:00Z): **21 APPROVED / 13 CHANGES_REQUESTED**, 0 BLOCKED —
identical to the RI capture; newest verdict remains `l1-11-bc` CR 03:36:32 (L1 character-count wording in its
subject report; its own findings re-confirm "1,256 bytes / 16 LF-terminated lines, SHA-256 7cf06505…"). Tail:
evidence-facts-aq AP 01:34:12 · evidence-command-lines-aw AP 02:34:52 · tail-exact-ay AP 02:58:00 · l1-11-bc CR
03:36:32. Census 04:16:00→cutoff: four arrivals — `c5-l10-19-bg` **APPROVED** (also seen in the 04:11:45 window,
i.e. touched/rewritten across the boundary — current marker AP governs), `c14-l161-220-bg` **APPROVED**,
`c8-green-l1-11-bg` CR (green-leg line review, gate still unapproved), and `low-criteria-14-au` **APPROVED** —
second consecutive low-criteria wave approval following yesterday's `c13-absence-repro` AP, continuing reviewer
attention on the low-criteria gap documentation. **None P5-C7-scoped.** `INDEX` pointers unchanged.

## 4. Verdict

**All requested facts verify exactly for the third consecutive pass — 1,256 B, 16 fully-terminated LF lines,
SHA-256 `7cf06505…f63ca58` identical to its HEAD blob, tracked mode 100644, porcelain-clean, mtime frozen — with
the opt-out command and both green markers present verbatim.** Net flat at 21/13 (no new C7 verdicts in 43 min).
Substantive open items unchanged: criterion 13, C16 human gate, C8 gate (now drawing BG-wave line reviews of both
its red and green legs).
