# P5 C12 — final-check review prep (s24)

**CAPTURE:** 2026-12-17 09:57Z · HEAD `4563094` · **Mode:** read-only. Only this file written.
No source, evidence, plan, config, or Git file was touched; no cargo, test, build, bench.

**Purpose:** prepare the reviewer to read `plans/work-p5-c12-final-check-s24.md` (117 L) by
stating, for each **open** fact / verification point in it, (a) what it says, (b) why it is still
**open** (not closed by any approval), and (c) what the reviewer should check live to close or
confirm it. Approved-factual lines are collected separately in §4 for reference only; they are not
the review's subject.

**Inputs read:** `work-p5-c12-final-check-s24.md` + the seven `plans/review-p5-c12-*-s24.md`
files (6 CHANGES_REQUESTED, 1 APPROVED). The APPROVED one (`review-work-p5-c12-replayability-check-fix-s24.md` /
the review behind the "fix APPROVED" claim in the final-check doc) is what the reviewer is
ultimately assessing the doc's satisfaction of.

---

## 1. Open verification points (the reviewer should check live)

### V1 — The APPROVED claim hinges on one fix doc; confirm it is the right one

The final-check doc § 0 says: *"the fix (`plans/work-p5-c12-replayability-check-fix-s24.md`, 56
lines) is **APPROVED** (review, 12 lines). It corrected § 6 … Verdict: 'replayable: yes, with
conditions.'"*

- **Open:** which `work-p5-c12-replayability-check-*fix*-s24.md` file is the approved one? There
  are two:
  | candidate | size | role |
  |---|---:|---|
  | `plans/work-p5-c12-replayability-check-fix-s24.md` | 1,895 B | **the approved fix** (referenced by name in the final-check doc) |
  | `plans/work-p5-c12-replayability-check-s24.md` | 1,822 B | the **original**, marked **superseded** by the final-check doc itself (§ 5, point 1) |
- **What to verify live:** the 56-line approved fix doc states its own § 6 ("the recorded
  dirty worktree at `64fae9b` plus the 12 input hashes — or any tree matching them"). Confirm that
  § 6 is the corrected one (does **not** offer the "clean checkout at `64fae9b`" alternative).
- **Why it matters:** the reviewer's whole critique of the *original* replayability check (§ 5
  point 1 of the doc) is conditional on the fix actually correcting that § 6. If the approved
  doc still carries the "or clean checkout" option, the replayability verdict is **not**
  correctly conditioned and the final-check conclusion in § 6 is wrong.

### V2 — The seven review verdicts are **not all closed**; one is APPROVED, six are CR — confirm the reviewer is asked to evaluate the right mix

Live state of the seven `review-p5-c12-*-s24.md` files (verified this session):

| file | L | verdict |
|---|---:|---|
| `review-p5-c12-finish-s24.md` | 16 | CHANGES_REQUESTED (RC1 MSRV/toolchain conflict unresolved) |
| `review-p5-c12-finish-fix-s24.md` | 13 | CHANGES_REQUESTED (deliverable addressed wrong review) |
| `review-p5-c12-evidence-header-check-s24.md` | 47 | CHANGES_REQUESTED (6 RCs: file names, exit values, two `versions.txt` reconciliation, self-referential closing, field claim, no citations) |
| `review-p5-c12-evidence-header-check-fix-s24.md` | 12 | CHANGES_REQUESTED (2 RCs: file citations/S3 header/replay claims) |
| `review-p5-c12-versions-reconcile-s24.md` | 13 | CHANGES_REQUESTED (3 RCs: rustup vs historical provenance, `-fix/mtime 07:45:19Z > run-window 07:43:32–44:14Z`, scope + missing metadata) |
| `review-p5-c12-replayability-check-s24.md` | 13 | CHANGES_REQUESTED (1 RC: § 6 "64fae9b or …" alternative; dirty worktree + untracked `deny.toml` must be required) |
| `review-work-p5-c12-replayability-check-fix-s24.md` (the fix's own review) | — | **APPROVED** (per the final-check doc's own § 0: "12 lines, APPROVED") |

