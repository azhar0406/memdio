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

Related INDEX claims: `:5` (tracking), `:30–35` (stale raw files + sizes), `:46` (detail
summary: "clippy, machete, deny **BLOCKED** (tools not installed). Criterion requires all five
exit 0"), `:52` (status group: "**Present but not green:** c12 (**fmt**/clippy/machete/deny
tools not installed, so criterion 12 not proven)"), `:63` (header list), `:74`/`:82`
(rerun reference / canonical-file note).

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

**M1 — "clippy/machete/deny BLOCKED (tools not installed)" and "c12 not proven" are stale and
false for the current canonical file.** `INDEX.md:46` says "clippy, machete, deny **BLOCKED**
(tools not installed). Criterion requires all five exit 0"; `INDEX.md:52` says "**Present but not
green:** c12 (**fmt**/clippy/machete/deny tools not installed, so criterion 12 not proven)" —
note that `:52` lists **four** tools (fmt, clippy, machete, deny) as "not installed" and uses the
phrase "Present but not green" rather than the word "BLOCKED," while `:46` names three tools
(clippy, machete, deny) and uses "BLOCKED." Both are stale: the live canonical evidence records
**all five required steps at exit 0** — L63 fmt, L64 clippy, L65 test, L66 machete, L67 deny,
each `exit 0` — plus maturin L68 and pytest L69 at exit 0, with detail confirming "clippy:
0 warnings, 0 errors" (L73), "cargo-machete didn't find any unused dependencies" (L82), "deny:
advisories ok, bans ok, licenses ok, sources ok" (L83), and the overall `# C12-VERDICT=PASS`
(L107). The INDEX row describes an **older tool-missing state** visible in the raw log files
(`c12-raw-clippy.txt:3–5`: `error: 'cargo-clippy' is not installed for the toolchain '1.79.0-…'`,
`[exit code: 1]`; `c12-raw-machete-deny.txt:3–17`: `error: no such command: machete`,
`error: no such command: deny`, `[exit code: 101]`); the row was not updated after the 07:46Z
toolchain-fix regeneration. The named predecessor
`c12-rust-verification-loop-pre-toolchain-fix-s24.txt` (23,812 B / 531 L) is **not** the
source of the blocked status — it explicitly records fmt, clippy, test, machete, and deny
**all exiting 0** at `:10–15` (with timestamps `04:35:18Z–04:35:43Z`) and
`C12-VERDICT=PASS` at `:27` and `:531`. Citations: `INDEX.md:22,46,52` vs
`phase5-results/c12-rust-verification-loop.txt:63–69,73,82–83,107`; tool-missing state in
`phase5-results/c12-raw-clippy.txt:3–5` and `phase5-results/c12-raw-machete-deny.txt:3–17`.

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
| `plans/work-p5-index-c12-row-s26.md` | created (original report) |
| `plans/work-p5-index-c12-row-fix-s26.md` | created (this fix) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.

---

## What changed (fix annotations, quoting the review's original wrong phrasing)

**Fix 1 — false predecessor explanation (report :65–68):**
- Original (wrong): "The INDEX row describes an **older state** (the 23,812 B pre-toolchain-fix
  file, when those tools were unavailable); it was not updated after the 07:46Z toolchain-fix
  regeneration."
- Fixed: The INDEX row describes an **older tool-missing state** visible in the raw log files
  (`c12-raw-clippy.txt:3–5` and `c12-raw-machete-deny.txt:3–17`); the named predecessor
  `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` (23,812 B / 531 L) explicitly records
  fmt, clippy, test, machete, and deny **all exiting 0** at `:10–15` and `C12-VERDICT=PASS`
  at `:27` and `:531` — it is **not** the source of the blocked status.
- Rationale (review :12–19): The INDEX row does **not** describe the named 23,812-B predecessor
  as a state "when those tools were unavailable." That predecessor explicitly records fmt,
  clippy, test, machete, and deny all exiting 0 at `:10–15`, and has `C12-VERDICT=PASS` at
  `:27` and `:531`. The older tool-missing state is instead visible in
  `c12-raw-clippy.txt:3–5` and `c12-raw-machete-deny.txt:3–17`. Keep the correct finding
  that INDEX is stale relative to the current 07:46Z canonical record, but do not attribute
  its blocked status to the all-green predecessor.

**Fix 2 — citation summary for INDEX.md:52 (report :21–22, :58–68, verdict recap):**
- Original (inexact): `:21–22` summarized `:46` and `:52` together as ("BLOCKED"/"not proven");
  `:58–68` (M1) characterized both lines as saying "clippy, machete and deny are BLOCKED because
  their tools are not installed," which conflates the two lines.
- Fixed: `:46` and `:52` are now quoted/paraphrased **separately and accurately**:
  - `:46`: "clippy, machete, deny **BLOCKED** (tools not installed). Criterion requires all five
    exit 0." (three tools; uses the word "BLOCKED")
  - `:52`: "**Present but not green:** c12 (**fmt**/clippy/machete/deny tools not installed, so
    criterion 12 not proven)." (four tools — includes **fmt**; uses "Present but not green," not
    "BLOCKED")
  - M1 now includes the **stale fmt assertion** when characterizing `:52` (fmt is also listed as
    "not installed" in `:52`, which is stale since the canonical L63 shows fmt `exit 0`).
  - The verdict recap preserves the finding that current canonical `:63–69` still shows every
    required step passing.
- Rationale (review :21–26): Line 52 says "Present but not green" and lists
  fmt/clippy/machete/deny tools not installed; it does not literally say "BLOCKED," and it
  includes fmt as well as the other three tools. Quote or paraphrase `:46` and `:52`
  separately/accurately, and include the stale fmt assertion when characterizing `:52`.
  This does not add a new mismatch category: current canonical `:63–69` still shows every
  required step passing.

All other content in the original report is preserved unchanged. The two-mismatch conclusion
(M1: stale status; M2: stale tracking) remains sound after these citation corrections. Verified
facts (canonical identity, 115-test count, header claim, raw-file sizes, rerun/canonical notes,
all five exit-0 rows at L63–69, `C12-VERDICT=PASS` at L107) are unchanged.

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no benchmark. Only this fix report was written.*