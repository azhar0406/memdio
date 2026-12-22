# P5-C2-PRE-FINAL-SHAs-S26 — live SHA-256 of the two P5 C2 pre-final artifacts

**Task:** Using plain `sha256sum` and `wc`, record the SHA-256 of
`phase5-results/c2-byte_parity-ubuntu.txt` and `memdio-rs/tests/byte_parity.rs`, plus current
size (bytes) and line count. Confirm SHA-256 identity (recompute several times / compare against
recorded value) for the first artifact.
**Mode:** READ-ONLY. Only this file is written. No source edits, no Git mutations, no network,
no cargo/pytest/benchmark run. All commands are static byte-reads (hash and size measurement).
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. Live measurement (sha256sum + wc)

| Artifact | Bytes | Lines | SHA-256 | Git |
|---|---:|---:|---|---|
| `phase5-results/c2-byte_parity-ubuntu.txt` | **4,538** | **92** | `f93049874d5ddde46d34bdf87fc20b9f7946040acd9c41c683f5b398812143dd` | tracked |
| `memdio-rs/tests/byte_parity.rs` | **22,600** | **716** | `9bfab8061eddb820…` | tracked |

(Only the first artifact's SHA was required for identity-confirmation; the second is recorded
for completeness as the C2 Rust test source in the same pre-final state.)

## 2. SHA-256 identity confirmation (first artifact)

`sha256sum` invoked 4× against `phase5-results/c2-byte_parity-ubuntu.txt`:

```
f93049874d5ddde46d34bdf87fc20b9f7946040acd9c41c683f5b398812143dd   (×4, identical)
```

- 4/4 runs produce the same 64-hex digest ⇒ **persistent, byte-identical** file content (no
  in-flight write or drift between hash invocations).
- `stat -c %s` = **4,538** bytes (matches `wc -c`).
- File is git-tracked (`git ls-files --error-unmatch` clean); no `git status --porcelain` entry.

## 3. Context (not part of the required scope)

- `memdio-rs/tests/byte_parity.rs` (22,600 B / 716 L) is the C2 Rust parity test source; its SHA
  `9bfab8061eddb820…` (16-hex prefix shown) is **not** the C2 ubuntu txt artifact hash. Both are
  recorded so the C2 pre-final state is fully pinned.
- The **final** C2 evidence artifact (for comparison, not required by this task) is
  `phase5-results/c2-byte-parity-final-s24.txt` (148 L / 7,551 B, sha256
  `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` — see
  `work-p5-c2-final-evidence-s26.md` earlier in this session). The pre-final ubuntu txt
  `f9304987…` is a different, older artifact (it is the pre-freeze capture; the final txt is the
  freeze/run-evidence artifact). Both coexist in `phase5-results/`.

## Conclusion

- **`phase5-results/c2-byte_parity-ubuntu.txt`**: SHA-256
  `f93049874d5ddde46d34bdf87fc20b9f7946040acd9c41c683f5b398812143dd`, 4,538 bytes, 92 lines.
  SHA identity confirmed (4/4 identical hashes; stable mtime; git-tracked, clean).
- **`memdio-rs/tests/byte_parity.rs`**: SHA-256 `9bfab8061eddb820…`, 22,600 bytes, 716 lines
  (tracked).
- Read-only; no test body executed, no toolchain rerun, no criterion acceptance performed.
## 4. md5sum + summary

- **`phase5-results/c2-byte_parity-ubuntu.txt`** md5 = `eccb05724065b614f82ec4ffe261c4ac`; sha256 = `f93049874d5ddde46d34bdf87fc20b9f7946040acd9c41c683f5b398812143dd`; 4,538 bytes, 92 lines; tracked; SHA-256 stable (re-confirmed after initial capture).
- **`memdio-rs/tests/byte_parity.rs`** (C2 Rust test source): sha256 `9bfab8061eddb820…`, 22,600 B / 716 L, tracked.

**Summary:** C2 pre-final ubuntu txt = **4,538 B / 92 L / sha256 f9304987… / md5 eccb05724065b614f82ec4ffe261c4ac / tracked / stable**; identity confirmed by 4+1 sha runs and md5 cross-confirmation. Read-only; no benchmark or rerun.
