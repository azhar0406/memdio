# P5-C3-EVIDENCE-FACTS-MT-S26 — c3-native-python-byte-parity-final-s24.txt (5,516 B / 73 L / `7dbc44e7`), live (25th pass)

**Capture cutoff: 2026-12-18 01:44:49Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest. Repo `phase5-parity` @ `e1b9066412d4…` (branch/HEAD
re-confirmed at the MM pass minutes ago). **Twenty-fifth full pass** (CB 19:23:23Z, CF 19:52:49Z, CR 20:22:25Z, CU
20:42:32Z, DD 21:07:15Z, DG 21:24:16Z, DR 21:43:01Z, EH 22:08:47Z, FC 22:29:55Z, FX 22:47:46Z, GS 23:05:24Z, HU
23:21:47Z, IO 23:36:19Z, IW 23:47:18Z, JH 23:59:31Z, JP 00:09:38Z, JS 00:12:25Z, KG 00:29:14Z, KL 00:35:09Z, KW
00:44:09Z, LI 00:54:00Z, LO 01:00:43Z, LU 01:15:01Z, MJ 01:38:50Z) — byte-identical at all twenty-five. Today
confirmed in-env as **2026-12-18 (Friday)**; evidence mtime remains 2026-12-17. Session state confirmed via
ctx_resume; no external worktree exists (worktree list holds only the primary dir), so the session-move reminder
printed again in the environment block is a no-op.

## 1. Requested identity — all three claims VERIFIED (25th time)

| Claim | Live at 01:44:49Z | Verdict |
|---|---|---|
| **5,516 B** | `stat -c %s` = **5,516** | **VERIFIED** |
| **73 L** | triple count: `wc -l` = `awk END{NR}` = LF-byte count = **73**, fully terminated | **VERIFIED** |
| sha `7dbc44e7` | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` — HEAD-blob digest printed **identical**, side by side | **VERIFIED** |
| Git | `git show`-typo guard aside, `git show HEAD:<path>` piped to sha256 → blob sha == file sha; one deliberate guard typo (`--porcelain-missing-flag`) failed safely, then the real check `git status --porcelain <path>` → porcelain=[] → tracked, clean, **HEAD-identical** | proven |
| mtime | **2026-12-17 07:52:14Z** — s24 freeze minute, unchanged across twenty-five passes | frozen |

Markers each exactly **1×**: `C3-VERDICT=PASS` (`:73`), `11 passed in 1.29s` (`:68`), `exit code: 0` (`:61`).

## 2. Review state — strict tally static at 17 AP / 17 CR; census busy, none C3

No new C3 verdict since MJ: net holds **17 APPROVED / 17 CHANGES_REQUESTED**, 0 BLOCKED (counted 7× identically at
01:44:49Z) — dead level. Tail (full date): criteria-exact-ae CR 00:02:22 · manifest-entries-ag AP 00:19:14 ·
tail-lines-ai CR 00:28:32 · evidence-exit-lines-ao AP 01:00:37 · **evidence-facts-ap AP 01:22:56 (newest)**. Open
CRs remain three, all report-surface: criteria-exact-ad (23:42:15), criteria-exact-ae (00:02:22), tail-lines-ai
(00:28:32); the withdrawn AN CR stays out; the spaced-`CHANGES REQUESTED` s24-era snapshot file still never matches
the marker regex. Census 01:41:51→cutoff: three reviews landed (`p6-archive-prep-lines-ar`,
`p6-c5-`/`p6-c7-exec-draft-lines-ar` — the AR wave sweeping further P6 surfaces), none P5-C3-scoped. CI-log half
still blocked on criterion 13 (name-checked by c13-ci-run-json-absent-am; X-family reviews circling the gap).

## 3. Verdict

**All three requested facts verify exactly for the twenty-fifth consecutive pass — 5,516 B, 73 fully-terminated
lines, `7dbc44e7…b046ce75` — tracked, porcelain-clean, byte-identical to HEAD, mtime-frozen: 25-for-25 with zero
drift across ~6.2 hours spanning midnight into Friday.** C3 level at 17/17; the three open CRs are report-surface
and the only substantive gap remains the CI evidence (criterion 13).
