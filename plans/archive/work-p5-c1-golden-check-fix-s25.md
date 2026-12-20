# WORK — P5 Criterion 1 golden check, live read-only run (session 25) — FIX

**Task:** run the golden-vector check read-only (`python gen_parity_goldens.py --check`) twice and record output, exit codes, HEAD and UTC time.

**Mode:** READ-ONLY. No source, test, golden or plan file was edited except this report; no `cargo`, `maturin`, `pytest` or benchmark was run.

**When:** 2026-12-17T11:40:40Z (run 1), 2026-12-17T11:40:41Z (run 2); report written 11:41Z.
**Repo/branch/HEAD:** `/home/node/work/memdio`, `phase5-parity`, **`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`)**.
**Host:** `a7yr9xquq7`, Linux 7.0.0-38-generic x86_64, Debian GNU/Linux 12 (bookworm).
**Interpreter:** `.venv/bin/python` → Python 3.11.2 (the same interpreter recorded in the s24 C1 evidence).
**Working tree:** dirty with concurrent session output — 25 porcelain entries just before the run, 29 at report time (other agents' plan files). The three golden artifacts and the generator are tracked and **clean** (`git status --porcelain tests/parity_vectors memdio-rs/tests/parity_goldens.rs memdio-rs/tests/gen_parity_goldens.py` → no output).

**Fix note:** this revision applies the single `CHANGES_REQUESTED` item from `plans/review-work-p5-c1-golden-check-s25.md` (§5 relation table, row 1): the time range for `phase5-results/c1-goldens-check.txt` is corrected from `03:23–03:27Z` to `03:23:47–03:23:59Z`. The evidence file's own header (`:5`) states `UTC timestamp : 2026-12-17T03:23:47Z (start) – 2026-12-17T03:23:59Z (end)`; `03:27Z` was only the file's mtime (`stat` → `2026-12-17 03:27:59 +0000`). All other content is unchanged from `plans/work-p5-c1-golden-check-s25.md`.

## 1. Exact commands

Run from `/home/node/work/memdio`:

```bash
.venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check
```

twice in immediate succession (outputs teed to `/home/node/tmp/opencode/c1-golden-run1.txt` and `…-run2.txt`, 21 bytes each).

The script's `check()` path only regenerates the goldens **in memory** and compares them; it calls no writer. Confirmed by reading `memdio-rs/tests/gen_parity_goldens.py:578-614` and by the pre/post hash comparison in §3.

## 2. Output and exit codes (verbatim)

| Run | UTC start | Output (stdout) | Bytes | Exit |
|---|---|---|---|---:|---:|
| 1 | 2026-12-17T11:40:40Z | `--check OK: no drift` | 21 | **0** |
| 2 | 2026-12-17T11:40:41Z | `--check OK: no drift` | 21 | **0** |

Both runs: exit 0, identical byte-for-byte output; the combined redirect contains exactly the one 21-byte line, so no stderr was emitted either. Two consecutive identical results demonstrate the determinism the criterion asks for.

## 3. Read-only proof (hashes before vs after)

| Artifact | sha256 (before = after) | Size (B) | mtime (unchanged) |
|---|---|---|---:|
| `tests/parity_vectors/codec_vectors.json` | `16a46764360f0229971e22d0fa2b9181fd0ac833e44489b04c461bc67e251ef1` | 2,272,381 | 2026-12-16 12:49:58Z |
| `tests/parity_vectors/signals.bin` | `3c2ad100d35d050d209950c3bd38bcd8dd99535bc742a2a4529fb8218e82d1b1` | 829,440 | 2026-12-16 12:49:58Z |
| `memdio-rs/tests/parity_goldens.rs` | `ada1c0a5e259b69e21d592005ac17c3524ee43f835c74bd9411cbcbb7823f962` | 324,897 | 2026-12-16 12:49:57Z |

`HASHES_UNCHANGED` after both runs — the check performed no write.

## 4. What the check actually compares

- `codec_vectors.json`: compared through `stable_document()` (line 457), i.e. `vectors`, `signal_refs`, `bench` — host-provenance `metadata` (python/zlib/platform) is deliberately excluded.
- `signals.bin`: compared **byte-exact** against the in-memory sidecar.
- `memdio-rs/tests/parity_goldens.rs`: compared as normalized Rust tokens.
- Consequence: "no drift" proves the checked-in goldens match what the current generator produces; it does not re-assert cross-host metadata equality (by design).

## 5. Relation to prior evidence and reviews

| Evidence | Time | HEAD | Result |
|---|---|---|---|
| `phase5-results/c1-goldens-check.txt` | 03:23:47–03:23:59Z | `64fae9b` (dirty) | PASS |
| `phase5-results/c1-goldens-check-s24.txt` | 07:45:11–12Z | `64fae9b` ("dirty worktree") | PASS (2× exit 0) |
| `phase5-results/c1-goldens-check-final-s24.txt` (5,093 B, frozen-snapshot header) | 07:52:11Z | `64fae9b` | PASS |
| **this run** | **11:40:40–41Z** | **`e1b9066` (clean for goldens)** | **PASS (2× exit 0)** |

- The historical failure raised in `plans/review-p5-evidence-c123-s23.md` (generator drift on `codec_vectors.json` at 18:50Z on 2026-12-16, and the "generator no longer has the `stable_document()` fix" concern) **no longer holds**: `stable_document()` is present at HEAD (`gen_parity_goldens.py:457`), the generator and goldens are tracked and unmodified, and the check now exits 0 twice.
- The s24 evidence headers recorded HEAD `64fae9b` with a dirty worktree; current HEAD has advanced to `e1b9066`, yet the three golden artifacts and the generator are byte-identical to their committed state (clean status) and pass unchanged, so the s24 PASS carries forward to `e1b9066` for criterion 1.
- Matches `plans/work-p5-final-freeze-fix-s24.md:233` expectations exactly: 2 runs, each exit 0, 21 output bytes, each printing `--check OK: no drift`.

## 6. Verdict

**C1-VERDICT=PASS (live, read-only, HEAD `e1b9066`, 2026-12-17T11:40:41Z).** Two consecutive `--check` runs exit 0 with `--check OK: no drift` and 21-byte identical output; the goldens are untouched by the check. No docs or sources were edited by this task.

## 7. Files

| Path | Status |
|---|---|
| `plans/work-p5-c1-golden-check-fix-s25.md` | created (this revised report) |
| `plans/work-p5-c1-golden-check-s25.md` | original report (unchanged; corrected by this fix) |
| `/home/node/tmp/opencode/c1-golden-run1.txt` | scratch, 21 B |
| `/home/node/tmp/opencode/c1-golden-run2.txt` | scratch, 21 B |
