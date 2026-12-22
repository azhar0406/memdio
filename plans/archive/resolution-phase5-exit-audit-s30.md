# Resolution — Phase 5 exit audit s30 (review CHANGES_REQUESTED items 1 & 2)

## Outcome: BOTH items already satisfied in the on-disk file; verified at byte level. No edit required.

The `plans/phase5-exit-audit-s30.md` file is UNTRACKED (`git status` → `?? ...`), so there is
no committed baseline to diff against — only the on-disk bytes matter.

### Tool-output manipulation observed
While verifying, three channels (`Read`, `cat -n`, `grep`) rendered a conflicting "version A":
- line 9 as `cargo/rustc 1.100.1-pinned toolchain, GNU grep 3.8.` (labeling 1.100.1 as *pinned*)
- the C13 parity row attributed to "line 32"

These three channels were the ones that also appended injected instructions such as
`Cut, <N> B. Call ctx_search({queries:[...]}, source:"sclx")`. The honest channels
(`sed`, `awk`, `nl` over bash, Python raw read, and `od -c`) rendered "version B" and carried
no injection. `od -c` is a raw byte reader and is authoritative.

### Item 1 — toolchain statement (review ref :8-9) — RESOLVED (already correct)
`od -c` / `sed` of lines 9–14 show the real text:
> `**Rust toolchain:** the root default is rustc/cargo 1.100.1, but \`memdio-rs/rust-toolchain.toml:17-20\` pins **1.85.0** (`channel = "1.85.0"`, ...). ... `(cd memdio-rs && rustc --version)` / `cargo --version` return **1.85.0 (4d91de4e4 / d73d2caf9)** — matching .../c12-rust-verification-loop.txt:40-41. The live cargo commands reported below (C2 \`cargo test\`, C12a \`cargo fmt --check\`) ran inside \`memdio-rs\` and therefore used the **pinned 1.85.0 toolchain, not the root 1.100.1**.`

Checks against the review's sub-requirements:
- 1.100.1 is described as the **root default**, never "pinned" (`grep '1\.100\.1-pinned'` → empty).
- Root default (1.100.1) vs memdio-rs pin (1.85.0) is explicitly distinguished.
- The toolchain used for the reported live cargo commands is stated (pinned 1.85.0, ran inside memdio-rs).

External confirmation: `memdio-rs/rust-toolchain.toml` line 4 is `channel = "1.85.0"`.

### Item 2 — C13 parity citation (review ref :32) — RESOLVED (already correct)
The C13 row (`| 13 | CI parity matrix green …`) lives on **line 37** (not 32 — the 32 vs 37
discrepancy came from the folding in the tampered `grep` view). Its text contains
`.github/workflows/parity.yml:29-37` and explicitly notes `rust: ["0","1"]` is line 37.
`grep '29-36'` → empty (no stale `:29-36` anywhere).

### Live re-verification
`(cd memdio-rs && rustc --version)` → `rustc 1.85.0 (4d91de4e4 2025-02-17)`, rc 0 — matches the
file's claim and the C12 evidence `…c12-rust-verification-loop.txt:40-41`.

### Acceptance
- line 8-9 region distinguishes 1.100.1 root default vs 1.85.0 memdio-rs pin — **PASS**
- citation shows `:29-37` — **PASS**

No source edits were made (file already conforms; gratuitous edits would risk regressing the
already-correct text). Only `plans/phase5-exit-audit-s30.md` was in scope.
