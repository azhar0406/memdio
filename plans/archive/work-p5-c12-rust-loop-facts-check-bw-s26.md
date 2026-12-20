# P5-C12-RUST-LOOP-FACTS-CHECK-BW-S26

**Task:** Verify `plans/work-p5-c12-rust-loop-facts-s26.md` exists live; record size/lines/sha, summary of its claims, and whether any review exists for it.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Existence and identity

| Item | Live value |
|---|---|
| Path | `plans/work-p5-c12-rust-loop-facts-s26.md` |
| Exists | yes |
| Size / lines | 3,148 B / 45 lines |
| SHA-256 | `1a841735fba8d5db70911ee00a6dda28001d0e657a5581c94cd3b0c43e469bff` |
| mtime | Dec 17 14:43 |

## 2. Summary of its claims

- **Canonical record (§1):** `phase5-results/c12-rust-verification-loop.txt` is 107 lines / 6,875 B / SHA-256 `743c2444…6fe79`, tracked and clean (commit `dfdef82`), ends `# C12-VERDICT=PASS` at L107, generated 2026-12-17T07:46:29Z at HEAD `64fae9b`; the pre-toolchain-fix predecessor (`…-pre-toolchain-fix-s24.txt`, 23,812 B) is preserved.
- **Loop results (§2):** all seven steps (fmt, clippy, test, machete, deny, maturin, pytest) exit 0 in the 07:46:04–11Z window; test totals 29+72+5+8+1+0+0 = 115 passed, 0 failed; parity 11 passed matching 11 `def test_`; clippy 0 warnings; machete clean; deny ok with 3 non-fatal license warnings.
- **Toolchain contract (§3):** `rust-toolchain.toml` pins 1.85.0 (minimal, rustfmt/cargo/clippy), Cargo `rust-version = "1.85"`, workflows `rust.yml:42,103` and `parity.yml:50` pin `"1.85.0"`; MSRV exception recorded in `decisions.md` (vote v1797491336 = A) — all live-identical.
- **Versions/host (§4):** rustc/cargo 1.85.0, rustfmt 1.8.0-stable, clippy 0.1.85, cargo-machete 0.10.1, cargo-deny 0.22.3, maturin 1.16.0; Debian 12, Linux 7.0.0-38-generic x86_64.
- **Input hashes (§5):** all 12 recorded input hashes still match live `sha256sum` at HEAD; the native `.so` (`d70bd1e9…bfd6a5`, 9,188,200 B) also matches.
- **Raw logs (§6):** `phase5-results/c12-raw-final-s24-fix2/` holds 13 files; `results.tsv` has all 7 rows exit 0.
- **Verdict (§7):** local-only PASS (not CI evidence, not a fresh re-execution at HEAD).

## 3. Review status

No review file exists for it: a listing of `plans/` filtered for `review.*c12-rust-loop` returns nothing.

## Result

The facts report exists (3,148 B, 45 lines, SHA-256 `1a841735…69bff`) and has no review yet. Its claims are summarized above as stated in the file; this check did not independently re-verify them.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c12-rust-loop-facts-check-bw-s26.md` | created (this report) |
