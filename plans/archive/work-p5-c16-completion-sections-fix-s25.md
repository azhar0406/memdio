# P5-C16 COMPLETION SECTIONS — FIX (s25, read-only)

**Task:** apply the required changes in `plans/review-work-p5-c16-completion-sections-s25.md`
(CHANGES_REQUESTED) to `plans/work-p5-c16-completion-sections-s25.md`. This is the revised report;
it supersedes the original where they differ.

**Mode:** READ-ONLY. Only this report file was written. No source, test, evidence, decision,
ledger, plan-of-record or Git file was edited; no Git mutation; no test, probe, build, benchmark
or network call.

**Capture:** 2026-12-17T13:07–13:14Z UTC · branch `phase5-parity` ·
HEAD **`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`)** ·
worktree tracked-file state: only pre-existing ` M status.md`; the original s25 sections report
and its review are untracked at capture.

**Supersedes / provenance:** original report `plans/work-p5-c16-completion-sections-s25.md`
(64 lines, 8,897 B, SHA-256
`2cebc1270676c5be07bc52e50ebe5ac79dedd9130d7bdcfc36766485b2536397`) — left unchanged; review
`plans/review-work-p5-c16-completion-sections-s25.md` (SHA-256
`9e98ec0104ad8871fce3d893976ab64a8b771c5f5f28e6e3d26021e98638886f`) — read-only.

---

## 0. Review corrections applied

| Review RC | Required correction | Correction in this report |
|---|---|---|
| **RC1 — Restore approved A–H specification** | The original table/outline misattributed the review's “what verifies” bullets as companion sections. Restore the approved headings and content/order from `plans/work-p5-c16-completion-plan-s24.md:145–180`: A D5 completion; B corrected register; C independent D3 re-analysis; D decisions cross-check; E Phase-5 evidence records; F C16 conclusion; G HEAD provenance; H read-only/files-changed closing. Preserve **PENDING**, unresolved D5 scope, both D3 paths/unproven outcomes, evidence ledger; incorporate two-clause criterion logic. | §2 restores the exact approved structure and content; §3 records current corrected facts and criterion logic; no section is taken from the plan review's verification bullets. |
| **RC2 — Unsupported verification/evidence claims** | `git show 387ac31` is not range evidence; the range `c1ec536..387ac31` has 2,710 paths and six named modified source/test/decision files plus additional modified names. ECC matrix/probe/static-check documents do not prove §7 commands were rerun; no unrelated dry-run/aggregate/preflight/wheel/attestation list; §7 is work plan `:211–250`; `run_repeats.py --selftest` cannot reproduce git/hash/source/decision checks. Give exact read-only commands and actual outputs/exits or label historical/unverified. Remove unrelated C14 gate pins/round docs/aggregate claims. | §4 gives exact commands, live outputs and exit codes at capture; corrects the commit/range claim; removes the false “all eleven reproduce” claim and unrelated lists; labels ECC/probe/static-check documents historical/unverified; §6 distinguishes historical from live HEADs. |
| **RC3 — Current risk/preservation/authorization** | D3 is open/risk, not established “silent partial-block fallback”; separate D3-ECC and D5 scope question. Do not assert no `except ImportError` in every codec file (`memdio/core/multichannel.py:139–154` is fail-loud); scope no-silent-substitution claim; historical pre-H8 path unverified. Preservation check says companion not written, corrected draft unreviewed, authorization outstanding; it does not close §H. Require named-path authorization + pre/post pin checks; status/ledger updates are separate authorized work; never modify preserved snapshot. Fix snapshot path; clean status of nonexistent target is not evidence. | §1, §3, §5 and §6 record the actual states; §5 gives the valid snapshot path and gate conditions; the invalid `plans/phase5-results/...` path is recorded absent. |
| **RC4 — Re-anchor time-bound facts/counts** | Original: 15,496 B, SHA-256 `f8c77bdc…c1da`, **243 newline characters and 244 content lines**, last byte `[`, no trailing newline — explain both counts. `c53a224` was historical review HEAD, not current; review-time HEAD `e1b9066`. Record capture time; distinguish `387ac31` comparison from live worktree; re-check before future write. No inference about unrelated gate artifacts from six-file diff. | §4 records the live pins and both counts; §6 lists anchors (`c1ec536`, `387ac31`, `c53a224`, `e1b9066`) and historical/live diff counts; no unrelated gate inference is made. |
| **RC5 — Reconcile later work** | Original draft has CHANGES_REQUESTED review; corrected `plans/phase5-c16-truncation-companion-draft-fix-s24.md` is explicitly a DRAFT and not independently re-reviewed; cite actual scope. Use real companion path `phase5-results/c16-divergence-review-completion-s24.md`, subject to explicit authorization; a `plans/` filename is not the evidence companion. Later `plans/work-p5-c16-sections-check-s26.md` incorrectly calls the outline structurally sound; do not use it to override the approved plan/corrections. | §5 states the draft/review/authorization chain and the correct companion path; rejects the s26 sections-check's outline conclusion while leaving the approved structure authoritative. |

