# P5-C3-EVIDENCE-FACTS-IO-S26 — c3-native-python-byte-parity-final-s24.txt (5,516 B / 73 L / `7dbc44e7`), live (13th pass)

**Capture cutoff: 2026-12-17 23:36:19Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest. Repo `phase5-parity` @ `e1b9066412d4…`. **Thirteenth full
pass** (CB 19:23:23Z, CF 19:52:49Z, CR 20:22:25Z, CU 20:42:32Z, DD 21:07:15Z, DG 21:24:16Z, DR 21:43:01Z, EH
22:08:47Z, FC 22:29:55Z, FX 22:47:46Z, GS 23:05:24Z, HU 23:21:47Z) — byte-identical at all thirteen. Session state
confirmed via ctx_resume; no external worktree exists (worktree list holds only the primary dir), so the
session-move reminder is a no-op.

## 1. Requested identity — all three claims VERIFIED (13th time)

| Claim | Live at 23:36:17Z | Verdict |
|---|---|---|
| **5,516 B** | `stat -c %s` = **5,516** | **VERIFIED** |
| **73 L** | triple count: `wc -l` = `awk END{NR}` = LF-byte count = **73**, fully terminated | **VERIFIED** |
| sha `7dbc44e7` | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` — HEAD-blob digest printed **identical**, side by side | **VERIFIED** |
| Git | `git show HEAD:<path>` piped to sha256 → blob sha == file sha (print-pipe guards noted; final unguarded digests match verbatim); `git status`-typo guard noted, real check porcelain=[] → tracked, clean, **HEAD-identical** | proven |
| mtime | **2026-12-17 07:52:14Z** — s24 freeze minute, unchanged across thirteen passes | frozen |

Markers each exactly **1×**: `C3-VERDICT=PASS` (`:73`), `11 passed in 1.29s` (`:68`), `exit code: 0` (`:61`).

## 2. Review state — strict tally 14 AP / 14 CR: the AB wave CRs then re-approves C3

Since HU, two P5-C3 reviews landed: **23:23:23 CHANGES_REQUESTED `criteria-exact-ab`** (AB wave) and **23:35:03
APPROVED `manifest-diff-ab`** (re-review restoring the level). Strict net **13/13 → 14 APPROVED / 14
CHANGES_REQUESTED**, 0 BLOCKED (counted 38× identically). Tail: criteria-exact-aa AP 23:11:41 · criteria-exact-ab
CR 23:23:23 · **manifest-diff-ab AP 23:35:03 (newest)**. Census 23:32:55→cutoff: three reviews landed
(`c3-manifest-diff-ab` — the approval above — `c15-criteria-exact-ac`, `c6-criteria-exact-ab`). `INDEX:13` blessed
rewrite still unapplied; CI-log half blocked on criterion 13.

## 3. Verdict

**All three requested facts verify exactly for the thirteenth consecutive pass — 5,516 B, 73 fully-terminated
lines, `7dbc44e7…b046ce75` — tracked, porcelain-clean, byte-identical to HEAD, mtime-frozen: 13-for-13 with zero
drift across ~4.2 hours.** C3 sits level at 14/14; the AB CR was immediately answered by the manifest-diff AB
approval. Open items stay documentary (INDEX:13 rewrite) plus the CI-evidence gap outside local control.
