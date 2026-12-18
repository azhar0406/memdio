# P5-C16-EVIDENCE-REVERIFY-BH-FIX-S27 — corrected live re-verification of `c16-divergence-review.md` (15,496 B / 243 newlines / `f8c77bdc`)

**Capture cutoff: 2026-12-18 08:21:21Z** (live re-read of the unchanged 15,496 B file; the prior s26 pass at 2026-12-17 18:07:15Z reproduced the same bytes).
Read-only: only this report written. The reviewed `plans/work-p5-c16-evidence-reverify-bh-s26.md` is left untouched; no source/plan/evidence edit, no Git mutation, no benchmark.
Repo `phase5-parity` @ `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

**Correction applied.** This report supersedes the register/verdict claims at reviewed-report `:21–23` and `:41–42` per `plans/review-work-p5-c16-evidence-reverify-bh-s26.md` (CHANGES_REQUESTED). The truncated file **does** contain a `## Deviation register` marker and per-item verdict text; what truncation prevents is a **completed consolidated D1–D5 register and final overall verdict**. C16 stays open.

## 1. Measured this pass

`phase5-results/c16-divergence-review.md` — the truncated primary C16 divergence review:

| Fact under test | Live value | Verdict |
|---|---|---|
| **15,496 B** | `stat -c %s` = 15,496 | **VERIFIED** |
| **243 newlines** | `wc -l` = **243**; `tr -cd '\n' \| wc -c` = **243**; `awk END{NR}` = **244** → 243 newline-terminated lines **plus one unterminated final line (L244)** | **VERIFIED**, and the 243/244 split is the file's real shape, not an error |
| **sha `f8c77bdc`** | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` | **VERIFIED**, 64-hex exact |
| Git state | `git ls-files --error-unmatch` → tracked; `git status --porcelain` → 0 entries for the file; `git check-ignore` → not ignored; mtime **2026-12-17T04:28:24Z** | tracked, clean, frozen |
| Truncation | tail bytes end `` `m e m d i a - r s / s r c / l i b . r s : 6 4 1 - 7 3 5 ` ( ` # [ `` — final byte **`[`** (0x5b), no trailing newline; L242 = D5 heading, L243 blank, unterminated L244 stops mid-`D5` citation | **VERIFIED truncated** |

The exact live tail string is `` `memdia-rs/src/lib.rs:641-735` (`#[` ``; the reviewed text spelled it `memdio-rs`, but byte-level re-read of L244 gives `memdia-rs`.

## 2. Register and verdict content actually present (corrects reviewed `:21–23`)

The truncated file is **not** devoid of register/verdict markers. Live `grep` of `phase5-results/c16-divergence-review.md`:

* **`## Deviation register` at L28**, with its **status legend at L30–L34** (`APPROVED` / `STALE-CLOSED` / `UNDOCUMENTED-DEVIATION`, the last being what criterion 16 forbids).
* **Per-item verdict text at L100, L155, L238–L240**: L100 `Verdict: **APPROVED** — class N1 …` (D2); L155 `**Verdict: substantive semantics are APPROVED and documented** …` (D3); L238–L240 `**Verdict: D3 is the only Rust silent-fallback that has no Python counterpart. D4 rescinded (pre-H8) …**`.
* **Six `### D…` headings**: L38 D1, L76 D1′, L80 D2, L110 D3, L178 D4, L242 D5.

What truncation actually removes is the **finish**, not the existence:

* **No completed consolidated D1–D5 register** — no summary table or row enumerating D1–D5 together (`grep -E '\| D[1-5] \|'` → 0 matches; no consolidated/overall/final heading beyond L28).
* **No final overall verdict** — the text ends at unterminated L244 mid-citation inside D5, before any synthesized D1–D5 conclusion.

Accurate statement: the register marker and per-item verdicts exist; a completed consolidated register and final overall verdict do not. Preserve that distinction when citing C16.

## 3. Sole-artifact wording, scoped to the top-level entry (corrects reviewed `:21–23`)

* `ls phase5-results | grep -ci c16` = **1** (re-checked 08:21:21Z): the **top-level `phase5-results` C16-named entry** is only `c16-divergence-review.md` — no top-level continuation or follow-up artifact. This count is **directory-scoped only**; it is not an unrestricted "anywhere" proof.
* Recursive `find phase5-results -iname '*c16*'` additionally shows **three byte-identical snapshot copies**:
  * `phase5-results/source-snapshot-final-s24/tree/phase5-results/c16-divergence-review.md`
  * `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c16-divergence-review.md`
  * `phase5-results/source-snapshot-s24/tree/phase5-results/c16-divergence-review.md`
  All four files (primary + three snapshots) hash to `f8c77bdc…c1da`. The recursive copies are snapshots, **not continuations**: none contains a completed register or final verdict, so they do not close the review gap.

## 4. Corroboration (re-verified, unchanged)

* `phase5-results/INDEX.md:26` row 16 = **PENDING** ("Manual review, each deviation with `decisions.md` id"), while `:50` lists c16 among "**Entirely missing (5)**" — a live self-contradiction in the INDEX; the 15,496 B on-disk file settles it as *truncated, not missing*.
* `decisions.md`: **0** C16/E7/E8 entries in both the capture-relevant **206-line HEAD** version and the **221-line worktree** version (later post-capture decisions do not falsify the historical statement); HEAD `:190` and `:205` are the cited C12 MSRV rulings.
* `plans/work-p5-c16-brief-s26.md:57–58` and `plans/phase5-c16-truncation-companion-draft-fix-s24.md:50,:118,:457` support the "243 newline-terminated lines + one unterminated L244" wording.

## 5. Note on the task shorthand

"243 newlines" matches `wc -l`; a verifier who counts physical lines gets 244. Both are correct for this file; the pinning documents above spell out the split ("243 newline-terminated lines + one unterminated L244"), so no defect — but any new citation should keep that wording to avoid false discrepancy reports.

## 6. Verdict (corrects reviewed `:41–42`)

**All three task facts reproduce exactly at 2026-12-18 08:21:21Z — 15,496 B, 243 newline characters (244 physical lines incl. the unterminated L244), SHA-256 `f8c77bdc…c1da` — with truncation confirmed at byte level (last byte `[`, text stops mid-`D5` citation) and the file tracked/clean/frozen since 04:28:24Z.** C16 remains **open**: the truncated review **does** carry a `## Deviation register` marker, its L30–L34 status legend, and per-item verdicts at L100/L155/L238–L240, **but** has no completed consolidated D1–D5 register and no final overall verdict; there is still no `decisions.md` entry, and the INDEX contradicts itself about the file's status. The sole-artifact observation is limited to the top-level `phase5-results` C16-named entry; three byte-identical recursive snapshot copies exist but are not continuations. Nothing here can be closed by re-measurement alone — C16 needs the manual review the PENDING row already asks for.
