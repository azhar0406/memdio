# P5-C2-EVIDENCE-SIZE-CHECK-S26 — Verify `work-p5-c2-evidence-size-s26.md` claims (live)

**Task:** Verify the claims in `plans/work-p5-c2-evidence-size-s26.md` against live files.
**Mode:** READ-ONLY. No source, plan, decision, evidence or snapshot file was edited; no Git-mutating
command; no benchmark, build, test or network call. Reads used `ls`, `wc`, `sha256sum`, `stat`,
`grep`, `sed`, `git ls-files/--error-unmatch/status/rev-parse/log`, and in-memory Python (hashing a
manifest only). **No `cargo test` was run.**
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

**Every claim in `work-p5-c2-evidence-size-s26.md` reproduces live.** The evidence file of record
`phase5-results/c2-byte-parity-final-s24.txt` is **7,551 bytes / 148 lines** (both `ls` and `wc`
agree), `sha256=b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`, tracked and clean
at `dfdef82`. Its recorded content (cargo command, `72 passed; 0 failed` tail, `VERIFY SUMMARY`,
`C2-VERDICT=PASS`) is verbatim on the live file, and the two supporting artifacts named in the
content-summary — the native `.so` and the final-snapshot manifest — match their recorded size, sha256
and self-hash exactly.

## 1. Evidence file — size, lines, sha256 (live, fresh)

`phase5-results/c2-byte-parity-final-s24.txt`:

| Property | Claim | Live | Match |
|---|---|---|:---:|
| Exists | yes (`ls -l`) | present | ✓ |
| Size | **7,551 bytes** | `ls -l` 7551 **and** `wc -c` 7551 | ✓ |
| Lines | **148** (`wc -l`) | 148 | ✓ |
| sha256 | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` | identical | ✓ |
| mtime | 2026-12-17 07:52 | `07:52:13` UTC | ✓ |
| Tracked | yes (`ls-files --error-unmatch`) | yes, exit 0 | ✓ |
| Clean | `git status` clean | `--porcelain -- <path>` empty | ✓ |
| Git blob | (recorded) | `HEAD:<path>` resolves | ✓ |
| Last commit | `dfdef82` `wip(s24): preserve session 24 work …` | `dfdef82 08:28:07` ✓ | ✓ |

## 2. Content the record carries (verbatim)

| Line | Claim | Live |
|---|---|---|
| Command | `cargo test --locked --test byte_parity` from `/home/node/work/memdio/memdio-rs` | `:55` matches; header `:1`, `:51` corroborate |
| Test tail | `test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s` | `:142` byte-identical |
| Verify block | `VERIFY SUMMARY:` / `C2-VERDICT=PASS` | `:146` / `:148` present |
| Criterion 2 | `plans/phase5-exit-criteria.md:6` Rust byte-parity, Local-only | unchanged (not re-verified; only the evidence file is in scope) |

## 3. Supporting artifacts named in the content-summary (read-only)

| Artifact | Claim | Live | Match |
|---|---|---|:---:|
| Native `.so` (size) | 9,188,200 B | 9,188,200 B (`ls -l`) | ✓ |
| Native `.so` sha256 | `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` | identical | ✓ |
| Native `.so` mtime | 2026-12-17T07:47:33Z | `07:47:33` | ✓ |
| Snapshot manifest self-hash | `b3944c7e…` | `b3944c7e104ee8cc…` (Python sha256 of `manifest.json`) | ✓ |

Note: the native `.so` lives under `.venv/` (not committed); its size/sha/mtime were read directly.

## 4. Scope / freshness note

This is a **read-only re-verification of the recorded s24 evidence**, not a gate re-execution. The
evidence was captured at the s24 freeze `64fae9b` (documented in the file); the current HEAD is
`e1b9066`. The recorded values reproduce exactly at the current tree, but re-closing C2 (running
`cargo test --locked --test byte_parity`) is intentionally **out of scope** for this read-only task and
was not run.

## 5. Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No new tracked-file change; the only new artifact is this report.
No source, plan, decision or evidence file was modified; no Git-mutating command was run; no
build/test/benchmark was executed (in particular, no `cargo test`).

## 6. Conclusion

The size/check claims in `work-p5-c2-evidence-size-s26.md` are all accurate and reproduced live:
`c2-byte-parity-final-s24.txt` is 7,551 B / 148 lines, sha256 `b3edf050…757`, tracked and clean at
`dfdef82`, with the cargo command, the `72 passed; 0 failed` tail and `C2-VERDICT=PASS` present
verbatim, and the named native `.so` and final-snapshot manifest matching their recorded identity.
