# P5-C9-CRITERIA-EXACT-AE-S26 — criterion-9 exact text (with line number, byte length)

**Task:** Quote criterion 9's exact text from `plans/phase5-exit-criteria.md:13` and record its byte
length.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index, or
decision file was edited; no Git mutation; no network; no benchmark.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Source identity

| Field | Value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| File lines / bytes | 29 L / 6,116 B |
| File SHA-256 (16-prefix) | `3f72eb3b780c0008` |
| Git | tracked, clean |
| Criterion-9 reference | **line 13** (`:13`) |

## 2. Criterion 9, exact text (line 13, byte-exact)

> `9. **Parity acceptance has no numeric tolerance.** Proof: `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` exits 0. **Local-only.** Scope note (supervisor decision, 2026-12-13, in `decisions.md`): the grep runs on exactly this file set; `tests/test_rust_dsp_cross_language.py` is **out of scope** — its `abs(denom) > 1e-10` line is a divide-by-zero guard inside `_PyMC` parabolic interpolation, not an acceptance predicate, so no allowlist filter is needed.`

- **Line:** 13 (single line, newline-terminated, begins `9.`).
- **Character count (L13, excluding trailing newline):** **580 characters** (includes **1 em-dash
  U+2014** at position 420, between "**out of scope**" and "its `abs(denom)...`").
- **Byte length (L13, excluding trailing newline):** **582 bytes** (580 ASCII chars + 1 em-dash @
  3 UTF-8 bytes, net +2 bytes → 580 + 2 = 582).
- **Byte length (L13, including trailing newline `\n`):** **583 bytes** (582 + 1).

## 3. Structure (no re-run)

- **Requirement:** **Parity acceptance has no numeric tolerance.**
- **Proof command:** a **negated** (inverted) grep:
  `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs`
  — exits 0 only if the pattern (any numeric-tolerance idiom: `pytest.approx`, `max_diff <`, `1e-<digits>`)
  matches **nowhere** in the four listed path sets.
- **File set the grep covers (4 path patterns):**
  1. `tests/test_*parity*.py` (glob → every `*parity*` test module)
  2. `tests/test_codec_parity_matrix.py` (explicit)
  3. `tests/test_codec_determinism.py` (explicit)
  4. `memdio-rs/tests/byte_parity.rs` (explicit)
- **Expected:** `exits 0` (i.e. grep finds no matches).
- **Scope:** `**Local-only.**`
- **Scope note (supervisor decision, 2026-12-13, in `decisions.md`):** the grep runs on **exactly
  this file set**; `tests/test_rust_dsp_cross_language.py` is **out of scope** — its `abs(denom) > 1e-10`
  line is a **divide-by-zero guard** inside `_PyMC` parabolic interpolation, **not** an acceptance
  predicate, so no allowlist filter is needed.

## 4. Local evidence (cited, not re-run)

The corresponding local evidence file is `phase5-results/c9-no-tolerance-grep.txt` (720 B / 13 L,
sha `a3e5cb74…`, quoted in this session's C9 tasks): L9 is the empty grep output (no tolerance idiom
matched) and L7 is `Exit code: 0` — i.e. the criterion-9 proof is realized.

## 5. Conclusion

Criterion 9 is quoted verbatim above from `plans/phase5-exit-criteria.md:13`. The line is **582 bytes**
excluding its trailing newline (580 ASCII chars + 2 bytes for the 1 em-dash U+2014), **583 bytes**
including the newline. The proof is a local-only, negated `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]'`
over the four listed path patterns, expected to exit 0 (no matches), with a supervisor-decided scope
note (2026-12-13) placing `tests/test_rust_dsp_cross_language.py` (`abs(denom) > 1e-10` divide-by-zero
guard) out of scope, so no allowlist filter is required. **0 discrepancies; the command was not
re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark.*