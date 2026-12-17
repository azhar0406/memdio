# P5 C16 truncation — review prep (s24)

**CAPTURE:** 2026-12-17 10:09Z · HEAD `df57c10` · **Mode:** read-only. Only this file written.
Every fact below was re-read live from disk at capture time; nothing was inherited from a
prior task. The input is `plans/work-p5-c16-truncation-status-note-s24.md` (217 L, 11,929 B,
capture 10:03–10:06Z, HEAD-at-capture `348427a`).

**Task:** for the reviewer of that status note, list the **verifiable facts** in three buckets —
(preservation, pending status, refs) — each with the **exact read-only command** to check it, the
**value the status note records**, and the **live value at this capture** (so the reviewer can
confirm the note did not copy a now-stale fact forward).

---

## 0. What the status note asserts (its own § 1/§ 2/§ 6/§ 9, abridged)

- The original evidence **is still truncated and preserved byte-exact** — `15,496 B`, `243`
  newline-terminated lines + **unterminated L244**, sha256 `f8c77bdc…c1da`, committed in that
  truncated state by `dfdef82`, working tree clean at capture.
- **No forward companion** exists (`phase5-results/*completion*` absent); the A–H completion
  content is specified (approved) but the companion is not written.
- **Both repair-track fixes are on disk and *not yet reviewed*.** Two *parent* docs were reviewed
  (one of them for the truncation audit, one for the completion plan — both **APPROVED**); two
  *parent* docs were reviewed as CHANGES_REQUESTED (the repair-plan, the context note) and the
  two *fixes* writing to those are the unreviewed units.
- **C16 is PENDING** (`INDEX.md` row 16); D3 open/risk, D5 unfinished, no route selected, no
  exception pre-authorized.
- The note's § 7 is explicitly a *"recheck, do not copy forward"* list — this prep re-runs it.

---

## 1. Preservation — the artifact is untouched (verifiable)

