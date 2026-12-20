# P5 C16 companion preservation check (s25)

**Task:** re-verify the original `c16-divergence-review.md` is byte-preserved at current HEAD and
check whether the companion draft / verify artifacts are internally consistent at current HEAD.

**Mode:** READ-ONLY. Only this report file was written; no source, evidence, plan artifact or Git
mutation; no companion write, test, build, benchmark, probe or network action.

**Capture:** 2026-12-17T11:45:32Z · **HEAD:** `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(branch `phase5-parity`). This is the same HEAD the s24 draft-fix report captured; the older verify
prep (`f206b1b`) and preflight (`df57c10`) explicitly say to re-anchor, which this check does.

## 1. Reproducible commands (read-only, from repo root)

```bash
git rev-parse HEAD
sha256sum phase5-results/c16-divergence-review.md
wc -c -l phase5-results/c16-divergence-review.md
tail -c 5 phase5-results/c16-divergence-review.md | od -c
git status --short phase5-results/c16-divergence-review.md
git status --short phase5-results
git show HEAD:phase5-results/c16-divergence-review.md | sha256sum
python3 - <<'PY'
import hashlib, pathlib, subprocess
b = pathlib.Path('phase5-results/c16-divergence-review.md').read_bytes()
head = subprocess.run(['git','show','HEAD:phase5-results/c16-divergence-review.md'],
                      capture_output=True).stdout
print(len(b), hashlib.sha256(b).hexdigest(), b == head)
PY
```

## 2. Original-file preservation — PASS (P1–P7 all reproduce)

| Point | Check | Live value at `e1b9066` |
|---|---|---|
| P1 | Full SHA-256 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` ✓ |
| P2 | Size + newline count | 15,496 B; `wc -l` = 243 (= 243 newline-terminated lines + unterminated L244; `splitlines()` = 244) ✓ |
| P3 | Truncation signature | `tail -c 5 \| od -c` → `  ( ` #  [` (last byte `[`, **no trailing newline**) ✓ |
| P4 | Git clean | `git status --short` on the file and on all of `phase5-results/` are both **empty** ✓ |
| P5 | Byte-identical to HEAD blob | `git show HEAD:…` is 15,496 B with the same SHA-256 and compares byte-for-byte equal ✓ |
| P6 | No companion in `phase5-results/` | `c16-divergence-review-completion-s24.md`, `…-completion.md`, `…-companion-s24.md` and any other `*completion*`/`*companion*` file (outside snapshot trees) are all **absent** ✓ |
| P7 | Truncation facts vs approved plan | 15,496 B / 243 + 1 lines / `f8c77bdc…` / last byte `[` — all match the pins in the draft and verify prep ✓ |

The original is therefore **byte-preserved at the current HEAD**, not merely "present": it matches
its own HEAD blob exactly, remains dirty-free, and has not been appended, padded, continued or
re-flowed. The known truncation (D5 ends mid-sentence at L244) is unchanged and remains a real
defect — this check does not repair it.

## 3. Companion artifact set — hashes/sizes still reproduce

| Artifact | Live size / lines | Live SHA-256 | Claimed in | Track state |
|---|---|---|---|---|
| `plans/phase5-c16-truncation-companion-draft-s24.md` (superseded draft) | 37,000 B / 494 | `7fd5e929ec78183ef1f4ac76d159c63072a53126f5601e55319f60787385af01` | fix report L41 (`7fd5e929…5af01`), verify prep L4 (494 lines) | tracked |
| `plans/phase5-c16-truncation-companion-draft-fix-s24.md` (current draft) | 45,572 B / 570 | `cfc6e668f41f7389c9391f87b31eacce8cbe7308b2a9c676cfdcf8088546b72e` | fix report L3 (exact match) | **untracked** |
| `plans/phase5-c16-truncation-companion-draft-fix-s24-report.md` | 2,966 B / 43 | `aa2c27e585c86c429a28a5b9f67820bd729668843c6f767727b50491b4f4d317` | (not hash-pinned by another artifact) | **untracked** |
| `plans/review-phase5-c16-truncation-companion-draft-s24.md` | 2,198 B / 12 | `931b24c80d4ee4b415a4b687654542f464c86cad477c0294250686a654ea35f4` | verify prep L20 (12 lines) | tracked |
| `plans/work-p5-c16-companion-verify-s24.md` (verify prep) | 11,071 B / 154 | `19b572979a5479c919ca9f18d66bbed4c28248f280db5230942446c78e7c9e4c` | self (154 lines) | tracked |
| `plans/work-p5-c16-truncation-companion-preflight-s24.md` | 9,332 B / 148 | `84e15877b157b1998b18095916cd936b158b4c5e022d76428e38a411dc1c358c` | self (148 lines) | tracked |

