# P5 C16 companion preservation verify (s26)

**Task:** Verify the claims in `plans/work-p5-c16-preservation-check-s25.md` (s25) against live files.
Write this report only.

**Mode:** READ-ONLY. This file is the only write. No source, evidence, plan artifact or Git file was
edited, appended, padded, re-flowed or deleted; no test, build, benchmark, probe or network action.
All figures are point-in-time captures at the current HEAD, observed this session; not a baseline.

**Capture:** 2026-12-17 (session 26) · **HEAD:** `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(branch `phase5-parity`) — identical to the HEAD s25 captured at `2026-12-17T11:45:32Z`.

**Verdict: PASS.** Every claim in s25 reproduces at the current HEAD with no discrepancies. s25's
seven verification points (`§2` P1–P7, `§3` six companion artifacts, `§4` seven cited hashes,
`§5` structural/review anchors, `§6` disposition) were all re-checked live and match.

---

## §2 Original-file preservation — PASS (P1–P7)

| Point | Check | s25 claim | Live (session 26) | Match |
|---|---|---|---|---:|
| P1 | Full SHA-256 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` | ✓ |
| P2 | Size + newline count | 15,496 B; `wc -l` 243; `splitlines()` 244 | 15,496 B; `wc -l` 243; `splitlines()` 244 | ✓ |
| P3 | Truncation signature | `tail -c 5 \| od -c` → `` ( ` # [ ``; last byte `[`, no trailing `\n` | `` ` # [ `` (last byte `[`, no trailing `\n`) | ✓ |
| P4 | Git clean | `git status --short` empty on file and on all of `phase5-results/` | both empty | ✓ |
| P5 | Byte-identical to HEAD blob | `git show HEAD:` = 15,496 B, same SHA, byte-equal | 15,496 B, SHA `f8c77bdc…`, `b == head` True | ✓ |
| P6 | No companion in `phase5-results/` | no `*completion*`/`*companion*` file (outside snapshot trees) | none found | ✓ |
| P7 | Truncation facts vs approved plan | 15,496 B / 243 + 1 / `f8c77bdc…` / last byte `[` | all match | ✓ |

The original `phase5-results/c16-divergence-review.md` is byte-preserved at HEAD: it equals its own
HEAD blob, stays dirty-free, and keeps its known truncation (D5 ends mid-line at L244). This check
does not repair it.

## §3 Companion artifact set — all reproduce

| Artifact | s25 size / lines | Live size / lines | s25 first-16 SHA | Live first-16 SHA | Track state |
|---|---|---|---|---|---|
| `plans/phase5-c16-truncation-companion-draft-s24.md` | 37,000 / 494 | 37,000 / 494 | `7fd5e929ec78183e…` | `7fd5e929ec78183e…` | tracked |
| `plans/phase5-c16-truncation-companion-draft-fix-s24.md` | 45,572 / 570 | 45,572 / 570 | `cfc6e668f41f7389…` | `cfc6e668f41f7389…` | untracked |
| `plans/phase5-c16-truncation-companion-draft-fix-s24-report.md` | 2,966 / 43 | 2,966 / 43 | `aa2c27e585c86c42…` | `aa2c27e585c86c42…` | untracked |
| `plans/review-phase5-c16-truncation-companion-draft-s24.md` | 2,198 / 12 | 2,198 / 12 | `931b24c80d4ee4b4…` | `931b24c80d4ee4b4…` | tracked |
| `plans/work-p5-c16-companion-verify-s24.md` | 11,071 / 154 | 11,071 / 154 | `19b572979a5479c9…` | `19b572979a5479c9…` | tracked |
| `plans/work-p5-c16-truncation-companion-preflight-s24.md` | 9,332 / 148 | 9,332 / 148 | `84e15877b157b199…` | `84e15877b157b199…` | tracked |

All pinned hashes, sizes and line counts reproduce; tracked/untracked state matches. The two newest
fix artifacts remain untracked — a durability consideration, not an inconsistency.

## §4 Seven cited full hashes — all reproduce

| Cited object | s25 (size / lines / hash) | Live | Match |
|---|---|---|---:|
| `phase5-results/c16-divergence-review.md` | 15,496 B / 243 / `f8c77bdc…` | 15,496 B / 243 / `f8c77bdc…` | ✓ |
| `plans/work-p5-c16-completion-plan-s24.md` | 17,730 B / 282 / `7ea6eb1e…d70384` | 17,730 B / 282 / `7ea6eb1e6845…` | ✓ |
| `plans/review-p5-c16-completion-plan-s24.md` | 4,272 B / 57 / `c4ebf4c9…f1568b` | 4,272 B / 57 / `c4ebf4c917db…` | ✓ |
| `plans/work-p5-c16-truncation-repair-plan-fix2-s24.md` | 41,360 B / 676 / `2b426561…b50688` | 41,360 B / 676 / `2b426561dae1…` | ✓ |
| `plans/review-work-p5-c16-truncation-repair-plan-fix-s24.md` | 3,087 B / 15 / `8e152650…e15a7` | 3,087 B / 15 / `8e152650e485…` | ✓ |
| `plans/phase5-exception-ledger.md` | 3,955 B / 19 / `337e32dc…b8f2c` | 3,955 B / 19 / `337e32dc48c8…` | ✓ |
| installed native `.so` (`memdio_rs_native.cpython-311…`) | 9,188,200 B / `d70bd1e9…fd6a5` | 9,188,200 B / `d70bd1e9227e1c05…b8bfd6a5` | ✓ |

The installed native extension is exactly 9,188,200 B with full SHA
`d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` — first-8 `d70bd1e9` and
last-5 `fd6a5` both match. (Note: a freshly built `memdio-rs/target/debug/libmemdio_rs_native.so`
and the two snapshot copies share this hash; the *installed* `.venv` extension is the one pinned.)

## §5 Structural / review-consistency — all reproduce

- **s24 draft** `plans/phase5-c16-truncation-companion-draft-s24.md`: companion text fenced
  `L69` (opens ````markdown```)–`L404` (closes). **§A–§H** at exactly `L116/153/168/322/334/346/366/387`.
  Pre-write pin region `L38–44`, post-write recheck `L491–494`, §5 scope note `L477–485` ("## 5. What
  this draft does not do") all present. ✓
- **draft-fix** `plans/phase5-c16-truncation-companion-draft-fix-s24.md`: **§A–§H** at exactly
  `L138/175/198/374/386/398/431/452`; `45,572 B` / SHA `cfc6e668…` equal the fix report's pin;
  `L1–18` state it is a DRAFT, not the companion, that the s24 draft is unedited, and that C16
  remains PENDING/BLOCKED. ✓
- **Review verdict** still `CHANGES_REQUESTED` ("**Verdict: CHANGES_REQUESTED.** …the draft carries
  unsupported corruption and criterion claims"). The review independently re-pins the original
  (byte-identical to HEAD, 15,496 B, 243 newlines, `f8c77bdc…`, unterminated final line) and states
  "All seven full hashes cited in the draft match their files" — corroborating s25. ✓
- No companion was written; none exists (see P6) — consistent with the authorization gate.

## §6 Disposition

**PASS.** The original is byte-identical to its HEAD blob and to every recorded pin (15,496 B /
`f8c77bdc…c1da` / 243 newline-terminated + unterminated L244). All companion-artifact hashes/sizes,
the seven cited full hashes, every line anchor, and the DRAFT-not-companion / authorization-gate
narrative reproduce at `e1b9066`. Open items are unchanged by this check: C16 remains
PENDING/BLOCKED with a truncated original, the fix draft stays untracked and unreviewed, and no
companion has been authorized.

*Read-only verify; numbers time-scoped to the current HEAD `e1b9066`. This report lives in `plans/`,
not `phase5-results/`.*
