# P5-FIX-DIFF-AUDIT-S27 — read-only session-27 diff hygiene audit

**Capture: 2026-12-18T08:48:14Z.** Read-only: only this report written. No git add/commit/checkout/restore,
no source/test/evidence edit, no test/build/benchmark/network call. Repo `/home/node/work/memdio`,
branch `phase5-parity`; `git rev-parse HEAD` = `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
`memdio search` failed with "database is locked" at capture, so memory lookup was skipped; all findings
below come from live git/file inspection.

## 0. Bottom line

* **6 tracked files modified, 0 staged.** Four are the expected session-27 fix set
  (`memdio_rs/__init__.py`, `memdio-rs/README.md`, `decisions.md`,
  `plans/phase5-exception-ledger.md`); **two are unexpected** (`memdio-issues.md`, `status.md` — see §4).
* `git diff --check` over all modified tracked files: **exit 0, no whitespace errors**.
* **All three live `memdio-rs/src/*.rs` files are byte-identical** to the final-s24 snapshot copies, so
  the frozen native extension is still valid. Live `.so` sha256 =
  `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` — the same value pinned in the
  C2/C3 final-freeze evidence headers.
* No test file is modified; no untracked s27 file sits outside `plans/`.

## 1. Tracked changes (`git status --porcelain` + `git diff --stat` / `--numstat`)

`git diff --stat`: `decisions.md | 26 +`, `memdio-issues.md | 2 +`, `memdio-rs/README.md | 16 +-`,
`memdio_rs/__init__.py | 211 +++-`, `plans/phase5-exception-ledger.md | 8 +-`,
`status.md | 2402 +` — 6 files, 2,644 insertions, 21 deletions. `git diff --cached --stat` is **empty**.

| File | +/− (numstat) | Expected in s27? | What changed / assessment |
|---|---|---|---|
| `memdio_rs/__init__.py` | +198 / −13 | **Yes** | The fallback ECC fix: adds GF division, GF polynomial multiply/eval, Berlekamp–Massey error locator, Forney/Horner-style correction and related decode branches; touches no Rust source. |
| `memdio-rs/README.md` | +12 / −4 | **Yes** | Documents the PyO3 module name `memdio_rs_native` vs the pure-Python `memdio_rs` fallback and their differing API surfaces; wheel path updated to `target/wheels/memdio_rs_native-*.whl`. |
| `decisions.md` | +26 / −0 | **Yes (file), unrelated content** | New 2026-12-18 vote `v1797565949` on C3 L30–L54 byte offsets (option A accepted). Expected file changed, but the content is a C3 ruling, not the memdio_rs fix. |
| `plans/phase5-exception-ledger.md` | +4 / −4 | **Yes** | E2 reopened/closed as "H8 landed": E1 (zlib) and E2 (signal) now recorded as closed under ruling A; D3/D5 remain PENDING. Consistent with the s27 C16/H8 work. |
| `memdio-issues.md` | +2 / −0 | **No — flagged** | Two added lines headed `## 2026-12-17 (session 26)`, about `memdio decode` CRC failures during task handoff. Dated s26, appearing in the s27 working tree; not part of the expected fix set. |
| `status.md` | +2,403 / −0 (`--stat` shows 2,402) | **No — flagged (running log)** | Append-only session log: opens `## Session 25 (2026-12-17 ~11:25 UTC)` and accumulates s25→s27 worker/reviewer outcomes (956 lines mention s27/2026-12-18). Large but plausible as a live status journal; still outside the declared expected set. |

## 2. Untracked files

`git status --porcelain` has **4,895** `??` entries overall — the pre-existing mass of s24/s25/s26
micro-report files in `plans/` plus scratch files (`tmp_c4_*.txt`, `memdio-rs-lib-head.rs`,
`.memq-*.sh`, `verdict-tally-s26.txt`). Scoped to session 27, **36** untracked files carry `s27` in the
name: **34** `.md` plans/reviews and **2** evidence `.txt`:

* `plans/work-p5-c16-ecc-fix-s27-cargo-byte-parity.txt` (2,906 B, mtime 08:43Z)
* `plans/work-p5-c16-ecc-fix-s27-pytest.txt` (16,501 B, mtime 08:42Z)

Both raw result logs live under `plans/`, not `phase5-results/` — a location-hygiene note, though they
are explicitly s27 fix evidence and are untracked like the rest of the plans corpus. No s27-named file
exists outside `plans/`.

## 3. `git diff --check`

Run over the whole tracked diff: **exit code 0, no output** — no trailing whitespace, no space-before-tab,
and no new blank line at EOF in any of the six modified files. Caveat: `git diff --check` does not inspect
untracked files (the 36 s27 files above were not whitespace-checked by it).

## 4. Rust source and native extension identity

Snapshot reference: `phase5-results/source-snapshot-final-s24/tree/memdio-rs/src/`.

| File | Live sha256 prefix vs snapshot | Result |
|---|---|---|
| `memdio-rs/src/dsp.rs` | identical (full 64-hex match) | **IDENTICAL** |
| `memdio-rs/src/lib.rs` | identical (full 64-hex match) | **IDENTICAL** |
| `memdio-rs/src/multichannel.rs` | identical (full 64-hex match) | **IDENTICAL** |

Therefore the s24-frozen native `.so` still corresponds to the shipped Rust source. Live extension:

```
d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5
  .venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so
```

This equals the native sha256 pinned in `c2-byte-parity-final-s24.txt` and
`c12-rust-verification-loop.txt` (`d70bd1e9…`); no Rust rebuild is implied by the current fix.

## 5. Flags and conclusion

1. **Unexpected tracked edit — `memdio-issues.md`** (+2, s26-dated CRC incident note): confirm whether
   this was an intentional late s26 addendum or should be reverted/split; it is not part of the s27 fix.
2. **Unexpected tracked edit — `status.md`** (+~2,402 log lines): expected for a running session journal,
   but it is not in the declared expected set and includes non-UTF-8 bytes (git reports a decode warning
   when read as UTF-8), so treat it as a log, not a source artifact.
3. **Content mismatch within an expected file — `decisions.md`**: the new vote is about C3 byte offsets,
   not the ECC fix; no decision records approval of the pending `memdio_rs/__init__.py` change itself.
4. **No test file changed** alongside the 198-line fallback-ECC implementation change; a separate s27
   report (`plans/work-p5-c16-ecc-test-coverage-s27.md`) records that fallback corruption/partial-block
   paths remain untested. Not an "edit" to flag, but a hygiene risk for the fix.
5. **Evidence location**: the two s27 fix logs are untracked `.txt` files under `plans/` rather than
   `phase5-results/`.

**Conclusion:** the core fix diff is hygienic (whitespace-clean, scoped to one Python fallback module plus
its README, Rust sources untouched, native `.so` still valid). The two unexpected tracked edits and the
missing decision/test coverage should be acknowledged before treating the s27 fix as complete.
