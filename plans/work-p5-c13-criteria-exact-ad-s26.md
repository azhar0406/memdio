# P5-C13-CRITERIA-EXACT-AD-S26 — criterion 13 quoted exactly with line number and byte length

**Task:** quote criterion 13's exact text from `plans/phase5-exit-criteria.md`, with its line number, and
record its byte length.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan, review or INDEX file was
edited; no Git-mutating command; no benchmark, build or test suite; no network call.
**Capture:** **2026-12-17T16:31Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Result

| Item | Value |
|---|---|
| **Criterion 13 location** | **`plans/phase5-exit-criteria.md:17`** (1-based; line 17 of 29) |
| **Byte length (excluding LF)** | **340 bytes** |
| **Character length** | **336 characters** |
| Non-ASCII code points on the line | **3** — two `×` (U+00D7, 2 bytes each) at characters 119 and 138, one `–` (U+2013, 3 bytes) at character 132 |
| Why bytes ≠ chars | 336 chars + 1 + 2 + 1 = **340** bytes (each `×` contributes +1 byte, the en dash +2) |
| Byte span in the file | 0-based offset **2,759** → **3,099** exclusive (1-based bytes **2,760–3,099**) |
| Bytes including the trailing LF | **341** (`sed -n '17p' … \| wc -c` = 341) |
| Trailing whitespace | **none** — the line ends `…**no benchmark host.**`, first char `1`, last char `*` |
| Tabs / CR | 0 / 0 |

## 2. Exact text — `plans/phase5-exit-criteria.md:17` (verbatim, one line)

