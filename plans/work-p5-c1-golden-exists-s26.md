# WORK — C1 golden files existence and sizes (s26)

**Task:** verify the 3 C1 golden files exist and record their sizes.

**Mode:** READ-ONLY. Only this report file was written. No source, test, plan, decision or evidence
file was edited; no Git-mutating command; no benchmark or test run.

**Capture:** 2026-12-17T13:48:02Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Which three files:** the three checked-in golden artifacts named in
`plans/work-p5-c1-golden-hashes-s26.md:18–20` and compared by
`gen_parity_goldens.py --check` (`codec_vectors.json`, `signals.bin`, `parity_goldens.rs`). The
generator `memdio-rs/tests/gen_parity_goldens.py` is a separate input, not a golden file.

## 1. Live existence and sizes

Measured with `test -e`, `stat` and `sha256sum`/`hashlib` over live bytes:

| # | Path | Exists | Size (bytes) | SHA-256 | Git |
|---|---|---|---:|---|---|
| 1 | `tests/parity_vectors/codec_vectors.json` | **yes** | **2,272,381** | `16a46764360f0229971e22d0fa2b9181fd0ac833e44489b04c461bc67e251ef1` | tracked, clean |
| 2 | `tests/parity_vectors/signals.bin` | **yes** | **829,440** | `3c2ad100d35d050d209950c3bd38bcd8dd99535bc742a2a4529fb8218e82d1b1` | tracked, clean |
| 3 | `memdio-rs/tests/parity_goldens.rs` | **yes** | **324,897** | `ada1c0a5e259b69e21d592005ac17c3524ee43f835c74bd9411cbcbb7823f962` | tracked, clean |

All three sizes and hashes reproduce exactly the values recorded in
`plans/work-p5-c1-golden-hashes-s26.md:29–31` (and in the s26 input-hash/evidence reports):
2,272,381 B ≈ 2.16 MiB; 829,440 B = 810 KiB exactly; 324,897 B ≈ 317.5 KiB (the "~318 KB" figure
in older reports).

## 2. Cross-checks (read-only)

- Each file's copy under `phase5-results/source-snapshot-final-s24/tree/` exists and is
  **byte-identical** (`cmp`-equivalent via direct byte comparison) to the live file.
- `git status --porcelain -- <path>` is empty for each; all three are git-tracked. The only tracked
  modification in the worktree is the pre-existing `M status.md`.
- No golden was regenerated, rewritten or rewritten by bytecode: this task only read the files.

## 3. Verdict and limits

**All three C1 golden files exist at the current HEAD with the recorded sizes** (2,272,381 /
829,440 / 324,897 bytes), tracked-clean and identical to their frozen-snapshot copies. No size
drift or absence found.

This verifies existence and size only. It does **not** re-run `gen_parity_goldens.py --check`,
regenerate the goldens, or assess criterion acceptance; those were covered in separate reports
(e.g. `plans/work-p5-c1-golden-check-s25.md`, `plans/work-p5-c1-inputs-facts-s26.md`).

## 4. Files

| Path | Status |
|---|---|
| `plans/work-p5-c1-golden-exists-s26.md` | created (this report) |

No other file was created or changed; no Git state changed.
