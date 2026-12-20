# P5-C9-CRITERIA-EXACT-AD-S26 — criterion 9 quoted exactly with line number and byte length

**Task:** quote criterion 9's exact text from `plans/phase5-exit-criteria.md:13`, with its byte length.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan, review or INDEX file was
edited; no Git-mutating command; no benchmark, build or test suite; no network call.
**Capture:** **2026-12-17T16:38Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Result

| Item | Value |
|---|---|
| **Criterion 9 location** | **`plans/phase5-exit-criteria.md:13`** (1-based; line 13 of 29) |
| **Byte length (excluding LF)** | **582 bytes** |
| **Character length** | **580 characters** |
| Non-ASCII code points on the line | **1** — an em dash `—` (U+2014, 3 bytes) at character index **420** (0-based), byte offset **420** |
| Why bytes ≠ chars | 580 chars + 2 = **582** bytes (the single em dash is 3 bytes instead of 1) |
| Byte span in the file | 0-based offset **1,614** → **2,196** exclusive (1-based bytes **1,615–2,196**) |
| Bytes including the trailing LF | **583** |
| Trailing whitespace | **none** — the line ends `…filter is needed.`; first char `9`, last char `.` |
| Tabs / CR | 0 / 0 |
| Whitespace-separated words | **64** |

## 2. Exact text — `plans/phase5-exit-criteria.md:13` (verbatim, one line)

```
9. **Parity acceptance has no numeric tolerance.** Proof: `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` exits 0. **Local-only.** Scope note (supervisor decision, 2026-12-13, in `decisions.md`): the grep runs on exactly this file set; `tests/test_rust_dsp_cross_language.py` is **out of scope** — its `abs(denom) > 1e-10` line is a divide-by-zero guard inside `_PyMC` parabolic interpolation, not an acceptance predicate, so no allowlist filter is needed.
```

It is one physical line (no wrapping in the source file). It is the second-longest criterion line
(after criterion 14) because it carries a 325-character / 327-byte **scope note** in addition to the
criterion and proof.

## 3. Byte / character census of line 13

| Property | Value |
|---|---|
| Characters / bytes (excl. LF) | **580** / **582** |
| `—` U+2014 em dash | **1** (char 420; byte 420) |
| En dash `–` U+2013 / other non-ASCII | **0** |
| Backticks | **10** = 5 code spans (the grep command, `decisions.md`, `tests/test_rust_dsp_cross_language.py`, `abs(denom) > 1e-10`, `_PyMC`) |
| Asterisks | **15** = 3 bold spans × 4 (12) + 2 in the glob `test_*parity*` + 1 in `max_diff *<` |
| Bold spans | **3** (`**Parity acceptance has no numeric tolerance.**`, `**Local-only.**`, `**out of scope**`) |
| Periods / semicolons / commas / colons | **12** / **1** / **4** / **2** |
| Pipes / bangs | **2** / **1** (regex alternation; inverted-grep `!`) |
| Single quotes / double quotes / `$` | **2** / **0** / **0** |
| Parentheses / square brackets | **2 open, 2 close** / **1 open, 1 close** |
| Words (whitespace-separated) | **64** |

## 4. Structural decomposition (sums exactly to 580 chars / 582 bytes)

