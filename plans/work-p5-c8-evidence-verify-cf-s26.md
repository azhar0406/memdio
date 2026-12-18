# P5-C8-EVIDENCE-VERIFY-CF-S26 — c8 green/red pair (1,212 B + 35,134 B), live (re-verification)

**Capture cutoff: 2026-12-17 19:48:59Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded legs. Repo `phase5-parity` @ `e1b9066412d4…`. Second full
identity pass of the pair (previous: BV 19:05:18Z) — both files byte-identical.

## 1. Requested identity — both files VERIFIED

| File | Claim | Live at 19:48:59Z | Verdict |
|---|---|---|---|
| `c8-native-green-run.txt` | **1,212 B** | `stat -c %s` = 1,212 | **VERIFIED** |
| | lines | `wc -l` = `awk` = LF = **11**, fully terminated | — |
| | sha | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f`; `git show HEAD:` blob = same | **HEAD-identical** |
| | Git / mtime | tracked, porcelain-clean; **2026-12-17 03:35:21Z** | frozen |
| `c8-red-leg-scratch-venv.txt` | **35,134 B** | `stat -c %s` = 35,134 | **VERIFIED** |
| | lines | `wc -l` = `awk` = LF = **634**, fully terminated | — |
| | sha | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`; HEAD blob = same | **HEAD-identical** |
| | Git / mtime | tracked, porcelain-clean; **2026-12-17 03:45:28Z** | frozen |

## 2. Verdict records re-read (same line numbers as the BV pass)

* **Green** (`:1` UTC 03:34:42Z; `:2` five-file native-mode pytest command): `:10` **`81 passed in 38.12s`**,
  `:11` **`# exit: 0`** — the full native-green leg with wheel installed.
* **Red** (header documents all four commands — red legs, negative control, paired green control — plus
  scratch-venv setup): `:436/:607` `1 skipped, 1 warning in 0.02s` and `:437` **`# exit: 0 (neg_rc=0; 1
  skipped)`** — negative control skips cleanly with the flag unset; `:448/:615` `11 passed in 3.59s` with
  `:449` **`# exit: 0 (green_rc=0; 11 passed)`** — the paired green control, the same 11-passed suite as the C3
  final (`:68`) and `:468/:629` `grep_PASS green.log :: 11 passed` assertions. Red-exit-1 evidence at `:107`/`:421`
  (BV-verified) precedes these blocks; structure unchanged.
* `:441/:451` explicitly cross-reference `phase5-results/c3-native-python-byte-parity.txt` as existing evidence
  "not edited by this rerun" — the C8↔C3 pairing statement inside the artifact itself.

## 3. Review state — one new approval since BV

Broad `.*c8` net: **10 APPROVED / 9 CHANGES_REQUESTED**, 0 BLOCKED (was 9/9 at 19:05Z). New: **19:35:40
APPROVED `review-work-p5-c8-evidence-header-b-s26.md` (1,909 B)** — C8 is now the fourth criterion (with C2, C6,
C15) to receive an APPROVED "evidence-header-b" review in the 19:33–19:41Z wave. Prior approvals: 18:24:55
status-facts, 18:39:26 ev-c8-identity. Census 19:48:26→cutoff: quiet.

## 4. Verdict

**Both requested sizes verify exactly — green 1,212 B and red 35,134 B — together with full termination, fresh
sha re-measurements (`49e12730…`, `c2c29cfb…`) matching their HEAD blobs byte-for-byte, both tracked, clean and
mtime-frozen since 03:35/03:45Z.** The red/green/negative-control trio remains the strongest *recorded* evidence
in the phase — with the standing caveat unchanged: the C8 gate is unapproved and criterion 13 (CI) has zero green
runs, so these remain recorded local verdicts, now under 10 approvals against 9 CRs whose newest entry is an
approval (19:35:40Z).
