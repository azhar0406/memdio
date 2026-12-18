# WORK — P5 INDEX.md criterion-12 row vs live C12 evidence identity (s26)

**Task:** compare the `phase5-results/INDEX.md` row for criterion 12 against live C12 evidence
identity and report mismatches with citations.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks read files/bytes
(`stat`, `wc`, `sha256sum`, `git ls-files/hash-object/log`, `find`, in-memory Python). No source,
test, evidence, plan, decision or review file was edited; no Git-mutating command; no benchmark or
test run.

**Capture:** 2026-12-17T14:46:36Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Only tracked change is the pre-existing
` M status.md`.

## The row under test — `phase5-results/INDEX.md:22`

```
| 12 | Rust verification loop | `c12-rust-verification-loop.txt` | **PRESENT (fmt/test PASS, clippy/machete/deny BLOCKED)** | fmt PASS, test PASS (115 tests); clippy, machete, deny BLOCKED (tools not installed) - criterion requires all five exit 0. Has proper evidence header. |
```

Related INDEX claims: `:5` (tracking), `:30–35` (stale raw files + sizes), `:46`, `:52`
("BLOCKED"/"not proven"), `:63` (header list), `:74`/`:82` (rerun reference / canonical-file note).

## 1. Live C12 canonical evidence identity

`phase5-results/c12-rust-verification-loop.txt`:

| Property | Live |
|---|---|
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **6,875 bytes** (`stat` = `wc -c`) |
| Lines | **107** (`wc -l` = `splitlines()`; newline-terminated) |
| SHA-256 | **`743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`** (Python = `sha256sum`) |
| Git blob / commit | `4bc8a7848e1deeb4cfcd0bd2844f841de187ffee` / `dfdef82` |
| Mode / mtime | `0o644` / 2026-12-17T07:46:33Z (file records "generated 07:46:29Z", L104) |

Identity matches `review-work-p5-c12-files-s26.md:9` (6,875 B, 107 lines, sha `743c2444…fe79`,
tracked, clean — "Exact") and `review-work-p5-c12-versions-facts-s26.md:7`.

## 2. Row elements that match live

- **Canonical file**: exists with the identity above; generated on the toolchain-fix run at 07:46Z.
- **"test PASS (115 tests)"**: correct — L74–81 record cargo-test results of 29 + 72 + 5 + 8 + 1 + 0
  + 0 = **115** passed, 0 failed. (The separate native-parity step L93 records `11 passed`, exit 0.)
- **"Has proper evidence header" / `:63`**: substantively true — HOST section L48–51 (Linux/Debian
  12), VERSIONS section L39–46 (rustc/cargo/rustfmt/clippy/machete/deny/maturin), COMMANDS L53–60,
  working dir L4, UTC result windows + "generated 07:46:29Z" L104, exit codes L62–69, RESULTS
  summary L62–83, and `C12-VERDICT=PASS` L107. (Note the header is comment-style, not the literal
  "Host OS"/"Exact command" labels of other criteria; the substance is present.)
- **`:30–35` stale raw-file sizes**: all six match live exactly — clippy 299, extra 740, fmt 3,601,
  machete-deny 442, test 25,155, versions 835 bytes. ✓
- **`:74`/`:82`**: `plans/work-p5-rerun-checklist-s23.md` exists; L101–102 of the canonical file name
  the previous canonical `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` (23,812 B — live size
  also 23,812), consistent with the row's canonical-file note. ✓

## 3. Mismatches

**M1 — "clippy/machete/deny BLOCKED (tools not installed)" is stale and false for the current
canonical file.** `INDEX.md:22` (status and notes), `:46` and `:52` say clippy, machete and deny are
BLOCKED because their tools are not installed, and that "criterion requires all five exit 0" / "c12
not proven". The live canonical evidence records **all five required steps at exit 0** —
L63 fmt, L64 clippy, L65 test, L66 machete, L67 deny, each `exit 0` — plus maturin L68 and pytest
L69 at exit 0, with detail confirming "clippy: 0 warnings, 0 errors" (L73), "cargo-machete didn't
find any unused dependencies" (L82), "deny: advisories ok, bans ok, licenses ok, sources ok" (L83),
and the overall `# C12-VERDICT=PASS` (L107). The INDEX row describes an **older state** (the
23,812 B pre-toolchain-fix file, when those tools were unavailable); it was not updated after the
07:46Z toolchain-fix regeneration. Citations: `INDEX.md:22,46,52` vs
`phase5-results/c12-rust-verification-loop.txt:63–69,73,82–83,107`.

**M2 — tracking claim at `:5` is stale and contradicts the row's own file.** `:5` says c12 is
"untracked" (along with c9/c10/c11/c14/c15), but `c12-rust-verification-loop.txt` is git-tracked
and clean (blob `4bc8a784…`, committed in `dfdef82`); all six named files are tracked live. Citation:
`INDEX.md:5` vs `:22`.

## 4. Verdict

The canonical-file identity, the 115-test count, the header claim, the stale-file size list, and the
rerun/canonical-file notes all hold. **Two mismatches** are recorded: the row's "clippy/machete/deny
BLOCKED / not proven" status (M1) — stale relative to the 07:46Z canonical file where all five steps
exit 0 and `C12-VERDICT=PASS` — and the stale "untracked" tracking line (M2). The INDEX file was not
edited, and this report makes no claim about criterion acceptance beyond what the evidence file
records.

## 5. Files

| Path | Status |
|---|---|
| `plans/work-p5-index-c12-row-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