| # | Segment | Chars | Bytes | Text |
|---:|---|---:|---:|---|
| 1 | Number + space | 3 | 3 | `9. ` |
| 2 | Bold title | 47 | 47 | `**Parity acceptance has no numeric tolerance.**` |
| 3 | Proof lead-in (space both sides) | 8 | 8 | ` Proof: ` |
| 4 | Code span: inverted grep command | 171 | 171 | `` `! grep -rnE '…' … byte_parity.rs` `` (169-char command + 2 backticks) |
| 5 | Result clause | 10 | 10 | ` exits 0. ` |
| 6 | Tag | 15 | 15 | `**Local-only.**` |
| 7 | Scope note lead | 49 | 49 | ` Scope note (supervisor decision, 2026-12-13, in ` |
| 8 | Code span: decision file | 14 | 14 | `` `decisions.md` `` |
| 9 | Scope note text | 43 | 43 | `): the grep runs on exactly this file set; ` |
| 10 | Code span: excluded file | 39 | 39 | `` `tests/test_rust_dsp_cross_language.py` `` |
| 11 | Connector | 4 | 4 | ` is ` |
| 12 | Bold: exclusion | 16 | 16 | `**out of scope**` |
| 13 | Em-dash clause (non-ASCII) | 7 | **9** | ` — its ` |
| 14 | Code span: guard expression | 20 | 20 | `` `abs(denom) > 1e-10` `` |
| 15 | Rationale text | 39 | 39 | ` line is a divide-by-zero guard inside ` |
| 16 | Code span: component | 7 | 7 | `` `_PyMC` `` |
| 17 | Closing rationale | 88 | 88 | ` parabolic interpolation, not an acceptance predicate, so no allowlist filter is needed.` |
| | **Total** | **580** | **582** | ✅ |

Segment #13 is the only byte-expanding segment (7 chars → 9 bytes).

The scope note alone (`Scope note … needed.`, segments 7–17) is **325 characters / 327 bytes**, of which
the one em dash contributes the +2.

## 5. The proof command (169 bytes, 8 shell words)

```
! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs
```

- The leading **`!`** inverts grep's status: the criterion passes (`exits 0`) only when **no** match is
  found. `grep` alone would exit 1 on an empty match set; the negation turns that into 0.
- Regex alternatives: `pytest\.approx` (approx comparisons), `max_diff *<` (tolerance thresholds),
  `1e-[0-9]` (scientific-notation literals).
- `shlex` word count = **8**; a naive whitespace split gives 9 because the single-quoted regex contains
  a space in `max_diff *<`.

## 6. The file set the command scans

| Argument as written | Live expansion (read-only `ls`) |
|---|---|
| `tests/test_*parity*.py` | 4 files: `test_codec_parity_matrix.py`, `test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py`, `test_parity_native_locator.py` |
| `tests/test_codec_parity_matrix.py` | re-listed explicitly (duplicate of a glob hit) |
| `tests/test_codec_determinism.py` | 1 file |
| `memdio-rs/tests/byte_parity.rs` | 1 file |

Distinct files scanned at capture = **4 + 1 + 1 = 6**. `tests/test_rust_dsp_cross_language.py` is
**not** in the set (it is the file the scope note excludes).

## 7. Scope note provenance

The scope note is a recorded supervisor decision: `decisions.md:162` states that “The exit-criterion-9
zero-tolerance grep runs on its verbatim file set only (`tests/test_*parity*.py`,
`tests/test_codec_parity_matrix.py`, `tests/test_codec_determinism.py`, `memdio-rs/tests/byte_parity.rs`).
`tests/test_rust_dsp_cross_language.py` is OUT of criterion-9 scope entirely — its `abs(denom) > 1e-10`
line is a divide-by-zero guard inside `_PyMC` parabolic interpolation, not an acceptance predicate …
Rationale: reviewer A2 finding 6.” The criterion text matches that ruling.

## 8. Proof that line 13 is criterion 9

| Check | Result |
|---|---|
| `grep -n '^9\.' plans/phase5-exit-criteria.md` | exactly one hit: **`13:`** |
| Criteria numbering 1–16 | lines **5–20**, one criterion per line; criterion *n* is on line *n*+4 |
| Neighbour above, line 12 | `8. **Native-required gate fails when native extension is absent.** …` → criterion **8** |
| Neighbour below, line 14 | `10. **No `_PyMC` framing authority remains.** …` → criterion **10** |

`plans/work-p5-exit-criteria-lines-d-s26.md:43` independently maps “9 No numeric tolerance” to line
**13**.

## 9. File identity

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

## 10. Repo mapping and evidence identity

