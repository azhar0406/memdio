# Phase 5 C12 advisory recheck (s24)

**Scope:** reconcile `plans/work-p5-c12-advisory-disposition-s23.md`,
`plans/work-p5-c12-toolchain-fix-s24.md`, decision `v1797491336`, current
`memdio-rs/Cargo.lock`, and root `deny.toml`.  
**Read-only:** no Cargo/cargo-deny command was run for this recheck; the reported latest
`cargo deny check` results are read from the two recorded final logs.

## Result

The five advisories identified in the earlier s23 disposition are resolved by dependency upgrades
under the decision-approved **pyo3 0.29.3 + Rust 1.85.0** contract. The later s24 toolchain-fix
record documents `cargo deny check` exit 0 with `advisories ok, bans ok, licenses ok, sources ok`;
the authoritative `fix2` run and the post-documentation confirmation run both record that result.
Neither final `deny.log` contains any `RUSTSEC-` finding. **No RUSTSEC exception/allowlist remains**
in `deny.toml`; no advisory ID is configured under `[advisories]`.

This means the historical five findings are fixed/not reported for the current locked graph, not
that the advisory database can never change or that every possible vulnerability has been ruled
out. The older s23 failure table is historical, superseded evidence and must not be read as the
current status.

## Exact advisory reconciliation

| Exact ID | s23 affected dependency | Remediation recorded in s24 | Current locked version(s) | Current status / exception |
|---|---|---|---|---|
| `RUSTSEC-2026-0176` | `pyo3 0.26.0`; PyO3 `PyList`/`PyTuple` iterator `nth`/`nth_back` out-of-bounds read | Upgrade PyO3 to `0.29.3`; s24 records PyO3 0.29.0+ as fixed and pins the compatible compiler | `pyo3`, `pyo3-ffi`, `pyo3-build-config`, `pyo3-macros`, `pyo3-macros-backend`: all `0.29.3` | **Fixed/not reported** in both final deny logs. **No exception.** |
| `RUSTSEC-2026-0177` | `pyo3 0.26.0`; missing `Sync` bound for `PyCFunction::new_closure` closures | Same PyO3 upgrade; s24 records PyO3 0.29.0+ as fixed | PyO3 stack: all `0.29.3` | **Fixed/not reported** in both final deny logs. **No exception.** |
| `RUSTSEC-2026-0649` | `serde_json 1.0.154`; RawValue deserialization validation issue | `serde_json` updated to `1.0.157` | `serde_json 1.0.157` | **Fixed/not reported** in both final deny logs. **No exception.** |
| `RUSTSEC-2026-0650` | `serde_json 1.0.154`; excessively deep RawValue nesting stack overflow | `serde_json` updated to `1.0.157` | `serde_json 1.0.157` | **Fixed/not reported** in both final deny logs. **No exception.** |
| `RUSTSEC-2026-0659` | `serde_json 1.0.154`; non-UTF-8 error message for affected boolean-key deserialization | `serde_json` updated to `1.0.157` (s23 listed 1.0.156/1.0.157 as fixes) | `serde_json 1.0.157` | **Fixed/not reported** in both final deny logs. **No exception.** |

`serde`, `serde_core`, and `serde_derive` are each locked at `1.0.230` (the s24 report notes the
earlier `1.0.229` lock was yanked). This is a lock hygiene update, not one of the five RUSTSEC
remediations listed above.

## Policy, toolchain, and approval distinction

- `deny.toml` has `[advisories] version = 2` and **no `ignore` entries**. It contains no RUSTSEC
  exception IDs. `unknown-registry` and `unknown-git` are denied; crates.io is the configured allowed
  registry. Its license allowlist contains `0BSD`, `Unlicense`, and `Zlib` alongside other licenses.
- Both final `deny.log` files end with `advisories ok, bans ok, licenses ok, sources ok`; their
  corresponding `results.tsv` records `deny` exit code `0`. Thus the three reported
  `license-not-encountered` messages are warnings about unused license allowances, not advisory
  exceptions or a failed deny check.
- Decision `v1797491336` chose **A**: keep the PyO3 0.29 security fixes, pin a supported compiler at
  or above 1.83, update the Rust toolchain/build contracts consistently, and record an approved
  MSRV change. The recorded vote was 7 A vs 2 C (one deleted voter abstained). The current project
  contract is Rust **1.85.0** (`rust-toolchain.toml`, crate `rust-version = "1.85"`); this is an
  approved exception to the former Rust 1.79 tooling-guide pin. It is **not** an exception to any
  RUSTSEC advisory.
- The rejected option B would have reverted to vulnerable pyo3 0.26.x and recorded advisory
  exceptions. That option was rejected; it is not the current policy or lock state.

## Evidence basis / limits

Current `Cargo.lock` SHA-256 is
`d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95`, matching the s24 toolchain-fix
record. Parsed lockfile versions are:

```text
pyo3                    0.29.3
pyo3-build-config       0.29.3
pyo3-ffi                0.29.3
pyo3-macros             0.29.3
pyo3-macros-backend     0.29.3
serde_json              1.0.157
serde                   1.0.230
serde_core              1.0.230
serde_derive            1.0.230
```

Evidence read:

- `phase5-results/c12-raw-final-s24-fix2/deny.log`: no `RUSTSEC-` lines; ends with
  `advisories ok, bans ok, licenses ok, sources ok`.
- `phase5-results/c12-raw-final-s24-fix2/results.tsv`: `deny` exit `0` (07:46:08–07:46:09Z).
- `phase5-results/c12-raw-final-s24-toolchain-fix/deny.log`: same no-advisory result and three
  unused-license warnings.
- `phase5-results/c12-raw-final-s24-toolchain-fix/results.tsv`: `cargo deny check` exit `0`
  (07:47:45–07:47:46Z).
- `plans/work-p5-c12-toolchain-fix-s24.md` records the dependency updates, toolchain, and outcomes;
  `decisions.md` records v1797491336 Decision A and the Rust 1.85.0 MSRV exception.

These are historical run artifacts and lock/config evidence; because this requested check explicitly
prohibited a Cargo run, no claim is made that cargo-deny was rerun at this recheck time. Re-run
`cargo deny check` only under a separately authorized task if fresh advisory-database state is needed.

---

*Reconciled s23's five historical failures against the s24 0.29.3/1.85.0 remediation; all five
exact IDs are fixed/not reported, and the remaining RUSTSEC exception count is zero.*
