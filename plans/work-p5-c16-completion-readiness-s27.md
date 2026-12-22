# P5 C16 — Completion-Companion READINESS map (s27, read-only)

**Date:** 2026-12-18 · **Repo:** `phase5-parity` @ `e1b9066` (worktree additionally dirty in
`memdio_rs/__init__.py` — the in-flight C16 D3-ECC fallback fix, sha256
`79db5302d717408522ef5eb175b138a88ba2541740e6dc330f806a0a784e6ee4`, pre-fix `3ba5d3b0…0fdd`)
**Mode:** read-only; the only file written by this pass is this report.
`phase5-results/c16-divergence-review-completion-s24.md` was **not** created (still absent, verified).

**Spec inputs (read live):** `plans/work-p5-c16-completion-plan-s24.md` (282 lines, the
approved plan: §1 pin, §3 corrected register, §4 RC1–RC4, §5 completion structure §A–§H,
§6 PENDING disposition, §7 verification commands, §9 open items) and
`plans/review-p5-c16-completion-plan-s24.md` (57 lines, **verdict APPROVED**; its Notes
confirm the ledger/drift caveats and that the companion session re-anchors per §9.5).

---

## 0. Pin re-verified this pass

| Required by plan | Live measurement (2026-12-18) | Status |
|---|---|---|
| `phase5-results/c16-divergence-review.md` sha256 `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` | re-hashed: exact match | **HOLDS** |
| 15,496 B; ends mid-D5 with `(`#[` and no newline | `wc -c` = 15,496; `tail -c 8` → ``3 ` ( `#[`` , no LF | **HOLDS** |
| Independent re-verification already on record | `plans/work-p5-c16-orig-identity-s27.md` (2,071 B, 2026-12-18 08:25Z) and `plans/work-p5-c16-evidence-reverify-bh-fix-s27.md` (6,729 B, 08:21Z; records mtime 2026-12-17T04:28:24Z, tracked, clean, frozen) | **READY** |

Reframe the companion must carry (from `work-p5-c16-evidence-reverify-bh-fix-s27.md`): the
truncated file **does** contain `## Deviation register` (L28) and the status legend
(L30–34); what truncation removed is the **consolidated D1–D5 register and the final
verdict**, not all verdict text.

## 1. Section-by-section readiness (§A–§H of plan §5)

