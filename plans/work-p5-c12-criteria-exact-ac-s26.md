# P5-C12-CRITERIA-EXACT-AC-S26 — criterion 12 quoted exactly with its line number and byte length

**Task:** quote criterion 12's exact text from `plans/phase5-exit-criteria.md`, with its line number, and
record its byte length.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan, review or INDEX file was
edited; no Git-mutating command; no benchmark, build or test suite; no network call.
**Capture:** **2026-12-17T16:26:15Z** (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Result

| Item | Value |
|---|---|
| **Criterion 12 location** | **`plans/phase5-exit-criteria.md:16`** (1-based; line 16 of 29) |
| **Byte length of the line (excluding LF)** | **213 bytes** |
| Characters | **213** (all ASCII — 0 non-ASCII bytes on the line) |
| Byte span in the file | 0-based offset **2,545** → **2,758** exclusive (1-based bytes **2,546–2,758**) |
| Trailing newline / whitespace | line ends with LF; **no trailing whitespace** (last characters are `**Local-only.**`) |
| Tabs / CR | 0 / 0 |

## 2. Exact text — `plans/phase5-exit-criteria.md:16` (verbatim, one line)

```
12. **Rust verification loop passes.** Proof: `(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check)` exits 0. **Local-only.**
```

The line is plain ASCII: no em dash, curly quote, tab or carriage return. It is one physical line
(the proof command is not wrapped in the source file).

## 3. Byte / character census of line 16

| Property | Value |
|---|---|
| Byte length (excl. LF) | **213** |
| Character length | **213** (identical, since pure ASCII) |
| Non-ASCII code points | **0** |
| Backticks | **2** = 1 pair around the whole proof command |
| Asterisks | **8** = 4 per bold span × 2 spans (`**Rust verification loop passes.**`, `**Local-only.**`) |
| Bold spans | **2** |
| Periods / semicolons / commas / colons | **4** / **0** / **0** / **1** |
| Pipes / bangs / carets | **0** / **0** / **0** (no shell pipe, negation or anchor in this criterion) |
| Double / single quotes / `$` | **0** / **0** / **0** |
| Whitespace-separated words | **33** |
| First / last character | `1` / `.` |

## 4. Structural decomposition (sums exactly to 213)

| # | Segment | Bytes | Text |
|---:|---|---:|---|
| 1 | Number + bold title + trailing space | **39** | `12. **Rust verification loop passes.** ` |
| 2 | Proof lead-in | **7** | `Proof: ` |
| 3 | Backticked command incl. both backticks (140 + 2) | **142** | `` `(cd memdio-rs && … && cargo deny check)` `` |
| 4 | Result clause (leading space) | **9** | ` exits 0.` |
| 5 | Separator space | **1** | ` ` |
| 6 | Tag | **15** | `**Local-only.**` |
| | **Total** | **213** | ✅ |

## 5. The proof command (140 bytes, 24 shell tokens)

```
(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check)
```

Five sub-gates chained with `&&` inside a subshell that first does `cd memdio-rs`:

| # | Sub-gate | Tokens |
|---:|---|---|
| 0 | `cd memdio-rs` | `(cd`, `memdio-rs` |
| 1 | `cargo fmt --check` | `cargo`, `fmt`, `--check` |
| 2 | `cargo clippy --all-targets -- -D warnings` | `cargo`, `clippy`, `--all-targets`, `--`, `-D`, `warnings` |
| 3 | `cargo test --locked` | `cargo`, `test`, `--locked` |
| 4 | `cargo machete` | `cargo`, `machete` |
| 5 | `cargo deny check` | `cargo`, `deny`, `check)` |

Notably absent from the criterion text: `maturin develop` and the native-parity `pytest` leg (those are
auxiliary records of the s24 runs, not part of criterion 12's command); also no `cargo check` even
though `plans/phase-plan-r4.md:238` / `phase-plan-r5.md:245` list it in the broader loop. The criterion
asks for exactly this single chain to exit 0, marked **Local-only**.

## 6. Proof that line 16 is criterion 12

| Check | Result |
|---|---|
| `grep -n '^12\.' plans/phase5-exit-criteria.md` | exactly one hit: **`16:`** |
| Criteria numbering 1–16 | lines **5–20**, one criterion per line; criterion *n* is on line *n*+4 |
| Neighbour above, line 15 | `11. **No conditional ECC wire-format path remains.** …` → criterion **11** |
| Neighbour below, line 17 | `13. **CI parity matrix is green for every claimed target.** …` → criterion **13** |

`plans/work-p5-exit-criteria-lines-d-s26.md:46` independently maps “12 Rust verification loop” to line
**16**, agreeing with the live measurement.

## 7. File identity

| Property | Value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| Size / lines | **6,116 B** / **29** (`wc -l -c`) |
| SHA-256 | **`3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`** |
| MD5 | `50bd72dd2587f9d44bd993b86aa124d0` |
| Git blob at HEAD | `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c` (`git rev-parse HEAD:<path>`) |
| Git state of this file | tracked, clean (`git status --porcelain -- <path>` = 0 lines); last commit **`c1ec536`** 2026-12-13T01:03:25+05:30 |
| mtime / birth / mode | `2026-12-16 12:49:57.732389290Z` / `2026-12-16 13:26:51.747849228Z` / 644 |
| Working-tree baseline at capture | two tracked modifications, both unrelated to this file: ` M memdio-issues.md`, ` M status.md` |

The working-tree content hashes to the same blob as HEAD (`b7e79fdb…`), so §2 is not a
working-tree-only variant.

## 8. How the repo maps criterion 12

| Source | Statement |
|---|---|
| `plans/phase5-ci-evidence-plan.md:35` | row `12` — “Rust verification loop (fmt --check, clippy -D warnings, test --locked, machete, deny)”; rust.yml covers fmt+test only, **no clippy/machete/deny job exists**; **Local-only** today; evidence `c12-rust-verification-loop.txt` |
| `plans/phase5-verify-script-map.md:70` | **S12** = the same five-gate chain; Step 2 covers `cargo test --locked` only → **PARTIAL, 1 of 5 sub-gates** |
| `plans/phase5-verify-script-map.md:33` / `:80` | Step 2 gives “partial **S12**”; the partial set is “S7, S12, S13 = **3**” |
| `plans/phase5-verify-script-map.md:92` | records that S12's fmt/clippy/machete/deny gates are missing from the script step |
| `phase5-results/INDEX.md:22` | row `12` — “PRESENT (fmt/test PASS, clippy/machete/deny BLOCKED)”; requires all five exit 0 |
| `phase5-results/c12-rust-verification-loop.txt` | canonical evidence: **6,875 B / 107 lines**, SHA-256 `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`, last line `# C12-VERDICT=PASS` (identity only — this task ran nothing) |

## 9. Fidelity of other quotations of criterion 12 (observations only)

`C` = criterion body without the `12. ` prefix = `**Rust verification loop passes.** Proof: … **Local-only.**`
(**209** characters).

| Document | Form | Machine verdict |
|---|---|---|
| `plans/work-p5-c1-criteria-quote-r-s26.md:41` | `16|` + the full line (216 chars) | **Byte-exact** — the complete criterion including `12. ` is present verbatim. |
| `plans/work-p5-c12-criteria-exact-aa-s26.md:34` | `16|` + the full line (216 chars) | **Byte-exact** — predecessor report agrees on line 16 and 213 B. |
| `plans/work-p5-exit-citations-s26.md:50` | editorial label `**Line 16 — Criterion 12.** ` + `C` | **Text-faithful** — contains `C` exactly; only the number prefix is replaced by the label. |
| `plans/work-p5-c12-evidence-exist-s26.md:13` | `> **12. Rust verification loop passes.** Proof: …` | **Bold re-scoped** — body equals `**12. Rust verification loop passes.**` + the rest of `crit` after the title; machine-verified equal to that 213-char transformation; wording exact, bold position moved. |
| `plans/work-p5-c12-record-lines-s26.md:13` | identical to the previous row (215 chars incl. `> `) | **Bold re-scoped**, same machine-verified transformation. |
| `plans/work-p5-c12-criteria-exact-ab-s26.md:9` | `` `12. **Rust …** Proof: (cd … check) exits 0. **Local-only.**` `` | **De-backticked** — the quote body equals `12. ` + `C` with both inner backticks removed (211 chars). Wording and line number correct; the code-span markup around the command is lost, so it is not byte-exact. |
| `plans/work-p5-c12-evidence-sha-check-s26.md:48` | 99-char excerpt `` `12. **Rust verification loop passes.** Proof: (cd memdio-rs && cargo fmt --check && cargo clippy `` | **Truncated excerpt** — cut mid-command, inner backticks dropped; the preceding line (`:47`) says “Criterion 12 is at **line 16**”, so the citation is right but the snippet is partial. |
| `plans/work-p5-c12-evidence-sha-fix-s26.md:20` | same 99-char excerpt | **Truncated excerpt**, same shape. |
| `plans/work-p5-c12-status-lines-s26.md:8,17` | quotes only “Rust verification loop passes” | **Title fragment** used as the criterion's short name — not presented as the full line. |
| `plans/work-p5-c12-evidence-sha-s26.md:11` | “line 12-13 area: … (fmt, clippy, test, machete, deny, maturin develop, native parity pytest)” | **Inaccurate citation** — criterion 12 is on **line 16**, not “line 12-13”, and the parenthetical adds `maturin develop` / native-parity `pytest`, which are not part of criterion 12's text (§5). Flagged, not edited. |

Every full-line quotation found cites **line 16**; no document quotes a different full-line text. No
conflicting line number was found beyond the imprecise “line 12-13 area” above.

## 10. Predecessor reports and what this AC adds

| Report | Size / SHA-256 | Relation |
|---|---|---|
| `plans/work-p5-c12-criteria-exact-aa-s26.md` | 3,653 B / 71 lines / `7502d9988728dc810e97f19c442347b8f0505debe5fc54d539fb11a179de0075`, birth 16:14:56.693Z | same line (16) and same 213 B / 213 chars; adds memory-note cross-check. Independently confirmed here. |
| `plans/work-p5-c12-criteria-exact-ab-s26.md` | 616 B / 12 lines / `762bb415abfb3c4585d24eae919b44497154b3967dfba57dec5b4732ceff0df5`, birth 16:19:58.994Z | same line number, but its rendered quote is de-backticked (§9 row 6), so its “exact text” block is not byte-exact. |

Additions in this AC report: the **byte span (2,545–2,758)**, the **six-segment accounting to 213**, the
ASCII/CR/tab/quotes/pipe/bang census, the **24-token five-gate command breakdown**, the numbering proof
from neighbours and `grep '^12\.'`, the repo mapping (§8), and the machine-checked quotation-fidelity
table (§9).

## 11. Scope and method

- Read-only commands: `nl -ba`, `sed -n`, `grep -n`, `wc -l -c`, `sha256sum`, `md5sum`, `stat`,
  `git rev-parse HEAD:…`, `git status --porcelain -- …`, `git log -1 -- …`, plus byte-level line
  splitting, offset arithmetic, ASCII census and string-equality/diff tests with `.venv/bin/python`.
- Scope is the live worktree at HEAD `e1b9066`; no external archives or backups consulted.
- No `pytest`, no `cargo`, no build, no benchmark, no network call; the C12 evidence transcripts were
  read only for identity facts (size/lines/hash/last line), never executed.

## 12. Read-only statement

Only `plans/work-p5-c12-criteria-exact-ac-s26.md` was written. No source, evidence, plan, review or INDEX
file was edited; no Git-mutating command was run; `plans/phase5-exit-criteria.md` was read only.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T16:26:15Z; line number, offsets and sizes are capture-time.*