All pinned hashes and line counts reproduce; the two newest fix artifacts are untracked, which is a
durability consideration, not an inconsistency.

**Key distinction preserved across artifacts:** the draft is a DRAFT, not the companion; every
artifact states that a real write to `phase5-results/` needs an explicit authorized task, a
pre-write hash match and a post-write recheck. C16 remains PENDING/BLOCKED, no route or exception
selected. The companion's absence is consistent with that gate.

## 4. The seven full hashes cited in the s24 draft — all reproduce

The review's "Verified" claim (all seven full hashes cited in the draft match their files) was
re-checked; the draft contains exactly **7 unique** 64-hex strings, and each resolves at current
HEAD:

| Cited object | Claim | Live check |
|---|---|---|
| `phase5-results/c16-divergence-review.md` | 15,496 B, `wc -l` 243, `f8c77bdc…` | MATCH (§2) |
| `plans/work-p5-c16-completion-plan-s24.md` (A–H spec) | 17,730 B, `wc -l` 282, `7ea6eb1e…d70384` | MATCH — `splitlines()` is 283 because the file has no trailing newline; `wc -l` is 282 as claimed |
| `plans/review-p5-c16-completion-plan-s24.md` | 4,272 B, 57 lines, `c4ebf4c9…f1568b` | MATCH |
| `plans/work-p5-c16-truncation-repair-plan-fix2-s24.md` | 41,360 B, 676 lines, `2b426561…b50688` | MATCH |
| `plans/review-work-p5-c16-truncation-repair-plan-fix-s24.md` (fix1 review) | 3,087 B, 15 lines, `8e152650…e15a7` | MATCH (note: the draft correctly names the *fix1* review; a review of fix2 does not exist) |
| `plans/phase5-exception-ledger.md` | 3,955 B, 19 lines, `337e32dc…b8f2c` | MATCH |
| installed native `.so` | 9,188,200 B, `d70bd1e9…fd6a5` | MATCH |

## 5. Structural and review-consistency checks

- The s24 draft's proposed companion text remains fenced at **L69–L404**; A–H sections present at
  L116/153/168/322/334/346/366/387; pre-write pin at L38–44, post-write recheck at L491–494; §5
  scope note at L477–485. All anchors cited by the verify prep still resolve.
- The draft-fix supersedes the s24 draft: the fix file (L1–18) explicitly says it is a DRAFT, not
  the companion, that the s24 draft is unedited, and that C16 stays PENDING/BLOCKED. Its 45,572 B /
  SHA-256 still equal the fix report's three-way pin.
- The review's **CHANGES_REQUESTED** verdict still applies to the s24 draft. In the fix draft the two
  RCs are visibly addressed: RC1's full-frame corruption sentence is quoted only as **removed /
  retracted inference** (L37, L527), and RC2's "intentional **and** shipped" wording is quoted only
  as **eliminated** while §D/§F now state criterion 16's two independent clauses (L38). The fix
  draft still carries all eight §A–§H headings (L138/175/198/374/386/398/431/452). The fix draft
  itself has **not** been independently re-reviewed; do not read this hash-consistency check as an
  approval of its content.
- No artifact claims the companion was written, and none exists — consistent with the gate.

## 6. Disposition

**PASS on preservation and consistency.** The original is byte-identical to its HEAD blob and to
every recorded pin (15,496 B / `f8c77bdc…c1da` / 243 + unterminated L244); all artifact hashes,
sizes, cited full hashes, line anchors and the DRAFT-not-companion / authorization-gate narrative
reproduce at `e1b9066`. Open items are unchanged by this check: C16 remains PENDING/BLOCKED with a
truncated original, the fix draft is untracked and unreviewed, and no companion has been authorized.

*Read-only check; numbers time-scoped to 2026-12-17T11:45:32Z. This report lives in `plans/`, not
`phase5-results/`.*