```
13. **CI parity matrix is green for every claimed target.** Proof: `.github/workflows/parity.yml` has Ubuntu and macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`, and `gh run list --workflow=parity.yml --limit 1` identifies a successful run with all matrix jobs successful; no target silently dropped. **CI runners; no benchmark host.**
```

It is one physical line (no wrapping in the source file). Distinctively, criterion 13 does **not** end
with `**Local-only.**` (criteria 1–12 and 14–16 do): its tag is **`**CI runners; no benchmark host.**`**
— the only criterion tagged with runners instead of local-only.

## 3. Byte / character census of line 17

| Property | Value |
|---|---|
| Characters / bytes (excl. LF) | **336** / **340** |
| `×` U+00D7 | **2** (chars 119, 138 — byte offsets 119, 141) |
| `–` U+2013 en dash | **1** (char 132 — byte offset 133) |
| `—` U+2014 em dash | **0** |
| Backticks | **6** = 3 code spans |
| Asterisks | **8** = 4 per bold span × 2 spans (`**CI parity matrix is green for every claimed target.**`, `**CI runners; no benchmark host.**`) |
| Bold spans | **2** |
| Periods / semicolons / commas / colons | **9** / **2** / **2** / **1** |
| Pipes / bangs / carets | **0** / **0** / **0** |
| Double / single quotes / `$` | **0** / **0** / **0** |
| Whitespace-separated words | **46** |

## 4. Structural decomposition (sums exactly to 336 chars / 340 bytes)

| # | Segment | Chars | Bytes | Text |
|---:|---|---:|---:|---|
| 1 | Number + bold title + trailing space | 60 | 60 | `13. **CI parity matrix is green for every claimed target.** ` |
| 2 | Proof lead-in | 7 | 7 | `Proof: ` |
| 3 | Code span 1 (workflow path) | 30 | 30 | `` `.github/workflows/parity.yml` `` |
| 4 | Matrix text (contains both `×` and the en dash) | 43 | **47** | ` has Ubuntu and macOS × Python 3.11–3.14 × ` |
| 5 | Code span 2 (Rust-mode expression) | 21 | 21 | `` `MEMDIO_USE_RUST=0,1` `` |
| 6 | Connector | 6 | 6 | `, and ` |
| 7 | Code span 3 (gh command) | 45 | 45 | `` `gh run list --workflow=parity.yml --limit 1` `` |
| 8 | Result/condition text | 89 | 89 | ` identifies a successful run with all matrix jobs successful; no target silently dropped.` |
| 9 | Separator space | 1 | 1 | ` ` |
| 10 | Tag | 34 | 34 | `**CI runners; no benchmark host.**` |
| | **Total** | **336** | **340** | ✅ |

The only byte-expanding segment is #4 (43 chars → 47 bytes: `×` +1, `–` +2, `×` +1).

## 5. What the line asserts (16-cell matrix)

| Element | Value in the line | Corroboration |
|---|---|---|
| OS matrix | "Ubuntu and macOS" (2) | `.github/workflows/parity.yml:35` `os: [ubuntu-latest, macos-latest]` |
| Python versions | "3.11–3.14" (4) | `parity.yml:36` `python-version: ["3.11", "3.12", "3.13", "3.14"]` |
| Rust modes | `MEMDIO_USE_RUST=0,1` (2) | `parity.yml:37` `rust: ["0", "1"]` |
| Product | **2 × 4 × 2 = 16 matrix cells** | `phase5-ci-evidence-plan.md:36` "all 16 jobs green"; `INDEX.md:23` |
| Proof command named | `gh run list --workflow=parity.yml --limit 1` | one of the 3 code spans |
| Acceptance | "a successful run with all matrix jobs successful; no target silently dropped" | — |

The criterion names **no evidence filename**; `c13-parity-ci-run.json` and
`ci/<run-id>/matrix-jobs.json` are derived from the evidence plan, not from this line.

## 6. Proof that line 17 is criterion 13

| Check | Result |
|---|---|
| `grep -n '^13\.' plans/phase5-exit-criteria.md` | exactly one hit: **`17:`** |
| Criteria numbering 1–16 | lines **5–20**, one criterion per line; criterion *n* is on line *n*+4 |
| Neighbour above, line 16 | `12. **Rust verification loop passes.** …` → criterion **12** |
| Neighbour below, line 18 | `14. **Phase 4 schema remains compatible.** …` → criterion **14** |

`plans/work-p5-exit-criteria-lines-d-s26.md:47` independently maps “13 CI parity matrix green” to line
**17**, and `:53` records `:17` (criterion 13) = **340** bytes, agreeing with the live measurement.

## 7. File identity

| Property | Value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| Size / lines | **6,116 B** / **29** (`wc -l -c`) |
| SHA-256 | **`3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`** |
| MD5 | `50bd72dd2587f9d44bd993b86aa124d0` |
| Git blob at HEAD | `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c` |
| Git state of this file | tracked, clean; last commit **`c1ec536`** 2026-12-13T01:03:25+05:30 |
| mtime / birth / mode | `2026-12-16 12:49:57.732389290Z` / `2026-12-16 13:26:51.747849228Z` / 644 |
| Working-tree baseline at capture | two tracked modifications, both unrelated to this file: ` M memdio-issues.md`, ` M status.md` |

The working-tree content hashes to the same blob as HEAD (`b7e79fdb…`), so §2 is not a
working-tree-only variant.

## 8. How the repo maps criterion 13

| Source | Statement |
|---|---|
| `phase5-results/INDEX.md:23` | row `13` — “CI parity matrix green”, evidence `c13-parity-ci-run.json` + `ci/<run-id>/matrix-jobs.json`, **CI-ONLY**; needs `gh run view <id> --json jobs`; requires GitHub REST access |
| `plans/phase5-ci-evidence-plan.md:36` | row `13` — parity.yml, “success with all 16 jobs green; job list dump proves no silent target drop”, **CI** (the one criterion CI produces), artifact `ci/<run-id>/matrix-jobs.json` |
| `plans/phase5-verify-script-map.md:37` | Step 6 YAML parse covers **S13**'s syntactic half only; “does **not** verify a recorded green CI run” |
| `plans/phase5-verify-script-map.md:71` | **S13** = “a *recorded* green CI run” → **PARTIAL** (L3 rule: CI criterion needs recorded results, not a local parse) |
| `plans/phase5-verify-script-map.md:80`, `:108`, `:123` | S13 among the 3 partials; “No recorded-CI-run verification”; gap **G-5** CRITICAL |
| Evidence on disk | **absent**: no `phase5-results/c13*` file and no `phase5-results/ci/` directory at capture (`ls` errors captured) — consistent with INDEX “CI-ONLY” |

Workflow identity used for §5 (read-only): `.github/workflows/parity.yml`, **8,744 B / 217 lines**,
SHA-256 `1f46e54350659e919f4e705b18b1c1a29f529953b1b71f77625be0934dfdffbb`, HEAD blob
`5818122a08ccee4a8c062e92c1b5a78a4a13ab87`; matrix block at `:35–:37`.

## 9. Fidelity of other quotations of criterion 13 (observations only)

`C` = criterion body without the `13. ` prefix = `**CI parity matrix is green for every claimed target.** … **CI runners; no benchmark host.**` (**332** characters / **336** bytes).

| Document | Form | Machine verdict |
|---|---|---|
| `plans/work-p5-c13-criteria-exact-aa-s26.md:34` | `17|` + the full line (339 chars / 343 B) | **Byte-exact** — predecessor agrees on line 17, 340 B / 336 chars. |
| `plans/work-p5-c13-criteria-exact-ab-s26.md:40` | the full line, no prefix (336 chars / 340 B) | **Byte-exact**; its note that criterion 13 uses `×` (U+00D7) and `–` (U+2013) and **no** em dash (U+2014) is correct — live census: 2 × U+00D7, 1 × U+2013, 0 × U+2014. |
| `plans/work-p5-c1-criteria-quote-r-s26.md:42` | `17|` + the full line | **Byte-exact**. |
| `plans/work-p5-c13-criteria-exact-ac-s26.md:9` | wrapper code span around the whole line, **inner backticks removed** (330 chars between the wrapper) | **De-backticked** — body equals the criterion with all 6 backticks deleted; wording/line/length right (it reports 340 B), markup not exact. |
| `plans/work-p5-c13-approval-status-s26.md:27` | `"` + `C` + `"` (table cell) | **Text-faithful** — contains `C` exactly; only the `13. ` number is dropped. |
| `plans/work-p5-c13-expected-k-s26.md:27–30` | `> **13.** **CI parity matrix …**` wrapped over 4 lines | **Bold re-scoped** — the joined block equals `**13.** ` + `C` exactly (340 chars); wording exact, bold position moved. |
| `plans/phase5-ci-workflow-audit.md:9–14` | wrapped 6-line blockquote starting `> **CI parity matrix …**` | **Text-faithful** — joined, stripped block equals `C` exactly (332 chars); number dropped. |
| `plans/work-p5-c13-ci-triggers-audit-s24.md:11–14` | wrapped 4-line blockquote | **Text-faithful** — joined, stripped block equals `C` exactly (332 chars). |
| `plans/work-p5-c13-close-decision-s26.md:14–16` | wrapped blockquote `criterion **13**: "**CI parity matrix …` | **Text-faithful** (claim quoted; continues into the next lines) — no contradiction found. |
| `plans/work-p5-c13-ci-evidence-fix-s26.md:51` | `Criterion 13: "**CI parity …**" Proof: `parity.yml` has …` | **Abridged restatement** — the claim is quoted exactly; the following proof text is the criterion's proof with the 18-character prefix `.github/workflows/` removed from the workflow path (`.github/workflows/parity.yml` → `parity.yml`), machine-verified; it sits outside the quotation marks. Not a full-line quote. |
| `plans/work-p5-c13-ci-evidence-s26.md:40` | identical to the previous row (371 chars) | **Abridged restatement**, same single deletion. |
| `plans/work-p5-c13-latest-facts-s26.md:40` | descriptive “Criterion 13 text = …” (ellipsis) | **Paraphrase**, not presented as a verbatim quote. |
| `plans/review-work-p5-c13-unblock-options-s26.md:9` | title fragment `"CI parity matrix is green for every claimed target"` | **Title fragment**, labelled as the criterion's name. |