- **Open:** the final-check doc does **not** itself adjudicate which of the six CHANGES_REQUESTED
  items are still open vs which the fix closed. Its § 4 gap list (4 items, 4.1–4.4) and § 5 stale
  list (3 items) cover some but not all of the six CR reviews' RCs. The reviewer must independently
  check that each of the **six CR** reviews' RCs is either explicitly closed by the approved fix
  (with a line citation) or still open. A common coverage gap is the **two `versions.txt`**
  reconciliation (RC3 of `evidence-header-check`) — the final-check doc § 2 cites
  `versions.txt` for both the approved (1.85.0) and the excluded (1.100.1) family but does not
  state the *distinction rule* (which one is approved, which one is the predator, why the
  latter is not used). Confirm the final-check doc does not cite the **predator** family
  (`c12-raw-final-s24/`, 04:35Z, `1.100.1`) as approved evidence — it does not, but a reviewer
  should confirm that no line of the final-check doc cites the 04:35Z file without qualification.
- **Live sanity:** `c12-raw-final-s24/` (04:35Z, 11 files) is the **excluded** predator;
  `c12-raw-final-s24-fix/` (07:45, 12 files) was the intermediate `-fix` (also not the canonical
  trace); `c12-raw-final-s24-fix2/` (07:46, 13 files) **is the canonical run** (referenced by
  name in the final-check doc § 2 row "13 raw files"). Confirm the reviewer knows these are
  **three distinct captures**, not three views of one.

### V3 — The "12-hash subset ≠ full-input proof" + "worktree match is time-bound" caveats are the **only** remaining factual open items after the approved fix

The final-check doc § 4 has 4 gaps:

1. **12-hash subset.** The 12 recorded input hashes do not cover *every* input the toolchain
   consumes (kache shims, `.venv`, transitive crate sources beyond `Cargo.lock`). This is a
   known, disclosed limitation of the replay procedure, **not a gate failure**. Reviewer should
   confirm they understand this is a *disclosure*, not an unresolved defect.
2. **Worktree match is time-bound.** `deny.toml` was recorded `origin=untracked` in the final
   snapshot manifest (committed untracked, 1,014 untracked files) but is **now tracked** in git
   (commit `dfdef82`, see `git log --oneline -1 -- deny.toml`). The worktree is the reliable
   holder of the recorded state, not the commit. Reviewer should confirm the doc says this
   explicitly (it does, § 4 item 2) and does not cite it as a content change (it is not —
   bytes unchanged, `65fe7562…` per the doc's own § 5).
3. **M1–M9 from the original report** — the doc carries these forward as *retained* (not closed
   by the fix). The reviewer should pick which of M1–M9 are still material to the C12 evidence:
   - M2 (kache shim PATH not in the record) — material to replay, not to the gate;
   - M3 (`rustup --version` not in `versions.txt`) — material to *provenance*, not the gate;
   - M4 (pytest `tests/` vs `../tests/` path) — cosmetic, not a C12 gate item;
   - M5 (HEAD drift) — the doc's own § 5 explains it is a historical anchor, not a current claim;
   - M6 (no combined stdout transcript) — material; the final-check doc § 2 does **not** show a
     combined transcript, so the reviewer cannot confirm single-PTY evidence from the doc alone;
     the gate is provable from `results.tsv` (7 rows, all exit 0) + the individual `.log` files;
   - M7 (warm-cache timing) — not a gate item;
   - M8 (unlabelled machete version) — material to the *header completeness* audit
     (separate task), not to the C12 gate;
   - M9 (no `--locked` on fmt/clippy/machete/deny) — not a C12 gate requirement;
     the criterion-12 text itself uses `--locked` only on `cargo test`.
4. **No new replay performed.** By design the final-check doc is read-only; it does not re-run.
   The reviewer should accept this and not demand a replay within this read-only audit.

### V4 — The `deny.toml` tracking drift is **label-only**, not content; confirm the reviewer does not misread

Final-check doc § 5, point 4: `"deny.toml` recorded `origin=untracked` in the final snapshot
manifest but now tracked in git — a **membership-label drift, bytes unchanged**
(`65fe7562…`, 427 B). Do not read this as an input-content change."*

- **Open (confirm):** the reviewer should run `git log --oneline -1 -- deny.toml` (→ `dfdef82
  wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans`) and
  cross-reference the SHA of the tracked file with the `input-hashes.txt` entry in
  `c12-raw-final-s24-fix2/input-hashes.txt` to confirm **byte equality** between the
  snapshot-recorded hash and the currently-tracked blob. If equal: the "drift" is purely
  membership (untracked→tracked) and the C12 evidence is unaffected. If not equal: this is a
  genuine content divergence that would invalidate the replay-procedure claim. The
  final-check doc **does not** show this cross-reference; it is a natural live check the
  reviewer should perform.
- **Live fact (this session):** `deny.toml` is tracked since `dfdef82`; the `p5-final-s24`
  snapshot manifest records it under `untracked_in_snapshot: 1014` (i.e., it was an untracked
  entry in the snapshot file list). The byte-equality check is the **single** open factual
  item a reviewer can close with one command.

### V5 — The five-command gate is **not the whole C12 story**; the greenleg (C8) and prior
predator runs (C12-raw 04:35Z, 1.100.1) are **deliberately excluded**, but the exclusion is
stated in the **doc** and should be independently re-verified

Final-check doc § 1 says: "The approved fix's five command lines match this canonical COMMANDS
block exactly … the **criterion-12 gate is the five cargo commands**." And § 3 lists the
five. The doc **does not** explicitly state that the 04:35Z run (`rustc 1.100.1`, `clippy
0.1.100`, `rustfmt 1.11.0`) is the **excluded predator** and why it is excluded. That
exclusion is documented in `plans/work-p5-c12-versions-reconcile-s24.md` (the CR-approved
versions reconcile). The reviewer should confirm that the final-check doc's § 2 (which cites
`versions.txt` with `1.85.0` only) intentionally uses the **approved** family and not the
predator.

