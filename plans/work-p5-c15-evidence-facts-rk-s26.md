# P5-C15-EVIDENCE-FACTS-RK-S26 — c15-parity-doc-set-equality.txt 2,342 B / 41 L / sha 5d62a968…, live

**Capture cutoff: 2026-12-18 04:07:27Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded set-equality checker. Repo `phase5-parity` @ `e1b9066412d4…`.
**First dedicated evidence-facts pass on the C15 artifact** (previously covered per-wave and by my filed
`work-p5-c15-doc-set-facts-fix-s26` correction at 02:13Z). Today confirmed in-env as **2026-12-18 (Friday)**;
artifact mtime remains 2026-12-16. Session state confirmed via ctx_resume; no external worktree exists (worktree
list holds one entry) and none is created by this task, so the `session.move` suggestion reprinted in the
environment block is a no-op.

## 1. Requested identity — all claims VERIFIED

| Item | Claim | Live at 04:07:00Z | Verdict |
|---|---|---|---|
| `c15-parity-doc-set-equality.txt` bytes | **2,342 B** | `stat -c %s` = 2,342 | **VERIFIED** |
| lines | **41 L** | `wc -l` = `awk END{NR}` = LF-bytes = **41**, fully terminated (0 CR) | **VERIFIED** |
| sha | `5d62a968…` | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` — full tail `…59d0f3df`; HEAD blob digest **identical** (printed side by side) | **VERIFIED** |
| md5 | `62e03dbd` | `62e03dbd7eb4a2488f489b300f186d7e` — matches the digest recorded since the s24 era | **VERIFIED** |
| Git | — | sentinel guards (`sha256sum`-style, `git show-nonexistent` ×6, `git show`-typo) failed safely; real `git status --porcelain <path>` → porcelain=[]; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | **2026-12-16 18:45:20Z** — pre-freeze batch (with c9/c10/c10/c11 twin), frozen | frozen |

**Copy inventory (per the filed C15-fix):** the document exists in **four TOTAL on-disk copies — the live
`phase5-results/` copy verified here plus three snapshot copies** (final-s24 snapshot tree + two nested s24-era
manifest copies, incl. the 10,917-byte pre-toolchain variant); the live copy is the canonical one all reviews
target.

## 2. Markers / content — VERIFIED verbatim (lines re-read in full)

- L1–L20 exact set-equality command (Python checker: PARITY.md-listed `tests/test_*.py` ∩ parity-glob vs actual
  `tests/test_*parity*.py`, both directions); L21–L22 forbidden-wording gate `grep -niE
  'approximate[[:space:]]+parity' PARITY.md`; L23–L25 provenance (Python 3.11.2, GNU grep 3.8, bash 5.2.15,
  Debian 12; `UTC timestamp: 2026-12-16T18:45:12Z`, 8 s before mtime — self-consistent).
- L27–L33 output block: `missing (actual - listed): []`, `extra (listed_parity - actual): []`,
  **`SET EQUALITY: PASS`**; L34 **`Exit code 1: 0`**.
- L36–L38 forbidden-wording block: empty match set + **`Exit code 2: 1 (grep no-match, expected for
  forbidden-wording gate)`** — both gates green in the documented format.
- L40–L41 terminal verdict: filenames equal in both directions; no "approximate parity" wording.

## 3. Review state — strict C15 net 16 AP / 17 CR; census busy, none strict C15

Strict P5-C15 tally (counted 3× identically at 04:07:26Z): **16 APPROVED / 17 CHANGES_REQUESTED**, 0 BLOCKED, 33
records — the only criterion currently sitting net-negative alongside C3/C12/C16, all 17 CRs report-wording
(approval-status-fix 02:25:26, mid-lines-ax 02:45:14, full-facts-az 03:14:49, l25-41-bb 03:30:07) with
**l1-14-facts-ba APPROVED 03:31:24 (newest)** breaking the five-CR streak by endorsing the header block. Census
04:01:52→cutoff: seven arrivals — the **BF wave** (`c1-l1-19`, `c2-l101-129`, `c3-l21-29`, `c12-l1-44`,
`c14-l101-160`), `c12-canonical-repro-au`, `low-criteria-8-ba` — **none P5-C15-scoped**. `INDEX` pointers and
criterion-13 gap unchanged.

## 4. Verdict

**All requested facts verify exactly — 2,342 B, 41 fully-terminated LF lines, SHA-256 `5d62a968…59d0f3df` and
MD5 `62e03dbd…186d7e` both identical to the recorded digests and to the HEAD blob, tracked mode 100644,
porcelain-clean, mtime frozen at 2026-12-16 18:45:20Z — with the dual green attestations (`SET EQUALITY: PASS` +
exit-0, and the no-match forbidden-wording gate at exit-1-as-expected) present verbatim.** Net 16/17 is
report-surface history; the newest line-fact review approved. Substantive open items unchanged: criterion 13,
C16 human gate, C8 gate.
