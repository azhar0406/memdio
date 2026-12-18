# P5-C10-EVIDENCE-FACTS-SH-S26 — c10-no-pymc-grep.txt 447 B / 9 L / sha 311b2b00…, live (2nd pass)

**Capture cutoff: 2026-12-18 05:28:36Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded inverted grep. Repo `phase5-parity` @ `e1b9066412d4…`. **Second
dedicated evidence-facts pass on the C10 artifact** (first: RM in this stream) — byte-identical at both. Today
confirmed in-env as **2026-12-18 (Friday)**; artifact mtime remains 2026-12-16. Session state confirmed via
ctx_resume; no external worktree exists (worktree list holds one entry) and none is created by this task, so the
`session.move` suggestion reprinted in the environment block is a no-op. Vote v1797565949 stands **recorded: A**
(developer offset set — the only internally consistent one against the frozen 5,516 B C3 artifact).

## 1. Requested identity — all claims VERIFIED (second consecutive time)

| Item | Claim | Live at 05:28:23Z | Verdict |
|---|---|---|---|
| `c10-no-pymc-grep.txt` bytes | **447 B** | `stat -c %s` = 447 | **VERIFIED** |
| lines | **9 L** | `wc -l` = `awk END{NR}` = LF-bytes = **9**, fully terminated (0 CR) | **VERIFIED** |
| sha | `311b2b00…` | `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` — full tail `…e7e07a4c`; HEAD blob digest **identical** (printed side by side; sentinel `git shwo-bogus` guard failed safely first) | **VERIFIED** |
| Git | — | sentinel guards (`git ls-nope`, `--porcelain-typo`) failed safely into the real commands; final real `git status --porcelain <path>` → porcelain=[]; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | **2026-12-16 18:45:20Z** — pre-freeze batch (with c9/c11), frozen | frozen |

## 2. Content / attestation — VERIFIED verbatim (2nd time)

Full file re-read via `cat -A` (9 lines): L1–L2 the exact inverted gate `! grep -rn '_PyMC'
tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v …`; L3 tool versions (GNU grep 3.8;
GNU bash 5.2.15); L4 host line (Debian 12, Linux 7.0.0-38-generic); L5 **`UTC timestamp:
2026-12-16T18:45:09Z`** (11 s before mtime — self-consistent); L6 **`Exit code: 0 (expected: inverted grep
found no matches)`** (1×); L7–L9 output block `(no output — empty match set)` — the em-dash confirmed as the
UTF-8 sequence `M-bM-^@M-^T` under `cat -A`, matching the recorded bytes. Word `PASS` **0× by format design** —
the attestation is the exit-code + empty-output pair, exactly as on the first pass.

## 3. Review state — strict C10 net FLAT at **21 AP / 18 CR**; census 3 arrivals, none strict C10

Strict P5-C10 tally (counted 2× identically at 05:28:34Z): **21 APPROVED / 18 CHANGES_REQUESTED**, 0 BLOCKED, 39
records. No new strict-C10 verdict since RM; newest remains `l1-5-bh` **APPROVED 04:33:18** (header-slice
endorsement). Tail: l1-9-bc CR 03:38:21 · l1-9-bd AP 03:48:42 · exit-facts-fix CR 03:51:36 · l1-5-bh AP 04:33:18
— every CR in the lineage targets report-surface wording, each re-confirming `447 B / 9 L / 311b2b00…`.

Census 05:25:01→cutoff: three arrivals, none P5-C10-scoped — `c9-l1-8-bl` **CR** (BL wave slice of C9's green
gate record; C9 folds 21/14 next pass), `c8-red-l1-20-bk` **CR** (the C8 gate's red-leg review continues on its
second leg), `low-criteria-14-bb` **APPROVED** (the gap-documentation family's re-endorsement of criterion 14 —
its approval column now spans criteria 2/5/10/11/13/14/15/16-era with one CR, on the C16 doc). Capture hygiene:
clean, bounded output throughout this pass. `INDEX` pointers and criterion-13 gap unchanged. **memdio:** the
consolidated retry chain (`sh_2879d85d…`, 6 retries) was already in flight at this capture and its early tries
were lock-eaten; this C10 note folds into the next round once it reports.

## 4. Verdict

**All requested facts verify exactly for the second consecutive pass — 447 B, 9 fully-terminated LF lines,
SHA-256 `311b2b00…e7e07a4c` identical to its HEAD blob, tracked mode 100644, porcelain-clean, mtime frozen at
2026-12-16 18:45:20Z — with the green attestation (exit-0 + empty-set) verbatim, em-dash bytes included.** Net
flat 21/18; artifact uncontradicted since the s24 freeze into its fifth hour. Substantive open items unchanged:
criterion 13, C16 human gate, C8 gate.