| Source | Statement |
|---|---|
| `phase5-results/INDEX.md:19` | row `9` — “No numeric tolerance”, evidence `c9-no-tolerance-grep.txt`, **“PRESENT, NOT ACCEPTANCE-GRADE … Untracked; its command (`grep -r -v ... plans/phase5-exit-criteria.md`) is not the criterion-9 grep: no inverted `!`, wrong file set. Re-run needed.”** |
| `plans/phase5-ci-evidence-plan.md:32` | row `9` — inverted grep, not CI-provable, **Local-only**; evidence “`c9-no-tolerance-grep.txt` — full grep command + empty match set” |
| `plans/phase5-verify-script-map.md:36` | Step 5 tolerance grep covers **S9** (H6) |
| `plans/phase5-verify-script-map.md:42` | **Step 5 vs S9: Aligned** — the script names the five files explicitly, the wider/safer set |
| `plans/phase5-verify-script-map.md:90` | script greps all five parity `.py` files vs S9's inline glob — “Alarmed (not a gap)”, no action |
| `decisions.md:162` | supervisor scope ruling (2026-12-13, reviewer A2 finding 6) — §7 |

**Live evidence file:** `phase5-results/c9-no-tolerance-grep.txt` — **720 B / 13 lines**, SHA-256
`a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`, **tracked and clean** at `dfdef82`
(HEAD blob `b191395581c1384684454a8bb4db1d6709346e85`). Its `:2` command is **byte-identical** to the
criterion's 169-char command (machine-checked, including the leading `!`); header gives tool versions,
host and UTC `2026-12-16T18:45:09Z`; `:11` `Exit code: 0 (expected: inverted grep found no matches)`;
`:13` `(no output — empty match set)`; `:7–:9` repeat the scope note.

**Observation (not edited):** `INDEX.md:19` describes a *different* command (`grep -r -v …` against
`plans/phase5-exit-criteria.md`, no `!`, wrong file set) and calls the file **untracked**. Both
statements are contradicted by the live file — it is tracked/clean and its command matches the
criterion exactly — so the INDEX row appears stale relative to the committed evidence.

## 11. Fidelity of other quotations of criterion 9 (observations only)

`C` = criterion body without the `9. ` prefix = `**Parity acceptance has no numeric tolerance.** …` (**577**
characters / **579** bytes).

| Document | Form | Machine verdict |
|---|---|---|
| `plans/work-p5-c1-criteria-quote-r-s26.md:38` | `13|` + the full line (583 chars / 585 B) | **Byte-exact** — complete criterion present verbatim. |
| `plans/work-p5-c9-criteria-exact-ab-s26.md:35` | `13|` + the full line (583 chars / 585 B) | **Byte-exact**. |
| `plans/work-p5-c9-criteria-exact-ac-s26.md:34` | full line, no prefix (580 chars / 582 B) | **Byte-exact**; its 580 chars / 582 bytes / 583-with-LF figures match this report. |
| `plans/work-p5-c9-criteria-exact-aa-s26.md:24` | `> ` + an outer code span wrapping the full line (584 chars) | **Content byte-exact, markup conflict** — the full line is present, but it is wrapped in single backticks while itself containing 10 backticks, so the code span breaks at the first inner backtick. AA reports 580 characters but no byte count. |
| `plans/work-p5-exit-citations-s26.md:44` | label `**Line 13 — Criterion 9.** ` + `C` (604 chars) | **Text-faithful** — contains `C` exactly; the `9. ` number is replaced by the label (label = 27 chars). |
| `plans/work-p5-c9-c10-c11-final-recheck-s24.md:27` | `> ` + `C` truncated at `**Local-only.**` (251 chars) | **Partial quote** — exactly the requirement + proof + tag, machine-equal to `C` cut at `**Local-only.**`; the scope note is paraphrased separately at `:29` (drops “in `decisions.md`” and the em dash). |
| `plans/work-p5-c9-conditional-s26.md:31` | table cell, heading bold re-scoped `**Criterion 9 — Parity acceptance …**`, scope note rewritten (`Scope note: exactly this file set; … is out of scope (its … is a divide-by-zero guard, not an acceptance predicate), so …`) | **Paraphrase** — no contiguous `C`; em dash removed, scope-note wording changed. Not a verbatim quote. |
| `plans/work-p5-exit-criteria-lines-d-s26.md:52` | “Line lengths (characters, `awk length`) … `:13` (criterion 9) = **582**” | **Units mislabel** — 582 is the byte count; the live character count is **580**. |
| `plans/work-p5-c8-criteria-exact-aa-s26.md:51` | table row `13 | 582 | … | criterion 9` | 582 is recorded as a byte/size value — correct. |
| `plans/work-p5-c9-c10-c11-recheck-s24.md:13`, `plans/work-p5-criteria-files-s26.md:113`, `phase5-results/local-evidence.md:55`, `plans/phase5-verify-script-map.md:36` | headings / titles / prose mention | Not full-line quotations. |

