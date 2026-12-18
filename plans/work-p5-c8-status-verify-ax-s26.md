# P5-C8-STATUS-VERIFY-AX-S26 — C8 status-facts report vs live files and reviews, re-verified

**Capture cutoff: 2026-12-17 18:09:36Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run. Repo `phase5-parity` @ `e1b9066412d4…`.

## 1. What is under review

`plans/work-p5-c8-status-facts-s26.md` — live identity **8,783 B / 105 L**, sha `00603380a665115468d4f4102444c13b3309b637202e8339f2d37e8f33543b7c`,
mtime **14:36:44Z**, untracked (`??`). Its §0 asserts: eleven manifest fields match; full 1,542-entry re-hash =
0 missing / 1,539 match / 3 mismatches; `.so` sha identical in manifest/snapshot/live `.venv`;
`run_criterion8_red` at `:127–:155`; and it self-reports three defects in the source it reviewed.

## 2. Spot-verification against live files (18:07:15Z–18:09:36Z)

| Facts-report claim | Live | Verdict |
|---|---|---|
| `run_criterion8_red` at `scripts/phase5_verify.sh:127` | `127:run_criterion8_red() {` (also invoked `:328`) | **VERIFIED** (function start exact; the `–155` end was not re-derived here) |
| Red-leg evidence 35,134 B / 634 L / `c2c29cfb…97a46`, green 1,212 B / 11 L / `49e12730…fd057f`, both tracked+clean | re-measured this session (17:43–17:55 pass); both byte-identical to their `dfdef82` HEAD blobs | **VERIFIED** |
| §0 defect 1: review "required **two** changes" is FALSE — actually one required + one *minor* | `review-work-p5-c8-status-facts-s26.md` (2,965 B, 16:11:33Z, **CHANGES_REQUESTED**) numbers exactly three numbered items, of which item 2 carries the minor sub-note pattern; the earlier fix-review's own text separates "required change (untracked count)" from one "*Minor* line-range note" | **VERIFIED** (self-reported defect is real) |
| §2.1 "all untracked are `plans/work-*`/`plans/review-*`" FALSE — one untracked root file exists | `git status --porcelain` shows untracked root-level entries besides `plans/` | **VERIFIED** (self-reported defect is real) |
| CR item 2's replacement fact: `work-p5-c8-status-fix2-s25.md` exists, 11,252 B, sha `e7c42245f8d95ddc…`, untracked, created 14:00:21Z | `stat` = 11,252 B, mtime **14:00:21Z**, sha `e7c42245f8d95ddc45b0714e…`, `git ls-files` → 0 | **VERIFIED** — so the facts report's "does not exist / no claims to verify" absence claim was already stale at its own 14:34–14:36Z capture |
| INDEX `:18` row 8 PRESENT with proper header | row 8 = "**PRESENT** … Native-import failure AND exit ≠ 0; paired with c3" | **VERIFIED** |

## 3. Review state (first-marker rule, all `plans/review-*c8*`)

Tally at 18:09:36Z: **7 APPROVED / 10 CHANGES_REQUESTED**, 0 BLOCKED, 17 files. The review *of the status-facts
document itself* is **CHANGES_REQUESTED** (16:11:33Z) with three required changes: (1) verify the assigned source,
not a different document; (2) report the absence claim as stale history, not a live verification — with the
fix2-s25 existence proof quoted above, and "do not claim to have reproduced the earlier `cat`/`find`/`grep` empty
results"; (3) qualify the Git-history inference instead of endorsing it. No re-review of status-facts has landed
since, so **that document is currently unapproved**, even though the newest overall C8-scoped verdicts are
APPROVED (`…approval-status-s26` 16:55:13Z, `…latest-facts-s26` 17:43:03Z — which verify evidence identity and
citations, not the status-facts document).

## 4. Verdict

**C8's status facts re-verify on every live-checkable point** (evidence identities, `run_criterion8_red:127`,
INDEX row, both self-reported defects), but the facts document itself stands **CHANGES_REQUESTED since 16:11:33Z**
and its headline absence claim ("`status-fix2-s25` does not exist") was already false at capture time — the CR
review's existence proof reproduces exactly (11,252 B, `e7c42245…`, 14:00:21Z, untracked). The criterion-8
position is unchanged: evidence PRESENT, criterion **not certified** (`phase5_verify.sh` not approved as a gate,
c8/c3 pairing partial, B2 concern open), as the facts report itself states at §6.