---

## 1. Current disposition (time-scoped)

- **C16 remains PENDING / BLOCKED — not PASS.** No approval, no preselected exception, no selected
  resolution route, and no new C16/E7/E8 ruling was found (`decisions.md` search for
  `C16|criterion 16|E7|E8|ecc_decode|partial.block` returned no matches at capture; status
  contract `plans/work-p5-c16-status-s25.md:16–28,72–107`).
- **The companion is not written.** `phase5-results/c16-divergence-review-completion-s24.md` is
  **absent** at capture. The only later artifact is a DRAFT
  (`plans/phase5-c16-truncation-companion-draft-fix-s24.md`), explicitly not the companion; its
  predecessor draft has a CHANGES_REQUESTED review; the corrections draft is untracked and not
  independently re-reviewed (§5).
- **The truncated original is preserved.** `phase5-results/c16-divergence-review.md` is 15,496 B,
  SHA-256 `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`, 243 newline
  characters, 244 content lines, ending with an unterminated L244 and last byte `[`. It is clean
  and byte-identical to its HEAD blob and to its snapshot copy (`phase5-results/source-snapshot-final-s24/tree/phase5-results/c16-divergence-review.md`).
- **Risk state:** D3 = open/risk; D3-ECC = separate open issue that blocks C16; D5 =
  unresolved/unclassified; D1 retracted but record reconciliation open; D2 APPROVED (N1) with
  corrected numbers; D4 historical claim corrected, with a live fail-loud `except ImportError`
  handler in `memdio/core/multichannel.py:139–154` (§3).
- **Authorization/status:** the companion write requires an explicit authorized task naming the
  companion path plus pre-write and post-write pin checks; no such authorization exists at capture.
  Any update to `plans/work-p5-c16-status-s25.md`, `plans/phase5-exception-ledger.md`, or
  `decisions.md` is separate authorized work after a decision/evidence and is not part of this
  report.

---

## 2. Approved §A–§H completion structure (restored)

**Authoritative specification:** `plans/work-p5-c16-completion-plan-s24.md:145–180` (approved by
`plans/review-p5-c16-completion-plan-s24.md:3`). The review's own “What verifies” bullets are
verification of the plan, **not** companion sections. The original s25 report's headings (A
Executive Summary, B Manual Review Evidence, C Deviations Documented, D Detailed Deviation
Analysis, E Cross-Reference Summary, F Provenance, G All eleven commands, H Notes) were drawn
from those bullets and are replaced entirely by the headings below.

The companion (recommended path
`phase5-results/c16-divergence-review-completion-s24.md`) **opens** by citing the truncated
original (SHA-256 `f8c77bdc…`, 15,496 B, ends mid-D5), states it supersedes the register, and
records the completion HEAD (see §G). It contains, in order, exactly these sections:

