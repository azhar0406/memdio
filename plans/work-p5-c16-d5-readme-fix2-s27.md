# work-p5-c16-d5-readme-fix2-s27 — Corrected README hashes, wheel-name rationale, export-scope env claim (s29)

**Date:** 2026-12-18 · **Task:** Phase 5 C16 D5 — report-only. Records the **corrected**
`memdio-rs/README.md` state, fixes the wheel-name rationale, and records the interpreter-
scoped correction of the export-scope environment claim. Also corrects the stale hashes /
wheel-name statements left in `plans/work-p5-c16-d5-readme-fix-s27.md`.

**Edits made (this task): `plans/work-p5-c16-d5-readme-fix2-s27.md` (new) and
`plans/work-p5-c16-d5-readme-fix-s27.md` (corrections only).** `memdio-rs/README.md`,
`memdio-rs/Cargo.toml`, `memdio-rs/src/`, and all other source were **read-only**. No git
mutation. No build, no test, no benchmark.

## 0. Chain of plans

| Plan | Role |
|---|---|
| `plans/work-p5-c16-d5-readme-fix-s27.md` | fix1: the original README narrowing. **Contains a wheel-name error** (renamed the build wheel to `memdio_rs_native-*.whl`). Corrected at s29 below. |
| `plans/work-p5-c16-d5-export-scope-fix-s27.md` | fix2: reverted the wheel name to `memdio_rs-*.whl` + 2 rationale lines, and corrected the export-scope environment claim by interpreter. |
| `plans/work-p5-c16-d5-export-scope-final-verify-s27.md` | read-only verification of fix2 against live probes. |
| `plans/review-work-p5-c16-d5-readme-fix-s27.md` | review verdict **CHANGES_REQUESTED** driving fix2 + env correction. |
| **this file** | records corrected README hashes + wheel-name rationale + export-scope env claim, and corrects the stale hashes/wheel name in fix1's plan. |

## 1. Corrected README — hashes (live, verified read-only 2026-12-18)

Confirmed on host (`sha256sum` / `wc -l` on `memdio-rs/README.md`):

| State | sha256 | Lines |
|---|---|---|
| before (HEAD `bdb86eb`, pre-fix1) | `fbf6e9ee8eac2390bfd0f226dd2892fc83473f70eb5df6ad831d1d9014449896` | 77 |
| after fix1 | `f5c67967dc6ef31e83bdeecaa4d47cebb0ec026962e5ceadb4cadd215d77dea2` | 77 |
| **after fix2 / corrected live** | **`2f99c7adf722d2f0b97b7f249490cfe73948ded58b11a87873b2c6e218d284c8`** | **79** |

- The **before** `fbf6e9ee…` reproduces the HEAD blob (review-work, fix-plan both agree).
- The fix1 `after` `f5c67967…` (77 lines) was fix1's end state.
- The **corrected live** `2f99c7ad…` (79 lines) is fix2's end state — byte-identical to HEAD
  on line :41 (the wheel-comment) plus the +2 rationale lines at :42-43, and the unchanged
  fix1 module-name / API-equality hunks (:12-14, :19-26). Verified live; matches
  `work-p5-c16-d5-export-scope-final-verify-s27.md` §4 exactly.

## 2. Wheel-name rationale (distribution vs. import module)

The confusion in fix1's plan was between maturin's two independent name inputs:

- **Distribution / wheel name → `memdio_rs-*.whl`**, from **`[package] name = "memdio-rs"`**
  (`memdio-rs/Cargo.toml:1-3`). maturin derives the wheel filename from the *package* name,
  converting dashes to underscores (so `memdio-rs` → `memdio_rs`).
- **Import module / native library → `memdio_rs_native`**, from **`[lib] name = "memdio_rs_native"`**
  (`memdio-rs/Cargo.toml:13-15`) and `#[pymodule] fn memdio_rs_native`
  (`memdio-rs/src/lib.rs:686-687`). This controls only the Python import name and the cdylib
  symbol, **never** the wheel filename.

Live proof on this host: the installed dist-info is
`.venv/lib/python3.11/site-packages/memdio_rs-0.1.0.dist-info/` with `METADATA Name: memdio-rs`,
`WHEEL Generator: maturin (1.16.0)`, `Tag: cp311-cp311-linux_x86_64` — i.e. installed from
`memdio_rs-0.1.0-…whl`, whose payload is the `memdio_rs_native/` package. Live CI agrees
(`.github/workflows/rust.yml:128,149,192`; `.github/workflows/parity.yml:89` install
`memdio-rs/target/wheels/memdio_rs-*.whl`), and the built-wheel record
`plans/phase3-linux-targets.md:30-31,158-160` names `memdio_rs-0.1.0-…whl` with a
`memdio_rs_native/` payload.