Every full-line quotation found cites **line 13**; no document quotes a conflicting full-line text and no
citation points criterion 9 at `:12` or `:14`. The deviations are: the AA wrapper markup, the
truncated + paraphrased final-recheck quote, the conditional-s26 paraphrase, and the lines-d units label.

## 12. Predecessor reports and what this AD adds

| Report | Size / lines / SHA-256 / birth | Relation |
|---|---|---|
| `plans/work-p5-c9-criteria-exact-aa-s26.md` | 4,144 B / 68 / `dea2aff898607db5093f39446a543a38e02c46238b83a50318d5049f914947d1` / 16:16:19.142Z | line 13, 580 chars; gives no byte count, quote wrapped in an outer code span (§11). |
| `plans/work-p5-c9-criteria-exact-ab-s26.md` | 4,402 B / 76 / `cbe0cc40d23e709b750f17aa9d955254d5e9e05784b84aa7c7d3f52c3e8725ad` / 16:21:38.475Z | line 13, 582 B / 580 chars, one em dash; byte-exact quote with `13|` prefix. |
| `plans/work-p5-c9-criteria-exact-ac-s26.md` | 4,476 B / 80 / `91de8edaae5080e5f3b2252a5aa602092d7a15fe314c2e8fad2a8fc3d360e823` / 16:25:59.632Z | line 13, 582 B / 583 with LF / 580 chars; byte-exact plain quote. |

No predecessor contradicts this report's line number or counts (580 chars / 582 bytes / 583 with LF).
Additions here: the **byte span (1,614–2,196)**, the **17-segment char/byte accounting**, the em-dash
offset, the full character census, the **command word count and inverted-grep semantics**, the live
**6-file set expansion**, the `decisions.md:162` provenance, the **evidence-file identity + INDEX
contradiction**, and the machine-checked quotation-fidelity table.

## 13. Scope and method

- Read-only commands: `nl -ba`, `sed -n`, `grep -n`, `grep -rn`, `grep -rln`, `ls`, `wc -l -c`,
  `sha256sum`, `md5sum`, `stat`, `git ls-files --error-unmatch`, `git status --porcelain -- …`,
  `git rev-parse HEAD:…`, `git log -1 -- …`, plus byte-level line splitting, codepoint/byte-offset
  arithmetic, per-segment encoding, `shlex` word counting and string-equality tests with
  `.venv/bin/python`.
- Scope is the live worktree at HEAD `e1b9066`; no external archives or backups consulted.
- No `pytest`, no `cargo`, no build, no benchmark, no network call; the criterion-9 grep was **not**
  re-executed (its recorded exit 0 is quoted from the evidence file, not reproduced).

## 14. Read-only statement

Only `plans/work-p5-c9-criteria-exact-ad-s26.md` was written. No source, evidence, plan, review or INDEX
file was edited; no Git-mutating command was run; `plans/phase5-exit-criteria.md`, `decisions.md` and the
evidence file were read only.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T16:38Z; line number, offsets and sizes are capture-time.*