| § | Approved heading | Required content and current facts |
|---|---|---|
| **A** | **D5 completion** | Current PyO3 export/caller scope (`memdio-rs/src/lib.rs:712–713` wrap `mc3m_encode_py`/`mc3m_decode_py`; definitions `:782`, `:787`; re-export at `:42`; `mc3m_bytes_to_slots`/`mc3m_slots_to_bytes` are **not** PyO3-exported). State whether absence in `memdio_rs` is a shipped divergence or out-of-scope, **evidence-based** (no assertion without caller/usage check). If unresolved, mark D5 **UNFINISHED**, not UNDOCUMENTED-DEVIATION. At capture D5 remains unclassified/unfinished; a user/supervisor scope declaration and evidence are still open (`work-p5-c16-status-s25.md:23,79`). |
| **B** | **Corrected deviation-register summary table** | One row per deviation with heading status, corrected status, `decisions.md` entry or “none”, Phase-5 evidence file or “none”, and disposition. Correct stale headings: D1/D4 retracted/rescinded; D2 APPROVED N1 with corrected FFT numbers; D3 open/risk; D3-ECC separate open/blocking issue; D5 unfinished. See §3.1 for live facts. |
| **C** | **D3 independent re-analysis (RC1)** | Full-block vs partial-block analysis for **both** Rust and Python, caller fallback behavior, CRC-before-ECC and conditional zlib, relevant existing tests, and **unproven outcomes flagged as risks** (no asserted `Ok(String)` difference). Conclude D3 is **open/risk**, not confirmed-divergent. Cite live line ranges: Rust `memdio-rs/src/lib.rs:160–198` (`ReedSolomonECC::decode`) and `:541–560` (`decode_bytes_with_header`); Python `memdio_rs/__init__.py:163–178` (`ecc_decode`) and `:353–374` (`decode`). The CRC-valid corrupt-final-block reachability question remains open. |
| **D** | **`decisions.md` cross-check** | Map every intentional deviation to an approved entry: Ruling A `v1797096661` (`decisions.md:144,155`) authorizes H7/H8 = E1/E2-signal; Ruling B `v1797096405` (`:127,141`) governs the per-surface parity predicate. List deviations with **no** entry — D3 and D5 are the candidates; D3-ECC is a separately open issue. The intentional-deviation test is only one clause of criterion 16; see §3.2 (no pre-authorized exception; `PARITY.md:43` N2 requires same-stage accept/reject and identical bytes on acceptance). |
| **E** | **Phase-5 evidence-record confirmation** | For each deviation that remains, name the evidence file or state “no evidence record exists” (criterion requires each intentional deviation be recorded in Phase 5 evidence). Current ledger: D1 — `c2-byte-parity-s24.txt`, `c3-native-python-byte-parity-*`; D1′ — parity suite; D2 — c4 codec-matrix records (N1); D3 — **none/no corruption-test record**; D3-ECC — plan-document probe only, **not** a Phase-5 evidence record and not source-matched; D4 — `c11-no-conditional-ecc-grep.txt` is encoder-only and does not cover all paths; D5 — **none** (`work-p5-c16-completion-plan-s24.md:87–94`; `work-p5-c16-status-s25.md:72–79`). |
| **F** | **Criterion-16 conclusion / verdict** | **PENDING**, never APPROVED and never a pre-authorized exception. Record the distinct resolution paths (exactly one must be chosen by an authorized actor; the plan/completion chooses none): (1) corrective parity fix + verification; (2) reviewed finding of no divergence; (3) separately user-approved exception in `decisions.md` + Phase-5 evidence record. See §3.2 and `work-p5-c16-completion-plan-s24.md:184–207`. |
| **G** | **HEAD provenance** | Primary review records **`c1ec536`**; the completion plan pinned **`387ac31`** (historical completion anchor); write-time HEAD must be recorded by the future writer and distinguished from those anchors. List the Rust source/test/`decisions.md` files changed between primary review and completion; state the historical range count truthfully (§4/§6). At capture current HEAD is **`e1b9066`**; `c53a224` is historical, not current HEAD. |
| **H** | **Read-only / files-changed closing** | Mode note mirroring the original's L9 read-only statement and a files-changed list. The preservation check does **not** close this section and does not authorize a write; only a future authorized companion can contain the closing. |

**What must not appear in a future companion or in this report:** the review's verification
bullets as section headings; “all eleven commands reproduce”; a claim that `git show 387ac31`
proves range contents; the unrelated dry-run/aggregate/preflight/wheel/attestation list; C14 gate
pins, round-document or aggregate-equality claims (not C16 completion-plan requirements); a
pre-filled APPROVED ruling or selected route; a claim that D3 is an established “silent
partial-block fallback” divergence; an unqualified “no `except ImportError` in every codec file”;
a `plans/phase5-results/...` snapshot path; or an instruction to update a preserved snapshot.

---

## 3. Current corrected C16 facts (for a future §B–§F)

### 3.1 Risk and status summary (live-reconciled at capture)