**fix2 README change (the only README change in fix2):** at `memdio-rs/README.md:41` the build
comment was restored to `target/wheels/memdio_rs-*.whl` (byte-identical to HEAD), with two
rationale lines added:

```
 maturin build --release        # produces target/wheels/memdio_rs-*.whl
+                               # (wheel name derives from [package] name = "memdio-rs";
+                               # the import module is memdio_rs_native via [lib] name)
```

fix1's erroneous `+memdio_rs_native-*.whl` was the introduced error; fix2 reverted it.

## 3. Export-scope environment claim — corrected by interpreter

`plans/work-p5-c16-d5-export-scope-s27.md:115-117,202-204` had stated (unqualified) that
`memdio_rs_native` "is not installed (`importlib.util.find_spec` → `None`)" and that the
in-tree cdylib was therefore the only native evidence. That is true **only for the system
interpreter**, not for the project venv. Corrected per interpreter:

| Interpreter | `find_spec("memdio_rs_native")` | Evidence |
|---|---|---|
| system `/usr/bin/python3` | `None` — not installed | live re-probe this task + `plans/work-p5-d5-env-probe-s27.md` §1 row "System" (:12) |
| `.venv/bin/python` (project venv) | `ModuleSpec(origin='…/.venv/lib/python3.11/site-packages/memdio_rs_native/__init__.py')` | live re-probe this task + probe doc §1–2 (:11, :21) |

The venv package dir holds `memdio_rs_native.cpython-311-x86_64-linux-gnu.so` (ABI-matched),
installed via maturin as `memdio_rs-0.1.0.dist-info` (§2 above). Accurate statement:
*"not installed for the system interpreter; installed in the project venv from the maturin-built
`memdio_rs-0.1.0` wheel, as the `memdio_rs_native` package."*

**D5 classification unchanged:** the installed `.so` and the in-tree debug cdylib are
byte-identical (`d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5`), so the
export-presence table reproduces against the installed wheel artifact. Evidence-provenance
correction only; the D5 verdict ("README over-claim was the defect; harness-only native export
plus Rust-internal helpers") stands.

## 4. Stale hashes / wheel name in `work-p5-c16-d5-readme-fix-s27.md` — corrected (this task)

**What was stale/wrong in the fix1 plan and how it was handled:**

| Location | Stale / wrong | Action |
|---|---|---|
| Hashes table (after) | `after` = `f5c67967…` (77 lines) no longer matches the live README; the README was further edited by fix2 to `2f99c7ad…` (79 lines) | **Corrected**: split into before/after-fix1/after-fix2 (live) rows; `f5c67967…` retained as the fix1 record, `2f99c7ad…` added as corrected-live. |
| Authority: `[lib] name` rationale | claimed `[lib] name` "derives" the maturin wheel name | **Corrected**: wheel name derives from `[package] name`; `[lib] name` is the import module. |
| Authority: pyproject | "distributed separately as `memdio_rs_native-*.whl`" | **Corrected**: distribution is `memdio_rs-*.whl` with `memdio_rs_native/` payload. |
| Exact-diff block `README:41` | `-memdio_rs-*.whl` / `+memdio_rs_native-*.whl` shown as a correction | **Superseded**: kept the verbatim diff; appended an explicit CORRECTION note flagging the hunk as an introduced error. |
| Notes item 3 | "only the produced wheel **name comment** was corrected" | **Corrected**: wheel name was left as `memdio_rs-*.whl`; only module-name + API wording was the real fix1 change. |

Result: the fix1 plan now carries correct hashes (including the corrected live `2f99c7ad…`)
and a correct wheel-name rationale; its wheel-name error is flagged, not silently rewritten.

## 5. Acceptance check (ran)

```
$ test -f plans/work-p5-c16-d5-readme-fix2-s27.md && \
  grep -q '2f99c7ad' plans/work-p5-c16-d5-readme-fix2-s27.md && \
  grep -q 'memdio_rs-\*.whl' plans/work-p5-c16-d5-readme-fix2-s27.md && \
  grep -q 'ModuleSpec' plans/work-p5-c16-d5-readme-fix2-s27.md
$ echo exit=$?
exit=0
```

## 6. Closing state

- New file: `plans/work-p5-c16-d5-readme-fix2-s27.md` (this report).
- Edited file: `plans/work-p5-c16-d5-readme-fix-s27.md` (5 corrections, stated above).
- `memdio-rs/README.md`, `Cargo.toml`, `src/` and all other files: read-only.
- No git commit/push. No build. No test. No benchmark. No remote calls.