- **Live fact (this session):** `c12-raw-final-s24/versions.txt` (04:35Z) = `rustc 1.100.1`
  (the **excluded** one); `c12-raw-final-s24-fix/versions.txt` (07:45Z) and
  `c12-raw-final-s24-fix2/versions.txt` (07:46Z) are both **1.85.0** (the approved). The
  final-check doc's § 2 cites only the 1.85.0 line — i.e., only the **approved** family. ✓
- **Reviewer action:** confirm no later line of the final-check doc (e.g. § 5 stale-citation
  list) falls back to the 04:35Z file for a *substantive* claim (without a "superseded"
  qualifier).

### V6 — The `cargo deny` "3 non-fatal license-not-encountered warnings" must not be treated
as a green wash; confirm the doc phrases this correctly

Final-check doc § 2, `deny.log` row: **"green with warnings, not warning-free."** ✓
Criterion 12 text in the doc (§ 1 + § 3 "Expected"): "deny 'advisories ok, bans ok, licenses
ok, sources ok' with 3 **non-fatal** license-not-encountered warnings (0BSD/Unlicense/Zlib)."
✓ These are consistent. The reviewer should confirm they are not being read as "deny passed
with warnings — fine" (which is what the criterion allows) vs "deny failed due to 3 license
findings" (which is **not** what the evidence shows). The **live** check is:
`grep -c "license-not-encountered" phase5-results/c12-raw-final-s24-fix2/deny.log` (expected
3) + the final line of `deny.log` must say "success" or equivalent.

### V7 — The "7 zero-exit steps" claim in § 6 must include **maturin** and **pytest**, not just
the 5 cargo commands

Final-check doc § 6: "13 raw files, **7 zero-exit steps**, 115 Rust test passes, 12/12 matching
input hashes". Live `c12-raw-final-s24-fix2/results.tsv` has **7 rows**: `fmt`, `clippy`,
`test`, `machete`, `deny`, **`maturin`**, **`pytest`** (verified this session). The reviewer
should confirm they understand the 7 rows (5 cargo + maturin develop + pytest native-parity)
all exit 0, and that the **criterion-12 gate is only the 5-cargo subset** — the maturin +
pytest rows are **auxiliary** and are not part of the gate (this is stated in the doc § 3
"Recorded auxiliary steps, not part of criterion 12"). The **subtlety** is that the `results.tsv`
is the *only* place that shows maturin + pytest also ran; the 5-command gate claim in § 1
omits them intentionally. ✓ The reviewer should accept this distinction.

### V8 — The M5 (HEAD drift) / "historical anchor" explanation must be read as a
**time-bound** claim, not a current-branch claim

Final-check doc § 5 point 2: "Current HEAD has advanced several times (`c53a224` → `0bd1886` →
`6a8e587` observed across this session). Any future statement of 'current HEAD' must be
freshly queried." **This session's live HEAD is `4563094`** (09:57Z) — the doc's `6a8e587`
is already superseded at the time this prep doc was written. The doc's own § 5 point 3
acknowledges the `-fix` mtime gap as an open provenance item; the reviewer should confirm the
doc's own "Historical HEAD anchors vs live" para is **general** (not tied to one HEAD) and does
not become stale by itself. ✓ The doc is correctly self-limiting, but the **reader** must
freshly re-query HEAD at review time (this prep doc records `4563094` as the live-HEAD-that-was
**at the time this prep doc was written**, which itself will be stale by the time the review
runs).

