# P5-C15 Set Facts (s26)

**Task:** Verify the C15 set-equality facts in the latest C15 records live, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T14:08:57Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`, branch `phase5-parity`).
**Records checked:** `plans/work-p5-c10-c15-verify-fix-s26.md` (latest C15 verification), `plans/review-work-p5-c10-c15-verify-s26.md`, and the evidence file `phase5-results/c15-parity-doc-set-equality.txt`.
**Criterion:** `plans/phase5-exit-criteria.md:19` (C15, local-only; filenames in `PARITY.md` equal `tests/test_*parity*.py`; no "approximate parity" wording).

## 1. Shell set equality (exact s25 command, under bash)

```bash
diff <(ls tests/test_*parity*.py | xargs -n1 basename | sort) \
     <(grep -oE 'test_[A-Za-z0-9_]*parity[A-Za-z0-9_]*\.py' PARITY.md | sort -u)
```

- Result: **empty diff, exit 0.**
- Left (4): `test_codec_parity_matrix.py`, `test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py`, `test_parity_native_locator.py`.
- Right: 9 raw mentions in `PARITY.md` → 4 unique (`sort -u`), identical to the left side.
- Duplicate-sensitivity control (right side without `-u`): diff exits **1**, with 5 duplicate entries (7 diff output lines including hunk headers). The cited command's `sort -u` is what makes it compare sets rather than multiset-vs-set.
- Bash is required: under `/usr/bin/sh` (dash) the command fails with `Syntax error: "(" unexpected` (reproduced this session; process substitution).

## 2. Python set equality (the evidence file's exact command)

Re-ran the command verbatim from `phase5-results/c15-parity-doc-set-equality.txt`:

- `missing (actual - listed): []`
- `extra (listed_parity - actual): []`
- `SET EQUALITY: PASS`, exit **0**.

## 3. Forbidden wording

| Command | Raw exit | Output |
|---|---:|---|
| `grep -niE 'approximate[[:space:]]+parity' PARITY.md` (required form) | 1 | empty |
| `grep -niE 'approximate\|approx' PARITY.md` (stricter form) | 1 | empty |

Both were run separately; the two claims are true.

## 4. Evidence file and attribution

| Fact | Live value |
|---|---|
| `phase5-results/c15-parity-doc-set-equality.txt` | 41 lines, **2,342 B**, SHA-256 `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`, tracked, clean |
| `PARITY.md` last change | `df4d6f9` (2026-12-13T01:03:19+05:30) |
| `tests/` last change | `dfdef82` (2026-12-17T08:28:07+00:00) |
| `git status --porcelain` for evidence/`PARITY.md`/`tests/` | empty |

The fix report's split attribution (PARITY.md → `df4d6f9`, tests/ → `dfdef82`) is correct; the combined `git log -1 -- PARITY.md tests/` would return `dfdef82` only because it selects the newest commit touching either path.

## 5. Verdict

**Confirmed.** Every C15 set-equality fact in the latest records reproduces live: exact shell command empty-diff/exit 0 with 4 = 4 unique members (9 raw mentions), Python form PASS with both differences empty, both wording greps exit 1, and the evidence file is 2,342 B with the recorded hash, tracked and clean. The attribution correction is right. C15 remains PASS (local) for the evidence set; no defect found.