| Dev | Heading status in truncated original | Corrected status at capture | Evidence / citation |
|---|---|---|---|
| **D1** | UNDOCUMENTED-DEVIATION (L38) | **RETRACTED** — body L40–74 retracts it; Rust `encode()` and Python `encode` build the same framed blob; heading is stale and register reconciliation remains open | `phase5-results/c16-divergence-review.md:38–74`; `work-p5-c16-status-s25.md:20,74`; `work-p5-c16-completion-plan-s24.md:89` |
| **D1′** | NOT a real divergence (L76) | **CONFIRMED not a divergence** — plan/spec naming issue (`encode_to_signal` vs `_encode_bytes`), not code | `work-p5-c16-completion-plan-s24.md:90` |
| **D2** | APPROVED (N1) (L80) | **APPROVED (N1), numbers corrected**: 960 samples @ 48 kHz → Python 481 non-negative bins @ 50 Hz; Rust pad to power-of-two ≥ 4×960 = 4096 → 2049 bins @ 11.71875 Hz. The original review's 480/1024/46.875 numbers are wrong. | `work-p5-c16-completion-plan-s24.md:91,96–104`; live arithmetic §4; `PARITY.md:42` N1 |
| **D3** | UNDOCUMENTED-DEVIATION severe (L110) | **OPEN / RISK** — not an established “silent partial-block fallback” divergence. Both Rust and Python paths use distinct full/partial handling; CRC is checked before ECC; zlib success is conditional; unproven outcomes must be listed as risks, not observed `Ok(String)` differences. CRC-valid corrupt-final-block reachability is unproven/open. | `work-p5-c16-completion-plan-s24.md:92,113–122`; `work-p5-c16-status-s25.md:53–79`; `plans/review-phase5-c16-truncation-companion-draft-s24.md:4–8`; live line ranges §4 |
| **D3-ECC** | Separate issue (not the D3 heading) | **OPEN — blocks C16.** Installed-pair discrepancy is reported: a 37-byte valid partial codeword returns 37 bytes in the Python fallback and 5 bytes in the native path; fallback short-block length handling and correction semantics differ. The installed `.so` is C12-rebuilt but not tied to source; source-matched rebuild/probe evidence is absent. D3-ECC is the shipped name-level divergence on valid inputs plus corruption handling; D3 is the Rust-side partial-block error arm. | `work-p5-c16-decision-options-s24.md:14–40`; `work-p5-c16-status-s25.md:53–67`; `work-p5-c16-deviation-disposition-fix-s24.md:29–40,201–210` |
| **D4** | UNDOCUMENTED-DEVIATION severe (L178) | **Historical claim corrected; ground it in source/commit or withdraw it.** Live `memdio_rs/__init__.py` has **no** `except ImportError` on that checked codec path, but this must not be generalised to every codec file: `memdio/core/multichannel.py:139–154` has a **fail-loud** `except ImportError: raise` (and `_loader.py:75,80` raises `ImportError` for opt-in/self-check). The historically alleged pre-H8 conditional-substitution path is **unverified** unless separately sourced; the encoder-only C11 grep and H7/H8 authorization do not prove all relevant paths. D4 does not close D3-ECC. | `work-p5-c16-status-s25.md:22,78`; `plans/review-phase5-c16-truncation-companion-draft-s24.md:4–8`; live lines §4 |
| **D5** | UNDOCUMENTED-DEVIATION (L242), truncated | **UNFINISHED / UNCLASSIFIED** — export/caller scope is not established. Current scope: `mc3m_encode_py`/`mc3m_decode_py` are PyO3-wrapped (`lib.rs:712–713`), definitions `:782,:787`; `mc3m_bytes_to_slots`/`mc3m_slots_to_bytes` are not PyO3-exported (re-export `lib.rs:42`; definitions `multichannel.rs:582,600`; used internally/tests). Whether their absence in `memdio_rs` is a shipped divergence or out-of-scope requires an evidence-based caller/usage check and a user/supervisor scope declaration. Do not use absence in one side as proof of out-of-scope. | `work-p5-c16-completion-plan-s24.md:93–94,152–157`; `work-p5-c16-status-s25.md:23,79` |

**Ledger E2 staleness (bookkeeping, not a parity conclusion):**
`plans/phase5-exception-ledger.md:18` says “E2 (signal) is OPEN under ruling A because H8 has not
landed”; live code has `fn sincos_poly` at `memdio-rs/src/dsp.rs:109` and `def _sincos_poly` at
`memdio_rs/__init__.py:220` (live grep §4). Distinguish stale ledger text from independently
verified implementation; do not treat H8 as absent, and do not treat code presence alone as
closing E2 or approving an exception. Any ledger/status correction is separate authorized work.

