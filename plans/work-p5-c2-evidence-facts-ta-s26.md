# P5-C2-EVIDENCE-FACTS-TA-S26 — c2-byte-parity-final-s24.txt tail: 7,551 B / 148 L / sha b3edf050…, live (9th pass)

**Capture cutoff: 2026-12-18 06:17:10Z.** Read-only: only this file written; no source/plan/evidence edit, no
Git mutation, no benchmark, no re-run of the recorded `cargo test --locked --test byte_parity`. Repo
`phase5-parity` @ `e1b9066412d4…`. **Ninth dedicated pass** (lineage: PZ, QO, QV, RA, RJ, RP, RX 04:41:24Z, SD
05:02:28Z, this pass 06:17:06Z) — byte-identical at all nine. Today confirmed in-env as **2026-12-18 (Friday)**
(env banner + live `date -u`); artifact mtime remains 2026-12-17. Session state confirmed via ctx_resume; no
external worktree exists and none is created by this task, so the `session.move` suggestion is a **no-op**. Vote
v1797565949 re-cast, **recorded A** (06:17:06).

## 1. Requested identity — all claims VERIFIED (ninth consecutive time)

| Item | Claim | Live at 06:17:06Z | Verdict |
|---|---|---|---|
| `c2-byte-parity-final-s24.txt` bytes | **7,551 B** | `stat -c %s` = 7,551 | **VERIFIED** |
| lines | **148 L** | `wc -l` ×2 = `awk END{NR}` = LF-bytes = **148**, fully terminated (0 CR) | **VERIFIED** |
| sha | `b3edf050…` | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` — full tail `…2a47d757`; **HEAD blob digest identical** | **VERIFIED** |
| Git | — | sentinel guards (`git ls-nope`, `git status-bogus`) failed safely (stderr lines only); per-path porcelain → **[]**; mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | 2026-12-17 07:52:13Z — frozen | frozen |

## 2. Requested tail — VERIFIED verbatim (9th time)

`VERIFY SUMMARY:` → `run 1: exit code 0; output_bytes=3010` → terminal **`C2-VERDICT=PASS`**; `PASS` 2×, `FAIL`
**0×**. Disambiguation unchanged: the triple matches `c2-byte-parity-final-s24.txt` among the three c2 candidates.

## 3. Review state — strict C2 net grows to **29 AP / 24 CR** (75? no: 53 records) — three band endorsements in, one late re-verify CR; census 3 arrivals

Strict P5-C2 tally (counted 2× identically at 06:17:06Z): **29 APPROVED / 24 CHANGES_REQUESTED**, 0 BLOCKED, 53
records. Since SD (26/23): `l1-20-bk` **AP 05:14:02**, `l21-60-bl` **AP 05:46:01** and `l101-129-bn` **AP
05:59:32** — the header, second and penultimate bands are now all endorsed (only L61–L100 and the last band
L130–L148 still unreviewed by AP) — plus a fresh `c2-evidence-reverify-bh` **CR 06:17:01**, which landed *during*
this capture (6 s before the timestamp line; counted). It targets the re-verification report's wording while
quoting `7,551 B / 148 L / b3edf050…` unchanged — consistent with the entire BA→BO lineage never disputing the
artifact's bytes. Tail: l1-20-bk AP · l21-60-bl AP · l101-129-bn AP · **evidence-reverify-bh CR 06:17:01
(newest)**.

Census 06:14:10→cutoff: three arrivals — the counted C2 CR, `c5-l10-19-bo` **CR** (the **BO wave** opens; C5
folds **21/13**) and `c1-l1-10-bo` **APPROVED** (C1 header band endorsed; C1 folds **27/21**). **memdio:** the
SV+SW+SY round (`sh_287ca065…`) was still mid-retry at capture (tries 1–4 lock-eaten, 06:17:07); the TA note
joins its fold-forward. `INDEX` pointers and criterion-13 gap unchanged.

## 4. Verdict

**All requested facts verify exactly for the ninth consecutive pass — 7,551 B, 148 fully-terminated LF lines,
SHA-256 `b3edf050…2a47d757` identical to its HEAD blob, tracked mode 100644, porcelain-clean, mtime frozen — with
the tail attestation verbatim and FAIL count zero.** Net 29/24: three of five bands now carry whole-slice
approvals. Substantive open items unchanged: criterion 13, C16 human gate, C8 gate.
