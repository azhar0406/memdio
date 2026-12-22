# work-p5-c16-d5-export-scope-fix-s27 — D5 README fix2 + export-scope env correction

**Date:** 2026-12-18 · **Tree:** `phase5-parity` @ `e1b9066` + uncommitted changes.
**Task:** apply `plans/review-work-p5-c16-d5-readme-fix-s27.md`
(CHANGES_REQUESTED) — edit **only** `memdio-rs/README.md`; then correct the
environment claim of `plans/work-p5-c16-d5-export-scope-s27.md`. No git
commit/push; no benchmark. **Edits made: `memdio-rs/README.md` only.**

## 1. README fix2 (review item 1: wheel filename + rationale)

The previous fix had renamed the build-comment wheel to
`memdio_rs_native-*.whl`, calling that a correction. It was wrong:

- Wheel/distribution name derives from `[package] name = "memdio-rs"`
  (`memdio-rs/Cargo.toml:1-3`) → maturin emits **`memdio_rs-*.whl`** (dashes →
  underscores). `[lib] name = "memdio_rs_native"` (`memdio-rs/Cargo.toml:13-15`)
  and `#[pymodule] fn memdio_rs_native` (`memdio-rs/src/lib.rs:686-687`)
  control only the **import module**, never the wheel filename.
- Live proof on this host: the installed dist-info is
  `.venv/lib/python3.11/site-packages/memdio_rs-0.1.0.dist-info/` with
  `METADATA Name: memdio-rs`, `WHEEL Generator: maturin (1.16.0)`,
  `Tag: cp311-cp311-linux_x86_64` — i.e. installed from
  `memdio_rs-0.1.0-…whl`, whose payload is the `memdio_rs_native/` package.
- Live CI agrees: `.github/workflows/rust.yml:128,149,192` and
  `.github/workflows/parity.yml:89` install
  `memdio-rs/target/wheels/memdio_rs-*.whl`; the built-wheel record
  `plans/phase3-linux-targets.md:30-31,158-160` names `memdio_rs-0.1.0-…whl`
  with a `memdio_rs_native/` payload.

**Edit applied (the only README change in this task):** at `memdio-rs/README.md:41`
the build comment was restored to `target/wheels/memdio_rs-*.whl` (byte-identical
to HEAD's line) and two rationale lines were added:

```
 maturin build --release        # produces target/wheels/memdio_rs-*.whl
+                               # (wheel name derives from [package] name = "memdio-rs";
+                               # the import module is memdio_rs_native via [lib] name)
```

**Kept intact** (from the previous fix, as required): the module-name
correction to `memdio_rs_native` (`README:12-14`) and the strict-superset /
fallback-loader-subset wording (`README:19-26`, loader list matches
`memdio_rs/_loader.py:56-70`).

**Hashes and diff hygiene:**

| State | sha256 | Size |
|---|---|---|
| HEAD (`bdb86eb` blob) | `fbf6e9ee8eac2390bfd0f226dd2892fc83473f70eb5df6ad831d1d9014449896` | 77 lines |
| before this task (fix1) | `f5c67967dc6ef31e83bdeecaa4d47cebb0ec026962e5ceadb4cadd215d77dea2` | 77 lines |
| after fix2 (working tree) | `2f99c7adf722d2f0b97b7f249490cfe73948ded58b11a87873b2c6e218d284c8` | 79 lines |

`git diff --check`: **clean** (no whitespace errors). `git diff` vs HEAD now
shows: the §Layout wording hunks (fix1, unchanged) + the +2 rationale lines at
:42-43; line 41 itself matches HEAD again. Not committed, per task.

**Consequential amendments to record** (those plan files are outside this
task's edit scope, so they are documented here rather than rewritten):

- `plans/work-p5-c16-d5-readme-fix-s27.md:25-26` ("maturin wheel/artifact name
  derives from this" pointing at `[lib] name`), `:34-35` ("distributed
  separately as `memdio_rs_native-*.whl`"), `:73-75` (the `-memdio_rs- +memdio_rs_native-`
  hunk shown as a correction) and `:108-109` ("only the produced wheel **name
  comment** was corrected") must be re-labeled: the rename was an **introduced
  error now reverted**, not a correction; only the module-name and API-equality
  wording fixes stand.
- `plans/work-p5-c16-d5-export-scope-s27.md:153-157,192-196`: the claimed stale
  defect "`:33` says the wheel is `memdio_rs-*.whl`" is **withdrawn** — that
  original README line was correct; the D5 defect list reduces to the module-name
  line and the API-equality over-claims.

## 2. Environment-claim correction (review item 2)

`plans/work-p5-c16-d5-export-scope-s27.md:115-117` and `:202-204` (§8) state
`memdio_rs_native` "is not installed on this host (`importlib.util.find_spec` →
`None`)" and that the in-tree cdylib therefore is the only native evidence
("no wheel in site-packages"). **Corrected, per interpreter:**

| Interpreter | `find_spec("memdio_rs_native")` | Evidence |
|---|---|---|
| system `/usr/bin/python3` | `None` — not installed | live re-probe this task + `plans/work-p5-d5-env-probe-s27.md` §1 row "System" (:12) |
| `.venv/bin/python` (project venv) | `ModuleSpec(origin='…/.venv/lib/python3.11/site-packages/memdio_rs_native/__init__.py')` | live re-probe this task + probe doc §1–2 (:11, :21) |

The venv package directory contains
`memdio_rs_native.cpython-311-x86_64-linux-gnu.so` (ABI-matched), installed via
maturin as `memdio_rs-0.1.0.dist-info` (§1 above). So the accurate statement is:
*"not installed for the system interpreter; installed in the project venv from
the maturin-built `memdio_rs-0.1.0` wheel, as the `memdio_rs_native` package."*

**Why D5 classification is unchanged:** the installed `.so` and the in-tree
debug cdylib are byte-identical —

```
d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5  memdio-rs/target/debug/libmemdio_rs_native.so
d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5  .venv/…/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so
```

(re-verified this task; matches the review's recorded digest), so the
export-presence table in `work-p5-c16-d5-export-scope-s27.md` reproduces
against the **installed wheel artifact**, not just the in-tree cdylib. This is
an evidence-provenance correction only; the D5 verdict ("not a shipped
divergence — harness-only native export plus Rust-internal helpers; README
over-claim was the defect") stands.

## 3. Closing state

- Modified files in the working tree: unchanged set plus the `memdio-rs/README.md`
  fix2 (`git status` still lists it as `M`; nothing committed).
- New files by this task: this report only.
- No benchmarks run; no test executed (documentation-only change).