---

## 2. Open items that **are NOT** closed by the approved fix but **are NOT** blockable by it

These are the doc's *own* disclosed caveats (§ 4), the M1–M9 residual items, and the
"no new replay performed" design choice. The reviewer should **not** treat these as defects
but as **reviewer work** to confirm they are understood and correctly scoped. (See § 1 V3 for
the per-item breakdown.)

---

## 3. Open items the reviewer **must** close by live check (the short list)

Ranked by "single-command" closability:

| rank | check | closes | command(s) |
|:---:|---|---|---|
| **1** | `deny.toml` byte equality: tracked blob == `input-hashes.txt` entry | V4 (label-only) | `git rev-parse --short <sha> \|\| sha256sum deny.toml` + compare to the `deny.toml` line in `c12-raw-final-s24-fix2/input-hashes.txt` |
| **2** | `deny.log` 3 license-not-encountered warnings + final "success" | V6 | `grep -c "license-not-encountered" …/deny.log` (expect 3); `tail -3 …/deny.log` |
| **3** | `results.tsv` 7 rows, all exit 0 | V7 | `cat …/results.tsv`; confirm 7 rows |
| **4** | `test.log` 115 passed, 0 failed | (gate) | `grep "test result: ok" …/test.log \| wc -l`; `grep -E "failed\|ignored" …/test.log` (expect only the "0 failed" count line) |
| **5** | approved fix's § 6 is the corrected variant (no "clean checkout" alternative) | V1 | `grep -n "clean checkout\|64fae9b or\|working tree whose hashes match" plans/work-p5-c12-replayability-check-fix-s24.md` (expect **no** "64fae9b or the clean" wording) |
| **6** | no line of the final-check doc cites the 04:35Z predator `versions.txt` (1.100.1) as approved | V5 | `grep -n "1.100.1\|c12-raw-final-s24/versions" plans/work-p5-c12-final-check-s24.md` (expect no unqualified citation) |
| **7** | current HEAD is freshly queried (the doc's `6a8e587` is already stale at this prep's time) | V8 | `git rev-parse --short HEAD` |

These are the **seven live checks** a reviewer should perform before accepting the
final-check doc. None is required to *run* cargo; all are read-only `git`/`grep`/`tail`.

---

## 4. Reference: approved-factual lines (context only; not the review's subject)

For the reviewer's orientation, the final-check doc's **asserted-and-verified** facts (per the
doc's own § 2 table + § 6) are:

- Canonical evidence `phase5-results/c12-rust-verification-loop.txt`: **6,875 B**, sha256
  `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`, **mtime 2026-12-17
  07:46:33Z** (verified this session; the doc says "07:46Z" — consistent).
- `c12-raw-final-s24-fix2/` = **13 files** present (verified this session; the doc says 13 ✓).
- `results.tsv` = **7 rows, all exit 0**, UTC window `07:46:04Z–07:46:11Z` (verified ✓).
- `test.log`: **115 passed / 0 failed / 0 ignored** across 7 suites (verified ✓).
- `input-hashes.txt`: **12 entries**, `sha256sum -c` clean (verified 12 lines present ✓).
- Toolchain in the approved run: **rustc/cargo 1.85.0, rustfmt 1.8.0-stable, clippy 0.1.85,
  machete 0.10.1, deny 0.22.3, maturin 1.16.0** (verified ✓ — matches the doc's § 2 row).
- `deny.toml` **is tracked** in git (commit `dfdef82`), was **untracked** at snapshot capture
  (verified ✓).

These do **not** need to be re-verified by the reviewer as *factual* items; the open work is
the **conditional** items in § 3 (the 7 single-command checks above).

---

## 5. What this doc does **not** do

- Does **not** re-run the C12 loop or any cargo command (read-only by task).
- Does **not** adjudicate any of the six CHANGES_REQUESTED reviews (that is the reviewer's
  job, after the 7 single-command live checks in § 3).
- Does **not** close any of the M1–M9 residual items (they are *retained* by the approved fix;
  closing them is a follow-up task, not part of this review).
- Does **not** refresh the HEAD anchor (the doc's own `6a8e587` is already stale; this prep
  doc records `4563094` as the live-HEAD-at-09:57Z, which is also already moving).

---

*Read-only review-prep; only this file written. No source, evidence, plan, config, or Git
mutation; no cargo/test/build/benchmark.*