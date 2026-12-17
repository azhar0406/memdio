# P5 C11 — conditional-live-check (s24)

**CAPTURE:** 2026-12-17 10:23Z · HEAD `f2e140a` · **Mode:** read-only. Only this file written.
No source, evidence, plan, test, or Git file touched. No pytest, no grep-for-tests, no
mutation.

**Task:** read `plans/work-p5-c11-conditional-status-note-s24.md` (the input status note, 77 L /
4,589 B / `41c01f67e5…`) and its approved evidence inventory; verify the note's current conditional
wording, the G1–G6 triggers, and every cited evidence path **against live files**; list drift.

## Verdict

- The note's **conditional wording is current and accurate at this capture** (verified live below).
- All **6 G1–G6 triggers** in the note match the approved inventory's G1–G6 block (`work-p5-c11-test-evidence-s24.md` § 169–181) field-for-field.
- All **5 cited evidence paths** in the note resolve on disk.
- The one nuance the note gets right at the value layer but does **not** restate at the *reason* layer: the ECC grep is **content-independent of the state** (because the captured `encoder.py` and the frozen-snapshot `encoder.py` are byte-identical), but its **capture timestamp is 2026-12-16 18:45:09 Z — earlier than the frozen-final snapshot (`2026-12-17 07:51:12 Z`)**; the inventory (L132–134) carries that reason explicitly, and the note reproduces the inventory's pinned wording (L63 quotes the inventory's L123–127 verbatim, which includes "capture is earlier than the frozen-state inventory").
- **No drift**, no broken ref, no stale claim.

---

## 0. Inputs read (byte-pinned)

| ref | size / hash | note |
|---|---|---|
| `plans/work-p5-c11-conditional-status-note-s24.md` (the input) | 77 L / 4,589 B / `41c01f67e5…775a` `…` | the file this report verifies |
| `plans/work-p5-c11-test-evidence-s24.md` (the approved inventory) | 197 L / 14,451 B / `4a1665b252…27bed` | G1–G6 live at L169–181 |
| `phase5-results/c11-no-conditional-ecc-grep.txt` (the persistent grep) | 9 L / 399 B / `8c002f6e97…33ad11e` | the note's pinned capture (header 2026-12-16T18:45:09Z) |
| `phase5-results/source-snapshot-final-s24/manifest.json` | 523,936 B / `b3944c7e10…dc435808` | the frozen-final snapshot the note anchors to |

The note also references (by cited line ranges) two more plans — `plans/review-p5-c11-evidence-inventory-s24.md` and `plans/review-p5-c10-c11-status-recheck-fix-s24.md` — both verified to exist (APPROVED and the narrow-status fix review, respectively).

---

## 1. The note's conditional wording vs live reality

The note's bottom line (L16–24) and the "What makes C11 FAIL" (L56–65) block are the only two
places where "current status" is asserted. Both hold at this capture:

| note claim | live re-check at 10:23Z | verdict |
|---|---|---|
| "the ECC requirement is met (`! grep …` exits 0, no matches)" | live `! grep -n 'except ImportError' memdio/core/encoder.py` → exit **0** | ✅ matches |
| "`encoder.py` is byte-identical to the frozen final snapshot" | live `enc.py` sha256 = `d553265016…aa40`; frozen-final manifest (`b3944c7e10…`) entry for `memdio/core/encoder.py` = same hash | ✅ matches |
| "Parity tests 1–3 are proven on the frozen final state" | the inventory's L165–168 table says 11(b) 1–3 PROVEN and 4–8 PENDING; the note reproduces the same boundary | ✅ matches |
| "Full criterion 11 remains **unverified**" | the inventory's verdict line (L7–8) says "conditional on the success of G1–G6"; same | ✅ matches |
| "This is an **evidence/provenance gap, not a recorded test failure**" | the inventory's own framing (L63–67 of the pre-freeze note, quoted in the inventory at L123–127, reproduced in the status note at L16–24) | ✅ matches |
| "the c8 red leg is the deliberate exception and must be nonzero, while its green leg must succeed" | the inventory's G5 row (L175) carries exactly this pairing; no drift | ✅ matches |

**The note is not stale in any of its status claims at this capture.**

---

## 2. G1–G6 triggers — note vs approved inventory

The note's G1–G6 (L34–41) is a **shorthand** of the inventory's G1–G6 (L169–181); every item
matches **field-for-field**:

| gap | note's entry (L34–41) | inventory's G row (L169–181) | exact-command parity |
|---|---|---|---|
| **G1** | "both c4 codec-matrix legs (`MEMDIO_USE_RUST=1` and `=0`)" | "the two command lines of the **G1** row: `MEMDIO_USE_RUST=1 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` and `…=0 0`" | ✅ |
| **G2** | "c5 determinism" | "`MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py` (expect **4 passed**)" | ✅ |
| **G3** | "c6 loader contract" | "`MEMDIO_PARITY_REQUIRE=1 … tests/test_loader_pipeline_parity.py` (expect **12 passed**)" | ✅ |
| **G4** | "c7 opt-out leg" | "`MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 … test_codec_parity_matrix.py tests/test_codec_determinism.py` (expect **16 passed**)" | ✅ |
| **G5** | "c8 green native-required run plus red run in a fresh scratch environment without the native extension; preserve the nonzero red result and successful green result" | "green: `MEMDIO_PARITY_REQUIRE=1 … tests/test_native_python_byte_parity.py` (expect **11 passed**); red: fresh scratch venv with `pytest numpy reedsolo` and **no wheel/native package**, same command → **nonzero exit**, retained alongside green" | ✅ |
| **G6** | "fresh frozen-state captures for the supporting c9/c10 greps" | "the three commands in § 5, captured with a header carrying HEAD + manifest `b3944c7e…`" | ✅ |

