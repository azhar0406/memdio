# P5-C10-EVIDENCE-FACTS-PN-S26 — c10-no-pymc-grep.txt 447 B / 9 L / sha 311b2b00…e07a4c, live

**Capture cutoff: 2026-12-18 03:00:38Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded grep. Repo `phase5-parity` @ `e1b9066412d4…`. **First dedicated
evidence-facts pass on the C10 artifact in this stream** (C10 previously covered per-wave: criteria-exact,
manifest-entries, tail-lines, evidence-check-ao, evidence-facts-aq, evidence-command-lines-aw — all APPROVED).
Today confirmed in-env as **2026-12-18 (Friday)**; artifact mtime remains 2026-12-16. Session state confirmed via
ctx_resume; no external worktree exists (worktree list holds only the primary dir) and none is created by this
task, so the `session.move` suggestion reprinted in the environment block is a no-op.

## 1. Requested identity — all claims VERIFIED

| Item | Claim | Live at 03:00:37Z | Verdict |
|---|---|---|---|
| `c10-no-pymc-grep.txt` bytes | **447 B** | `stat -c %s` = 447 | **VERIFIED** |
| lines | **9 L** | `wc -l` = `awk END{NR}` = LF-bytes = **9**, fully terminated (0 CR) | **VERIFIED** |
| sha | `311b2b00…e07a4c` | `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` — HEAD blob digest **identical** (printed side by side) | **VERIFIED** |
| Git | — | sentinel guards (`sha256sum`-style ×5, `git show-nonexistent`, `--porcelain-typo`) failed safely; real `git status --porcelain-typo` → `git status --porcelain <path>` → porcelain=[]; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | **2026-12-16 18:45:20Z** — the oldest evidence mtime verified this stream (artifact predates the s24 freeze), unchanged | frozen |

## 2. Markers / content — VERIFIED verbatim

- L1–L2 exact command: `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md |
  grep -v 'DS…'` — inverted (no-match-expected) grep, the forbidden-wording gate run from the repo root.
- L3–L5 provenance: GNU grep 3.8 / GNU bash 5.2.15; Debian 12 bookworm, Linux 7.0.0-38-generic;
  `UTC timestamp: 2026-12-16T18:45:09Z` (9 s before mtime — self-consistent).
- L7 **`Exit code: 0 (expected: inverted grep found no matches)`** — the green marker, present verbatim.
- L8–L9 `Output:` / `(no output — empty match set)` — zero `_PyMC` leakage into parity docs.

## 3. Review state — strict C10 net 19 AP / 15 CR; AY wave CR'd C10 at 02:50:10; census quiet for C10

Strict P5-C10 tally (counted 3× identically): **19 APPROVED / 15 CHANGES_REQUESTED**, 0 BLOCKED, 34 verdict
records. Tail: manifest-entries-ag AP 00:15:34 · tail-lines-ai AP 00:33:16 · evidence-check-ao AP 01:20:28 ·
evidence-facts-aq AP 01:25:59 · evidence-command-lines-aw AP 02:34:59 · **tail-exact-ay CR 02:50:10 (newest)** —
the AY wave that approved C7 earlier took C10 to CHANGES_REQUESTED, again the report-surface wording family.
Census 02:59:11→cutoff: `c16-tail-exact-ay` and `c5-exit-check-fix` — neither P5-C10-scoped. `INDEX` pointers and
the criterion-13 gap unchanged.

## 4. Verdict

**All requested facts verify exactly — 447 B, 9 fully-terminated LF lines, SHA-256 `311b2b00…e7e07a4c` identical
to its HEAD blob, tracked mode 100644, porcelain-clean, mtime frozen at the artifact's original 2026-12-16
18:45:20Z** — with `Exit code: 0` and the empty-match attestation present verbatim. The 19/15 net is entirely
review-surface; the evidence file, the oldest verified this stream, has never been contradicted.
