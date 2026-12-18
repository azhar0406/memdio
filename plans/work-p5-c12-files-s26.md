# P5-C12 Files Check (s26)

**Task:** Check the canonical C12 evidence files exist and record their sizes.

**Criterion 12 (Rust verification loop):** cargo `fmt`, `clippy`, `test`, `machete`, `deny` — all five
must exit 0. The authoritative/`C12-VERDICT=PASS` record is the refreshed verification loop; the root
`c12-raw-*.txt` transcripts are stale ("not to be used" per `phase5-results/INDEX.md`).

**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited, moved or deleted; no git
mutation (only `ls`, `stat`, `grep`, `sha256sum`, `git ls-files`, `git status`). No benchmark.

**Capture:** 2026-12-17 (UTC), branch `phase5-parity`, HEAD `e1b9066`
(`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`).

---

## Canonical C12 record

| File | Size (bytes) | Lines | SHA-256 | Tracked |
|------|-------------:|------:|---------|:-----:|
| `phase5-results/c12-rust-verification-loop.txt` | **6875** | 107 | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` | yes |

**Present.** This is the canonical C12 evidence (INDEX.md line 22; `c12-rust-verification-loop.txt`
named as the canonical record in `phase5-results/INDEX.md`). It carries a proper evidence header
(host, UTC, tool versions, command, cwd, exit code, summary) and records `C12-VERDICT=PASS`
(`c12-rust-verification-loop.txt:107`): fmt PASS, test PASS (115 tests); clippy/machete/deny BLOCKED
(tools not installed on the capture host). Git-tracked and clean at HEAD `e1b9066`.

## Supporting C12 artifacts (exist)

| File | Size (bytes) | Notes |
|------|-------------:|-------|
| `phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt` | 23812 | pre-toolchain-fix variant; not the canonical record |
| `phase5-results/c12-raw-clippy.txt` | 299 | stale root transcript (INDEX.md: "not to be used") |
| `phase5-results/c12-raw-extra.txt` | 740 | stale root transcript |
| `phase5-results/c12-raw-fmt.txt` | 3601 | stale root transcript |
| `phase5-results/c12-raw-machete-deny.txt` | 442 | stale root transcript |
| `phase5-results/c12-raw-test.txt` | 25155 | stale root transcript |
| `phase5-results/c12-raw-versions.txt` | 835 | stale root transcript |

All six stale root transcripts **exist** and their live byte counts **match `phase5-results/INDEX.md`
exactly** (299 / 740 / 3601 / 442 / 25155 / 835). They are retained as history but are superseded by the
canonical loop record.

## Cross-checks

- **All C12 evidence present:** the canonical record and every supporting artifact exist at HEAD.
- **Git state:** `git ls-files phase5-results/c12-rust-verification-loop.txt` returns the path (tracked);
  `git status --short phase5-results/` is empty → tree clean, no untracked/modified top-level files.
  (`phase5-results/INDEX.md` line 5's claim that c12 is "untracked" is itself stale.)
- **Field-order note:** `wc -c -l` prints counts in a non-obvious column order here, so sizes are
  reported from `stat -c %s` (authoritative), not from a mis-parsed `wc` line.

## Conclusion

The canonical C12 evidence file `phase5-results/c12-rust-verification-loop.txt` exists (6875 bytes) and
is tracked and clean at HEAD `e1b9066`. All supporting C12 artifacts also exist; the six stale root
transcripts' sizes reproduce `INDEX.md` exactly. No evidence files were modified.
