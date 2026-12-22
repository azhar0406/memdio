# P5-INDEX-C10-ROW-S26 — INDEX.md row for criterion 10 vs. live C10 evidence identity

**Task:** Compare the INDEX.md row for criterion 10 against live C10 evidence identity and report
mismatches with citations.
**Mode:** READ-ONLY. Only this report file is written. No source edits, no Git mutations, no
network, no benchmark.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. INDEX.md — the criterion-10 row (L20) and corollaries

File: `phase5-results/INDEX.md`, 8,095 B / 83 L, tracked.

```
L20:  | 10 | No `_PyMC` authority | `c10-no-pymc-grep.txt` | **PRESENT, INCOMPLETE HEADER** | Untracked; has command, empty output, exit 0. Missing tool version/host/UTC header per plan S3. |
L41:  - **c10:** Missing evidence header (needs tool version, host OS, UTC timestamp).
L67:  - c10: No header (untracked)
```

**INDEX row claims:**

1. Status token: `PRESENT, INCOMPLETE HEADER`
2. The file is **Untracked** (git status)
3. The file has: command ✓, empty output ✓, exit 0 ✓
4. The file is **missing** the tool-version / host-OS / UTC-timestamp header fields

## 2. Live C10 evidence identity (static re-measurement)

`phase5-results/c10-no-pymc-grep.txt`:
- **9 lines / 447 bytes**
- **sha256 = `311b2b005cb57bc8afa2…`**
- **git: TRACKED** (`git ls-files --error-unmatch` succeeds) — **clean** (empty `git status --porcelain`)
- Last touching commit: (frozen at `dfdef82` per git log)

**Content (all 9 lines, `cat -A | nl`):**

| Line | Content |
|---|---|
| 1 | `Exact command (run from /home/node/work/memdio):` |
| 2 | `    ! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'` |
| 3 | `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| 4 | `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| 5 | `UTC timestamp: 2026-12-16T18:45:09Z` |
| 6 | (blank) |
| 7 | `Exit code: 0 (expected: inverted grep found no matches)` |
| 8 | `Output:` |
| 9 | `(no output — empty match set)` |

## 3. Criterion-10 cross-check

- Criterion 10 text (`plans/phase5-exit-criteria.md:14`):
  `!0. **No _PyMC framing authority remains.** Proof: `! grep -rn '_PyMC' … \| grep -v 'DSP'` exits 0. **Local-only.**`
- The criterion command is **byte-identical** to the evidence file's L2 (101 = 101 chars, `EQUAL: True`). ✓
- **Live re-run** of the C10 inverted grep: exit **0** (zero matches — `PARITY.md` and the in-scope test files contain no `_PyMC` reference outside the excluded DSP lines). ✓ Consistent with the recorded `Exit code: 0`.

## 4. Mismatches found

### M1 — INDEX says "INCOMPLETE HEADER / missing tool version, host OS, UTC timestamp" → **FALSE**

- The INDEX row (L20 and its corollaries at L41, L67) states the file is missing the
  tool-version / host-OS / UTC-timestamp header fields.
- **Live check:** The file has **all three required header fields**, at L3 (`Tool version: grep
  (GNU grep) 3.8; GNU bash 5.2.15(1)-release`), L4 (`Host OS: Debian GNU/Linux 12 (bookworm),
  Linux 7.0.0-38-generic x86_64`), and L5 (`UTC timestamp: 2026-12-16T18:45:09Z`).
- **Mismatch:** The "INCOMPLETE HEADER" / "Missing tool version/host/UTC" claim is **contradicted by
  the live file**. The file is header-complete per plan S3 requirements.
- **Severity: high** — a review gate that relied on the INDEX row would wrongly flag this evidence
  file as incomplete.

### M2 — INDEX says "Untracked" → **FALSE**

- The INDEX row (L20) and L67 state the file is **untracked**.
- **Live check:** `git ls-files --error-unmatch phase5-results/c10-no-pymc-grep.txt` **succeeds**
  (the file is tracked, with `git status --porcelain` empty = clean).
- **Mismatch:** The file **is** git-tracked. The "Untracked" claim is false.
- **Severity: medium** — affects any process that keys off git tracking status to filter evidence.

### M3 — INDEX says "has command, empty output, exit 0" → **ACCURATE**

- Command present (L2, byte-identical to criterion 10) ✓
- Empty output (L9: "no output — empty match set") ✓
- `Exit code: 0` (L7) ✓, matches live re-run (exit 0, zero matches) ✓

## 5. Bottom line

The INDEX.md criterion-10 row is **wrong on two points**:

| # | IndexError | INDEX claim | Live reality | Severity |
|---|---|---|---|---|
| M1 | L20 / L41 / L67 | "INCOMPLETE HEADER" / missing tool version, host OS, UTC timestamp | file is **header-complete** (L3/L4/L5 all present) | **HIGH** |
| M2 | L20 / L67 | "Untracked" | file is **git-tracked**, clean | **MEDIUM** |
| M3 | L20 | has command, empty output, exit 0 | **all true** (live re-run confirms exit 0) | — |

The two mismatches (M1, M2) are caused by the INDEX being drafted when the file was still in its
untracked, header-incomplete form. Since the s24 freeze (`dfdef82`), the file gained its header
fields and was committed to git. **The INDEX row was never refreshed** to reflect this.

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no benchmark.*