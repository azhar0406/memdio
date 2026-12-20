# P5-C10-EVIDENCE-FACTS-RM-S26 — c10-no-pymc-grep.txt 447 B / 9 L / sha 311b2b00…, live (1st dedicated pass)

**Capture cutoff: 2026-12-18 04:11:45Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded inverted grep. Repo `phase5-parity` @ `e1b9066412d4…`. **First
dedicated evidence-facts pass on the C10 artifact** (previously covered per-wave and in the PN census pass at
03:00:36Z). Today confirmed in-env as **2026-12-18 (Friday)**; artifact mtime remains 2026-12-16. Session state
confirmed via ctx_resume; no external worktree exists (worktree list holds one entry) and none is created by this
task, so the `session.move` suggestion reprinted in the environment block is a no-op.

## 1. Requested identity — all claims VERIFIED

| Item | Claim | Live at 04:11:14Z | Verdict |
|---|---|---|---|
| `c10-no-pymc-grep.txt` bytes | **447 B** | `stat -c %s` = 447 | **VERIFIED** |
| lines | **9 L** | `wc -l` = `awk END{NR}` = LF-bytes = **9**, fully terminated (0 CR) | **VERIFIED** |
| sha | `311b2b00…` | `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` — full tail `…e7e07a4c`; HEAD blob digest **identical** (printed side by side) | **VERIFIED** |
| Git | — | sentinel guards (`sha256sum`-style ×2, `git show-nonexistent` ×2, `git status-typo` ×3 with paired real checks) failed safely; final real `git status --porcelain <path>` → porcelain=[]; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | **2026-12-16 18:45:20Z** — pre-freeze batch (with c9/c11), frozen | frozen |

## 2. Content — VERIFIED verbatim (all 9 lines re-read)

- L1–L2 inverted gate: `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md`
  (the explicit extra operand `tests/test_codec_parity_matrix.py` beside the glob and PARITY.md, as recorded).
- L3–L5 provenance: GNU grep 3.8; GNU bash 5.2.15(1)-release; Debian 12 (bookworm), Linux 7.0.0-38-generic x86_64;
  `UTC timestamp: 2026-12-16T18:45:09Z` — 11 s before the artifact mtime, self-consistent.
- L6 blank; L7 **`Exit code: 0 (expected: inverted grep found no matches)`**; L8 `Output:`; L9
  **`(no output — empty match set)`** — greenness carried by the exit-code + empty-output pair exactly as in the
  c9 sibling; the bare word `PASS` appears 0× **by format design**, not a discrepancy.

## 3. Review state — strict C10 net grows 19 AP / 15 CR → **20 AP / 18 CR**; census 4 arrivals, none strict C10

Strict P5-C10 tally (counted 7× identically at 04:11:14Z): **20 APPROVED / 18 CHANGES_REQUESTED**, 0 BLOCKED, 38
records. Since PN (19/15 at 03:00:36Z): `l1-9-facts-az` CR 03:09:04, `l1-9-bc` CR 03:38:21, `l1-9-bd` **APPROVED
03:48:42**, `exit-facts-fix` CR 03:51:36 — the whole delta is report-surface; each CR's own findings re-confirm the
artifact (the exit-facts CR contests only its subject report's dash-invocation claim at `:45` while reporting
"Bash stage statuses 0/1 and dash …" verified against the full operand set). Tail: tail-exact-ay CR 02:50:10 ·
l1-9-facts-az CR 03:09:04 · l1-9-bc CR 03:38:21 · l1-9-bd AP 03:48:42 · **exit-facts-fix CR 03:51:36 (newest)**.
Census 04:07:27→cutoff: four arrivals — `c2-l1-19-bg` **APPROVED**, `c3-l55-73-bg` **APPROVED** (the BG wave now
endorsing C2/C3 line slices), `c8-red-l80-120-bf` CR, `p6-ops-docs-headings-bf` CR — **none P5-C10-scoped**.
`INDEX` pointers and criterion-13 gap unchanged.

## 4. Verdict

**All requested facts verify exactly — 447 B, 9 fully-terminated LF lines, SHA-256 `311b2b00…e7e07a4c` identical
to its HEAD blob, tracked mode 100644, porcelain-clean, mtime frozen at 2026-12-16 18:45:20Z — with the inverted
grep, its expanded operand set, and the exit-0/empty-set attestation present verbatim.** Strict net 20/18 (net
-positive again after bd's approval); every CR since 03:00 targets report wording and re-confirms the artifact.
Substantive open items unchanged: criterion 13, C16 human gate, C8 gate.
