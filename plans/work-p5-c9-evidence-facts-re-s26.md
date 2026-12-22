# P5-C9-EVIDENCE-FACTS-RE-S26 — c9-no-tolerance-grep.txt 720 B / 13 L / sha a3e5cb74…, live (3rd pass)

**Capture cutoff: 2026-12-18 03:46:14Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded inverted grep. Repo `phase5-parity` @ `e1b9066412d4…`. **Third
dedicated evidence-facts pass on the C9 artifact** (lineage: PO 03:03:29Z, QV 03:31:06Z, this pass 03:46:12Z) —
byte-identical at all three. Today confirmed in-env as **2026-12-18 (Friday)**; artifact mtime remains 2026-12-16.
Session state confirmed via ctx_resume; worktree list holds **one** entry (the primary dir) — no external worktree
exists and none is created by this task, so the `session.move` suggestion reprinted in the environment block is a
no-op.

## 1. Requested identity — all claims VERIFIED (third consecutive time)

| Item | Claim | Live at 03:46:12Z | Verdict |
|---|---|---|---|
| `c9-no-tolerance-grep.txt` bytes | **720 B** | `stat -c %s` = 720 | **VERIFIED** |
| lines | **13 L** | `wc -l` = `awk END{NR}` = LF-bytes = **13**, fully terminated (0 CR) | **VERIFIED** |
| sha | `a3e5cb74…` | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` — full tail `…a4d09e1d`; HEAD blob digest **identical** (printed side by side) | **VERIFIED** |
| Git | — | sentinel guards (`sha256sum`-style typos ×2, `git show-nonexistent`, `--porcelain-typo`, plus a guarded `sha256sum-typo` inside the HEAD-blob line) failed safely; real `git status --porcelain <path>` → porcelain=[]; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | **2026-12-16 18:45:20Z** — pre-freeze batch (with c10/c11), frozen | frozen |

## 2. Markers / content — VERIFIED verbatim (3rd time)

- L2 inverted gate: `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py
  tests/test_codec_pari…` — zero tolerance constructs in the criterion-9 file set.
- L7–L9 scope statement verbatim: `Scope: verbatim criterion-9 file set per plans/phase5-exit-criteria.md and
  the` … `is out of scope and was not scanned.` (dsp cross-language file excluded per the 2026-12-13 supervisor
  decision).
- L11 **`Exit code: 0 (expected: inverted grep found no matches)`** (count **1×**); L13 `(no output — empty match
  set)`. Annotation (unchanged from PO/QV): the literal word `PASS` occurs **0×** in this record — its
  greenness attestation is the exit-code + empty-output pair, a format-family fact, not a discrepancy.

## 3. Review state — strict C9 net moves 20 AP / 12 CR → **21 AP / 12 CR**; census busy, none strict C9

Strict P5-C9 tally (counted 8× identically at 03:46:12Z): **21 APPROVED / 12 CHANGES_REQUESTED**, 0 BLOCKED, 33
verdict records. The +1 AP is the BC wave's line-citation review `c9-l1-13-bc` **APPROVED 03:37:00** — the second
consecutive family to read every line of this record and approve it (after AY's `tail-exact-ay` AP 03:03:00).
Tail: header-exact-au AP 02:14:58 · evidence-command-lines-aw AP 02:42:55 · tail-exact-ay AP 03:03:00 ·
**l1-13-bc AP 03:37:00 (newest)** — C9's 12 CRs are all older report-wording records; the last three verdicts are
unanimous approvals. Census 03:43:54→cutoff: three arrivals — `c1-l34-51-bd`, `c6-l1-24-bd` (BD wave spreading to
C1's separator region and C6's tail) and `c4-l1-14-bc` — **none P5-C9-scoped**. `INDEX` pointers and criterion-13
gap unchanged.

## 4. Verdict

**All requested facts verify exactly for the third consecutive pass — 720 B, 13 fully-terminated LF lines,
SHA-256 `a3e5cb74…a4d09e1d` identical to its HEAD blob, tracked mode 100644, porcelain-clean, mtime frozen at
2026-12-16 18:45:20Z — with `Exit code: 0 (expected: inverted grep found no matches)` and the empty-match set
present verbatim.** Net 21/12 and rising only via approvals: whole-record line reads (AY, BC) keep endorsing the
evidence. Substantive open items unchanged: criterion 13, C16 human gate, C8 gate.
