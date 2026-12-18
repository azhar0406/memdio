# Phase 5 — C16 companion destination check (read-only)

**Date:** 2026-12-18 · **Working tree:** `phase5-parity` @ HEAD `e1b9066` (drifted beyond the plan's pinned `387ac31`) · **Mode:** read-only; no edits, no builds, no git mutations, no benchmarks, no network.

## 1. Required companion artifact path + filename

Per `plans/work-p5-c16-completion-plan-s24.md` §5 (L147–150) and §8 (L252–254):

- **Path:** `phase5-results/`
- **Filename:** `c16-divergence-review-completion-s24.md`
- **Full path:** `phase5-results/c16-divergence-review-completion-s24.md`

The plan recommends this exact name and is explicit that the completion is a **companion file** — it opens by citing the truncated original and supersedes the register — and that the completing session writes **only** that file (never the original, never `decisions.md`/ledger without authorization; §5 L147–150, §7 L252–254, §8 L258–264).

Note on HEAD drift: the plan anchors everything to HEAD `387ac31` (committed 2026-12-17 08:31:46Z). Live HEAD is now `e1b9066` (and the review file itself notes HEAD drifted to `c53a224` at its verification time). The companion destination is unaffected by the drift — the path/filename is fixed regardless of which HEAD the completion records.

## 2. Required section headings (§A–§H, in order)

Per plan §5 (L152–180), the completion contains exactly these sections, in this order:

| # | Heading | Content (verbatim from plan §5) |
|---|---------|----------------------------------|
| §A | D5 completion | Current PyO3 export/caller scope (`lib.rs:712–713` wrap `mc3m_encode_py`/`mc3m_decode_py`; re-export at `lib.rs:42`; `mc3m_bytes_to_slots`/`mc3m_slots_to_bytes` NOT PyO3-exported). State whether absence in `memdio_rs` is a shipped divergence or out-of-scope, **evidence-based** (no assertion without a caller/usage check). If unresolved, mark D5 **UNFINISHED**, not UNDOCUMENTED-DEVIATION. |
| §B | Corrected deviation-register summary table | The §3 table (plan §3 L87+, corrected D2: 960 samples @48kHz → 481 bins @50Hz; Rust pow2 pad ≥4×960=4096 → 2049 bins @11.71875Hz), with heading-vs-corrected status, `decisions.md` entry or "none", evidence file or "none", and disposition. D1/D4 marked retracted/rescinded (stale headings fixed). |
| §C | D3 independent re-analysis (RC1) | Full-block vs partial-block for **both** Rust and Python, caller-fallback behavior, CRC-before-ECC and conditional zlib, the relevant existing tests, and a list of **unproven outcomes flagged as risks** (no asserted `Ok(String)` difference). Conclude D3 is **open/risk**, not confirmed-divergent. |
| §D | `decisions.md` cross-check | Map every intentional deviation to an approved entry (Ruling A `v1797096661` closes H7/H8 = E1/E2-signal; Ruling B `v1797096405` = per-surface assertions). List any deviation with **no** entry — D3 and D5 are the candidates; the criterion is failed for those only if they are confirmed intentional+shipped, which is not yet established. |
| §E | Phase-5 evidence-record confirmation | For each deviation that remains, name the evidence file or state "no evidence record exists" (criterion requires each intentional deviation be recorded in Phase 5 evidence). |
| §F | Criterion-16 conclusion / verdict | See §6 (L184–207): **PENDING**, with the distinct resolution paths — no pre-authorized exception. Do not record APPROVED; do not pre-fill an APPROVED ruling. |
| §G | HEAD provenance | Primary review = `c1ec536`; completion = `387ac31`; list the Rust source/test/`decisions.md` files changed between them (`git diff --name-status c1ec536..HEAD` = 2,710 entries, incl. `memdio-rs/src/{dsp,lib,multichannel}.rs`, `memdio-rs/tests/{byte_parity,dsp_parity_and_ecc}.rs`, `decisions.md`). |
| §H | Read-only / files-changed closing | Mode note mirroring L9 (the L9 read-only note at L5–L9: "`phase5-results/c16-divergence-review.md` was **not** edited; it is inspected, pinned by hash, and left byte-exact. No source edits, no git mutations, no benchmarks, no network."). |

The companion must **open by citing** the truncated original (sha256 `f8c77bdc…`, 15,496 B, ends mid-D5) and **record HEAD `387ac31`** (plan §5 L148–150), and it must state it supersedes the register (plan §5 L148–150).

Section contents are fixed by the plan, not by the reviewer; the reviewer (review file §1, lines 31–41) verifies the plan's live references and the required structure but does not define it.

## 3. `phase5-results/INDEX.md` reference status

**The companion file is NOT referenced anywhere in `phase5-results/INDEX.md`.** Verified by direct check at HEAD `e1b9066`:

- `grep -n "c16\|completion" phase5-results/INDEX.md` → only three matches, all for the TRUNCATED ORIGINAL (`c16-divergence-review.md`), not for a completion file:
  - L26: `| 16 | No divergent shipped path / exception | `c16-divergence-review.md` | **PENDING** | Manual review, each deviation with `decisions.md` id. Needs rerun after source fixes land. |`
  - L50: `- **Entirely missing (5):** c5, c6, c7, c13, c16. …`
  - L55: `- **PENDING rerun after source fixes:** c5, c6, c7, c9, c16. …`
  - L74: `- `plans/work-p5-rerun-checklist-s23.md` — exact commands… for regenerating … c16.`
  - L79: `1. **Rerun after source fixes land:** Regenerate c5, c6, c7, c9, c16 using `work-p5-rerun-checklist-s23.md`. …`
- `grep -in "completion\|companion" phase5-results/INDEX.md` → no matches (exit 1).
- `ls phase5-results/ | grep -i "completion"` → no matches (exit 1); the companion file does **not** exist (`phase5-results/` contains `c16-divergence-review.md` and no `c16-divergence-review-completion-s24.md`).

Implication: the INDEX.md currently reports criterion 16 as **PENDING** with the primary review as its sole evidence file. No INDEX edit is authorized by this read-only plan or by the completion plan, and none is needed for the companion to land — the companion is an additional evidence artifact, not a replacement. If a forward-fix writes the companion, it is expected to be listed/recorded by the supervisor/owner (a separate step); this check only confirms absence and does NOT create or edit INDEX.md.

## 4. Original-file-untouched assertion

The original `phase5-results/c16-divergence-review.md` MUST remain byte-exact and is NOT edited by this check (or by the companion). Verified live at HEAD `e1b9066`:

- `sha256sum phase5-results/c16-divergence-review.md` →
  `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` (matches pin; the review file re-verified the same hash at 387ac31)
- `wc -c phase5-results/c16-divergence-review.md` → `15496` bytes
- `tail -c 40 phase5-results/c16-divergence-review.md` → ends with `src/lib.rs:641-735` + two newline-less bytes `` (`#[` — od -c tail: `s r c / l i b . r s : 6 4 1 - 7 3 5 ` ( `#` `[`, no newline). Confirms the truncation: D5 heading body is missing, last byte is `[`.
- `git status --short phase5-results/` → no modifications (only untracked other files); the file is tracked (`dfdef82 wip(s24): preserve session 24 work…`).

The pin to keep is sha256 `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`, 15,496 B, ending mid-D5 fragment `(`#[` with no trailing newline. The completion plan §8 (L263–264) / review file (§4) and the original truncated review's own read-only note all require byte-exact retention; the companion must cite this pin, not the edited file.

## 5. HEAD drift note

- Plan/review anchor HEAD: `387ac31` (committed 2026-12-17 08:31:46Z); primary review records earlier HEAD `c1ec536` (an ancestor of both).
- Review file note: `git rev-parse --short HEAD` shows HEAD has drifted (review notes `c53a224` at its verification time).
- Live HEAD at this check (2026-12-18): `e1b9066`.
- Line-number citations in the primary review (e.g., `lib.rs:641-735`, `dsp.rs:204–222`) are anchored to the original's c1ec536/387ac31-era tree, NOT to the current tree — the completion plan §9 open item 5 (L278–280) requires re-anchoring all citations to the completion's recorded HEAD (`387ac31`) in §G/§A.
- The companion destination itself is HEAD-independent; only its contents (§A line refs, §G provenance) are HEAD-dependent.

## 6. decisions.md rulings referenced by §D (live at HEAD `e1b9066`)

- `v1797096405` (L127): Phase 5 parity predicate wording — rename to codec byte-parity, per-surface exact assertions (header bytes, zlib stream, RS blocks, MC3M slots, normalized signal array). Votes + supervisor decision recorded at L127–L142. Mapped as Ruling B.
- `v1797096661` (L144): OQ-2/OQ-3 (R3 signal and zlib byte parity) — Decision: A = authorize H7 (Cargo.toml zlib-compatible backend) and H8 (shared polynomial sin/cos for signal generation), full byte parity, no exception. Recorded at L144–L156. Mapped as Ruling A (H7/H8 = E1/E2-signal).
- D3 and D5 are the §D no-entry candidates (neither deviation has an approved `decisions.md` entry): D3 (partial-block fallback, RC1) and D5 (export scope, unestablished). Per plan §D (L166–170), the criterion fails for them only if confirmed intentional+shipped — not yet established.

## 7. Conclusion

The companion destination is unambiguous and unambiguous in filename:

- **Target:** `phase5-results/c16-divergence-review-completion-s24.md`
- **Sections §A–§H in the plan's fixed order**, opening with the truncated-original citation (sha256 `f8c77bdc…`, 15,496 B, ends mid-D5 `(`#[`) and supersedes-the-register statement, recording HEAD `387ac31`
- **INDEX.md does not reference or list the companion** — do not edit INDEX.md (not authorized by this plan); the companion is an added evidence artifact, not a replacement for the PENDING row
- **Original file untouched and pinned byte-exact** at sha256 `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` (15,496 B)
- C16 stays **PENDING** — no pre-authorization, no verdict flip; the completion must not record APPROVED

**Note (HEAD drift, non-blocking for destination):** the plan/review pin `387ac31`; live HEAD is `e1b9066`. The companion must record the plan's pinned HEAD `387ac31` as the completion anchor (per plan §5 L148–150, §3, §9 open item 5), and §G must list files changed c1ec536→HEAD; the drift note is informational and does not change the destination.

Read-only check; no files edited (this file only, as a new plans/ artifact).
