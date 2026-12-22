# P5 C16 companion preservation check — corrected (fix, s25)

**Task:** revise `plans/work-p5-c16-preservation-check-s25.md` (7,850 B, 110 lines) against
`plans/review-work-p5-c16-preservation-check-s25.md` (CHANGES_REQUESTED, 2 required changes).
This file is the corrected report; §2–§6 are the check, §1 is the reproduction procedure that
now covers every assertion it relies on.
**Mode:** READ-ONLY. Only this report file was written. No source, evidence, plan artifact, companion,
fixture, config or Git state was modified; no tests, builds, benchmarks, probes or network calls.
Commands used: `git rev-parse/status/show/ls-files/check-ignore`, `sha256sum`, `stat`, `wc`,
`tail`/`od`, `sed`, `grep`, `find`, `cmp`, plus the read-only assertion script in §1.
**Capture:** 2026-12-17T13:07–13:11Z (assertion script last run 13:11Z, exit 0).
**Worktree/HEAD:** `/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); shared/dirty worktree
(`M status.md` plus untracked `plans/*` from concurrent sessions); `phase5-results/` is clean.
**Original under check:** `phase5-results/c16-divergence-review.md` (tracked, truncated).

---

## 0. Review-change closure

| Review change | Resolution in this report |
|---|---|
| **RC1** — correct the "every artifact" authorization-gate overclaim | §3.2 replaces the blanket sentence with a per-artifact table citing the exact locations. Only the s24 draft (§1), the fix draft (§2) and the preflight (§3) state the full three-element gate; the verify prep states the three as a requirement; the fix report and the s24 review name the gate only. |
| **RC2** — reproduction must cover the preservation-check verdict, not only the original file | §1 is a single fail-fast script that asserts: HEAD, P1–P5 original-file facts, P4 clean state, the six-artifact table (size/lines/hash/tracked state), the seven full hashes, the "7 unique hashes" count, the draft/fix fences and A–H anchors, the retraction line, the per-artifact gate wording, and the absence searches (P6). Any mismatch aborts non-zero. |

---

## 1. Reproduction procedure (read-only, fail-fast)

Run from the repository root. `set -euo pipefail` makes every assertion fatal: a wrong hash, size,
line count, tracked state, anchor, or an unexpected companion file exits non-zero instead of merely
printing a value. (Negative control: `bash -c 'set -e; test "abc" = "abd"; echo unreachable'` exits 1
and prints nothing.) Last run 2026-12-17T13:11Z at `e1b9066`: **exit 0, `ALL CHECKS PASSED`**.

```bash
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
ORIG=phase5-results/c16-divergence-review.md
DRAFT=plans/phase5-c16-truncation-companion-draft-s24.md
FIX=plans/phase5-c16-truncation-companion-draft-fix-s24.md
REPORT=plans/phase5-c16-truncation-companion-draft-fix-s24-report.md
REVIEW=plans/review-phase5-c16-truncation-companion-draft-s24.md
VERIFY=plans/work-p5-c16-companion-verify-s24.md
PREFLIGHT=plans/work-p5-c16-truncation-companion-preflight-s24.md
SO=.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so

# HEAD and original-file preservation (P1-P5)
test "$(git rev-parse HEAD)" = e1b9066412d4eb7e9ed3dc483d6f527803f186cb
test "$(sha256sum "$ORIG" | cut -d' ' -f1)" = f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da
test "$(wc -c < "$ORIG")" = 15496
test "$(wc -l < "$ORIG")" = 243
test "$(tail -c 1 "$ORIG" | od -An -c | tr -d ' \n')" = '['
cmp -s "$ORIG" <(git show HEAD:"$ORIG")
test -z "$(git status --porcelain "$ORIG")"
test -z "$(git status --porcelain phase5-results)"

# artifact table: path size lines sha tracked|untracked
check() {
  local f=$1 s=$2 l=$3 h=$4 t=$5
  test "$(stat -c %s "$f")" = "$s"
  test "$(wc -l < "$f")" = "$l"
  test "$(sha256sum "$f" | cut -d' ' -f1)" = "$h"
  if [ "$t" = tracked ]; then git ls-files --error-unmatch "$f" >/dev/null 2>&1
  else ! git ls-files --error-unmatch "$f" >/dev/null 2>&1; fi
}
check "$DRAFT" 37000 494 7fd5e929ec78183ef1f4ac76d159c63072a53126f5601e55319f60787385af01 tracked
check "$FIX" 45572 570 cfc6e668f41f7389c9391f87b31eacce8cbe7308b2a9c676cfdcf8088546b72e untracked
check "$REPORT" 2966 43 aa2c27e585c86c429a28a5b9f67820bd729668843c6f767727b50491b4f4d317 untracked
check "$REVIEW" 2198 12 931b24c80d4ee4b415a4b687654542f464c86cad477c0294250686a654ea35f4 tracked
check "$VERIFY" 11071 154 19b572979a5479c919ca9f18d66bbed4c28248f280db5230942446c78e7c9e4c tracked
check "$PREFLIGHT" 9332 148 84e15877b157b1998b18095916cd936b158b4c5e022d76428e38a411dc1c358c tracked

# the seven full hashes cited by the s24 draft
check plans/work-p5-c16-completion-plan-s24.md 17730 282 7ea6eb1e6845ec0fdc46b85ec0d75c72246e28577943fd86dddb474974d70384 tracked
check plans/review-p5-c16-completion-plan-s24.md 4272 57 c4ebf4c917dbf8322aaa17f8ebbe36443af84425951ac62f2196da2a97f1568b tracked
check plans/work-p5-c16-truncation-repair-plan-fix2-s24.md 41360 676 2b426561dae1e0ab69672f159fde8aefdc7977dcf45c717c9eb55ff8c1b50688 tracked
check plans/review-work-p5-c16-truncation-repair-plan-fix-s24.md 3087 15 8e152650e485dce82c2253985da7b51137a6edd1ad2f54709c515cc53a1e15a7 tracked
check plans/phase5-exception-ledger.md 3955 19 337e32dc48c81f4ea8caabd7102380948bbfcb0454403ac47adf85e7914b8f2c tracked
test "$(stat -c %s "$SO")" = 9188200
test "$(sha256sum "$SO" | cut -d' ' -f1)" = d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5
test "$(grep -oE '\b[0-9a-f]{64}\b' "$DRAFT" | sort -u | wc -l)" = 7

# fences and A-H anchors
test "$(grep -n '^````markdown$' "$DRAFT" | cut -d: -f1)" = 69
test "$(grep -n '^````$' "$DRAFT" | cut -d: -f1)" = 404
for n in 116 153 168 322 334 346 366 387; do sed -n "${n}p" "$DRAFT" | grep -q '^## §[0-9A-H]'; done
test "$(grep -n '^````markdown$' "$FIX" | cut -d: -f1)" = 91
test "$(grep -n '^````$' "$FIX" | cut -d: -f1)" = 470
for n in 138 175 198 374 386 398 431 452; do sed -n "${n}p" "$FIX" | grep -q '^## §[0-9A-H]'; done
sed -n '528p' "$FIX" | grep -q 'must be measured, not deduced'

# authorization-gate wording, per artifact (line-pinned; see §3.2)
sed -n '52p' "$DRAFT"   | grep -q 'Explicit authorized task naming the companion path'
sed -n '73p' "$FIX"     | grep -q 'Explicit authorized task naming the companion path'
sed -n '57,58p' "$PREFLIGHT" | grep -q 'explicit authorized task'
sed -n '60,61p' "$PREFLIGHT" | grep -q 'Pre-write hash check\|Post-write hash check'
sed -n '27,28p' "$VERIFY" | tr '\n' ' ' | grep -qE 'explicit +authorized task naming the path'
sed -n '42p' "$REPORT"  | grep -q 'authorization gate'
sed -n '12p' "$REVIEW"  | grep -q 'authorization gate'

# no companion/completion file under phase5-results (snapshot tree excluded by design)
test -z "$(find phase5-results -path '*source-snapshot*' -prune -o -type f \( -iname '*completion*' -o -iname '*companion*' \) -print)"
test -z "$(find phase5-results -path '*source-snapshot*' -prune -o -type f -name 'c16-divergence-review-*' -print)"
echo "ALL CHECKS PASSED"
```

Scope note: the `find` clauses intentionally prune the preserved snapshot copies under
`phase5-results/source-snapshot-*` (they contain historical trees, not live companions). If a
companion were ever written, both `-iname` patterns and the `c16-divergence-review-*` clause would
see it and the script would fail.

---

## 2. Original-file preservation — PASS (P1–P7)

| Point | Check | Live value at `e1b9066` (asserted in §1) |
|---|---|---|
| P1 | Full SHA-256 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` ✓ |
| P2 | Size + newline count | 15,496 B; `wc -l` = 243 (243 newline-terminated lines + unterminated L244; `splitlines()` = 244) ✓ |
| P3 | Truncation signature | last byte `[`, no trailing newline (`tail -c 1` → `[`; `tail -c 5 | od -c` → `` (`#[ ``) ✓ |
| P4 | Git clean | `git status --porcelain` empty for the file and for all of `phase5-results/` ✓ |
| P5 | Byte-identical to HEAD blob | `cmp` live file vs `git show HEAD:…` is silent; both 15,496 B / `f8c77bdc…` ✓ |
| P6 | No companion in `phase5-results/` | no `*completion*` / `*companion*` / `c16-divergence-review-*` file outside the snapshot trees ✓ |
| P7 | Truncation facts vs approved plan | 15,496 B / 243+1 lines / `f8c77bdc…` / last byte `[` — all match the completion-plan pins and the s24 draft's pre/post pins ✓ |

The original is **byte-preserved at HEAD**: it equals its own HEAD blob exactly, is dirty-free, and
has not been appended, padded, continued or re-flowed. The truncation (D5 ends mid-sentence at L244)
is unchanged and remains a real defect; this check does not repair it.

---

## 3. Companion artifact set and the authorization gate

### 3.1 Artifact table (live at `e1b9066`, all rows asserted in §1)

| Artifact | Size / lines | SHA-256 | Pinned in | Track state |
|---|---|---|---|---|
| `plans/phase5-c16-truncation-companion-draft-s24.md` (superseded draft) | 37,000 B / 494 | `7fd5e929ec78183ef1f4ac76d159c63072a53126f5601e55319f60787385af01` | fix report `:41` (`7fd5e929…5af01`), verify prep `:4` (494 lines) | tracked |
| `plans/phase5-c16-truncation-companion-draft-fix-s24.md` (current draft) | 45,572 B / 570 | `cfc6e668f41f7389c9391f87b31eacce8cbe7308b2a9c676cfdcf8088546b72e` | fix report `:3` (three-way pin: lines/B/sha) | **untracked** |
| `plans/phase5-c16-truncation-companion-draft-fix-s24-report.md` (fix report) | 2,966 B / 43 | `aa2c27e585c86c429a28a5b9f67820bd729668843c6f767727b50491b4f4d317` | not pinned elsewhere | **untracked** |
| `plans/review-phase5-c16-truncation-companion-draft-s24.md` (s24 draft review) | 2,198 B / 12 | `931b24c80d4ee4b415a4b687654542f464c86cad477c0294250686a654ea35f4` | verify prep `:20` (12 lines) | tracked |
| `plans/work-p5-c16-companion-verify-s24.md` (verification prep) | 11,071 B / 154 | `19b572979a5479c919ca9f18d66bbed4c28248f280db5230942446c78e7c9e4c` | self (154 lines) | tracked |
| `plans/work-p5-c16-truncation-companion-preflight-s24.md` (preflight) | 9,332 B / 148 | `84e15877b157b1998b18095916cd936b158b4c5e022d76428e38a411dc1c358c` | self (148 lines) | tracked |

All sizes, line counts, hashes and tracking states reproduce. The two newest fix artifacts are
untracked — a durability consideration, not an inconsistency.

### 3.2 Authorization-gate coverage — corrected, per artifact (RC1)

The superseded draft's blanket claim ("every artifact states that a real write needs an explicit
authorized task, a pre-write hash match and a post-write recheck") is **withdrawn**. The accurate
position:

| Artifact | What it actually says | Gate elements present |
|---|---|---|
| s24 draft | §1 table `:48–58`: row 1 "Explicit authorized task naming the companion path" (`:52`, **open** — this task authorizes `plans/` drafting only), row 2 pre-write hash check (`:53`), row 3 post-write hash check (`:54`), row 4 evidence header (`:55`); header `:14–16` | **all three**, as an operative table |
| fix draft | §2 table `:69–79`: same four rows (`:73` explicit task, `:74` pre-write, `:75` post-write, `:76` header); status `:14–18` (DRAFT, PENDING/BLOCKED) | **all three**, as an operative table |
| preflight | §3 "Authorization gate (hard stop)" `:53–67`: item 1 explicit authorized task naming the path (`:57–58`), item 2 pre-write hash (`:60`), item 3 post-write hash (`:61`), item 4 header (`:62`); conclusion `:34–35` | **all three**, as a hard-stop list |
| verify prep | §0 item 1 `:26–28`: the draft "must state: … requires an explicit authorized task naming the path, a pre-write hash match, and a post-write hash recheck"; P5 `:48` reads the draft's pre/post pins | the three are stated as a **requirement the draft must meet**, not as its own gate table |
| fix report | `:42`: "The companion write to `phase5-results/` remains behind the authorization gate; C16 stays PENDING/BLOCKED" | names the gate only; **does not enumerate** the three checks |
| s24 draft review | `:12`: "The draft retains A–H, the authorization gate, source-attribution caveat and pending disposition" | names the gate only; **does not enumerate** the three checks |

So: three artifacts carry the complete gate, one states it as an acceptance requirement, and two
mention it only generically. No artifact claims the companion was written.

---

## 4. The seven full hashes cited by the s24 draft — all reproduce

The s24 draft contains exactly **7 unique** 64-hex strings (asserted via `grep -oE` + `sort -u` =
7), each resolving at current HEAD:

| Cited object | Claim | Live check |
|---|---|---|
| `phase5-results/c16-divergence-review.md` | 15,496 B, `wc -l` 243, `f8c77bdc…` | MATCH (§2) |
| `plans/work-p5-c16-completion-plan-s24.md` (A–H spec) | 17,730 B, 282 lines, `7ea6eb1e…d70384` | MATCH (`splitlines()` = 283; no trailing newline) |
| `plans/review-p5-c16-completion-plan-s24.md` | 4,272 B, 57 lines, `c4ebf4c9…f1568b` | MATCH |
| `plans/work-p5-c16-truncation-repair-plan-fix2-s24.md` | 41,360 B, 676 lines, `2b426561…b50688` | MATCH |
| `plans/review-work-p5-c16-truncation-repair-plan-fix-s24.md` (fix1 review) | 3,087 B, 15 lines, `8e152650…e15a7` | MATCH (a review of fix2 does not exist) |
| `plans/phase5-exception-ledger.md` | 3,955 B, 19 lines, `337e32dc…b8f2c` | MATCH |
| installed native `.so` (`.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so`) | 9,188,200 B, `d70bd1e9…fd6a5` | MATCH; not git-tracked (`.venv` is ignored, `.gitignore:113`) |

---

## 5. Structural, status and review-consistency checks

- **s24 draft:** the proposed companion text is fenced at `:69–404` (opening 4-backtick "markdown"
  fence at `:69`, closing 4-backtick fence at `:404`); A–H headings at `:116` (§A), `:153` (§B),
  `:168` (§C), `:322` (§D), `:334` (§E), `:346` (§F), `:366` (§G), `:387` (§H); pre-write pin
  `:38–39` (10:25:57Z), post-write recheck `:41–44` (10:29:39Z), restated at `:491–494`; §5 scope
  note `:477–485`. All asserted.
- **fix draft:** fenced at `:91–470`; A–H headings at `:138/:175/:198/:374/:386/:398/:431/:452`;
  status `:1–18` states it is a DRAFT, supersedes the s24 draft as deliverable, and that the s24
  draft is unedited; `:528` records the retraction ("must be measured, not deduced"). All asserted.
- **C16 status:** DRAFT, **PENDING/BLOCKED**, no route/exception/approval selected (both drafts
  `:14–18` / `:13–18`; fix report `:42`).
- **Review standing:** the s24 draft carries CHANGES_REQUESTED
  (`review-phase5-c16-truncation-companion-draft-s24.md:3`); the two RCs are addressed in the fix
  draft as removals/rewrites (`:37–39`, `:526–529`), but **no review of the fix draft exists**
  (`plans/review-*truncation-companion-draft-fix*` absent). The single reference to the fix draft as
  "explicitly a draft" is in `plans/review-work-p5-c16-completion-sections-s25.md:11`, which reviews
  a different (s25) document. This hash-consistency check is **not** an approval of the fix draft.

---

## 6. Disposition

**PASS on preservation and consistency, with the authorization claim corrected.** The original is
byte-identical to its HEAD blob and to every recorded pin (15,496 B / `f8c77bdc…c1da` / 243
newline-terminated lines + unterminated L244, last byte `[`); the six-artifact table, the seven cited
full hashes, the fences/A–H anchors, the retraction line and the absence of any companion reproduce
at `e1b9066` under the fail-fast script in §1. The full write gate is stated by three artifacts, as a
requirement by one, and only named by two — not by "every artifact".

Open items are unchanged: C16 remains PENDING/BLOCKED with a truncated original; the fix draft is
untracked and unreviewed; no companion has been authorized or written; no criterion-16 disposition
has changed.

---

## 7. Read-only statement

Only `plans/work-p5-c16-preservation-check-fix-s25.md` was created. No other file was written; no
Git mutation, companion write, test, build, benchmark, probe or network call was made. The §1 script
was executed read-only (it only reads files and git objects) and exited 0; the negative control was
a pure string comparison. Numbers are time-scoped to the 2026-12-17T13:07–13:11Z capture.

**File created:** `plans/work-p5-c16-preservation-check-fix-s25.md`.
