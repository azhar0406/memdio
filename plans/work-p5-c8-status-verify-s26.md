# P5-C8-STATUS-VERIFY-S26 — Verification of `plans/work-p5-c8-status-s25.md`

**Task:** verify the claims in `plans/work-p5-c8-status-s25.md` (175 lines, 9,152 B) against live files.
**Mode:** READ-ONLY. No source, plan, decision or evidence file edited; no git mutation; no benchmark;
no network. This file is the only write.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`, HEAD `e1b9066`
(`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`).
**Document under review:** `plans/work-p5-c8-status-s25.md` (mtime 11:46:30Z).

**Verdict: CHANGES REQUESTED** — 3 major, 5 minor defects. The document's quantitative core is
**exactly right** (I reproduced 1542 entries / 0 missing / 1539 match / 3 mismatches bit-for-bit), but
it mislabels its own comparand ("the capture HEAD"), misattributes the §1 provenance, mis-cites fix4
in §7, and quotes a live `git status` count with no capture instant.

---

## 0. Commands used (read-only)

```bash
git rev-parse --short HEAD; git rev-parse HEAD; git branch --show-current
git status --porcelain | wc -l ; git status --porcelain | awk '{print $1}' | sort | uniq -c
python3 - <<'EOF'   # re-hash all 1542 manifest entries + native .so, single pass
import json,hashlib,os
m=json.load(open('phase5-results/source-snapshot-final-s24/manifest.json'))
...
EOF
sha256sum phase5-results/source-snapshot-final-s24/native/*.so \
          .venv/lib/python3.11/site-packages/memdio_rs_native/*.so
sed -n '120,160p' scripts/phase5_verify.sh          # run_criterion8_red extent
grep -c 'def test_' tests/test_check_relative_links.py tests/test_native_python_byte_parity.py
for f in plans/work-p5-c8-ready-check-*.md plans/review-p5-c8-ready-check-*.md; do ...; done
cat plans/work-p5-c8-ready-check-fix4-s24.md plans/work-p5-c8-ready-final-note-s24.md
cat phase5-results/source-snapshot-final-s24/{git-info.txt,git-status-porcelain.txt}
git diff --name-only 64fae9b..HEAD -- memdio-rs/
# live file hash vs `git show 64fae9b:<path>` vs manifest sha (python)
grep -n -i 'sha256|d70bd1e9|9db3e059' phase5-results/c3-native-python-byte-parity-final-s24.txt
stat -c '%y %n' <the 3 mismatching files>
```

---

## 1. Claims verified CORRECT

### 1.1 Snapshot-of-record (§1) — every manifest field reproduced

| Draft claim | Live `manifest.json` | Result |
|---|---|---|
| `snapshot_id` `p5-final-s24-20261217T075112Z-faa149c6` | same | ✅ |
| `identity_digest` `faa149c6…802e88` | same | ✅ |
| `captured_at_utc` `2026-12-17T07:51:12Z` | same | ✅ |
| `repo.base_commit_HEAD` `64fae9be3e4e729893fcbe87dc66d3e42e71062e` | same | ✅ |
| `repo.branch` `phase5-parity` | same | ✅ |
| `contents.entry_count` 1542 | 1542 | ✅ |
| `contents.tracked_count` 527 | 527 | ✅ |
| `contents.untracked_count` 1014 | 1014 | ✅ |
| `contents.total_bytes` 30,602,759 | 30602759 | ✅ |
| `drift_check.live_drift_paths` `[]` | `[]` | ✅ |
| `drift_check.head_stable` / `branch_stable` `True` | `True` / `True` | ✅ |

Corroboration: `source-snapshot-final-s24/git-info.txt` records the same HEAD, 527 tracked, 24
modified tracked, 1014 untracked, 1542 entries, identity digest `faa149c6…`, and
`manifest_sha256: b3944c7e…` — which equals the live `sha256sum manifest.json`.

### 1.2 Per-entry re-hash (§2.2) — reproduced exactly

Independent single-pass re-hash of all 1542 `manifest.files[].sha256` against the live worktree:

```
entries: 1542
missing: 0
match: 1539
mismatch: 3
  phase5-results/source-snapshot-s24-verify-v2.py        (measured 01aff57a → live b092ede6)
  plans/phase5-ci-capture-recipe-fix-s24.md              (measured b09aa79e → live 97cb1b8e)
  status.md                                              (measured 4ddb2b7f → live f4f89603)
```

This matches the draft's table **exactly** (same 3 paths, same counts). All three have mtimes after
the 07:51:12Z capture (07:51:14, 08:00:01, and status.md live-mutating), and none is a Rust, pytest
or native-artifact path — so "documentation-only" is supported.

### 1.3 Native extension (§3)

| Item | Verified |
|---|---|
| Snapshot `.so` sha256 `d70bd1e9…bfd6a5` | `sha256sum` → `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` ✅ |
| Manifest `native.sha256` | same ✅ |
| `.venv/.../memdio_rs_native/*.so` exists and is the same binary | exists, same sha256 (9,188,200 B both) ✅ |
| `phase5-results/c3-native-python-byte-parity-final-s24.txt` records that hash | `:17` `sha256: d70bd1e9…bfd6a5`, and `:13` `entries: 1542 (527 tracked, 1014 untracked, 1 native .so), total_bytes=30602759` ✅ |

### 1.4 Scripts/tests (§4) and gate semantics (§5)

| Claim | Verified |
|---|---|
| `scripts/check_relative_links.py` present, unmodified vs capture | present; manifest sha matches live (not among the 3 mismatches) ✅ |
| `tests/test_check_relative_links.py` has 25 test cases | `grep -c 'def test_'` → 25 ✅ |
| `scripts/phase5_verify.sh` present, `run_criterion8_red` defined at 127–154 | present; function starts 127, `return 0` at 154, closing `}` at **155** (see D5) ⚠ |
| `tests/test_native_python_byte_parity.py` present, unmodified, 11 tests | present; manifest sha matches; `grep -c 'def test_'` → 11 ✅ (the "11-r1" fragment is unverifiable — D7) |
| `tests/_parity_native.py` present, unmodified, gate semantics unchanged | present; manifest sha matches; `class NativeExtensionRequired(RuntimeError)` at `:71`, `require_native()` at `:224`, raises at `:192/202/207` ✅ |
| Rust crate + `.github/workflows/parity.yml` unmodified **vs. the capture snapshot** | manifest sha matches live for every listed path ✅ (but see D1 for "vs. the capture HEAD") |
| `MEMDIO_PARITY_REQUIRE=1` is the contract, no skip | `phase5_verify.sh:115,119,132,142`; `_parity_native.py` requires the extension ✅ |
| B2 accepts any nonzero pytest exit without checking the diagnostic | confirmed by reading `run_criterion8_red` (`rc=$?` → `return 0`, no diagnostic assertion) ✅ |
| `require_native()` raises `NativeExtensionRequired` on absence | ✅ |

### 1.5 Chain of record (§0) — files and verdicts

All seven files exist. Review verdicts, read live:
`review-p5-c8-ready-check-s23.md` CHANGES_REQUESTED · `review-p5-c8-ready-check-fix-s23.md`
CHANGES_REQUESTED · `review-p5-c8-ready-check-fix2-s24.md` CHANGES_REQUESTED ·
`review-p5-c8-ready-check-fix3-s24.md` CHANGES_REQUESTED · `review-p5-c8-ready-check-fix4-s24.md`
**APPROVED** (`L3`). The draft's table matches, and fix4 `L3` confirms `@ 64fae9b`. (A separate
`review-p5-c8-rerun-s23.md` is also APPROVED; the draft does not mention it — informational only.)

### 1.6 Qualifications (§6, §7) — sourced from fix4

- "Review readiness is not acceptance: criterion 8 is not certified, the Phase 5 gate and
  `scripts/phase5_verify.sh` are not approved" = fix4 **§5 L51** ✅.
- "c8/c3 pairing remains observed/partial; shared-snapshot identity and binary identity are
  unverified for final acceptance" = fix4 §5 L52 / §4 L47 ✅.
- "B2 … accepts any nonzero pytest exit … (open concern, unchanged)" = fix4 §2 L38 ✅.

### 1.7 Scope of live dirt (§2.1) — qualitative invariants still hold

- `status.md` is the only modified tracked file: `git status --porcelain | awk '$2 !~ /^plans\//'` → `M status.md` only ✅.
- No dirty path under `memdio-rs/`: `git status --porcelain | grep -c memdio-rs/` → 0 ✅.
- Every untracked path is under `plans/` ✅.

---

## 2. Defects

### MAJOR

**D1 — "The Rust tree is byte-identical to the capture HEAD" (§2.1, L60) is false.**
The live tree is byte-identical to the capture **snapshot/working tree**, not to commit `64fae9b`:

- `git diff --name-only 64fae9b..HEAD -- memdio-rs/` lists **10** files: `Cargo.lock`,
  `Cargo.toml`, `build.rs`, `rust-toolchain.toml`, `src/dsp.rs`, `src/lib.rs`,
  `src/multichannel.rs`, `tests/byte_parity.rs`, `tests/dsp_parity_and_ecc.rs`,
  `tests/gen_parity_goldens.py`.
- Spot hashes (`sha256(live)` vs `sha256(git show 64fae9b:<path>)` vs manifest): live **≠** commit
  64fae9b and live **=** manifest for `memdio-rs/Cargo.toml`, `Cargo.lock`, `rust-toolchain.toml`,
  `src/lib.rs`, `tests/byte_parity.rs`, and also `tests/_parity_native.py` and
  `scripts/phase5_verify.sh` (the latter differs from 64fae9b by 311 insertions / 24 deletions).
- Cause, recorded by the snapshot itself: `source-snapshot-final-s24/git-status-porcelain.txt` has
  **24 `M` + 295 `??`**, and `git-info.txt` says `modified_tracked_files: 24`. The 24 modified
  tracked files include 10 `memdio-rs/` paths, both workflows, `scripts/phase5_verify.sh`,
  `tests/_parity_native.py` and four other test files. The snapshot therefore preserves a **dirty**
  tree at `HEAD 64fae9b`, not that commit's content.

Consequently §7's "No Rust source or parity-test drift" is true only against the snapshot; against
the commit the draft names as its baseline, there *is* Rust/parity drift (later committed in the 30
commits `64fae9b..HEAD`, e.g. `dfdef82`). Fix: say "byte-identical to the `p5-final-s24` capture
(working tree at 07:51:12Z, which carried 24 uncommitted tracked edits over `64fae9b`)", and state the
`64fae9b..e1b9066` commit relation explicitly.

**D2 — §1 misattributes its provenance (final note / fix4 do not contain the table's values).**
The draft says the facts are "From `work-p5-c8-ready-final-note-s24.md` §1 and re-read live from
`manifest.json`", and labels `captured_at_utc` "(per fix4 + final note)". Live documents:
- `work-p5-c8-ready-final-note-s24.md` (1,393 B) records only: historical snapshot `07a76158`, final
  snapshot id `p5-final-s24-…faa149c6`, identity digest `faa149c6…`, `.so` sha prefix `d70bd1e9…`.
  It records **no** capture timestamp, HEAD, entry/tracked/untracked counts, total_bytes or drift flags.
- `work-p5-c8-ready-check-fix4-s24.md` (6,420 B, @`64fae9b`) never mentions `faa149c6` or
  `07:51:12Z`; its snapshot of record is the **historical** `07a76158` (691/691 files, 18,850,739 B,
  digest `07a76158…`), and it states "The existing s24 snapshot does not satisfy this for the current
  state (§1)".

The values in the table are recorded in `plans/work-p5-final-freeze-s24.md:10–18` ("Captured (UTC)
2026-12-17T07:51:12Z", "Entries 1542 = 527 tracked (24 modified from HEAD) + 1014 untracked + 1
venv-binary", "30,602,759 bytes") and in the manifest's own `git-info.txt`. The sentence
"matches the approved fix4 + final note" must become "matches the final-freeze record and the
manifest; continuity from fix4's historical snapshot `07a76158` is asserted by the final note (§3:" only
the final freeze of the same source state"), and is not itself verified here".

**D3 — §7's fix4 citation is wrong, and the red-leg statement is misleading.**
Row: "C8 'certified' … fix4 §2 explicit: approved doc is still wait / evidence-only; native-absence
scratch-venv leg remains un-run live".
- fix4 **§2** is "Historical C8 red run vs. the current helper script (row B split)"; it contains no
  "wait / evidence-only" statement. The qualification lives in fix4 **§5 L51** ("criterion 8 is not
  certified, the Phase 5 gate and `scripts/phase5_verify.sh` are not approved"). `grep -n "wait\|evidence-only"`
  over fix4 returns nothing.
- The native-absence red leg **was run and recorded**: `phase5-results/c8-red-leg-scratch-venv.txt`
  (35,134 B; `#UTC 2026-12-17T03:44:22Z`, controlled run 03:39:13–03:44:23Z) captures the whole-file
  pytest run, the single-test red leg, the flag-unset negative control and the paired green control.
  That file **is inside the snapshot** (manifest entry present). What fix4 §2 actually says is "no
  evidence shows it was produced by B2" and "B1's scratch paths no longer exist on disk", i.e. the
  transcript is not tied to the current helper/state — not that the leg was never run.
Fix: cite §5 for the certification statement; describe the red leg as "recorded historically (B1,
03:39–03:44Z) but not tied to B2/current state; no current-state red run".

### MINOR

**D4 — §2.1's live `git status` count is unanchored and already stale.**
The draft asserts "51 lines: 1 modified, 50 untracked". Live at verification: **116** lines
(1 `M` + 115 `??`; it moved to 118 during the pass as concurrent sessions wrote files). Mtime analysis
of the current entries shows 52 paths dated ≤ 11:46, so the 11:46 count was plausible — the problem is
that the document carries only a date, no capture instant, so its only "live" numbers cannot be
re-checked. The qualitative invariants still hold (D1.7). Fix: add `hh:mmZ` capture times, or write
"at capture (11:46Z): 51 = 1 M + 50 ??", and note that the shared worktree grows monotonically.

**D5 — `run_criterion8_red` line range is 127–155, not 127–154.**
Live: definition at `scripts/phase5_verify.sh:127`, last statement `return 0` at `:154`, closing
`}` at `:155`. The "127–154" figure is inherited verbatim from fix4 §2's table, so the draft should
mark it as fix4's anchor (captured against an earlier revision) or refresh it.

**D6 — `native.snapshot_path` is not quoted literally.**
§3 prints `phase5-results/source-snapshot-final-s24/native/memdio_rs_native…so`; the manifest value is
snapshot-root-relative: `native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so`. The resolved path
exists, so this is a quoting-precision issue only.

**D7 — "11 tests + 11-r1 + authority tests" is not verifiable.**
`grep -rn "11-r1"` across the C8 docs and evidence finds only this draft. The test file has 11
`def test_` functions. Replace the fragment with a checkable statement or drop it.

**D8 — §5 sentence is a category error.**
"The B2 script still asserts that acceptance is not yet closed per fix4 §3" — a shell function cannot
assert acceptance state. The enumerated items are fix4 §3's *reproduction requirements*. Reword to
"the B2 helper does not satisfy fix4 §3's reproduction requirements: …". The 5-item list also omits
two of fix4 §3's requirements: newly allocated unique scratch paths (`mktemp`, never delete/overwrite
historical paths) and preservation of stdout/stderr plus every command's exit code.

---

## 3. Effect on the C8 status claim

The document's bottom line — **snapshot of record is internally consistent; live drift is
documentation-only; C8 is "ready/conditional" but NOT certified; c8/c3 pairing partial; B2 open
concern unchanged** — is supported by the evidence I re-derived, with one important correction: the
correct comparand is the **snapshot** (`p5-final-s24`, 1542 entries), not commit `64fae9b`, and the
approval chain's own record (fix4) is anchored to the older snapshot `07a76158`. Nothing in the live
tree contradicts that status; the defects are provenance/precision errors in the write-up, not a
change in C8 readiness.

## 4. Minimum fix set

1. Replace every "capture HEAD = byte-identical" statement with "capture snapshot / working tree"
   wording, and disclose that 24 tracked files (incl. 10 `memdio-rs/` paths) were modified at capture
   and that 10 `memdio-rs/` files differ between `64fae9b` and `e1b9066`.
2. Cite `plans/work-p5-final-freeze-s24.md:10–18` + `phase5-results/source-snapshot-final-s24/git-info.txt`
   for the §1 table; keep the final note only for the `07a76158 → faa149c6` continuity statement.
3. Fix §7's fix4 citation (§5 L51, not §2) and restate the red-leg fact (recorded B1 run, not tied to B2).
4. Add capture instants to §2.1 (and any other live count), refresh `run_criterion8_red` to 127–155,
   quote `native.snapshot_path` literally, and drop "11-r1".
5. Fix the §5 wording ("B2 asserts acceptance …") and complete the fix4 §3 requirement list.

---

*Read-only verification. Only this file was written. `README.md`, `status.md`, the reviewed document,
`plans/`, `scripts/`, `tests/`, `memdio-rs/` and `phase5-results/` were not modified; no git-mutating
command was run; no build, test or benchmark was executed.*