| § | Required content (plan cite) | Live artifacts | Status | Blocked on |
|---|---|---|---|---|
| **A** | D5 completion: export/caller scope; `lib.rs:712–713` wraps exactly `mc3m_encode_py`/`mc3m_decode_py`; `mc3m_bytes_to_slots`/`mc3m_slots_to_bytes` not PyO3-exported; classify shipped-divergence vs out-of-scope, else UNFINISHED (plan §5 §A, L152–157) | draft evidence report `plans/work-p5-c16-d5-export-scope-s27.md` (12,992 B, 2026-12-18 08:25Z, inspected at `e1b9066` + the uncommitted ECC diff); export lines `lib.rs:712–713` re-confirmed live this pass | **DRAFT EXISTS — awaiting review + final classification wording** | **D5 export-scope** s27 task finalization + review pass |
| **B** | Corrected D1–D5 register summary table (heading-vs-corrected status, `decisions.md` entry or "none", evidence file or "none", disposition; D1/D4 stale headings fixed) (plan §3 + §5 §B, L87–104, L158–160) | all four cited evidence files live (see §2); D4 rescission re-confirmed this pass (zero `except ImportError` in `memdio_rs/__init__.py`); ledger E2 now CLOSED (see §2); earlier companion draft `plans/phase5-c16-truncation-companion-draft-fix-s24.md` (45,572 B) predates the ledger fix and the ECC fix | **PARTIAL — table body writable, but the D3 and D5 disposition cells cannot be finalized** | D3 outcome (**ecc fix** + **ecc tests** s27 tasks) and **D5 export-scope**; **D4 history** record still missing (see §3) |
| **C** | D3 independent re-analysis RC1: full-block vs partial-block both sides, caller fallback, CRC-before-ECC, conditional zlib, relevant tests, unproven outcomes as risks, conclusion open/risk (plan §4.1, §5 §C L113–122, L161–165) | draft analysis `plans/work-p5-c16-d3-controlflow-analysis-s27.md` (5,384 B, 08:23Z) — anchored to `git show HEAD:` blobs and states "No concurrent fixes were identified that would alter the logic"; the worktree already carries the uncommitted fallback fix, so this sentence is **committed-HEAD-true, worktree-false**; supporting probe evidence `plans/work-p5-c16-probe-prefix.txt` / `-postfix.txt` / `probe2-postfix.txt` (post-fix: 15/15 lengths MATCH, corruption classes MATCH, fuzz 400/400, correctable 200/200) | **DRAFT EXISTS — must be re-anchored after the ECC fix lands; no fallback-corruption test in the suite yet** | **ecc fix** (commit + `plans/work-p5-c16-ecc-fix-s27.md` work report + suite re-runs) and **ecc tests** (fallback correction/parity test + evidence file) |
| **D** | `decisions.md` cross-check: map intentional deviations to approved entries (Ruling A `v1797096661`, Ruling B `v1797096405`); list deviations with none — D3/D5 candidates (plan §5 §D L166–170) | re-confirmed live: `decisions.md` L127 = `v1797096405`, L144 = `v1797096661`; no D3/D5 exception entries exist; ledger `plans/phase5-exception-ledger.md` explicitly keeps D3/D5 PENDING | **READY to write** — the "fails only if confirmed" wording for D3/D5 still depends on §A/§C outcomes | wording depends on §A/§C; RC2 forbids any pre-authorized exception |
| **E** | Phase-5 evidence-record confirmation per remaining deviation (plan §5 §E L171–173) | every evidence file cited by plan §3 exists (see §2); D3 and D5 cells are and remain **"no evidence record exists"** until the s27 tests/review land | **READY for the retracted cells (D1/D1′/D2/D4); D3/D5 cells pending** | **ecc tests** + D5 review |
| **F** | Criterion-16 verdict: **PENDING**, three distinct resolution paths, no pre-authorized exception (plan §5 §F + §6 L174–207; exit criterion 16 re-read at `plans/phase5-exit-criteria.md:20`) | none yet; vote v1797581928 this session endorsed route A (code fix), but no `decisions.md` ruling closes D3 | **READY to write as PENDING**; **cannot be written as PASS** | both open deviations (§A, §C); any APPROVED verdict needs one of the §6 paths, user-authorized |
| **G** | HEAD provenance: primary=`c1ec536`, completion=HEAD-at-write; list changed paths (plan §5 §G L176–179) | `c1ec536` is an ancestor of HEAD ✓ (re-checked); `git diff --name-only c1ec536..HEAD` = **3,047 paths** (plan's 2,710 was at `387ac31`); drift chain now `c1ec536 → 387ac31 → c53a224 (review note) → e1b9066 (live)` | **READY, but every line-number citation MUST re-anchor at write time**: Python `ecc_decode` moved `__init__.py:163–178 → :311` and `decode` `:353–374 → :530` in the dirty worktree (Rust side unchanged: `ReedSolomonECC::decode` still `lib.rs:160–198`, caller `lib.rs:541`) | ECC fix commit (line numbers shift once more) |
| **H** | Read-only / files-changed closing (plan §5 §H L180) | trivial — author at write time | **READY** | — |

## 2. Evidence-requirement mapping (plan §3/§5 cells → live files)

| Cell cited | Live file (exact path · bytes · mtime) | Status |
|---|---|---|
| `c2-byte-parity-s24.txt` (D1) | `phase5-results/c2-byte-parity-s24.txt` · 4,249 B · 2026-12-17 06:51:53Z (plus `c2-byte-parity-final-s24.txt` 7,551 B, `c2-byte_parity-ubuntu.txt` 4,538 B) | EXISTS |
| `c3-native-python-byte-parity-*.txt` (D1/D1′) | `phase5-results/c3-native-python-byte-parity.txt` 4,562 B · `-s24.txt` 2,919 B · `-final-s24.txt` 5,516 B | EXISTS (3 files) |
| `c4-codec-matrix-*-USE_RUST{0,1}.txt` (D2) | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` 2,818 B · `…USE_RUST1.txt` 2,817 B (exact names differ from the plan's glob shorthand — cite the real names) | EXISTS |
| `c11-no-conditional-ecc-grep.txt` (D4) | `phase5-results/c11-no-conditional-ecc-grep.txt` · 399 B · 2026-12-16 18:45:20Z; live re-check this pass: zero `except ImportError` in `memdio_rs/__init__.py` | EXISTS + HOLDS |
| Exception ledger (E1–E5; §9.4 stale-E2 flag) | `plans/phase5-exception-ledger.md` · **4,401 B** (plan cited 3,955 B) · E2 row now **CLOSED** citing `sincos_poly` `dsp.rs:109` / `_sincos_poly` `__init__.py:220`; change recorded in `plans/work-p5-ledger-e2-update-s27.md` (8,416 B, 08:22Z) | STALE-FLAG **RESOLVED**; companion must re-cite size/date |
| `PARITY.md:43` (N2 same-stage accept/reject + identical bytes) | re-confirmed live at `PARITY.md:43` | EXISTS |
| Criterion 16 text | `plans/phase5-exit-criteria.md:20` — "No divergent shipped path or unapproved exception remains…" | EXISTS |
| H8 both sides (RC3 staleness check) | `sincos_poly` in `memdio-rs/src/dsp.rs` (7 sites) + `_sincos_poly` in `memdio_rs/__init__.py` (4 sites), re-counted this pass | HOLDS |
| D5 export scope | `memdio-rs/src/lib.rs:712–713` `wrap_pyfunction!(mc3m_encode_py/mc3m_decode_py)` re-confirmed; no `mc3m_bytes_to_slots`/`mc3m_slots_to_bytes` export | HOLDS |

## 3. Missing artifacts still to be produced

1. **`phase5-results/c16-divergence-review-completion-s24.md`** — the companion itself (§A–§H;
   not started; deliberately not created by this read-only pass).
2. **`plans/work-p5-c16-ecc-fix-s27.md`** + committed fix — the ECC-fix work report with the
   before/after sha256, diff summary and pre/post probe table (fix currently lives only as an
   uncommitted worktree edit + `plans/work-p5-c16-probe*.py|txt`).
3. **Fallback ECC corruption/correction tests in `tests/`** — the suite still has only
   round-trip slice assertions (`tests/test_rust_extension.py:77,80,87,95,114`); the golden
   C4 corruption row (`tests/test_codec_parity_matrix.py::test_p_c06_c4_corruption`, L349–368)
   exercises reedsolo + native only, **not** the fallback → the §3 D3 evidence cell stays
   "none (no corruption test run)" until this lands, plus its `phase5-results/` evidence file.
4. **D4 history record** — no s27 artifact documents the D4 `except ImportError` history;
   needed to firm the §B D4 row (currently carried only by the c11 grep + plan §3 retraction).
5. **Reviewed verdicts on the two s27 drafts** — `work-p5-c16-d3-controlflow-analysis-s27.md`
   and `work-p5-c16-d5-export-scope-s27.md` need the review pass (the D3 draft's
   "no concurrent fixes" claim must be re-anchored post-commit).
6. **Optional user-approved `decisions.md` entry** — only if route B/§6.3 is chosen; nothing
   pre-authorized (RC2).

## 4. Exact verification commands required by the plan (§7), with this pass's live results

```bash
cd /home/node/work/memdio
sha256sum phase5-results/c16-divergence-review.md   # -> f8c77bdc…c1da  REPRODUCED (this pass)
wc -c phase5-results/c16-divergence-review.md       # -> 15496         REPRODUCED (this pass)
tail -c 40 phase5-results/c16-divergence-review.md  # ends "(`#[" no newline  REPRODUCED (this pass)
git rev-parse --short HEAD                          # plan expects 387ac31; LIVE NOW e1b9066 -> RE-ANCHOR (plan §9.5; review Note 3)
git merge-base --is-ancestor c1ec536 HEAD && echo c1ec536-ancestor        # -> yes  REPRODUCED
git diff --name-status c1ec536..HEAD -- memdio-rs/src memdio_rs | head    # changed-path total now 3,047 (was 2,710 @387ac31) -> RE-CITE
sed -n '160,198p' memdio-rs/src/lib.rs              # ReedSolomonECC::decode  REPRODUCED (Rust side unchanged)
sed -n '541,560p' memdio-rs/src/lib.rs              # decode_bytes_with_header  REPRODUCED
sed -n '163,178p' memdio_rs/__init__.py             # ONLY VALID on committed HEAD; worktree drifted to L311 (dirty ECC fix) -> RE-ANCHOR
sed -n '353,374p' memdio_rs/__init__.py             # worktree drifted to L530 -> RE-ANCHOR
grep -n "except ImportError" memdio_rs/__init__.py # -> none  REPRODUCED
grep -n "wrap_pyfunction!(mc3m" memdio-rs/src/lib.rs # -> lib.rs:712,713 (encode/decode only)  REPRODUCED
grep -n "pub fn encode" memdio-rs/src/lib.rs        # -> L519 free fn (+ :81, :140)  REPRODUCED
grep -n "def encode" memdio_rs/__init__.py          # committed HEAD :344; worktree drifted -> RE-ANCHOR
grep -n "sincos_poly" memdio-rs/src/dsp.rs memdio_rs/__init__.py  # both sides present  REPRODUCED
grep -n "v1797096405\|v1797096661" decisions.md     # -> L127, L144  REPRODUCED
```

## 5. Readiness verdict

Mechanical inputs are READY or REPRODUCED (§0 pin, §2 evidence set, ledger E2 fix,
decisions.md anchors, provenance ancestry). The companion's **substantive verdicts are not
writable yet**: §B/C/F depend on the in-flight **ecc fix** (uncommitted; work report and
suite/cargo re-runs outstanding) and **ecc tests** (no fallback-corruption test), and §A/B/F
depend on the reviewed **D5 export-scope** classification; **D4 history** is still absent.
C16 therefore remains **PENDING** exactly per plan §6, and HEAD/line re-anchoring (§G) must
be taken at companion-write time after the ECC fix is committed — the tree is still moving
(three distinct HEADs since the plan was captured).

*Read-only: only this file was written. No source/test/evidence edits, no git mutations,
no benchmarks. `phase5-results/c16-divergence-review.md` re-hashed byte-exact;
companion file deliberately not created.*
