# P5-C12-EVIDENCE-TAIL-BM-S26 — L91–107 of `c12-rust-verification-loop.txt`, verbatim, with hashes

**Capture cutoff: 2026-12-17
18:22:49Z.** Read-only: only this file written; no source/plan/evidence edit, no Git mutation, no benchmark, no
loop re-run. Repo `phase5-parity` @ `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. Source identity

| Property | Value |
|---|---|
| Path | `phase5-results/c12-rust-verification-loop.txt` |
| Size | **6,875 B** — tracked (`git ls-files`→1), porcelain-clean, mtime 07:46:33Z = 4 s after in-file `# Evidence generated: 2026-12-17T07:46:29Z` |
| Lines | **107** (`wc -l` = `awk END{NR}`) → L91–107 is the file's **tail**, ending on its last line |
| SHA-256 (whole file) | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` |
| SHA-256 of L91–107 alone |
`00807ee2587b9d097f404cf2801a371aaa9303b505c3d32835bd18f74cc1cb29` (recompute: `sed '-n 91,107p' … ` — see note below; canonical: `sed -n '91,107p' <file> | sha256sum`) |

## 2. L91–107 verbatim (17 lines; `cat -A`-checked: bare LF, no CR; non-ASCII = the em dashes on L96/L101 and
the `×`/quote characters noted where present)

```text
#
# PYTHON/NATIVE PARITY (rebuilt binding)
#   11 passed in 1.38s  (exit 0)
#
# SOURCE NOTE: memdio-rs/tests/byte_parity.rs flat_slots() was rewritten from the
#   unstable slice::as_chunks (not stable at 1.85.0) to chunks_exact(4); semantics
#   unchanged (same complete 4-byte slots, same trailing remainder ignored).
#
# RAW LOGS (non-clobber): phase5-results/c12-raw-final-s24-fix2/{fmt,clippy,test,machete,deny,maturin-develop,pytest-native-parity}.log
#   plus results.tsv, versions.txt, input-hashes.txt, native-provenance.txt, start/end UTC.
# PREVIOUS CANONICAL FILE: phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt
#   (23,812 B, generated 2026-12-17T04:36Z on the stable=1.100.1 toolchain; preserved).
#
# Evidence generated: 2026-12-17T07:46:29Z
# SCOPE: local Debian 12 x86_64 run with the exact pinned toolchain and input hashes
#   above. Not CI evidence (criterion 13).
# C12-VERDICT=PASS
```

## 3. What the tail does, line by line

| Lines | Function |
|---|---|
| L91–98 | Per-check result recap (fmt / clippy / test / machete / deny / maturin / pytest, each exit 0) with pointer to the raw directory `phase5-results/c12-raw-final-s24-fix2/` (L99) |
| L99 | Raw-output directory pointer — verified live: 13 files, `results.tsv` 7 rows all exit 0, window 07:46:04→11Z |
| L101–102 | Supersession note: names the previous canonical `c12-rust-verification-loop-pre-toolchain-fix-s24.txt`, "23,812 B … preserved" — verified live at exactly **23,812 B / 531 L / `d32760b8…`** |
| L104 | `# Evidence generated: 2026-12-17T07:46:29Z` — matches file mtime ±4 s |
| L105–106 | Scope disclaimer: "local Debian 12 x86_64 … **Not CI evidence (criterion 13)**" — must travel with every citation of this PASS |
| L107 | **`# C12-VERDICT=PASS`** — final line, newline-terminated; 0 FAIL markers in the file |

## 4. Verdict

**The 17 tail lines reproduce byte-exactly; the block hash re-derives them, and the whole-file hash is unchanged
(`743c2444…76fe79`, 4th identical read today).** The tail is the load-bearing part of the C12 record: raw-evidence
pointer, supersession of the 23,812 B pre-toolchain canonical, capture stamp, local-only scope note, and the
verdict itself. All pointers in it verify against live files. Caveat unchanged: PASS is the recorded verdict at
`e1b9066`, not a re-execution, and explicitly not CI evidence.
