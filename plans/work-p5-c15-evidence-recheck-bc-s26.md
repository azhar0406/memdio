# P5-C15-EVIDENCE-RECHECK-BC-S26 — `c15-parity-doc-set-equality.txt` re-measured live (size/sha/lines/exit markers)

**Capture cutoff: 2026-12-17 18:07:15Z** (re-checked 18:13:56Z; identical). Read-only: only this file written; no
source/plan/evidence edit, no Git mutation, no benchmark, **no re-run of the two commands**.
Repo `phase5-parity` @ `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. Identity

`phase5-results/c15-parity-doc-set-equality.txt`:

| Property | Live value | Verdict |
|---|---|---|
| Size | **2,342 B** (`stat`) | **VERIFIED** — matches `work-p5-c15-approval-status-s26.md:49` and `-fix-s26.md:62` (**2,342 B / 41 lines**) |
| Lines | **41** — `wc -l` = `awk END{NR}` = 41 → fully newline-terminated, no truncation | **VERIFIED** |
| SHA-256 | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` | **VERIFIED** — the exact string cited at `approval-status-s26.md:50` / `-fix-s26.md:63` |
| Git | tracked (`git ls-files`→1), `git status --porcelain` empty; mtime **2026-12-16 18:45:20Z**, 8 s after the in-file stamp `UTC timestamp: 2026-12-16T18:45:12Z` | tracked, clean, frozen since capture |

## 2. Exit markers (task's "exit markers" check), verbatim

| Line | Content | Meaning |
|---|---|---|
| `:33` | `SET EQUALITY: PASS` | command 1 (python set-equality) outcome; `:31–32` show `missing: []` and `extra: []` |
| `:34` | **`Exit code 1: 0`** | exit status of command 1 |
| `:37` | `(no output — empty match set)` | command 2 `grep -niE 'approximate[[:space:]]+parity' PARITY.md` found nothing |
| `:38` | **`Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)`** | exit status of command 2 — exit 1 is the **expected green** for an inverted grep |
| `:40–41` | `Verdict: PASS — filenames listed in PARITY.md equal the existing tests/test_*parity*.py files in both directions; no "approximate parity" wording in PARITY.md` | recorded verdict |

Provenance header is complete and machine-checkable: exact commands (`:1–22`), `Python 3.11.2 (.venv/bin/python);
GNU grep 3.8; GNU bash 5.2.15` (`:23`), `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` (`:24`),
UTC `2026-12-16T18:45:12Z` (`:25`).

## 3. The stale INDEX row (the only defect found)

`INDEX.md:25` row 15 reads: "**PRESENT, INCOMPLETE HEADER** | **Untracked**; … Missing tool version/host/UTC header
per plan S3." Both descriptors are now wrong against the live file: it **is tracked**, and the tool/host/UTC header
**is present** (`:23–25`) — which is exactly what `work-p5-c15-approval-status-s26.md:20` states ("complete …
header with commands/versions/host/UTC and both exit records"). The INDEX row lags the evidence by a header fix
that landed in the same 2026-12-16 capture. This joins `:22` (c12 "BLOCKED") and `:26`-vs-`:50` (c16 PENDING vs
"entirely missing") as a stale-INDEX defect; three of the five spot-checked rows are out of date.

## 4. Review state

C15-scoped reviews (first-marker rule): **APPROVED** 16:46:32Z (`…c9-c10-c11-c15-recheck-fix2-s25`), CR 16:53:06Z
(`…c15-cmd-exit`), CR 17:19:47Z (`…c15-approval-status`), **APPROVED 18:02:20Z (`…c15-lines`)** — the newest verdict
is APPROVED. No C15 review has landed since (census 18:13–18:14 shows only p6-c3/p6-c4 reviews).

## 5. Verdict

**C15's evidence rechecks exactly: 2,342 B, 41 newline-terminated lines, SHA-256 `5d62a968…f3df`, both exit markers
present and self-explanatory (`Exit code 1: 0`, `Exit code 2: 1` with the no-match-is-green rationale), verdict
PASS, tracked, clean and frozen since 2026-12-16 18:45:20Z.** The one correction needed is documentary: refresh
`INDEX:25` (drop "INCOMPLETE HEADER"/"Untracked", cite the header lines). Caveat: recorded verdict, not a re-run —
the python/grep pair was not re-executed here (read-only task), so PASS is the recorded outcome at the frozen
capture, corroborated by the s26 approval chain.
