# P5-C2-CRITERIA-EXACT-AA-S26 — criterion-2 exact text (with line number)

**Task:** Quote criterion 2's exact text from `phase5-exit-criteria.md` with its line number.
**Mode:** READ-ONLY. Only this report is written. No source, plan, decision or evidence file was
edited; no Git mutation; no network; no benchmark. The file was read statically; the command was
**not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Source identity (re-measured live)

| Field | Value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| Lines (`wc -l`) | **29** |
| Bytes (`wc -c`) | **6,116** |
| SHA-256 (16-prefix) | `3f72eb3b780c0008` |
| Git | tracked, clean |
| Criterion-2 line | **L6** |

## 2. Criterion 2, exact text (line 6, byte-exact)

> `2. **Rust byte parity passes.** Proof: `(cd memdio-rs && cargo test --locked --test byte_parity)` exits 0. **Local-only.**`

- **Line:** L6 (122 characters, single line, newline-terminated).
- **Requirement:** **Rust byte parity passes.**
- **Proof command (56 chars):** `(cd memdio-rs && cargo test --locked --test byte_parity)`
- **Expected:** `exits 0`.
- **Scope:** `**Local-only.**`

## 3. Notes (no re-run)

- The proof is a **Rust** command (`cargo test --locked --test byte_parity`) run **inside the
  `memdio-rs/` subdirectory** (the `cd memdio-rs && …` prefix), with `--locked` (the `Cargo.lock` is
  honored — no dependency re-resolution).
- `--test byte_parity` selects the Rust integration test target `memdio-rs/tests/byte_parity.rs`
  (referenced by the C2 byte-parity evidence family).
- Per the read-only constraint, the command was **not** re-executed; this report quotes the criterion
  text only.

## 4. Conclusion

Criterion 2 is quoted verbatim above from `plans/phase5-exit-criteria.md` **L6** (122 chars):
*"Rust byte parity passes. Proof: `(cd memdio-rs && cargo test --locked --test byte_parity)` exits
0. **Local-only.**"* — a 56-character `cargo test --locked --test byte_parity` command run from
`memdio-rs/`, expected to `exits 0`. **0 discrepancies; the command was not run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark.*