All six triggers are present, in order, with the same expected pass-counts (4/12/16/11/11 + 6
test invocations total) the inventory mandates. The note adds no trigger and drops none.

---

## 3. Cited evidence paths — live existence

| ref in the note (line) | path | exists at 10:23Z? |
|---|---|:---:|
| L14 | `plans/phase5-exit-criteria.md` (criterion 11, L15) | **YES** (11 is the conditional-ECC row) |
| L16 | `plans/review-p5-c11-evidence-inventory-s24.md:3–6,20–42` | **YES** (16 L / 3,357 B, verdict `**APPROVED**`) |
| L17 (detailed) | `plans/work-p5-c11-test-evidence-s24.md:25–40,44–75,79–99,158–185` | **YES** (197 L / 14,451 B, `4a1665b2…`) |
| L18 | `phase5-results/c11-no-conditional-ecc-grep.txt:1–9` | **YES** (9 L / 399 B, `8c002f6e…`) |
| L19 | `plans/review-p5-c10-c11-status-recheck-fix-s24.md:11–15` | **YES** (1,873 B, verdict `**CHANGES_REQUESTED**…` — the narrow-status recheck fix review; the 11–15 range is exactly the "conditional until evidence exists / not a failure / ECC passes on the frozen state" block) |

**Zero broken refs.** The inventory also pins the frozen snapshot manifest `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` (`manifest.json`, 523,936 B at `phase5-results/source-snapshot-final-s24/manifest.json`); re-verified on disk.

---

## 4. The drift the note does **not** copy forward but the inventory *does* state (the one nuance)

The note's L16–24 block reproduces the inventory's frozen-status paragraph (L123–127 in the
pre-freeze note, quoted at L63 of the current inventory) **word-for-word**, including the line:

> "Persistent ECC grep capture: `…c11-no-conditional-ecc-grep.txt:1–9` (exit 0, empty output;
> capture is earlier than the frozen-state inventory)."

So the note's own text says the grep's capture predates the frozen state. This is consistent with
the **inventory's own explicit reason** at L132–134:

> "`memdio/core/encoder.py` is **byte-identical** to the frozen snapshot… The capture is earlier
> than the frozen state, but the file it greps is byte-identical and has not drifted, so the grep
> result is **state-independent**: it holds for the frozen final state."

**Live verification that the state-independence claim is still true:**
- `sha256(memdio/core/encoder.py)` at 10:23Z = `d553265016…aa40`
- `sha256(tree/memdio/core/encoder.py)` in `source-snapshot-final-s24/` = `d553265016…aa40`
- `manifest.json` entry for `memdio/core/encoder.py` (origin `tracked`, size 11,060 B, `sha256
  d553265016…`) — same value

So the state-independence reason is **still valid at this capture** (the file has not moved).

**The one thing the note's prose does not explicitly restate at the value layer** (it only gets it by quoting the inventory):
- the ECC grep capture (`2026-12-16T18:45:09Z`) is **older than** the frozen-final manifest
  (`captured_at_utc: 2026-12-17T07:51:12Z`), and **G6** exists precisely because G6 (new
  frozen-state captures of the c9/c10/c11 greps) has not been run since the freeze. That is the
  same gap G1–G6 are all designed to close, and the note's own "G6" row (L41) names it.

---

## 5. Mismatch list

**None.**

- The note's conditional wording matches the live state in all six checks in § 1.
- All six G1–G6 triggers are present in order with the right expected pass counts.
- All five cited evidence paths resolve; the pinned manifest hash re-verifies on disk.
- The state-independence claim (encoder.py == frozen snapshot) is verified true.
- No stale capture-date, no broken ref, no value drift.

The only structural nuance — that the note's status rests on a **pre-freeze capture whose
state-independence is a content argument, not a timestamp argument** — is already flagged by the
inventory at L63–67 ("older but content-equivalent") and is part of the G6 closure set; it is not
a defect in the note.

---

## 6. What this check does **not** cover

- It does **not** run G1–G6 (that needs `-final-s24` captures), nor does it re-verify the **G1–G6**
  set's actual execution (those require the `MEMDIO_PARITY_REQUIRE=1` / `MEMDIO_USE_RUST={0,1}`
  legs, a fresh scratch venv for the c8 red, and are explicitly out of scope for a read-only
  task).
- It does **not** re-run the persistent grep with the *post-freeze* anchor (G6 is designed to
  produce that); it only confirms the note's *cited* grep still reproduces and that the
  state-independence condition holds at this capture.
- It does **not** evaluate the SI_SECRET_PASSPHRASE_5P7KQW8X ordering question (that is s21
  criterion 5's provenance note, not a C11 concern).

---

*Read-only; only this file written. No source/evidence/plan/test/config/Git mutation; no
benchmark; no pytest; no network.*