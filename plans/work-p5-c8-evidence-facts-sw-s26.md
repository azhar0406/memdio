# P5-C8-EVIDENCE-FACTS-SW-S26 — red leg 35,134 B / 634 L / sha c2c29cfb… + native green 1,212 B / 11 L / sha 49e12730…, both live (1st dedicated C8 pass)

**Capture cutoff: 2026-12-18 06:11:42Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded controlled pair. Repo `phase5-parity` @ `e1b9066412d4…`.
**First dedicated evidence-facts pass on the C8 pair** (prior C8 coverage was line-slice reviews of these exact
files, never an identity pass) — both byte-identical to the digests quoted by those reviews. Today confirmed
in-env as **2026-12-18 (Friday)**. Session state confirmed via ctx_resume; no external worktree exists and none
is created by this task, so the `session.move` suggestion is a **no-op**. Vote v1797565949 re-cast, **recorded
A** (06:11:14).

## 1. Requested identity — both files VERIFIED

| Item | `c8-red-leg-scratch-venv.txt` | `c8-native-green-run.txt` | Verdict |
|---|---|---|---|
| bytes | **35,134** (`stat`) | **1,212** (`stat`) | **VERIFIED ×2** |
| lines | `wc -l` = `awk` = LF-bytes = **634**, 0 CR | triple count = **11**, 0 CR | **VERIFIED ×2** |
| sha | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` | **VERIFIED ×2** |
| HEAD blob | digest **identical** | digest **identical** | proven |
| Git / mode | porcelain=[], **100644** | porcelain=[], **100644** | proven |
| mtime | 2026-12-17 03:45:28Z — frozen | 2026-12-17 03:35:21Z — frozen | frozen |

## 2. Attestation blocks — VERIFIED verbatim

**Red leg** header: `#UTC 2026-12-17T03:44:22Z (controlled run start 2026-12-17T03:39:13Z …)` →
`# CRITERION 8 RED-LEG EVIDENCE — P5-C8-RERUN (current source/locator)`, self-naming `# Evidence file:` line and
three `# CMD` lines (identified native-dependent test, whole criterion-8 test file, negative control with the
flag unset — all under `/tmp/opencode/p5-c8-rerun-venv`). Tail gate block verbatim: `grep_PASS green.log :: 11
passed` followed by `forbidden_ABSENT` for **all four logs** (`red-full.log`, `red-single.log`, `neg.log`,
`green.log`); the word `failed` appears exactly once (the genuine red failure record) and RED/VERDICT markers 7×
— consistent with a controlled red + green + negative pair, unchanged from what the line-review wave quoted.
L451 cross-reference to the existing C3 evidence (not edited by the rerun) present.

**Green run** (11-line file re-read whole): UTC `2026-12-17T03:34:42Z`; `# CMD: MEMDIO_PARITY_REQUIRE=1
.venv/bin/python -m pytest -q tests/test_native_python_byte_pari…`; success marker block; one pytest-asyncio
deprecation line; progress 88 %/100 %; **`81 passed in 38.12s`**; **`# exit: 0`**. The red-file gate line
`grep_PASS green.log :: 11 passed` refers to that green log's 11 forbidden-wording-checked lines — quoted here
verbatim, no contradiction with the 81-test count (different subject).

## 3. Review state — strict C8 tally **26 AP / 27 CR / 0 BLOCKED** (53 records); red leg now 3 endorsements deep, BN CR keeps gate open; census 2 arrivals (one strict, counted)

Strict P5-C8 tally (counted 2× identically at 06:11:14Z): **26 APPROVED / 27 CHANGES_REQUESTED**, 0 BLOCKED, 53
records. Trajectory tail: `red-l1-19-bl` **AP 05:36:41 (first ever red-leg approval)** · `red-l20-60-bm` **AP
05:52:18 (second)** · `status-verify-ax` **AP (re-endorsement rewrite, mtime 06:07:49)** · **`red-l120-160-bn` CR
06:10:13 (newest)**. The gate itself stays **unapproved**: no green re-run has been recorded, and the BN slice CR
(re-report wording; quotes `c2c29cfb…` unchanged) continues the pattern of CRs never disputing the pair's bytes —
first-ever identity pass found zero contradiction.

Census 06:09:37→cutoff: two arrivals — the counted `c8-red-l120-160-bn` CR plus `c12-l21-44-bn` **CR** (C12 folds
**31/44** next pass). **memdio:** SS+SU fold round (`sh_287c32bd…`) was mid-retry at capture (try1 lock-eaten);
SV+C8 notes queue into its successor; stored notes `d8848bd2`/`46d0ead9` unaffected. `INDEX` pointers and
criterion-13 gap unchanged.

## 4. Verdict

**Both C8 records verify exactly — red 35,134 B / 634 fully-terminated LF lines / SHA-256 `c2c29cfb…76697a46`
and green 1,212 B / 11 LF lines / SHA-256 `49e12730…17fd057f`, each identical to its HEAD blob, tracked mode
100644, porcelain-clean, mtimes frozen — with the controlled-run header, negative control, four-way
forbidden-ABSENT gate block and the `81 passed in 38.12s` / `# exit: 0` green attestation verbatim.** The C8
evidence surface is now fully characterized; the gate still awaits a green re-run for approval. Substantive open
items unchanged: criterion 13, C16 human gate, C8 gate.
