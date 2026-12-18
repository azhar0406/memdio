# WORK — P5 C16 package claims vs live files (session 26, read-only)

**Task:** verify the C16 package claims against live files, read-only.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no benchmark. Only this report was written.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**The C16 package checked:** `phase5-results/c16-divergence-review.md` (243 lines, tracked, clean, committed by `dfdef82`) plus its recorded status in `phase5-results/INDEX.md:26` and the exception ledger `plans/phase5-exception-ledger.md`. Criterion 16 text: `plans/phase5-exit-criteria.md:22`.

## 1. Claim-by-claim

| # | Claim in the package | Live check | Verdict |
|---|---|---|---|
| 1 | Branch `phase5-parity`, HEAD `c1ec536` | `c1ec536` is a real commit and an ancestor of HEAD | ✅ reproduces (capture-time HEAD) |
| 2 | Ruling A = vote `v1797096661`, "full byte parity, no exception", H7+H8 (`:5`) | `decisions.md:144` is that vote; the A option text matches; the recorded tally at `:149–153` is A-majority | ✅ |
| 3 | Ruling B = vote `v1797096405`, per-surface exact assertions (`:4`) | `decisions.md:127` is that vote with the same option text | ✅ |
| 4 | Criterion-9 grep scoping decision 2026-12-13 (`:6`) | `decisions.md:158–162` matches verbatim in substance | ✅ |
| 5 | Exception ledger E1–E5 exists; "no exception may be recorded unless the user approves" (`:8`) | `plans/phase5-exception-ledger.md` has E1–E5; E1 CLOSED, E2 **OPEN**, E3 governance, E4 CLOSED, E5 deferred | ✅ ledger exists; note E2 is still OPEN |
| 6 | D1 (`:38`): Rust `encode()` at `lib.rs:520–531` frames no ECC/zlib, Python `encode` (`__init__.py:344–350`) does | `lib.rs:519–531` is exactly that code; `__init__.py:344–350` is exactly that code | ✅ code claim accurate (both frame: Rust with silent fallbacks, Python without) |
| 7 | D3 (`:110`): Rust `ReedSolomonECC::decode` has an `Err(_)` keep-verbatim arm with no Python counterpart (`lib.rs:160–198`, `__init__.py:163–178`) | `lib.rs:160–194` has the `Err(_) => out.extend_from_slice(&block[..block.len() - self.nsym])` arm with that docstring; `__init__.py` `ecc_decode` appends the trailing partial verbatim without correction | ✅ real asymmetry |
| 8 | D4 (`:178`) initially "UNDOCUMENTED-DEVIATION (severe)", later rescinded pre-H8 (`:238`) | final verdict rescinds D4; `memdio_rs/__init__.py` has no `reedsolo` `except ImportError` on the codec path | ✅ self-corrected; the heading still says UNDOCUMENTED while the verdict rescinds it |
| 9 | D5 (`:242`): `encode_to_signal_py` / `mc3m_*` exports absent from `memdio_rs` | Python package exports are a narrower set; the Rust PyO3 module registers the wider set | ✅ consistent (export-surface difference) |
| 10 | H7 landed: `flate2` with zlib backend, level 6 (ledger E1) | `memdio-rs/Cargo.toml:45` `flate2 = { version = "1.1.11", default-features = false, features = ["zlib"] }`; `lib.rs:235` `ZlibEncoder::new(…, Compression::default())` | ✅ |
| 11 | H8 not landed (ledger E2 OPEN): no shared polynomial sin/cos | 11 libm `.sin()`/`.cos()` call sites remain in `lib.rs` (7) and `dsp.rs` (4), including `lib.rs:452–453`, `812`, `dsp.rs:175–176` | ✅ E2 OPEN is accurate |
| 12 | C16 status | `phase5-results/INDEX.md:26`: **PENDING** ("Manual review, each deviation with `decisions.md` id. Needs rerun after source fixes land.") | C16 is **not closed** |

## 2. Defects / notes

1. **The package's own statuses do not meet criterion 16.** Criterion 16 requires no divergent shipped path and every intentional deviation approved in `decisions.md`. The package itself records D3 as an undocumented deviation (no `decisions.md` entry and no E6 in the ledger) and D1/D5 as undocumented. The ledger's core rule is that no exception may be recorded without user approval, so C16 cannot pass while those remain unapproved.
2. **D4 is contradictory within the file:** the heading says `UNDOCUMENTED-DEVIATION` but the verdict (`:238`) rescinds it as a pre-H8 artifact. A reader must reach the end to learn it is dropped.
3. **Line-range drift:** the D3 citation `lib.rs:160–198` is now `160–194` (the code matches; the end line drifted). The D1 citation matches exactly.
4. **Naming:** 24 occurrences of `memdia` (e.g. `memdia_rs`, `memdia-rs`) where the real names are `memdio_rs` / `memdio-rs`. Cosmetic, but it makes the citations hard to resolve.
5. INDEX row 26 says "Needs rerun after source fixes land"; H7 has landed and H8 has not, so the row is a fair summary but not an exit.

## 3. Verdict

The package's factual claims reproduce: the code citations for D1 and D3 are accurate, the ruling/ledger references resolve, H7 is landed and H8 is not, and E2 is OPEN. The package itself does not support a C16 pass: documented deviations remain unapproved, and INDEX marks C16 PENDING. The defects are status/bookkeeping (items 2–4 above) rather than false factual claims.

## 4. Commands used (read-only)

```bash
sed -n '127,162p' decisions.md
sed -n '160,198p' memdio-rs/src/lib.rs; sed -n '163,178p' memdio_rs/__init__.py; sed -n '519,531p' memdio-rs/src/lib.rs
grep -n 'flate2' memdio-rs/Cargo.toml; grep -c '\.sin()\|\.cos()' memdio-rs/src/lib.rs memdio-rs/src/dsp.rs
grep -n -E '\| 16 \|' phase5-results/INDEX.md
git log --oneline -1 -- phase5-results/c16-divergence-review.md
```

## 5. Files

| Path | Status |
|---|---|
| `plans/work-p5-c16-package-review-check-s26.md` | created (this report) |
