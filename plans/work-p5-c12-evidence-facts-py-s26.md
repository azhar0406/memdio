# P5-C12-EVIDENCE-FACTS-PY-S26 — c12-rust-verification-loop.txt 6,875 B / 107 L / sha 743c2444…6fe79, live

**Capture cutoff: 2026-12-18 03:11:50Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the loop. Repo `phase5-parity` @ `e1b9066412d4…`. **Second dedicated pass on
the C12 artifact** (first: the AP-fix correction pass at 02:05:37Z which re-verified the same identity while
applying the three review corrections). Today confirmed in-env as **2026-12-18 (Friday)**; artifact mtime remains
2026-12-17. Session state confirmed via ctx_resume; no external worktree exists (worktree list holds only the
primary dir) and none is created by this task, so the `session.move` suggestion reprinted in the environment block
is a no-op.

## 1. Requested identity — all claims VERIFIED (second time)

| Item | Claim | Live at 03:11:32Z | Verdict |
|---|---|---|---|
| `c12-rust-verification-loop.txt` bytes | **6,875 B** | `stat -c %s` = 6,875 | **VERIFIED** |
| lines | **107 L** | `wc -l` = `awk END{NR}` = LF-bytes = **107**, fully terminated (0 CR) | **VERIFIED** |
| sha | `743c2444…6fe79` | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` — HEAD blob digest **identical** (printed side by side) | **VERIFIED** |
| Git | — | sentinel guards failed safely; `git status --porcelain-typo` → `git status --porcelain <path>` → porcelain=[]; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | 2026-12-17 07:46:33Z — unchanged | frozen |

## 2. Verdict + loop record — VERIFIED

- **L107 `# C12-VERDICT=PASS`** — exact, terminal line; `C12-VERDICT=PASS` count **1×**; `FAIL` count **0**.
- Cited raw dir `c12-raw-final-s24-fix2/`: **13 files** live; `results.tsv` = **7 method rows — ALL exit 0**
  (awk column recount: fmt, clippy, test, machete, deny, maturin, pytest; window 07:46:04–07:46:11Z).
  Method note: my first recount attempt used `grep -E '(^|\t)0(\t|$)'` — GNU ERE reads `\t` as literal `t`, so the
  regex (not the data) was wrong; the awk recount is authoritative.
- Input-hash line L27 (`d424815f…  memdio-rs/Cargo.lock`) and the **no self-record** fact stand exactly as
  corrected in `plans/work-p5-c12-evidence-facts-ap-fix-s26.md` (02:09:46).
- Manifest context (per the ap-fix): the final-s24 manifest holds **two** entries for this path — canonical
  6,875 B / `743c2444…` (matches live) and the nested s24-tree copy 10,917 B / `656002ca…` (pre-toolchain record,
  a different file, not a contradiction).

## 3. Review state — strict C12 net 28 AP / 38 CR over 66 reviews (largest surface); census AZ-heavy, none strict C12

Strict P5-C12 tally (counted 4× identically): **28 APPROVED / 38 CHANGES_REQUESTED**, 0 BLOCKED — the most
reviewed and most CR'd criterion, because its loop-log format invited repeated line-citation scrutiny; every CR
targets report wording, never the file. Notably the AP-family CR at 01:23:55 (`evidence-facts-ap`) is precisely
the one satisfied by my filed `…-ap-fix-s26.md`. Tail: header-exact-au AP 02:10:49 · evidence-command-lines-av AP
02:31:40 · raw-repro-ag CR 02:32:17 · **mid-lines-ax CR 02:47:17 (newest)**. Census 03:08:18→cutoff: four
arrivals (`c10-l1-9-facts-az`, `c11-l1-9-facts-az`, `c14-l260-275-az` — AZ wave line-citations — plus a re-touched
`low-criteria-15-au`), **none P5-C12-scoped**. `INDEX` pointers and criterion-13 gap unchanged.

## 4. Verdict

**All requested facts verify exactly — 6,875 B, 107 fully-terminated LF lines, SHA-256 `743c2444…3676fe79`
identical to its HEAD blob, tracked mode 100644, porcelain-clean, mtime frozen — verdict `C12-VERDICT=PASS`
present and the loop's own tsv shows 7/7 methods exit 0.** The CR-heavy 28/38 history is entirely report-surface
(one of its reviews already answered by the filed ap-fix); the evidence has never been contradicted.
