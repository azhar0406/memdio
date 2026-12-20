# P5 C12 replayability — final check (s24)

**Task:** read `plans/review-work-p5-c12-replayability-check-fix-s24.md` (**APPROVED**) and the
criterion-12 requirements; list all approved C12 artifacts/commands and any remaining gaps or stale
citations.

**Mode:** READ-ONLY. No cargo, test, build, benchmark, source, evidence, or Git file was modified; only
this report was written. All facts below were re-read live from disk this audit
(`2026-12-17T09:52:45Z`). No replay was executed — this is an inventory/citation check.

**Approval state:** the fix (`plans/work-p5-c12-replayability-check-fix-s24.md`, 56 lines) is
**APPROVED** (review, 12 lines). It corrected §6 of the original `work-p5-c12-replayability-check-s24.md`
so replay requires the recorded **dirty worktree** at HEAD `64fae9b` plus the 12 recorded input hashes
(or any tree matching them), never a bare clean checkout. Verdict: **"replayable: yes, with
conditions."**

---

## 1. Criterion 12 requirement (the gate being evidenced)

`plans/phase5-exit-criteria.md:16` — **Local-only**:
`(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check)` exits 0.

The approved fix's five command lines match this canonical COMMANDS block exactly (from
`memdio-rs/`); the fix adds a `maturin develop` and a `pytest` line as recorded auxiliary steps in the
raw `results.tsv`, but the **criterion-12 gate is the five cargo commands**.

---

## 2. Approved artifacts (verified live this audit)

| Artifact | Live fact | Status |
|---|---|---|
| `phase5-results/c12-rust-verification-loop.txt` (canonical evidence) | **6,875 B**, SHA-256 `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` — reproduces exactly; header L2–3 records HEAD `64fae9b` **dirty worktree** | ✅ |
| `phase5-results/c12-raw-final-s24-fix2/` (13 raw files) | all 13 present: `clippy.log`, `deny.log`, `end_utc.txt`, `fmt.log`, `input-hashes.txt`, `machete.log`, `maturin-develop.log`, `native-provenance.txt`, `pytest-native-parity.log`, `results.tsv`, `start_utc.txt`, `test.log`, `versions.txt` | ✅ |
| `results.tsv` (7 rows) | `fmt`, `clippy`, `test`, `machete`, `deny`, `maturin`, `pytest` — **all exit 0**, UTC windows `07:46:04Z`–`07:46:11Z` | ✅ |
| `test.log` (Rust tests) | seven `test result: ok` suites: 29 + 72 + 5 + 8 + 1 + 0 + 0 = **115 passed**, 0 failed/ignored | ✅ |
| `input-hashes.txt` (12 inputs) | `sha256sum -c` from repo root: **12/12 OK**, exit 0 | ✅ |
| `deny.log` | `advisories ok, bans ok, licenses ok, sources ok` + **3 non-fatal `license-not-encountered` warnings** (0BSD, Unlicense, Zlib) | ✅ (green with warnings, not warning-free) |
| `fmt.log` | 0 B — consistent with `cargo fmt --check` exit 0 | ✅ |
| `machete.log` | "didn't find any unused dependencies" | ✅ |
| tool versions (`versions.txt`) | rustc/cargo **1.85.0**, rustfmt **1.8.0-stable**, clippy **0.1.85**, machete **0.10.1** (bare line), deny **0.22.3**, maturin **1.16.0** | ✅ |
| native `.so` + Build ID | sha `d70bd1e9…`, 9,188,200 B; `build_id=142fc95a3dfc257c9e60c4d83a6d8b58426d1da6` in `native-provenance.txt:4` and canonical L89 | ✅ |

**Replay target (approved, §6 corrected):** HEAD `64fae9b` **plus** the complete recorded dirty input
state — the 12 files in `c12-raw-final-s24-fix2/input-hashes.txt`, including the root `deny.toml`
(absent at `64fae9b`) — or any tree proven to match all 12 hashes; 1.85.0 installed, kache shim `PATH`
and `.venv` present; then `cd memdio-rs` and run the five commands. A clean `64fae9b` checkout alone is
**not** replayable.

