# P5-C16-EVIDENCE-TAIL-BM-S26 — L235–243 of `c16-divergence-review.md`, verbatim, with hashes

**Capture cutoff: 2026-12-17
18:24:12Z.** Read-only: only this file written; no source/plan/evidence edit, no Git mutation, no benchmark.
Repo `phase5-parity` @ `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. Source identity (re-measured in this pass)

| Property | Value |
|---|---|
| Path | `phase5-results/c16-divergence-review.md` |
| Size | **15,496 B** |
| Lines | 243 newlines / **244 physical** — the last line (L244) is **unterminated** |
| SHA-256 (whole file) | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |
| SHA-256 of L235–243 alone |
`3f47b34ef758a223c3cf9307e6a1f9dd388fafc472891e18a4d8616505c38ac7` (canonical: `sed -n '235,243p' <file> | sha256sum` — the range as tasked, **9 lines**)
| Git | tracked, `git status --porcelain`-clean, mtime 2026-12-17 04:28:24Z, unchanged since the s24 capture |

## 2. L235–243 verbatim (9 lines; `cat -A`-checked: bare LF, no CR; em dashes at L235/L239/L242 noted below)

```text
  (lib.rs L160–198) can return different `Option<String>` for the same input.  This
  **is** the D3 finding above, re-stated.

**Verdict: D3 is the only Rust silent-fallback that has no Python counterpart.
D4 rescinded (pre-H8) — the H8 diff applied; the current code has no `reedsolo`
`except ImportError` on the codec path.**

### D5 — `encode_to_signal_py` / `mc3m_bytes_to_slots` / `mc3m_slots_to_bytes` (PyO3 exports) are **not** in `memdia_rs` — **UNDOCUMENTED-DEVIATION (intentional, `plans/phase5-exit-criteria` does not forbid it)**

```

The requested range **stops one line before the file's end**: the true last line is the truncated
L244 = `` `memdia-rs/src/lib.rs:641-735` (`#[ `` with **no trailing newline**, last byte `[` — quoted here for
completeness but excluded from the block hash above, which covers L235–243 only.

## 3. What this stretch contains, line by line

| Line | Content | Reading |
|---|---|---|
| L235–236 | "(lib.rs L160—198) can return different `Option<String>` for the same input. This **is** the D3 finding above, re-stated." | closes the current deviation entry by folding it into **D3** |
| L238–240 | "**Verdict: D3 is the only Rust silent-fallback that has no Python counterpart. D4 rescinded (pre-H8) — the H8 diff applied; the current code has no `reedsolo` `except ImportError` on the codec path.**" | a **scoped** verdict: it settles D3/D4 only — it is *not* an overall C16 verdict |
| L241 | blank | separator |
| L242 | "### D5 — `encode_to_signal_py` / `mc3m_bytes_to_slots` / `mc3m_slots_to_bytes` (PyO3 exports) are **not**" | D5 heading — **opened and never filled** |
| L243 | blank | the file's last newline-terminated line |

Two refinements to earlier reports on this file, both evidenced by this quote:
1. The claim "no verdict anywhere in the file" needs precision — **a scoped verdict exists at L238–240** (D3/D4);
   what is genuinely missing is the **overall** register verdict and the D5 body.
2. The truncated L244 names the continuation target as `memdia-rs/src/lib.rs:641-735` — a **typo**: the directory
   is `memdio-rs`. The cut-off point of the review thus carries a 4th defect class (path typo) besides
   truncation, missing register and missing verdict. (Em dashes inside "L160—198" on L235 and elsewhere in the
   range mean re-encoders alter the block hash; the value above is over raw bytes.)

## 4. Verdict

**The nine quoted lines are byte-exact (`sed`-injected, block hash re-derives them) and the whole-file hash is
unchanged — the artifact remains frozen.** The quoted stretch is the review's own finish attempt: a D3/D4-scoped
verdict followed by an empty D5 opening whose citation is cut mid-line at EOF. It corroborates the standing
conclusion exactly — C16's review is **truncated, register-less and overall-verdict-less** (D5 pending, no
`decisions.md` entry), so criterion 16 stays PENDING and no part of this file can be cited as certifying it.
