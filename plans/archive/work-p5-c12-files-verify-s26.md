# WORK — P5 C12 files check verification (session 26, read-only)

**Task:** verify the claims in `plans/work-p5-c12-files-s26.md` against live files.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no benchmark, test or build. Only this report was written.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Canonical record

| Claim | Live | Verdict |
|---|---|---|
| `phase5-results/c12-rust-verification-loop.txt` is 6,875 B, 107 lines | `stat` 6875; `wc -l` 107 | ✅ |
| sha256 `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` | identical | ✅ |
| Git-tracked, clean | `git ls-files` returns it; `git status --porcelain phase5-results/` empty | ✅ |
| Header has host, UTC, tool versions, command, cwd, exit code, summary | header `:1–25` and `RESULTS` block `:62–74` contain all of them | ✅ |
| Ends with `C12-VERDICT=PASS` at `:107` | `:107` is exactly `# C12-VERDICT=PASS` | ✅ |
| `phase5-results/INDEX.md` line 22 names it | line 22 is the criterion-12 table row naming the file (it does not use the word "canonical") | ✅ with a wording caveat |
| **"fmt PASS, test PASS (115 tests); clippy/machete/deny BLOCKED (tools not installed on the capture host)"** | **The canonical record says the opposite for the three tools:** `:64–67` give `fmt`, `clippy`, `test`, `machete`, `deny` all **exit 0** (`clippy: 0 warnings, 0 errors`), and `maturin`/`pytest` exit 0 too. `grep -i 'blocked\|not installed'` finds nothing in the file. | ❌ **false as attributed** |

The "BLOCKED" wording comes from the stale `INDEX.md:22` row, not from the canonical record. The
INDEX row is also stale about tracking (`INDEX.md:5` says c12 is "untracked", while
`git ls-files` lists it), as the draft itself notes for line 5. Repeating line 22's BLOCKED text as
a description of the canonical record is the defect.

- "115 tests": the record lists 29+72+5+8+1 = 115 passed across suites (plus two 0-test suites). The
  number is correct as a sum; it appears in the file only as per-suite lines, not as a "115" total.
  Acceptable if described as a sum.

## 2. Supporting artifacts

| Claim | Live | Verdict |
|---|---|---|
| Pre-toolchain-fix variant 23,812 B | 23812 | ✅ |
| Six raw transcripts exist with sizes 299 / 740 / 3601 / 442 / 25155 / 835 matching INDEX | all match exactly | ✅ |
| They are stale / "not to be used" per INDEX | INDEX `:30–35` say so | ✅ |

## 3. Cross-checks

| Claim | Live | Verdict |
|---|---|---|
| Canonical record and all supporting artifacts exist | yes | ✅ |
| `git status --short phase5-results/` empty | empty | ✅ |
| `INDEX.md:5` "untracked" claim is stale | true: c12 files are tracked | ✅ |
| `wc -c -l` prints in a non-obvious order, so `stat -c %s` is used | `wc` always prints newline/word/byte order: `107 6875`; using `stat` for size is correct | ✅ (minor: it is `wc`'s fixed order, not something specific to this file) |

## 4. Defects

1. **Major:** the draft states clippy/machete/deny were BLOCKED "on the capture host", but the
   canonical record it cites shows all five criterion-12 tools (and maturin/pytest) exiting 0. That
   contradicts criterion 12's requirement ("all five must exit 0") being unmet: per the canonical
   record it *was* met, while INDEX row 22 still says BLOCKED. Either the INDEX row is stale or the
   canonical file is wrong; the draft must not assert one without checking. Fix: report the
   canonical record's exit 0 for all five, note INDEX:22 as stale, and flag the contradiction for
   an owner decision rather than repeating the BLOCKED text.
2. **Minor:** "named as the canonical record in INDEX.md" overstates the wording of line 22 (it
   names the file in the criterion-12 row but does not call it canonical).
3. **Minor:** "115 tests" is a derived sum, not a value in the file; label it as such.

## 5. Verdict

All size/hash/tracking/existence claims reproduce. The one substantive error is the
BLOCKED attribution for clippy/machete/deny, which the canonical record contradicts (all exit 0);
INDEX.md:22 is the stale source of that wording.

## 6. Commands used (read-only)

```bash
stat -c '%s %n' phase5-results/c12-rust-verification-loop.txt phase5-results/c12-raw-*.txt
wc -l phase5-results/c12-rust-verification-loop.txt
sha256sum phase5-results/c12-rust-verification-loop.txt
git ls-files phase5-results/c12-*.txt
git status --porcelain phase5-results/
sed -n '1,25p;62,74p;107p' phase5-results/c12-rust-verification-loop.txt
grep -n -i 'blocked|not installed' phase5-results/c12-rust-verification-loop.txt
sed -n '5p;22p;30,35p' phase5-results/INDEX.md
```

## 7. Files

| Path | Status |
|---|---|
| `plans/work-p5-c12-files-verify-s26.md` | created (this report) |
