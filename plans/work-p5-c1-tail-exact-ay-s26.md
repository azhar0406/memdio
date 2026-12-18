# P5-C1-TAIL-EXACT-AY-S26 — verbatim L47–L51 of c1-goldens-check.txt

**Task:** Quote lines 47–51 of `phase5-results/c1-goldens-check.txt` verbatim (byte-exact).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
or decision file was edited; no Git mutation; no network; no benchmark. The C1 goldens-check
command was **not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c1-goldens-check.txt` |
| **Lines (`wc -l`)** | **51** |
| **Bytes (`wc -c`)** | **3,003 B** |
| **SHA-256 (16-prefix)** | `68f5344e85b7760d` |
| Git | tracked, clean |
| mtime | 2026-12-17 03:xxZ (recorded this session, pre-toolchain) |
| Final byte | `\n` (newline-terminated; 51 `\n` bytes = 51 physical lines) |

The file is exactly 51 lines, so L47–L51 is the **final** 5 lines (the file ends at L51).

## 2. Lines 47–51 verbatim (byte-exact, `cat -A`)

| Line | Content (byte-exact) |
|---:|---|
| **L47** | `NOTES` |
| **L48** | `  - Re-run in this session against the current source state; previous file` |
| **L49** | `    (2026-12-16T18:47Z) is superseded by this one.` |
| **L50** | `  - No repository source was edited to produce this evidence.` |
| **L51** | `==============================================================================` (72 `=` chars) |

Every line is newline-terminated (each carries a trailing `$` in the `cat -A` output); **L51 is the
file's final line** (72 `=` rule).

## 3. Reading of the tail

- **L47** — the **`NOTES`** section header (a section of the evidence file).
- **L48–L49** — the first note (two wrapped lines): this file is a **re-run in the current session
  against the current source state**; the **previous file (2026-12-16T18:47Z) is superseded** by this
  one — i.e. this goldens-check record replaces the earlier 18:47Z capture.
- **L50** — the second note: **no repository source was edited** to produce this evidence (the
  evidence is read-only / no source mutation).
- **L51** — the closing **72-`=` rule** (the same width as the VERIFY SUMMARY / top border rule seen
  earlier in the file), terminating the evidence block.

## 4. Cross-check

- Identity (51 L / 3,003 B / sha `68f5344e…`) matches the earlier C1 tasks this session — the
  **shared** `c1-goldens-check.txt` (3,003 B / `68f5344e…`) that the C1 manifest-diff AB task
  recorded as identical in both the s24 and final-s24 manifests. **Live re-measure confirms 0
  drift.**
- The NOTES block (L47–L51) confirms this is the **re-run** goldens-check record (current source
  state, previous 18:47Z file superseded, no source edit), consistent with the C1 criterion-1
  "Golden vectors are stable" proof.
- The trailing 72-`=` rule (L51) is stylistically consistent with the file's header/footer rule
  width (cf. the C2/C14 files' 72-`=` rules).

## 5. Conclusion

`phase5-results/c1-goldens-check.txt` is **51 lines / 3,003 B**, SHA-256 `68f5344e85b7760d…`,
tracked, clean, newline-terminated. **Lines 47–51** (the **final** 5 lines) are quoted byte-exact
above: the `NOTES` header (L47), the two-line note that this is a re-run against the current source
state with the previous 2026-12-16T18:47Z file **superseded** (L48–L49), the "no source edited"
note (L50), and the closing **72-`=` rule** (L51, the file's final line). **0 discrepancies; no file
was modified; no command re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C1 goldens-check command was not re-executed.*