### 3.2 Criterion-16 logic (two independent clauses)

`plans/phase5-exit-criteria.md:20` states: **“No divergent shipped path or unapproved exception
remains. Proof: record manual code-path review and confirm every intentional deviation has an
approved entry in `decisions.md` and is recorded in Phase 5 evidence. Local-only.”**

- Clause (i): **no divergent shipped path or unapproved exception remains.**
- Clause (ii): every **intentional** deviation has an approved `decisions.md` entry and a Phase-5
  evidence record.
- The intentional-deviation test governs clause (ii) **only**. Under clause (i), a confirmed
  shipped divergence is disqualifying whether or not intent is proven. The original draft's
  wording that failure requires intentional **and** shipped was corrected
  (`plans/review-phase5-c16-truncation-companion-draft-s24.md:4–8`;
  `plans/phase5-c16-truncation-companion-draft-fix-s24.md:38,381`).
- Current facts are unresolved (D3 outcome unproven; D3-ECC demonstrated at the installed pair
  but not source-matched; D5 unclassified), so C16 is **PENDING**, not failed and not PASS.
- No entry is paraphrased as an approval and no new entry is proposed. The three resolution paths
  in §2/F are distinct; this report selects none and asserts no user approval.

---

## 4. Live read-only verification — exact commands, outputs and exits

Run at **2026-12-17T13:07–13:14Z**, branch `phase5-parity`, HEAD `e1b9066`. These are the
read-only checks corresponding to the completion plan's §7 (`plans/work-p5-c16-completion-plan-s24.md:211–250`), not the
plan review. No tests, probes, builds or benchmarks were run. The plan's line references were
pinned to historical `387ac31`; live ranges were re-read at `e1b9066`.

### 4.1 Commands used

```bash
cd /home/node/work/memdio
sha256sum phase5-results/c16-divergence-review.md
wc -c phase5-results/c16-divergence-review.md
wc -l phase5-results/c16-divergence-review.md
tail -c 40 phase5-results/c16-divergence-review.md
python3 -c "import pathlib; b=pathlib.Path('phase5-results/c16-divergence-review.md').read_bytes(); print('bytes',len(b),'newlines',b.count(b'\n'),'splitlines',len(b.splitlines()),'last4',b[-4:])"
git show HEAD:phase5-results/c16-divergence-review.md | sha256sum
git status --short -- phase5-results/c16-divergence-review.md
git status --short phase5-results
git rev-parse --short HEAD
git show -s --format='%h %cI %s' 387ac31
git merge-base --is-ancestor c1ec536 HEAD && echo c1ec536-ancestor
git diff --name-status c1ec536..HEAD -- memdio-rs/src memdio_rs | head
git diff --name-status c1ec536..387ac31 | wc -l
git diff --name-status c1ec536..HEAD | wc -l
git diff --name-status c1ec536..387ac31 -- memdio-rs tests decisions.md
awk 'BEGIN { printf "python_bin_count=%d python_hz=%.1f rust_pad=%d rust_bins=%d rust_hz=%.5f\n", 960/2+1, 48000/960, 4096, 4096/2+1, 48000/4096 }'
sed -n '160,198p' memdio-rs/src/lib.rs
sed -n '541,560p' memdio-rs/src/lib.rs
sed -n '163,178p' memdio_rs/__init__.py
sed -n '353,374p' memdio_rs/__init__.py
grep -n "except ImportError" memdio_rs/__init__.py
sed -n '135,158p' memdio/core/multichannel.py
grep -n "raise ImportError" memdio_rs/_loader.py
grep -n "wrap_pyfunction!(mc3m" memdio-rs/src/lib.rs
grep -nE 'fn mc3m_(encode|decode)' memdio-rs/src/lib.rs
grep -rn "mc3m_bytes_to_slots\|mc3m_slots_to_bytes" memdio-rs/src memdio_rs memdio-rs/tests tests 2>/dev/null
grep -n "pub fn encode" memdio-rs/src/lib.rs
grep -n 'pub fn encode(' memdio-rs/src/lib.rs
grep -n "def encode" memdio_rs/__init__.py
grep -n "sincos_poly" memdio-rs/src/dsp.rs memdio_rs/__init__.py
grep -n "v1797096405\|v1797096661" decisions.md
```