Every citation found uses **line 17**; no document quotes a different full-line text and no citation
points criterion 13 at `:16` or `:18`. The only text-level deviations are the abridgement in the two
C13-evidence reports and the de-backticked quotation in AC.

## 10. Predecessor reports and what this AD adds

| Report | Size / SHA-256 / birth | Relation |
|---|---|---|
| `plans/work-p5-c13-criteria-exact-aa-s26.md` | 3,825 B / 70 lines / `397dccec1f69f8efad1245fd1fca38e5ec2292bc6babd05ecf6367b89a08facf` / 16:12:47.971Z | line 17, 340 B / 336 chars — independently confirmed here. |
| `plans/work-p5-c13-criteria-exact-ab-s26.md` | 4,181 B / 79 lines / `062c04ac42b3870ac8782d703d5262efef33ada551a2d6e8d1587c13260b2a93` / 16:21:25.734Z | same line and counts; adds codepoint census and criterion-14 dash contrast (verified correct). |
| `plans/work-p5-c13-criteria-exact-ac-s26.md` | 907 B / 16 lines / `a9225d5eabe55f0a785a5b5a9f0bfa3fd13af4cdc51cb553846a2f72638fe315` / 16:27:05.027Z | same line and 340 bytes, but its rendered quote is de-backticked (§9 row 4). |

Additions here: the **exact byte span (2,759–3,099)**, the **10-segment char/byte accounting to
336/340**, the non-ASCII byte-offset map, the full character census, the **16-cell matrix arithmetic**
with the workflow lines that support it, the file-identity/baseline block, the repo mapping (§8, incl.
the confirmed evidence absence), and the machine-checked quotation-fidelity table (§9).

## 11. Scope and method

- Read-only commands: `nl -ba`, `sed -n`, `grep -n`, `grep -rn`, `wc -l -c`, `sha256sum`, `md5sum`,
  `stat`, `git rev-parse HEAD:…`, `git status --porcelain -- …`, `git log -1 -- …`, plus byte-level
  line splitting, codepoint/byte-offset arithmetic, per-segment encoding and string-equality/diff tests
  with `.venv/bin/python`.
- Scope is the live worktree at HEAD `e1b9066`; no external archives or backups consulted.
- No `pytest`, no `cargo`, no build, no benchmark, no network call; no CI run was queried and no
  evidence file was executed.

## 12. Read-only statement

Only `plans/work-p5-c13-criteria-exact-ad-s26.md` was written. No source, evidence, plan, review or INDEX
file was edited; no Git-mutating command was run; `plans/phase5-exit-criteria.md` and the workflow file
were read only.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T16:31Z; line number, offsets and sizes are capture-time.*