---

## 3. Approved commands (canonical, verbatim)

```bash
cd memdio-rs
cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked \
  && cargo machete && cargo deny check
```
Expected: each step exit 0; 115 tests pass; machete clean; deny "advisories ok, bans ok, licenses ok,
sources ok" with 3 non-fatal license-not-encountered warnings (0BSD/Unlicense/Zlib).

Recorded auxiliary steps (raw `results.tsv`, not part of criterion 12): `maturin develop`, `pytest
tests/test_native_python_byte_parity.py`.

---

## 4. Remaining gaps / caveats (all disclosed, retained by the fix)

1. **12-hash subset ≠ full-input proof.** The 12 hashes are the recorded input subset, not proof that
   every tool or transitive input is identical; environment (kache shims, `.venv`, 1.85.0) is
   documented but not itself hashed.
2. **Worktree match is time-bound.** HEAD has moved since capture; `deny.toml` is now tracked. The
   live worktree matched all 12 hashes at check time, but the worktree — not the commit — is the
   reliable holder of the recorded state.
3. **M1–M9 from the original report** remain valid and are *not* closed by the fix: `deny.toml` found
   via upward search from `memdio-rs/`; kache shim `PATH`/config unrecorded (M2); `rustup --version`
   not in `versions.txt` (M3); pytest `tests/` vs `../tests/` path inconsistency (M4); warm-cache
   timing (M7); unlabelled machete version (M8); no `--locked` on fmt/clippy/machete/deny (M9); no
   combined stdout transcript (M6); HEAD drift (M5, see stale citations below).
4. **No new replay performed.** The APPROVED fix and this check are read-only records; a byte-for-byte
   replay still requires restoring the dirty tree and running the commands (not done here).

---

## 5. Stale citations / doc inconsistencies to flag

- **`plans/work-p5-c12-replayability-check-s24.md:59,67` (original, superseded):** M5 says "current
  HEAD is `b413cdf`" — long stale (live HEAD `6a8e587` at this audit). §6's "git at `64fae9b` or the
  working tree whose hashes match" is the **defective alternative** the fix corrected. This original
  doc is superseded by the fix but still present; do not cite it as current.
- **Historical HEAD anchors vs live:** canonical evidence and the approved fix legitimately cite
  `64fae9b` (the capture-time HEAD); this is a historical fact, not a current-branch claim. Current
  HEAD has advanced several times (`c53a224` → `0bd1886` → `6a8e587` observed across this session).
  Any future statement of "current HEAD" must be freshly queried.
- **Version `-fix` file mtime vs run window** (from `work-p5-c12-versions-reconcile-fix-s24.md`):
  `c12-raw-final-s24-fix/versions.txt` mtime `07:45:19Z` postdates its `07:43:32–07:44:14Z` run — an
  open provenance gap, not a criterion-12 gate failure. The canonical fix2 run (`07:46Z`) is the one
  bound to the loop; do not confuse the two captures.
- **`deny.toml` tracking state:** recorded as `origin=untracked` in the final snapshot manifest but
  now tracked in git — a membership-label drift, bytes unchanged (`65fe7562…`, 427 B). Do not read
  this as an input-content change.

---

## 6. Conclusion

Criterion 12 is evidenced by an **APPROVED** replayability fix: canonical loop
(`743c2444…`, 6,875 B), 13 raw files, 7 zero-exit steps, 115 Rust test passes, 12/12 matching input
hashes, and the five-command gate. All cited artifacts and commands reproduce live. Remaining items
are disclosed caveats (12-hash subset, time-bound worktree match, M1–M9, no new replay) plus stale
citations in the **superseded** original doc (`b413cdf` HEAD; the defective §6 "clean checkout"
alternative). No gap blocks the criterion-12 evidence as recorded; no replay or benchmark was run.

---

*Prepared for P5-C12-REPLAYABILITY-FINAL-CHECK (s24). Read-only; no cargo, test, build, or benchmark.*
