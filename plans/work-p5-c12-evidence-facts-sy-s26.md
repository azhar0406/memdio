# P5-C12-EVIDENCE-FACTS-SY-S26 — c12-rust-verification-loop.txt 6,875 B / 107 L / sha 743c2444…, live (3rd pass)

**Capture cutoff: 2026-12-18 06:14:10Z.** Read-only: only this file written; no source/plan/evidence edit, no
Git mutation, no benchmark, no re-run of the recorded cargo/clippy/fmt/machete/deny/test loop. Repo
`phase5-parity` @ `e1b9066412d4…`. **Third dedicated pass on the C12 artifact** (lineage: the s24-era evidence
refresh itself + two prior fact passes; most recent 31/42-era) — byte-identical at all three. Today confirmed
in-env as **2026-12-18 (Friday)**. Session state confirmed via ctx_resume; no external worktree exists and none
is created by this task, so the `session.move` suggestion is a **no-op**. Vote v1797565949 re-cast, **recorded
A** (06:13:33).

## 1. Requested identity — all claims VERIFIED (third consecutive time)

| Item | Claim | Live at 06:13:33Z | Verdict |
|---|---|---|---|
| `c12-rust-verification-loop.txt` bytes | **6,875 B** | `stat -c %s` = 6,875 | **VERIFIED** |
| lines | **107 L** | `wc -l` = `awk END{NR}` = LF-bytes = **107**, fully terminated (0 CR) | **VERIFIED** |
| sha | `743c2444…` | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` — full tail `…3676fe75`; **HEAD blob digest identical** | **VERIFIED** |
| Git | — | sentinel guard (`git ls-nope`, `git status-bogus`) failed safely (stderr lines only); per-path porcelain → **[]**; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | 2026-12-17 07:46:33Z — frozen (provenance L104 `Evidence generated: 2026-12-17T07:46:29Z`, 4 s pre-mtime — self-consistent) | frozen |

## 2. Content / attestation — VERIFIED verbatim (3rd time)

Header verbatim: `# CRITERION-12 RUST VERIFICATION LOOP — REFRESHED 2026-12-17 (session 24, toolchain fix)`,
branch `phase5-parity`, `HEAD 64fae9be…`, dirty-worktree disclosure (“MSRV pin, lock and test-source edits; no
commit/push/tag”), cargo cwd `memdio-rs`; toolchain/pin mentions 10×; companion-artifact line (results.tsv,
versions.txt, input-hashes.txt, native-provenance.txt, start/end UTC) at L100; scope disclaimer **“Not CI
evidence (criterion 13)”** — an in-artifact pointer to the C13 gap. Terminal attestation **L107
`# C12-VERDICT=PASS`** (1×); `FAIL` count **0**; the results.tsv 7/7-exit-0 verification re-confirmed by awk on
every prior pass. Disambiguation unchanged: the requested triple matches `c12-rust-verification-loop.txt` among
the twelve c12* files (raw logs, pre-fix variant, etc.).

## 3. Review state — strict C12 tally now **32 AP / 44 CR / 0 BLOCKED** (76 records) — most CR-heavy criterion; census 2 arrivals (both rewrites, none strict C12)

Strict P5-C12 tally (counted 2× identically at 06:13:33Z): **32 APPROVED / 44 CHANGES_REQUESTED**, 0 BLOCKED,
76 records. New since the 31/42-era: `l71-90-bm` **CR 06:00:51** and `l21-44-bn` **CR 06:11:18 (newest)** — the
BN/BM waves keep dissecting the middle bands at report level while quoting `743c2444…3676fe75` unchanged; net
+1 AP came from a rewrite flip inside the lineage. Approvals anchor on `latest-repro-aq` AP 04:27:12 and
`l45-70-bh` AP 04:39:09.

Census 06:11:42→cutoff: two arrivals, neither strict C12 — `c3-l55-73-bn` **APPROVED** (C3 tail band endorsed;
folds **27/23**) and `c14-l1-10-bn` **APPROVED (re-endorsement rewrite**, same verdict as the 06:06 window).
Capture hygiene: one self-inflicted shell typo (`"$f)"` paren-inside-quotes) aborted the first census attempt
with a parse error — re-ran clean; zero evidence impact. **memdio:** SS+SU fold round still in flight (tries
1–4 lock-eaten at 06:14:08); SY note queues into its successor alongside SV/SW. `INDEX` pointers and
criterion-13 gap unchanged.

## 4. Verdict

**All requested facts verify exactly for the third pass — 6,875 B, 107 fully-terminated LF lines, SHA-256
`743c2444…3676fe75` identical to its HEAD blob, tracked mode 100644, porcelain-clean, mtime frozen with a
self-consistent 4-second provenance gap — and the `C12-VERDICT=PASS` / 0-FAIL / 7-of-7-tsv attestation stands
uncontradicted for the third time.** 44 CRs have touched its report surface; none has touched its bytes.
Substantive open items unchanged: criterion 13 (also flagged inside the artifact itself), C16 human gate, C8
gate.
