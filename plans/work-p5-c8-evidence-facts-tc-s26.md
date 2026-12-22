# P5-C8-EVIDENCE-FACTS-TC-S26 — red leg 35,134 B / 634 L / sha c2c29cfb… + green 1,212 B / 11 L / sha 49e12730…, live (2nd dedicated C8 pass)

**Capture cutoff: 2026-12-18 06:20:11Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded controlled pair. Repo `phase5-parity` @ `e1b9066412d4…`.
**Second dedicated evidence-facts pass on the C8 pair** (first: SW at 06:11:42Z, 8.5 min prior) — both files
byte-identical to that pass and to every line-slice review that quoted them. Today confirmed in-env as
**2026-12-18 (Friday)** (env banner + live `date -u`); artifact mtimes remain 2026-12-17. Session state confirmed
via ctx_resume; no external worktree exists and none is created by this task, so the `session.move` suggestion is
a **no-op**. Vote v1797565949 re-cast, **recorded A** (06:20:08).

## 1. Requested identity — both files VERIFIED (2nd consecutive time)

| Item | `c8-red-leg-scratch-venv.txt` | `c8-native-green-run.txt` | Verdict |
|---|---|---|---|
| bytes | **35,134** (`stat`) | **1,212** (`stat`) | **VERIFIED ×2** |
| lines | `wc -l` = `awk` = LF-bytes = **634**, 0 CR | triple count = **11**, 0 CR | **VERIFIED ×2** |
| sha | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` | **VERIFIED ×2** |
| HEAD blob | digest **identical** | digest **identical** | proven |
| Git / mode | porcelain=[], **100644** | porcelain=[], **100644** | proven |
| mtime | 2026-12-17 03:45:28Z — frozen | 2026-12-17 03:35:21Z — frozen | frozen |

## 2. Attestation blocks — marker counts re-verified (fully enumerated this pass)

Red leg: `failed` appears exactly **1×** (the genuine red-failure record), RED/VERDICT markers **7×**,
`forbidden_ABSENT` lines **8×** (both gate blocks covering all four logs `red-full.log` / `red-single.log` /
`neg.log` / `green.log`) and `grep_PASS green.log :: 11 passed` **2×** — the controlled red + green + negative
control pair, consistent with SW's verbatim read. Green run: `81 passed in 38.12s` **1×**, `# exit: 0` **1×**.
No contradiction between the red file's `11 passed` gate line (its own forbidden-wording-checked log) and the
green file's 81-test run — different subjects, unchanged from first pass.

## 3. Review state — strict C8 net FLAT at **26 AP / 27 CR / 0 BLOCKED** (53 records); red leg still 3 endorsements deep, gate still open; census 1 arrival, not strict C8

Strict P5-C8 tally (counted 2× identically at 06:20:08Z): **26 APPROVED / 27 CHANGES_REQUESTED**, 0 BLOCKED, 53
records — identical to SW. Tail unchanged: `red-l1-19-bl` **AP 05:36:41** · `red-l20-60-bm` **AP 05:52:18** ·
`status-verify-ax` **AP 06:07:49** (re-endorsement rewrite) · **`red-l120-160-bn` CR 06:10:13 (newest)**. The
gate itself remains **unapproved**: no green re-run recorded; the newest CR edits report wording while quoting
`c2c29cfb…76697a46` unchanged — the second identity pass again found zero byte-level contradiction anywhere in
the C8 corpus.

Census 06:18:38→cutoff: one arrival, not P5-C8-scoped — `c6-l14-24-bo` **APPROVED** (C6 tail band endorsed; C6
folds **30/19**, its lead widening). **memdio:** the SV+SW+SY fold round completed **lock-eaten 6/6** at
06:20:04 — three consecutive full rounds lost to writer contention since 05:59; the TC/TA notes now ride a fresh
round immediately after this filing (stored `d8848bd2`/`46d0ead9` still hold the SF→SU era). Auxiliary only, zero
evidence impact. `INDEX` pointers (:11/:14/:25 stale) and criterion-13 gap unchanged.

## 4. Verdict

**Both C8 records verify exactly for the second consecutive pass — red 35,134 B / 634 fully-terminated LF lines /
SHA-256 `c2c29cfb…76697a46`, green 1,212 B / 11 LF lines / SHA-256 `49e12730…17fd057f`, each identical to its
HEAD blob, tracked mode 100644, porcelain-clean, mtimes frozen — with the attestation marker set fully enumerated
(1 genuine failure, 7 RED/VERDICT, 8 forbidden-ABSENT gate lines, `grep_PASS … 11 passed` ×2, `81 passed in
38.12s` / `# exit: 0`).** Net flat 26/27; the gate still awaits a green re-run. Substantive open items unchanged:
criterion 13, C16 human gate, C8 gate.
