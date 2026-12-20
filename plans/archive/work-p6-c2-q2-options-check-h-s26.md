# P6 C2-Q2 options note — verification of `phase6-c2-q2-memdio-issues-options-s24.md` (s26, part H)

**Task:** verify claims in `plans/phase6-c2-q2-memdio-issues-options-s24.md` against live files.
**Mode:** READ-ONLY; only this report written; no source/plan/review/tracker edit, no Git
mutation, no checker run, no benchmark, no network.
**Cutoff:** 2026-12-17 **15:21:50–15:24:35Z** · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 0. Target identity and position in its own chain

`plans/phase6-c2-q2-memdio-issues-options-s24.md` — **647 B, 5 physical lines (only 4 newlines —
no final newline), mtime 06:51:10Z, tracked** (`git ls-files` rc=0). It is a 5-line compressed
note, not an options analysis: title + 3 numbered items + a "Decision" line.

**Chain:** this note → **CHANGES_REQUESTED** (`review-phase6-c2-q2-memdio-issues-options-s24.md`,
07:59:31, 23 lines, "3 factual errors") → `…-options-fix-s24.md` (2,427 B/40 L, 08:07:56) CR
08:15:12 → `…-fix2-s24.md` (7,737 B/123 L, 08:12:33) CR 08:16:46 → `…-fix3-s24.md` (20,988 B/
**350 L**, 08:23:36) **APPROVED 08:54:40**. So the audited file is the twice-superseded *original*;
the approved version is fix3. Its own successor cites it as the source of the very numbers the
review called wrong, so this check doubles as a provenance check on fix3's table.

Minor: the review headers "Reviewed: … (6 lines, 647 B)" — live line count is **5** (4 newline
characters); the byte count 647 is exact.

## 1. Claims verified true

| Claim (`:` line) | Live check |
|---|---|
| `:2` "memdio-issues.md is at the root" | `stat` = **376 B**, 4 lines, sha256 `dacc93c80d54e85ad667a11f4ffb3b4f727799974f94c025cb21f37b474e6b0f`, tracked + clean; `docs/history/memdio-issues.md` absent → still at root ✓ |
| `:3` refers to a "CRC Item" existing in the tracker | `memdio-issues.md:3` = "Worker `8de604c6` reported `memdio decode 35087515` … **CRC mismatch** … Not a blocker; flagged for a future store-integrity check" ✓ the item exists and is still open |
| `:4` Option A = keep at root, Option B = archive/move | matches the option set in the APPROVED fix3 note (`:214` "**A — keep at root as the live issues log** | **Recommended**"; B = move) ✓ |

## 2. Claims that are false or unreproducible

1. **`:2` "References are scattered across 15 files, with 75 total references across the
   project" — one half scoped-but-undocumented, the other unreproducible.**
   Live scopes measured at cutoff (`git grep` on tracked paths, token `memdio-issues`):
   all tracked paths **1,136 matching lines / 249 files** (1,293 occurrences); tracked Markdown
   **1,125 lines / 245 files**; **excluding the `phase5-results/` snapshot trees: 628 lines /
   111 files**; `plans/` only: 616 lines / 110 files; root-level `*.md`: 1 file.
   **No scope reproduces "75".** The "15 files" half is traceable: the approved fix3 note records
   "working tree, Markdown only … **38 lines / 15 files**" captured 08:20:43Z (`fix3:36–40`), and
   the review names that lineage ("the s23 audit's 15 files / 35 lines") — so 15 files is a real
   historical figure for one narrow scope, while **75 matches nothing then or now**, and the note
   states neither command nor scope. Under the note's own implied scope (project-wide) the correct
   live figure is ~1.1 k lines over ~250 files, i.e. an order of magnitude off.
2. **`:3` "CRC Item Handling: Not explicitly mentioned in the read-only audit plans … not present
   in the provided reference audit documentation" — false.** `grep -rl CRC plans/*.md` →
   **149 files**; specifically `…-options-fix3-s24.md:180` "## 4. CRC item — the open follow-up
   (retained)" with the tracker quote at `:187`, and the review's own Verified section states "The
   s23 ref-audit and both disposition analyses (s23 + s24 fix) cover CRC handling explicitly and
   recommend keep-root (Option A)". So the claim was already wrong at capture (06:51Z), not merely
   overtaken — which is why the review's required change 2 was to *cite* that analysis.
3. **`:4` "Decision: Keep at root (Option A) … pending further review" — a self-awarded decision
   that no authority record supports.** `decisions.md` has **zero** Q2 entries at cutoff, and the
   doc's own approved successor says the opposite of a decision: `fix3:227` "It is **not** a
   decision, ruling, selection, approval or authorisation. **Q2 is an open user [decision]**",
   reinforced at `fix3:233` ("…deletion, or any C2 edit of the tracker"). `plans/phase6-chunk-precheck.md:30,43`
   still lists Q2 as one of three open user rulings gating C2 (RUN GATED).
4. **`:4` risk framing is directionally right but numerically hollow** — "updates across ~75
   references if Option B is chosen" inherits the unreproducible 75; and the concrete
   link-consequence is verifiably small instead: an independent re-grep of all 7 Markdown
   destination forms (inline/image/URL-encoded/root-relative/reference-definition/wiki/HTML `href`)
   finds **0 active inbound links** to root `memdio-issues.md` (the 8 pattern hits are quoted grep
   examples inside plan docs, e.g. `work-p6-c2-q2-link-check-audit-s24.md:48`), so Option B's true
   link-update cost is zero — the real cost is prose/reference edits in ~110 plan docs, not links.
5. **`:3` "Risks … not if Option A (Keep Root) is chosen"** ✓ consistent with the APPROVED fix3
   consequence row (Option A = no C2 byte edit) — the one risk statement that survives review.

## 3. Review cross-check (the review itself is accurate)

The review's three "factual errors" reproduce exactly against live files: reference count
unreproducible (§2.1), CRC dismissal false (§2.2), rationale too thin (§2.3 — the file is a 376 B
single-entry live tracker, so "minimal immediate disruption" is not the load-bearing reason).
Its Verified section is right about the file and the analyses, with **one stale parenthetical**:
"memdio-issues.md exists at root (376 B, **untracked**)" — it has been **tracked and clean** since
HEAD `e1b9066` (committed 10:41:26Z, after the review's 07:59:31 capture).

## 4. Bottom line

**Of the note's five assertions, three are sound (tracker at root, CRC item exists, A/B option
shape) and two are defects: the "15 files / 75 references" measurement (15 files = an undocumented
narrow historical scope; 75 = unreproducible, live scope gives 1,136 lines / 249 files, or 628 /
111 excluding snapshots) and the "CRC … not explicitly mentioned" claim, which is false against
149 plan files including the option note's own approved successor (§4 at `fix3:180`); the closing
"Decision:" line overreaches — Q2 remains an open user decision with zero `decisions.md` entries,
as the approved fix3 note states verbatim.** These are the same three defects the 07:59:31Z review
listed, all three were corrected in the chain, and the chain ends **APPROVED** at 08:54:40Z on
fix3; the audited 5-line original remains unreviewed-clean and superseded.

## 5. Read-only compliance

Commands: `date`, `stat`, `wc`, `sed`, `awk`, `grep`, `git
rev-parse/ls-files/grep/diff/log`. Only this file written; no edits elsewhere; no Git mutation;
no checker run; no benchmark; no network.
