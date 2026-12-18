# P5-C7-EVIDENCE-FACTS-RI-S26 — c7-optout-leg-s24.txt 1,256 B / 16 L / sha 7cf06505…, live (2nd pass)

**Capture cutoff: 2026-12-18 03:58:10Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest command. Repo `phase5-parity` @ `e1b9066412d4…`. **Second
dedicated evidence-facts pass on the C7 artifact** (first: PL at 02:58:39Z, same stream) — byte-identical at both.
Today confirmed in-env as **2026-12-18 (Friday)**; artifact mtime remains 2026-12-17. Session state confirmed via
ctx_resume; no external worktree exists (worktree list holds one entry) and none is created by this task, so the
worktree/session-move suggestion reprinted in the environment block is a no-op.

## 1. Requested identity — all claims VERIFIED (second consecutive time)

| Item | Claim | Live at 03:57:37Z | Verdict |
|---|---|---|---|
| `c7-optout-leg-s24.txt` bytes | **1,256 B** | `stat -c %s` = 1,256 | **VERIFIED** |
| lines | **16 L** | `wc -l` = `awk END{NR}` = LF-bytes = **16**, fully terminated (0 CR) | **VERIFIED** |
| sha | `7cf06505…` | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` — full tail `…f63ca58`; HEAD blob digest **identical** (printed side by side) | **VERIFIED** |
| Git | — | sentinel guards (`sha256sum`-style typos ×2, `git show-nonexistent`, `--porcelain-typo` ×2 with paired real checks between) failed safely; final real `git status --porcelain <path>` → porcelain=[]; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | 2026-12-17 06:51:55Z — frozen | frozen |

## 2. Markers / provenance — VERIFIED verbatim (2nd time)

- L1 opt-out command: `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_…`
  (BC line-review independently measures the command portion at 137 chars; quoted rows match live source exactly).
- Provenance L2–L6: `Python 3.11.2, pytest 9.2.0`; recorded host `Linux a7yr9xquq7 …` (the protected instance —
  read here as data only, never touched); `UTC: Thu Dec 17 06:51:07 UTC 2026`; `HEAD: 64fae9b`; `Snapshot Manifest
  SHA256: dbaf5a1d…db1a5cd91` — same manifest digest as c6 (co-dated s24 batch).
- Results L14 **`16 passed in 14.72s`** (count 1×), L16 **`Exit Code: 0`** (count 1×); pytest_asyncio deprecation
  warning block L9–L12 present as recorded.

## 3. Review state — strict C7 net slips 21 AP / 12 CR → **21 AP / 13 CR**; census 2 arrivals (incl. first C13 approval)

Strict P5-C7 tally (counted 20× identically at 03:57:37Z): **21 APPROVED / 13 CHANGES_REQUESTED**, 0 BLOCKED. The
13th CR is `review-work-p5-c7-l1-11-bc-s26.md` (**03:36:32Z**, first counted here) whose sole point corrects an
*L1 character-count wording* in the reviewed report while affirming "1,256 bytes / 16 LF-terminated lines, SHA-256
7cf06505…" and "quoted L1–L11 rows match the live source exactly". Tail: tail-lines-ai CR 00:37:44 ·
evidence-facts-aq AP 01:34:12 · evidence-command-lines-aw AP 02:34:52 · tail-exact-ay AP 02:58:00 ·
**l1-11-bc CR 03:36:32 (newest)**. Census 03:57:01→cutoff: two arrivals —
`review-work-p5-c13-evidence-absence-repro-aq` **APPROVED**, the first review verdict to engage the criterion-13
evidence-*absence* story and endorse its reproduction (milestone for the CI-gap documentation, disposition of the
gap itself unchanged), and `c14-l61-100-bd` CR — **none P5-C7-scoped**. `INDEX` pointers unchanged.

## 4. Verdict

**All requested facts verify exactly for the second consecutive pass — 1,256 B, 16 fully-terminated LF lines,
SHA-256 `7cf06505…f63ca58` identical to its HEAD blob, tracked mode 100644, porcelain-clean, mtime frozen — with
the green markers (`16 passed in 14.72s`, `Exit Code: 0`) and the opt-out command present verbatim.** Net 21/13;
the one new CR re-confirms the artifact. Substantive open items unchanged: criterion 13 (now drawing approvals on
its *absence* documentation), C16 human gate, C8 gate.