| # | assertion (in the note) | exact command (read-only) | note's recorded value | **live value at 10:09Z** |
|---:|---|---|---|---|
| 1 | size = **15,496 B** | `wc -c phase5-results/c16-divergence-review.md` | 15,496 | `15496` ✅ |
| 2 | `wc -l` = **243** (newline-terminated) | `wc -l phase5-results/c16-divergence-review.md` | 243 | `243` ✅ (L244 is the unterminated trailing line, not counted by `wc -l`) |
| 3 | sha256 = `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` | `sha256sum phase5-results/c16-divergence-review.md` | `f8c77bdc…c1da` | identical ✅ |
| 4 | ends mid-D5 at ``(`#[`` with **no trailing newline** (L244 unterminated) | `tail -c 40 phase5-results/c16-divergence-review.md \| od -c \| tail -2` | `…(`#[  (no newline) | last bytes `…(`#[  with **no `\n` byte** ✅ |
| 5 | committed **truncated** by `dfdef82`; working tree clean for this file | `git log --oneline -- phase5-results/c16-divergence-review.md` + `git status --short phase5-results/c16-divergence-review.md` | `dfdef82` (single add); status empty | one `dfdef82` add; `git status` empty ✅ |
| 6 | the truncation was real and single-commit (no recoverable prior complete version) | `git log --oneline -- phase5-results/c16-divergence-review.md` (only one commit touches the path) | single commit `dfdef82` | ✅ one commit, `dfdef82 wip(s24): preserve session 24 work, …` |

**Reviewer spot-check (one combined command):**
```bash
cd /home/node/work/memdio
sha256sum phase5-results/c16-divergence-review.md   # expect f8c77bdc…c1da
wc -c -l phase5-results/c16-divergence-review.md     # expect 15496 / 243
tail -c 40 phase5-results/c16-divergence-review.md | od -c | tail -2   # expect …(`#[  no \n
git log --oneline -- phase5-results/c16-divergence-review.md          # expect one dfdef82
```
All four reproduce at this HEAD (`df57c10`). **Preservation holds.**

---

## 2. Pending status — what the reviewer must verify as still-PENDING (not PASS)

| # | assertion | exact command | note | **live value** |
|---:|---|---|---|---|
| 7 | **C16 is PENDING** in the index | `sed -n '26p' phase5-results/INDEX.md` | row 16 = PENDING ("Needs rerun after source fixes land") | identical ✅ |
| 8 | D3 is **open/risk**, no same-input example yet | open `plans/work-p5-c16-truncation-repair-plan-fix-s24.md` and look for D3 disposition (not a command; this is a **content** fact) | D3 disposition = "open, risk, needs same-input example + exception ruling" | retained in the fix: "D3 ... open (risk, pending same-input example and exception ruling)" ✅ |
| 9 | D5 is **unfinished** (export scope not yet decided) | same content check | D5 = "unfinished (export scope not yet defined for `mc3m_bytes_to_slots` / `mc3m_slots_to_bytes`)" | retained in the fix: "D5 ... unfinished until the exported-surface decision lands" ✅ |
| 10 | **No route is selected** (E7/E8 not chosen; A/B/C not chosen) | content scan of both fixes for "selected" / "pre-label" | "no route selected; no pre-label" | both fixes carry "no pre-label; the three routes (E7/E8, A/B/C) are unselected" ✅ |
| 11 | **No exception is pre-authorized** (C16 cross-check RC2) | content scan | "no pre-authorized exception" | both fixes explicitly state no pre-authorized path ✅ |
| 12 | E2 (the H8 / `sincos_poly` ledger) is **stale** (the fixes flag it; the note's § 7 point 5 repeats it) | `grep -c 'sincos_poly' memdio-rs/src/dsp.rs` + `grep -c '_sincos_poly' memdio_rs/__init__.py` | E2 text in `decisions.md` is 2026-12-16 ("H8 absent"); the code has `sincos_poly` in both files | `dsp.rs` = **7** hits; `__init__.py` = **4** hits ✅ (the code *does* carry the symbols, so the "H8 absent" ledger line is stale, as the note asserts) |
| 13 | **Both 09:54/09:55 fixes have no review** (this is the headline pending item) | `ls plans/review-*c16*truncation* plans/review-work-p5-c16-truncation*` (the *existing* set) + `grep -rlF 'truncation-repair-plan-fix-s24\|truncation-context-fix-s24' plans/review-*` (expect empty) | "no later review of either fix at capture" | the 4 C16 truncation reviews present are for the 08:32/08:38 approveds + the 09:41/09:48 superseded parents; **none names either 09:54/09:55 fix** ✅ |

**Reviewer spot-check (one combined command):**
```bash
cd /home/node/work/memdio
sed -n '26p' phase5-results/INDEX.md                                                                   # C16 PENDING
grep -rlF 'truncation-repair-plan-fix-s24\|truncation-context-fix-s24' plans/review-*   2>/dev/null    # expect: (empty)
grep -c 'sincos_poly'   memdio-rs/src/dsp.rs   # 7
grep -c '_sincos_poly'  memdio_rs/__init__.py  # 4
```
All reproduce. **Pending status holds: C16 is PENDING; the two fixes are unreviewed.**

### Nuance the reviewer must not conflate (the one place a casual read goes wrong)

- **Parent docs** `work-p5-c16-truncation-repair-plan-s24.md` (09:41) and
  `work-p5-c16-truncation-context-s24.md` (09:48) were **reviewed** — as **CHANGES_REQUESTED**
  (3 RCs and 2 RCs respectively). The **fixes** to them (`-repair-plan-fix`, 24,357 B / 425 L;
  `-context-fix`, 9,202 B / 138 L) describe how they will close those RCs, but the fixes
  themselves have **no review file yet**. A reader could read "the parent is already
  CHANGES_REQUESTED" and (mistakenly) mark the *fix* "not needed"; the actual state is "the
  parent was reviewed & had RCs; the fix *addresses* the RCs but awaits its own review."
- The **approved** docs (`work-p5-c16-truncation-audit-s24.md`, `work-p5-c16-completion-plan-s24.md`)
  are the *inputs* the fix builds on, not the *target* of the pending review.
- Therefore: the **pending** review queue for this repair track, at this capture, is exactly
  two units: **(i)** `work-p5-c16-truncation-repair-plan-fix-s24.md`, **(ii)**
  `work-p5-c16-truncation-context-fix-s24.md`.

---

## 3. Refs — every file path the status note cites, and whether it still exists / matches

The note cites six (6) in-body file refs plus a set of *commands* that are themselves refs.
All six are confirmed live below.

| # | ref (quoted from the note, with § where it appears) | exists at 10:09Z? | note's stated size / SHA / time | **live** |
|---:|---|:---:|---|---|
| 1 | `phase5-results/c16-divergence-review.md` (§ 1, table row) | **YES** | 15,496 B / `f8c77bdc…c1da` / `dfdef82` | `15496 B / f8c77bdc…c1da / dfdef82` ✅ (bitwise identical) |
| 2 | `plans/work-p5-c16-completion-plan-s24.md` (§ 2 role table, "APPROVED (09:14)") | **YES** | `review-p5-c16-completion-plan-s24.md` 09:14:00Z | `review-p5-c16-completion-plan-s24.md` 09:14:00, **APPROVED** ✅ |
| 3 | `plans/review-p5-c16-truncation-audit-s24.md` (§ 2 role table, "APPROVED (09:05)") | **YES** | same mtime | `review-p5-c16-truncation-audit-s24.md` 09:05:46, **APPROVED** ✅ |
| 4 | `plans/review-p5-c16-truncation-repair-plan-s24.md` (§ 2, "CHANGES_REQUESTED 3 RCs") | **YES** | 09:51:39 | same mtime, verdict `**Verdict: CHANGES_REQUESTED.** The truncation size and final fragment reproduce, but this plan is neither the exact repair specification requested nor consistent with the approved completion plan.` ✅ (note: the parent plan's own size was 2,982 B at 09:41; the review is 2,570 B at 09:51:39) |
| 5 | `plans/review-work-p5-c16-truncation-context-s24.md` (§ 2, "CHANGES_REQUESTED 2 RCs") | **YES** | 09:53:03 | same mtime, verdict `**Verdict: CHANGES_REQUESTED.** The note correctly preserves the original and carries forward most approved A–H safeguards, but it omits two material corrections required by the approved completion plan.` ✅ (1,773 B / 13 L) |
| 6 | `plans/work-p5-c16-truncation-repair-plan-fix-s24.md` (§ 2.1, "425 lines"; the unreviewed fix) | **YES** | 24,357 B / 425 L / 09:55 | identical (24,357 B / 425 L / 09:55:xx) ✅ |
| 7 | `plans/work-p5-c16-truncation-context-fix-s24.md` (§ 2.2, the unreviewed fix) | **YES** | 9,202 B / 138 L / 09:54 | identical ✅ (1,485 B is the *parent* `…-context-s24.md`, not the fix — do not confuse them) |
| 8 | `phase5-results/INDEX.md` row 16 (§ 1, "PENDING") | **YES** | PENDING | identical (row 16 = PENDING) ✅ |
| 9 | `phase5-results/*completion*` (§§ 2, 5, 6 — "no forward companion") | **ABSENT** (asserted) | none | `ls phase5-results/*completion* 2>&1` → `No such file or directory` ✅ (the absence is the fact) |
| 10 | `memdio-rs/src/dsp.rs:109` — `fn sincos_poly` (§ 7 point 5 + the two fixes) | **YES** | 7 hits in the file | `grep -c 'sincos_poly' memdio-rs/src/dsp.rs` → **7** ✅ |
| 11 | `memdio_rs/__init__.py:220` — `def _sincos_poly` (§ 7 point 5 + the two fixes) | **YES** | 4 hits in the file | `grep -c '_sincos_poly' memdio_rs/__init__.py` → **4** ✅ |

**Ref-integrity spot-check (one combined command):**
```bash
cd /home/node/work/memdio
for f in phase5-results/c16-divergence-review.md \
         plans/work-p5-c16-completion-plan-s24.md \
         plans/review-p5-c16-truncation-audit-s24.md \
         plans/review-p5-c16-truncation-repair-plan-s24.md \
         plans/review-work-p5-c16-truncation-context-s24.md \
         plans/work-p5-c16-truncation-repair-plan-fix-s24.md \
         plans/work-p5-c16-truncation-context-fix-s24.md \
         phase5-results/INDEX.md \
         memdio-rs/src/dsp.rs \
         memdio_rs/__init__.py ; do
  [ -f "$f" ] && echo "OK  $f" || echo "MISSING  $f"
done
ls phase5-results/*completion* 2>&1   # expect: No such file or directory
grep -c 'sincos_poly' memdio-rs/src/dsp.rs memdio_rs/__init__.py  # 7, 4
```
All refs resolve; the one "missing" is the *expected* absence of a companion. **No broken ref in the status note.**

---

## 4. Do-not-copy-forward items (note § 7) — what to recheck, and the re-check result

The status note explicitly lists five "recheck, do not copy forward" items. All five were
re-run live at this capture:

| # | § 7 item | recheck at 10:09Z | result |
|---:|---|---|---|
| 1 | HEAD `0aee456` at 10:04Z, then `348427a` at the last check (moved from `6a8e587`) | `git rev-parse --short HEAD` now | `df57c10` — **also stale**; the re-anchor rule survives, the value does not. Reviewer must freshly query at review time (per § 7's own instruction and the final-check doc's rule). |
| 2 | Artifact re-pinned to `f8c77bdc…c1da`, 15,496 B, 243 + unterminated L244 | re-pinned above | identical ✅ (see § 1). |
| 3 | No `phase5-results/*completion*`; no review of either 09:54/09:55 fix | re-checked above | identical ✅ (see § 3 rows 9, 13). |
| 4 | C16 row still PENDING | re-checked above | identical ✅ (see § 2 row 7). |
| 5 | `sincos_poly` / `_sincos_poly` still present (E2 ledger text still stale) | re-checked above | identical ✅ (see § 2 row 12 / § 3 rows 10–11). |

**Net:** the status note is **self-honest** — it tells the reader what is a stable fact (size,
hash, PENDING status, no companion, both fixes unreviewed, E2 stale) and what is
capture-bound (HEAD), and § 7 explicitly tells the reader to re-check. None of the five items
demonstrates that the note is wrong at this capture; the only item that *cannot* survive is the
HEAD value (it moves), and the note *already* says so.

---

## 5. What a reviewer **cannot** verify from the note alone (out-of-scope facts the note does not assert)

The note is *read-only, status only* and deliberately does **not** provide:

1. The reviewer's confirmation that **D3 has the same-input example + exception ruling** (the
   note says D3 = open/risk and the fix inherits that; a reviewer asked "is D3 *now* closed"
   must not infer from the note alone — it is not).
2. The reviewer's confirmation that **D5's export scope** (whether `mc3m_bytes_to_slots` /
   `mc3m_slots_to_bytes` are in the exported API) has been decided (the note says D5 =
   unfinished and the fix inherits that; not inferable from the note alone).
3. The reviewer's confirmation that a **future companion** could be written now (the note
   says "no authorization exists at capture"; the *act* of writing one is owned by a
   separate, authorized task — outside this note's scope and outside this prep's scope).
4. The **contents** of the two fixes — the note § 2.1–2.2 *summarize* what each fix does
   (425 lines / 138 lines) but **quote no line numbers or verbatim text** beyond the
   reference that these files exist with those mtimes/sizes. A reviewer wanting to verify
   the fixes themselves must open `work-p5-c16-truncation-repair-plan-fix-s24.md` and
   `work-p5-c16-truncation-context-fix-s24.md` directly; this prep points to them but does not
   re-quote them.

---

## 6. Conclusion for the reviewer

- **Preservation:** all six pin facts (§ 1) hold at 10:09Z — the artifact is byte-exact and
  preserved; the tail, size, line count, sha256, and single-commit attribution all reproduce.
- **Pending status:** all seven status claims (§ 2) hold at 10:09Z — C16 is PENDING in the
  index, D3 is open/risk, D5 is unfinished, no route is selected, no exception is
  pre-authorized, the E2 ledger text is stale (both symbols present in the code), and
  **neither the 09:54/09:55 fix has any review file**. The *parent* CHANGES_REQUESTED reviews
  (09:51/09:53) are the parent plans' reviews, not the fixes' — the pending review units are
  the two fixes themselves.
- **Refs:** every path the note cites resolves; the expected absence (no companion) is
  confirmed; the only capture-bound fact (HEAD) is explicitly flagged as capture-bound.

Read-only; only this file written. No source, evidence, plan, ledger, `decisions.md`, or Git
state changed; no tests, benchmarks, or CI.

---

*Prepared for P5-C16-TRUNCATION-STATUS-REVIEW-PREP (s24). Read-only; no benchmark, no test,
no source/evidence/plan/config/Git mutation; only this file written.*