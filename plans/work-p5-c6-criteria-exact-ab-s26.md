# P5-C6-CRITERIA-EXACT-AB-S26 — criterion 6 quoted exactly with its line number

**Task:** quote criterion 6's exact text from `plans/phase5-exit-criteria.md`, with its line number.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan, review or INDEX file was
edited; no Git-mutating command; no benchmark, build or test suite; no network call.
**Capture:** **2026-12-17T16:22:34Z** (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Result

| Item | Value |
|---|---|
| **Criterion 6 location** | **`plans/phase5-exit-criteria.md:10`** (1-based; line 10 of 29) |
| Bytes on the line (excluding LF) | **135** |
| Characters | **135** (all ASCII — no multi-byte code point anywhere on the line) |
| Byte span in the file | offset **987** → **1,122** (exclusive of the terminating LF; 988–1,123 1-based) |
| Trailing newline | yes (line 10 is the 10th of 29 `\n`-terminated lines) |
| Trailing whitespace | none (the line ends `…**Local-only.**`) |

## 2. Exact text — `plans/phase5-exit-criteria.md:10` (verbatim, one line)

```
6. **Loader contract passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` exits 0. **Local-only.**
```

The line is plain ASCII: **no** em dash, curly quote, or other non-ASCII byte; no tab and no carriage
return.

## 3. Byte / character facts of line 10

| Property | Value |
|---|---|
| Byte length (excl. LF) | **135** |
| Character length | **135** (identical, since ASCII) |
| Non-ASCII code points | **0** |
| Backticks | **2** = 1 pair (`` `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` ``) |
| Asterisks | **8** = 4 per bold span × 2 spans (`**Loader contract passes.**`, `**Local-only.**`) |
| Bold spans | **2** |
| Periods / semicolons / commas / colons | **5** / **0** / **0** / **1** |
| Whitespace-separated words | **12** |
| Tabs / CR | **0** / **0** |
| First / last character | `6` / `.` |

## 4. Structural decomposition (sums exactly to 135)

| # | Segment | Bytes | Text |
|---:|---|---:|---|
| 1 | Number + bold title (trailing space) | **31** | `6. **Loader contract passes.** ` |
| 2 | Proof lead-in | **7** | `Proof: ` |
| 3 | Backticked command (70 + 2 backticks) | **72** | `` `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` `` |
| 4 | Result clause | **9** | ` exits 0.` |
| 5 | Tag (leading space) | **16** | ` **Local-only.**` |
| | **Total** | **135** | ✅ |

The backticked command is **70 bytes**:
`MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py`
(env prefix `MEMDIO_PARITY_REQUIRE=1`, `pytest -q`, and the single test file — no multi-file or
`MEMDIO_USE_RUST=0` variant, unlike criteria 3–5 and 7).

## 5. Proof that line 10 *is* criterion 6 (neighbour context)

| Line | Bytes | Starts with | Criterion |
|---:|---:|---|---|
| 9 | 181 | `5. **Determinism passes.** …` | criterion **5** |
| **10** | **135** | **`6. **Loader contract passes.** …`** | **criterion 6** |
| 11 | 197 | `7. **Opt-out/fallback leg preserves parity.** …` | criterion **7** |

`grep -n '^6\.' plans/phase5-exit-criteria.md` returns **exactly one** hit: `10:`. Criteria are numbered
1–16 on lines 5–20, so line 10 is uniquely criterion 6.

## 6. File identity

| Property | Value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| Size / lines | **6,116 B** / **29** (`wc -l -c`) |
| SHA-256 | **`3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`** |
| MD5 | `50bd72dd2587f9d44bd993b86aa124d0` |
| Git blob at HEAD | `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c` (`git rev-parse HEAD:plans/phase5-exit-criteria.md`) |
| Git state of this file | tracked, clean (`git status --porcelain -- <path>` = 0 lines); last commit **`c1ec536`** 2026-12-13T01:03:25+05:30 |
| mtime / birth / mode | `2026-12-16 12:49:57.732389290Z` / `2026-12-16 13:26:51.747849228Z` / 644 |
| Working-tree baseline at capture | two tracked modifications, both unrelated to this file: ` M memdio-issues.md`, ` M status.md`; the criteria file is unmodified |

Because the working-tree content hashes to the same blob as HEAD (`b7e79fdb…`), the quote is not a
working-tree-only artefact.

## 7. Meaning of criterion 6 and how the repo maps it

Criterion 6 requires one green run: `MEMDIO_PARITY_REQUIRE=1 pytest -q
tests/test_loader_pipeline_parity.py` → exit 0, marked **Local-only**. Mapping in the phase plans:

| Source | Statement |
|---|---|
| `plans/phase5-ci-evidence-plan.md:29` | row `6` — "Loader contract (`test_loader_pipeline_parity.py`)", parity.yml `parity-python` **both `USE_RUST` values**, "**Local-only**", evidence names `c6-loader-contract-USE_RUST{0,1}-py3<minor>-<os>.txt` |
| `plans/phase5-verify-script-map.md:35` | Step 4 `pytest -q` (five files, `MEMDIO_PARITY_REQUIRE=1`) covers **S6** (loader contract) among S3–S7, with S10 partial |
| `plans/phase5-verify-script-map.md:79` | marks S6 as "Full (script step supplies the named proof)" |
| `phase5-results/INDEX.md:16` | row `6` — "Loader contract", 16 CI-cell artifact names, status **PENDING** (the 16 CI matrix files are not present; the criterion itself is Local-only) |
| `plans/review-work-p5-c6-loader-parity-s25.md:11` | confirms `:10` "contains the quoted criterion-6 contract: run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py`, require exit 0, and treat it as local-only" |

## 8. Fidelity of other quotations of criterion 6 (observations only)

`C` = the criterion body without its number prefix = `**Loader contract passes.** Proof: … **Local-only.**`
(132 characters).

| Document | Form | Machine verdict |
|---|---|---|
| `plans/work-p5-c1-criteria-quote-r-s26.md:35` | `10|` + the full line | **Byte-exact** — the complete criterion (including `6. `) is present verbatim. |
| `plans/work-p5-exit-citations-s26.md:38` | `**Line 10 — Criterion 6.** ` + a quote | **Text-faithful** — contains `C` exactly (bold markers and both spans intact); only the `6. ` number is replaced by the editorial label. |
| `plans/work-p5-c6-loader-facts-s26.md:12–14` | label "`:10` verbatim:" then `"**Loader contract passes.** … **Local-only.**"` | **Text-faithful** — the joined paragraph contains `C` exactly; it quotes the contract body, not the numbered line, so the "verbatim" label is fair for what it quotes. |
| `plans/work-p5-c6-loader-parity-s25.md:8–10` | `Phase 5 exit criterion 6 (…:10): "Loader contract passes. … exits 0. Local-only."` | **Markup-stripped** — the quoted body equals the criterion with every `**` removed and the `6. ` prefix dropped, machine-verified; words are exact, formatting is not. |
| `plans/work-p5-c6-evidence-lines-s26.md:66` | `> **6.** Loader contract passes. … **Local-only.**` | **Bold re-scoped** — equivalent to `**6.** ` + criterion body with only the title's bold removed; machine-verified equal to that transformation; wording exact. |
| `plans/work-p5-c6-testcount-s26.md:8,17` | quotes only "Loader contract passes" | Title fragment, introduced as the criterion's short name — not presented as the full line. |
| `plans/work-p5-criteria-files-s26.md:80` | heading `### Criterion 6: Loader contract passes` | Heading/label, not a quotation. |

No document was found quoting criterion 6 at a different line number: every citation seen (`work-p5-c6-loader-parity-s25.md:8`, `work-p5-c6-loader-facts-s26.md:12`, `review-work-p5-c6-loader-parity-s25.md:11`, `review-p5-c10-c11-status-recheck-s24.md:29` "exit-criteria L10", and `work-p5-c6-approval-status-s26.md:12`) uses **:10**.

## 9. Corroboration and predecessor report

`plans/work-p5-c6-criteria-exact-aa-s26.md` (2,758 B, SHA-256
`5799a55366647b89d37507ca91823ccd7cc18a2ab13f88e75da22bc31ed3082f`, birth 16:13:28.442Z) reached the
same conclusion independently: **line 10**, **135 characters**, **136 bytes including the trailing
newline**, plain ASCII, no trailing whitespace. This AB report re-measures all of those values and agrees
on every one; additions here are the byte span (987–1,122), the segment accounting, the ASCII/no-CR/no-tab
census, the repo mapping (§7) and the quotation-fidelity table (§8). The AA report's stated working-tree
baseline (` M memdio-issues.md`, ` M status.md`) also matches the live tracked state at this capture.

## 10. Scope and method

- Read-only commands: `nl -ba`, `sed -n`, `grep -n`, `grep -rn`, `wc -l -c`, `sha256sum`, `md5sum`,
  `stat`, `git rev-parse HEAD:…`, `git status --porcelain -- …`, `git log -1 -- …`, plus byte-level line
  splitting, offset arithmetic, ASCII census and string-comparison tests with `.venv/bin/python`.
- Scope is the live worktree at HEAD `e1b9066`; no external archives or backups consulted.
- No `pytest`, no `cargo`, no build, no benchmark, no network call; criterion-6 evidence files were not
  opened for execution.

## 11. Read-only statement

Only `plans/work-p5-c6-criteria-exact-ab-s26.md` was written. No source, evidence, plan, review or INDEX
file was edited; no Git-mutating command was run; `plans/phase5-exit-criteria.md` was read only.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T16:22:34Z; line number, offsets and sizes are capture-time.*