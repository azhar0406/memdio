# P5-C16-EVIDENCE-FACTS-PI-S26 — c16-divergence-review.md 15,496 B / 243 LF lines / sha f8c77bdc…, live

**Capture cutoff: 2026-12-18 02:52:40Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark. Repo `phase5-parity` @ `e1b9066412d4…`. **First dedicated live re-verification of the C16
divergence artifact in this stream** (the C16 surface was previously covered only by the review lineage below —
criterion 16 remains the one gate awaiting human disposition, so the artifact itself was never disputed, merely
pending). Today confirmed in-env as **2026-12-18 (Friday)**; artifact mtime remains 2026-12-17. Session state
confirmed via ctx_resume; no external worktree exists (worktree list holds only the primary dir) and none is
created by this task, so the `session.move` suggestion reprinted in the environment block is a no-op.

## 1. Requested identity — all three claims VERIFIED (with one honest annotation)

| Item | Claim | Live at 02:52:39Z | Verdict |
|---|---|---|---|
| `c16-divergence-review.md` bytes | **15,496 B** | `stat -c %s` = 15,496 | **VERIFIED** |
| LF lines | **243** | LF bytes = `wc -l` = **243**; annotation: `awk END{NR}` = **244** — the 244th record is the file's **unterminated tail**, whose final bytes are `…(` + backtick + `#[` (`tail -c1` = `[`); the document stops mid-line, matching the recorded C16 truncation context (`truncation-audit` APPROVED 09:05:46, `truncation-status-note` APPROVED 10:11:56). The claim "243 LF lines" itself holds exactly (fully-terminated lines = 243) | **VERIFIED** |
| sha | `f8c77bdc…` | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` — HEAD blob digest **identical** (printed side by side) | **VERIFIED** |
| Git | — | sentinel-guarded typo lines (`sha256sum-typo`, `git show-nope`, `--porcelain-typo`) failed safely; `git status --porcelain <path>` → `git status --porcelain <path>` → porcelain=[]; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | 2026-12-17 04:28:24Z — frozen | frozen |

(First capture attempt against `c16-divergence-review.txt` returned the empty-string digest
`e3b0c442…b855` for a nonexistent HEAD path and an empty stat — the sentinel guards caught it; the real artifact
is `.md`.)

## 2. Content shape (read, not re-run)

L1 `# CRITERION-16 DIVERGENCE REVIEW — Python fallback vs Rust native`; `## Governing rulings consulted` (:12);
`## Deviation register` (:28) with five entries: **D1** MEM3 signal framing (Rust: no ECC/zlib) :38, **D1′**
tone-signal decodability caveat :76, **D2** FFT zero-padding/bin resolution — **APPROVED (N1)** :80, **D3**
`ReedSolomonECC::decode` silent trailing-partial-block fallback :110, **D4** `memdia_rs.ecc_decode` ImportError
nuance :178, **D5** PyO3 export surface :242. It is a review/register document, not a run log (`PASS` count 0,
single `FAIL` mention in prose) — no exit-line expectation applies.

## 3. Review state — strict C16 net 19 AP / 32 CR over 51 reviews; the only criterion needing a human ruling

Strict P5-C16 tally (counted 2× identically): **19 APPROVED / 32 CHANGES_REQUESTED**, 0 BLOCKED — the largest
review surface this stream (51 verdict records, 12/17 08:11:40 → 12/18 02:24:16, spanning the s24 truncation
audit era, the s25/s26 brief/companion/probe era, and tonight's header/tail/manifest/facts waves). Newest C16
verdicts: manifest-diff-ad AP 23:55:48 · header-lines-ah CR 00:28:30 · tail-lines-am CR 00:44:48 ·
header-check-an CR 01:10:16 · **evidence-facts-ar CR 01:52:25** (the AR wave approved c1/c3/c4/c5 but CR'd C16 —
again report-surface) · **brief-repro-ag CR 02:24:16 (newest)**. Census 02:49:25→cutoff: three arrivals
(`c10-tail-exact-ay` — a new AY wave — `c14-fixture-first-ax`, `c8-red-mid-lines-ax`), none P5-C16-scoped.
`decisions.md`/`status.md` remain the only dirty tracked files; C16's substantive gate is still the human
disposition of the deviation register (D-001/OQ-5 lineage), untouched by any of these reviews.

## 4. Verdict

**All three requested facts verify exactly — 15,496 B, 243 fully-terminated LF lines, SHA-256 `f8c77bdc…a7b9c1da`
identical to its HEAD blob, tracked, porcelain-clean, mtime frozen at 2026-12-17 04:28:24Z.** The only nuance is
the artifact's own truncated final record (no newline; ends mid-attribute `#[`), which is the *recorded* state of
this document — not drift. C16 remains the one criterion whose completion awaits a human ruling on its deviation
register; its 19/32 tally is entirely review-surface history across 51 verdict records.
