# Revision note (P5-C7-OPT-OUT-CLAIMS, s26)

**This is the revised version** of `plans/work-p5-c7-optout-claims-s26.md`, produced to address
`plans/review-work-p5-c7-optout-claims-s26.md` (verdict **CHANGES_REQUESTED**).

- **Change (1, two occurrences):** corrected the command-length assertion from `107-character` to
  `137-character`.
  - `:21` (Section 1, claim row 5): "the **107**-character command string" → "the **137**-character command
    string".
  - `:34` (closing paragraph): "the report's claim verbatim is the **107**-character command string" →
    "…the **137**-character command string".
- **Why 137:** the exact command after removing the nine-character `Command: ` prefix is **137
  characters / 137 bytes** (ASCII); the complete artifact line 1 is 146 characters including the
  nine-character prefix. Verified live over `phase5-results/c7-optout-leg-s24.txt` line 1.
- **Unchanged:** the command itself remains **byte-exact** (no evidence-result change); all **15**
  substantive claims are unchanged; the rest of the original report body is verbatim with the single
  correction applied.

**Mode:** READ-ONLY. Only this revised report file was written. No source, plan, decision, or evidence
file edited; no Git mutation; no network; no cargo/pytest/benchmark run (the artifact file is a static
record; no test body was executed).

---

# P5-C7-OPT-OUT-CLAIMS-S26 — C7 opt-out claims in work-p5-c7-evidence-check-s26.md (live)

**Task:** Verify, live and read-only, the C7 opt-out-leg evidence claims recorded in
`plans/work-p5-c7-evidence-check-s26.md` — artifact identity, version/UTC/HEAD/manifest headers,
progress dots, pass count, exit line, file metadata, test-function counts, and the git-ancestor
claim.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, or evidence
file edited; no Git mutation; no network; no cargo/pytest/benchmark run (the artifact file is a
static record; no test body was executed).
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(`e1b9066`).

## 1. Claim-by-claim verification (source: work-p5-c7-evidence-check-s26.md)

| # | Claim (line in source report) | Live measurement | Match |
|---|---|---|---|
| 1 | Exists, git-tracked, clean | `git ls-files --error-unmatch` ⇒ path returned; `git status --porcelain -- phase5-results/c7-optout-leg-s24.txt` ⇒ **empty** (clean) | ✓ |
| 2 | SHA-256 `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` | exact (recomputed over file bytes) | ✓ |
| 3 | **1,256 bytes** | `stat -c %s` ⇒ **1,256** | ✓ |
| 4 | 16 lines | `wc -l` / `splitlines` ⇒ **16** (file ends with newline) | ✓ |
| 5 | L1 command `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` | L1 = `Command: <exact same string>` — the 137-character command string is byte-exact; L1 prepends the label `Command: ` (label detail, not the claim) | ✓ (byte-exact modulo the `Command: ` label) |
| 6 | L2 `Versions: Python 3.11.2, pytest 9.2.0` | L2 = `Versions: Python 3.11.2, pytest 9.2.0` exact | ✓ |
| 7 | L4 UTC `Thu Dec 17 06:51:07 UTC 2026` | L4 = `UTC: Thu Dec 17 06:51:07 UTC 2026` exact | ✓ |
| 8 | L5 `HEAD: 64fae9b` | L5 = `HEAD: 64fae9b` exact | ✓ |
| 9 | L6 manifest `dbaf5a1d…` | L6 = `Snapshot Manifest SHA256: dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` — prefix **dbaf5a1d** exact | ✓ |
| 10 | L13 sixteen progress dots `[100%]` | L13 = **16** dot characters + trailing spaces + `[100%]` (dot count = 16; whitespace between dots normalized) | ✓ |
| 11 | L14 `16 passed in 14.72s` | L14 = `16 passed in 14.72s` exact | ✓ |
| 12 | L16 `Exit Code: 0` | L16 = `Exit Code: 0` exact | ✓ |
| 13 | Modified "Dec 17 06:51 UTC", mode `rw-r--r--` | mtime **2026-12-17T06:51:55Z** (same minute as L4's 06:51:07 UTC), mode **0644** (= `rw-r--r--`) | ✓ |
| 14 | `test_codec_parity_matrix.py` = 12 test functions, `test_codec_determinism.py` = 4, sum 16 | `grep -c "def test_"` ⇒ **12** and **4**; **12 + 4 = 16** ⇒ matches `16 passed` | ✓ |
| 15 | `64fae9b` is an ancestor of `e1b9066`, 30 commits behind (`git rev-list --count 64fae9b..HEAD`) | `git rev-list --count 64fae9be3e4e729893fcbe87dc66d3e42e71062e..HEAD` ⇒ **30** | ✓ |

**All 15 claims reproduce live.** The only detail beyond the literal claim on L1 is the
`Command: ` prepended label (the report's claim verbatim is the 137-character command string,
which matches byte-exactly); every other claim matches byte-for-byte or counts exactly.

## 2. Artifact identity (re-measured)

| Fact | Value |
|---|---|
| Path | `phase5-results/c7-optout-leg-s24.txt` |
| Bytes | 1,256 |
| Lines | 16 (ends with `\n`) |
| SHA-256 | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` |
| mtime | 2026-12-17T06:51:55Z |
| Mode | 0644 (`rw-r--r--`) |
| Git | tracked; porcelain empty (clean) |

## 3. Conclusion

All 15 C7 opt-out-leg evidence claims in `work-p5-c7-evidence-check-s26.md`
(`:18–35`) reproduce live: artifact identity (1,256 B / 16 lines / sha / tracked / clean),
header fields (command, versions, UTC, HEAD, manifest), progress dots (16), `16 passed in 14.72s`
(L14), `Exit Code: 0` (L16), file metadata (mtime 06:51:55Z, mode 0644), test-function counts
(12 + 4 = 16 = `16 passed`), and the git-ancestor claim (`64fae9b` ⇒ `e1b9066`, 30 commits).
No claim is stale, miscounted, or byte-mismatched. The source report's claims are **verified**.
No new defects introduced by this check. *Read-only; no test body executed, no toolchain rerun,
no criterion acceptance performed.*

## 4. Command-length correction (this revision)

The command-length assertion was corrected from `107-character` to `137-character` in both
occurrences (`:21` and `:34`). Verified live over `phase5-results/c7-optout-leg-s24.txt` line 1:

- Complete L1 = **146** characters (`Command: ` prefix + command), where the nine-character
  `Command: ` prefix is `Command: ` (9 chars).
- Exact command (L1 with the `Command: ` prefix removed) = **137** characters / **137** bytes
  (the string is ASCII, so character count and byte count are identical).
- The command string itself is **byte-exact** against the claim; only the descriptive length label in
  the report text changed. No evidence-result change was required.
