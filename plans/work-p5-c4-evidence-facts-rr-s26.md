# P5-C4-EVIDENCE-FACTS-RR-S26 — codec-matrix pair RUST0 2,818 B / RUST1 2,817 B, both 34 L, live (40th pass)

**Capture cutoff: 2026-12-18 04:26:11Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded matrix legs. Repo `phase5-parity` @ `e1b9066412d4…`. **40th
dedicated pass on the C4 pair** (lineage: … RG 03:50:10Z, this pass 04:25:57–04:26:11Z) — byte-identical at all
forty. Today confirmed in-env as **2026-12-18 (Friday)**; artifact mtimes remain 2026-12-17. Session state confirmed
via ctx_resume; no external worktree exists (worktree list holds one entry) and none is created by this task, so
the `session.move` suggestion reprinted in the environment block is a no-op.

## 1. Requested identity — both files VERIFIED (40th time)

| Item | Claim | Live at 04:25:57Z | Verdict |
|---|---|---|---|
| `_USE_RUST0.txt` bytes | **2,818 B** | `stat -c %s` = 2,818 | **VERIFIED** |
| `_USE_RUST1.txt` bytes | **2,817 B** | `stat -c %s` = 2,817 | **VERIFIED** |
| lines (each) | **34 L** | `wc -l` = `awk END{NR}` = LF-bytes = **34** for both, fully terminated (0 CR) | **VERIFIED** |
| shas | `8787971e…` / `8d94c63b…` | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` and `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` — HEAD blob digests **identical** for both | **VERIFIED** |
| Git | — | sentinel guards (`sha256sum`-style, `git show-nonexistent`, `git status-typo` ×2 per file with paired real checks) failed safely; final real `git status --porcelain <path>` → porcelain=[] both; index modes **100644**; **HEAD-IDENTICAL + CLEAN ×2** | proven |
| mtimes | — | 04:35:42Z / 04:35:51Z (9 s apart, self-consistent) — frozen | frozen |

## 2. The 1-byte delta — re-probed live, corrected wording confirmed (3rd time)

`sed -n 21p` on both: RUST0 **`12 passed in 14.66s`** (19 chars), RUST1 **`12 passed in 9.34s`** (18 chars) — the
entire byte-count difference sits in the L21 pytest wall-time text, exactly as self-corrected in RG-C4. The full
`diff` shows 4 differing pairs (8 `<>` lines): L1 `USE_RUST=0` vs `USE_RUST=1` (byte-neutral single-char
substitution), L21 (the 1-char delta), and two same-length provenance/timestamp lines — consistent with all 39
prior passes; **no length difference anywhere except L21**.

## 3. Review state — strict C4 net grows 21 AP / 16 CR → **22 AP / 16 CR**; census 5 arrivals, none strict C4

Strict P5-C4 tally (counted 10× identically at 04:26:11Z): **22 APPROVED / 16 CHANGES_REQUESTED**, 0 BLOCKED, 38
records. The +1 AP is `review-work-p5-c4-tail-5-be-s26` **APPROVED 03:54:49** (first counted here) — the tail-5
slice endorsed, i.e. the final `12 passed` lines themselves approved. Tail: mid-lines-ax CR 02:56:07 ·
l25-34-facts-az CR 03:22:17 · l1-14-bc CR 03:43:55 · **tail-5-be AP 03:54:49 (newest)**. Census 04:23:11→cutoff:
five arrivals, **all five APPROVED** — `c7-l1-16-bg` AP (**first C7 whole-file line-read endorsement; its verdict
moves the strict C7 tally to 22 AP / 13 CR**, noted here as census data), `c2-l21-60-bh` AP, `c5-l1-9-bh` AP (BH
wave), `c16-l181-243-bg` AP, `p6-ops-docs-l1-30-bg` AP. None P5-C4-scoped. Capture hygiene: first script died on a
bash-only `<(...)` process-substitution under `sh` (line 30, exit 2, pair identity already printed, nothing else
lost); re-ran clean — fourth self-inflicted capture artifact of the stream. `INDEX` pointers and criterion-13 gap
unchanged.

## 4. Verdict

**All requested facts verify exactly for the fortieth pass — 2,818 B and 2,817 B, 34 fully-terminated LF lines
each, both SHA-256s identical to their HEAD blobs, tracked mode 100644, both porcelain-clean, mtimes frozen — and
the pair's single-byte delta re-confirmed as the L21 timing text.** Net 22/16: the first approval of the tail
slice lands this pass. Substantive open items unchanged: criterion 13, C16 human gate, C8 gate.
