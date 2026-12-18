# P5-C2-EVIDENCE-FACTS-LS-S26 — c2-byte-parity-final-s24.txt (7,551 B / 148 L / `b3edf050`), single em dash L1, live (19th pass)

**Capture cutoff: 2026-12-18 01:09:13Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded suite. Repo `phase5-parity` @ `e1b9066412d4…`. **Nineteenth full
pass** (CB 19:16:38Z-era lineage: CB–DL, DW/ED/EY, FR 22:44:55Z, GI 23:00:05Z, HQ 23:19:18Z, IF 23:28:12Z, IQ
23:39:30Z, JM 00:02:28Z) — byte-identical at every one. Today confirmed in-env as **2026-12-18 (Friday)**; evidence
mtime remains 2026-12-17. Session state confirmed via ctx_resume; no external worktree exists (worktree list holds
only the primary dir), so the session-move reminder printed again in the environment block is a no-op.

## 1. Requested identity — all claims VERIFIED (19th time), incl. the new em-dash claim

| Claim | Live at 01:09:13Z | Verdict |
|---|---|---|
| **7,551 B** | `stat -c %s` = **7,551** | **VERIFIED** |
| **148 L** | triple count: `wc -l` = `awk END{NR}` = LF-byte count = **148**, fully terminated | **VERIFIED** |
| sha `b3edf050` | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` — HEAD-blob digest printed **identical**, side by side | **VERIFIED** |
| **single em dash on L1** | `head -1 \| grep -o '—' \| wc -l` = **exactly 1**; L1 = `# CRITERION 2 — RUST BYTE-PARITY TEST (cargo test --locked --test byte_parity) (FINAL …)`; whole-file em-dash count = **1** (the L1 one; no others anywhere) | **VERIFIED** |
| Git | `git show`-typo guards aside, `git show HEAD:<path>` piped to sha256 → blob sha == file sha; real `git status`-typo-free `git status --porcelain`→corrected `git status --porcelain <path>` → porcelain=[] → tracked, clean, **HEAD-identical** | proven |
| mtime | **2026-12-17 07:52:13Z** — unchanged across nineteen passes | frozen |

Markers each exactly **1×**: `C2-VERDICT=PASS`, `72 passed`, `exit code: 0`.

## 2. Review state — strict tally 20 AP / 18 CR; AN and AO waves approve C2

Since JM, five C2 verdicts landed (all recorded with full timestamps): manifest-entries-ag AP 00:07:27 ·
tail-lines-am CR 00:46:34 · **header-check-an AP 00:58:51** · **evidence-exit-lines-ao AP 01:04:15 (newest)**
(plus the AD CR ~00:00Z already counted at JM). Strict net **17/17 → 20 APPROVED / 18 CHANGES_REQUESTED**, 0
BLOCKED (counted 6× identically). Census 01:00:43→cutoff: five files landed (`c2-`/`c6-`/`c15-
evidence-exit-lines-ao`, a `preview-` twin of the c15 review, `low-criteria-14-ad`) — the AO wave sweeping the
criteria, one C2-scoped (the approval). Gaps unchanged: no macOS/matrix leg; CI evidence blocked on criterion 13
(name-checked by the c13-ci-run-json-absent-am review).

## 3. Verdict

**All requested facts verify exactly for the nineteenth consecutive pass — 7,551 B, 148 fully-terminated lines,
`b3edf050…47d757`, and the L1 header carries exactly one em dash (and it is the file's only one) — tracked,
porcelain-clean, byte-identical to HEAD, mtime-frozen: 19-for-19 with zero drift across ~17.5 hours spanning
midnight.** C2 net positive 20/18; open CRs (evidence-command-y, criteria-exact-ad, tail-lines-am) are all
report-surface.