### 4.2 Actual evidence at capture

| # | Check | Actual output / result (exit status) |
|---|---|---|
| 1 | Original SHA-256 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` (`sha256sum` exit 0) |
| 1 | Original size / newline count / content lines | `15496` bytes (`wc -c` exit 0); `wc -l` = `243` (243 newline characters); `splitlines()` = `244` content lines because the final line is unterminated; last 4 bytes `(` `#` `[` (hex `28 60 23 5b`, i.e. ``(`#[``), last byte `[`, no trailing newline; exit 0 |
| 1 | HEAD blob / worktree identity | `git show HEAD:phase5-results/c16-divergence-review.md \| sha256sum` = same `f8c77bdc…c1da`; `git status --short` for the file and for `phase5-results` = empty; exit 0. Snapshot copy at `phase5-results/source-snapshot-final-s24/tree/phase5-results/c16-divergence-review.md` is 15,496 B / `f8c77bdc…c1da`. |
| 1 | Snapshot path validity | `phase5-results/source-snapshot-final-s24/tree/phase5-results/c16-divergence-review.md` **PRESENT** (same hash/size); `plans/phase5-results/source-snapshot-final-s24/tree/phase5-results/c16-divergence-review.md` **ABSENT** (invalid path) |
| 2 | Live HEAD / ancestry | `git rev-parse --short HEAD` = `e1b9066`; `git merge-base --is-ancestor c1ec536 HEAD && echo c1ec536-ancestor` prints `c1ec536-ancestor`; both exit 0 |
| 2 | Live diff (src) | `git diff --name-status c1ec536..HEAD -- memdio-rs/src memdio_rs \| head` output: `M memdio-rs/src/dsp.rs`, `M memdio-rs/src/lib.rs`, `M memdio-rs/src/multichannel.rs`; exit 0 |
| 2 | Historical anchor | `git show -s --format='%h %cI %s' 387ac31` = `387ac31 2026-12-17T08:31:46+00:00 wip(s24): checkpoint plans, reviews and evidence after first push`; exit 0. `git merge-base --is-ancestor 387ac31 HEAD` exit 0 (yes). |
| 2 | Historical range count | `git diff --name-status c1ec536..387ac31 \| wc -l` = **2,710**; exit 0. Live range at capture `git diff --name-status c1ec536..HEAD \| wc -l` = **3,047**; exit 0. **Not the same range/time.** |
| 2 | Named and additional modified files in `c1ec536..387ac31` | Command restricted to `memdio-rs tests decisions.md` returned: the **six named** files (`decisions.md`, `memdio-rs/src/dsp.rs`, `memdio-rs/src/lib.rs`, `memdio-rs/src/multichannel.rs`, `memdio-rs/tests/byte_parity.rs`, `memdio-rs/tests/dsp_parity_and_ecc.rs`) **plus additional modified files**: `memdio-rs/Cargo.lock`, `memdio-rs/Cargo.toml`, `memdio-rs/build.rs`, `memdio-rs/rust-toolchain.toml`, `memdio-rs/tests/gen_parity_goldens.py`, `tests/_parity_native.py`, `tests/test_codec_determinism.py`, `tests/test_loader_pipeline_parity.py`, `tests/test_native_python_byte_parity.py`, `tests/test_parity_native_locator.py`; exit 0. The full 2,710-path list has 2,686 A / 24 M entries, so these are not the only changed paths. `git show 387ac31` shows that commit's own changes, not this range; it is not used here as range evidence. |
| 2 | D2 arithmetic (informational) | `awk` output: `python_bin_count=481 python_hz=50.0 rust_pad=4096 rust_bins=2049 rust_hz=11.71875`; exit 0. No benchmark. |
| 3 | D3 Rust control flow | `sed -n '160,198p' memdio-rs/src/lib.rs` (exit 0): full block calls `self.gf.decode_block(block).map_err(...InvalidData...)?` (L160–176); trailing partial branch (`rest.len() > self.nsym` loop, else branch) calls `self.gf.decode_block(block)` and on `Ok` keeps `corrected[..block.len() - self.nsym]`, on `Err` keeps `block[..block.len() - self.nsym]` verbatim (L177–194). |
| 3 | D3 Rust caller | `sed -n '541,560p' memdio-rs/src/lib.rs` (exit 0): `parse_header`; length guard; `if crc32(payload) != expected_crc { return None; }` before `ReedSolomonECC::new().decode(payload)`; `ecc.unwrap_or_else(|_| payload.to_vec())`; `zlib_decompress(&compressed).ok()?`; `String::from_utf8(...).ok()`. |
| 3 | D3 Python helper/caller | `sed -n '163,178p' memdio_rs/__init__.py` (exit 0): `while i + RS_NSYM <= len(data)`, `block = data[i : i + RS_DATA_SIZE + RS_NSYM]`, `out.extend(block[:RS_DATA_SIZE])`, then `if i < len(data): out.extend(data[i:])`. `sed -n '353,374p'` (exit 0): `decode` checks header/length, `if crc32(payload) != expected_crc: return None` before `ecc_decode(payload)`, then `zlib.decompress(payload).decode("utf-8")` in `try/except`. |
| 4 | D4 scoped grep | `grep -n "except ImportError" memdio_rs/__init__.py` = **no output, exit 1**. `sed -n '135,158p' memdio/core/multichannel.py` shows `except ImportError:` at L150 followed by `raise` at L152 (fail-loud); `grep -n "raise ImportError" memdio_rs/_loader.py` = L75 `raise ImportError("opt-in disabled (MEMDIO_USE_RUST not set)")`, L80 raise for self-check; exit 0. Thus the no-handler statement is **scoped to the checked codec/encoder path**, not every codec file. |
| 5 | D5 export scope | `grep -n "wrap_pyfunction!(mc3m" memdio-rs/src/lib.rs` = L712 `mc3m_encode_py`, L713 `mc3m_decode_py` (exit 0); `grep -nE 'fn mc3m_(encode\|decode)'` = L782, L787 (exit 0); repo grep shows `mc3m_bytes_to_slots`/`mc3m_slots_to_bytes` at `lib.rs:42` re-export and `multichannel.rs:582,600`, not PyO3-wrapped (exit 0). |
| 6 | D1 encode paths | `grep -n "pub fn encode" memdio-rs/src/lib.rs` = L81, L140, L349, L519 (exit 0); exact `grep -n 'pub fn encode('` = L519 (exit 0); `grep -n "def encode" memdio_rs/__init__.py` = L344 (exit 0). |
| 7 | H8 | `grep -n "sincos_poly" memdio-rs/src/dsp.rs memdio_rs/__init__.py` exit 0; key matches: `memdio-rs/src/dsp.rs:109:fn sincos_poly`, `memdio_rs/__init__.py:220:def _sincos_poly`, plus call sites. |
| 8 | Decisions | `grep -n "v1797096405\|v1797096661" decisions.md` = L127 (`v1797096405`), L144 (`v1797096661`); exit 0. |

**Historical/unverified material:** `plans/work-p5-c16-ecc-test-matrix-s24.md`,
`plans/work-p5-c16-ecc-probe-disposition-note-s24.md`, and
`plans/work-p5-c16-ecc-static-check-s24.md` are historical documents; they do **not** prove that
every completion-plan §7 command was rerun, and no rerun is claimed here beyond the commands and
outputs above. The unrelated dry-run/aggregate/preflight/wheel/attestation list in the original
s25 report is removed; `run_repeats.py --selftest` cannot reproduce the git/hash/source/decision
checks and was not run. The C14 gate-pin, round-document and aggregate claims are also removed
— they are not C16 completion-plan requirements.

---

## 5. Preservation, companion state and authorization gates

- **Original preserved:** at capture the original is clean, 15,496 B, 243 newlines / 244 content
  lines, last byte `[` with no trailing newline, SHA-256 `f8c77bdc…c1da`, byte-identical to
  `HEAD:phase5-results/c16-divergence-review.md` and to the actual snapshot copy under
  `phase5-results/source-snapshot-final-s24/tree/phase5-results/`. The snapshot must **not** be
  updated to follow drift; it is preserved evidence.
- **Companion absent; draft-only chain:** `phase5-results/c16-divergence-review-completion-s24.md`
  is absent. `plans/phase5-c16-truncation-companion-draft-s24.md` has a **CHANGES_REQUESTED**
  review (`plans/review-phase5-c16-truncation-companion-draft-s24.md:3`), though its hashes and
  read-only/pending structure were verified. The corrected draft
  `plans/phase5-c16-truncation-companion-draft-fix-s24.md` is **a DRAFT, not the companion**
  (its L1, L14–17), untracked at capture (45,572 B / 570 lines / SHA-256
  `cfc6e668f41f7389c9391f87b31eacce8cbe7308b2a9c676cfdcf8088546b72e`), and has **not** been
  independently re-reviewed (`plans/work-p5-c16-preservation-check-s25.md:89–99`). It does not
  authorize writing the companion and does not change C16's PENDING/BLOCKED disposition.
- **Preservation check scope:** `plans/work-p5-c16-preservation-check-s25.md:101–107` reports
  PASS on **preservation and consistency only**; it explicitly says C16 remains PENDING/BLOCKED,
  the fix draft is untracked/unreviewed, and no companion has been authorized. It does **not**
  close §H or authorize a write.
- **Authorization gates for any future real companion write:**
  1. an explicit authorized task naming the real companion path
     (`phase5-results/c16-divergence-review-completion-s24.md` recommended; a `plans/` filename
     is not the evidence companion);
  2. a pre-write hash/size/line check equal to the pin (`f8c77bdc…c1da` / 15,496 B / 243
     newlines + unterminated L244 / last byte `[`);
  3. a post-write check proving the original remains byte-identical;
  4. no route/scope selection and no exception/approval recorded without the separate required
     authorization.
  No such task/authorization exists at capture.
- **Separate authorized work:** updates to `plans/work-p5-c16-status-s25.md`,
  `plans/phase5-exception-ledger.md`, or `decisions.md` are separate authorized work after the
  relevant decision/evidence exists; they are not part of the companion write, and the preserved
  snapshot must never be modified to reflect drift. This report instructs none of those edits.
- **Later sections-check is not authority on the outline:**
  `plans/work-p5-c16-sections-check-s26.md:58–64` calls the original s25 outline “structurally
  sound and factually accurate” and “cleared for use”; that conclusion is incorrect for the
  A–H structure (RC1) and is not used to override the approved plan or this fix.

---

## 6. Anchors and time-bound provenance

| Datum | Value at capture | Meaning |
|---|---|---|
| Capture | 2026-12-17T13:07–13:14Z UTC | Time-scoped live facts; branch `phase5-parity`; status shows only pre-existing ` M status.md` |
| Primary review HEAD | `c1ec536` | HEAD recorded inside truncated `phase5-results/c16-divergence-review.md` |
| Completion-plan anchor | `387ac31` (commit 2026-12-17T08:31:46Z) | Historical anchor of `plans/work-p5-c16-completion-plan-s24.md`; ancestor of current HEAD; historical range `c1ec536..387ac31` = 2,710 paths |
| Historical review HEAD | `c53a224` (commit 2026-12-17T08:51:30Z) | Historical review's HEAD, not current; ancestor of current HEAD; do not label it current HEAD |
| Live review-time/current HEAD | **`e1b9066`** | HEAD at this capture; live `c1ec536..HEAD` = 3,047 paths at capture; line ranges in §4 re-read here |
| Original report / review | 64 lines / 8,897 B / `2cebc127…`; review `9e98ec…` | Both unchanged read-only inputs |
| Original review file | 15,496 B; 243 newline characters; 244 content lines; `f8c77bdc…c1da`; last byte `[` | Byte-exact preserved; `wc -l` counts newlines (243), `splitlines()` counts the unterminated final line (244) |

The six-file modification list from the historical range is not evidence about unrelated gate
artifacts; no such inference is made. Paths, line numbers and dirty state must be re-checked
immediately before any future authorized write.

---

## 7. Files and read-only compliance

| Path | Action |
|---|---|
| `plans/work-p5-c16-completion-sections-fix-s25.md` | created — this revised report |
| `plans/work-p5-c16-completion-sections-s25.md` | read-only original; superseded where it differs |
| `plans/review-work-p5-c16-completion-sections-s25.md` | read-only review (CHANGES_REQUESTED) |
| all source/evidence/decision/ledger/plan-of-record files | unchanged |

Only this report was written. No source, evidence, decision, ledger, plan-of-record or Git file
was modified; no Git mutation; no test, probe, build, benchmark or network call was performed.
The read-only commands in §4 are the only checks run for this fix.

*Read-only fix; C16 remains PENDING/BLOCKED; no route, scope, exception or approval selected.*
