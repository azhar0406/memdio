# P5-C12-EVIDENCE-RECHECK-BC-S26 — `c12-rust-verification-loop.txt` re-measured live

**Capture cutoff: 2026-12-17 18:03:38Z** (corroborating reads 17:29:27Z and 17:55:05Z agree). Read-only: only this
file written; no source/plan/evidence edit, no Git mutation, no benchmark, **no re-run of the loop**.
Repo `phase5-parity` @ `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. Identity of the canonical C12 record

`phase5-results/c12-rust-verification-loop.txt`, measured 18:03:38Z:

| Property | Live value | Verdict vs the claims in the C12 doc chain |
|---|---|---|
| Size | **6,875 B** (`stat`; `wc -c` agrees) | **VERIFIED** — matches 107-L/6,875-B claims in `work-p5-c12-file-lines-s26.md:14,22`, `work-p5-c12-canonical-check-s26.md:15–16`, `work-p5-c12-latest-state-s26.md:17–19` |
| Lines | **107** — `wc -l` = 107 **and** `awk END{NR}` = 107 → every line newline-terminated (no truncation, unlike the C16 file) | **VERIFIED** |
| SHA-256 | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` | **VERIFIED**, exact 64-hex match with every citation |
| Verdict line | L107, the final line: `# C12-VERDICT=PASS`; **0** `C12-VERDICT=FAIL` markers anywhere; `od` tail = `… S \n` (ends on the PASS line + newline) | **VERIFIED** |
| Git state | `git ls-files` → 1 (tracked); `git status --porcelain --` → empty (clean); not gitignored | **VERIFIED** |
| mtime | 2026-12-17 **07:46:33Z**, 4 s after the header's `# Evidence generated: 2026-12-17T07:46:29Z` | consistent |
| Scope note in-file | "local Debian 12 x86_64 run with the exact pinned toolchain and input hashes … **Not CI evidence (criterion 13)**" | recorded — this file cannot close C13 |

Three independent measurements today (17:29:27Z, 17:55:05Z, 18:03:38Z) return identical size/lines/sha — the file has
not moved since the `dfdef82`/s24 freeze.

## 2. The verdict is backed by its own raw run

The loop's cited raw directory `phase5-results/c12-raw-final-s24-fix2/` (loop L99) holds **13 files**; its
`results.tsv` has exactly **7 rows** — `fmt, clippy, test, machete, deny, maturin, pytest` — window
`07:46:04Z → 07:46:11Z` (per-step end stamps 07:46:05/07/08/09/10/11Z), **all seven exit codes 0** (re-checked:
0 non-zero rows). So `C12-VERDICT=PASS` is consistent with its per-command evidence at the same capture.
Of the 13 raw files: **6 tracked, 7 are `*.log` matched by `.gitignore:66`** — present-and-clean either way
(`git status --porcelain` on the dir: empty). Supporting records in-dir: `input-hashes.txt` (12 lines),
`native-provenance.txt` (`.so` sha `d70bd1e9…`, 9,188,200 B), `versions.txt`.

## 3. Documentary defects (unchanged from the 17:56:35Z AU report, re-checked live)

1. **`INDEX.md:22` is stale**: row 12 still reads "**PRESENT (fmt/test PASS, clippy/machete/deny BLOCKED)**".
   The canonical file it names records **all seven** methods exit 0 and `C12-VERDICT=PASS`. The INDEX row
   describes the pre-toolchain-fix state.
2. **Predecessor preserved**: the superseded canonical `c12-rust-verification-loop-pre-toolchain-fix-s24.txt`
   exists at **23,812 B / 531 L / sha `d32760b8…`**, exactly as loop L101–102 and `work-p5-c12-latest-state-s26.md:18–19`
   state (07:44:35Z mtime). But `work-p5-c12-latest-state-s26.md:128–130` mislabels the 10,917 B / `656002ca…`
   snapshot copy as the "pre-toolchain variant" — that is a third, intermediate artefact.
3. Manifest origin mislabel: `source-snapshot-final-s24/manifest.json` gives `size 6875 / sha256 743c2444… / mode 0644`
   ✓ but `"origin": "untracked"` for a file that is tracked at HEAD.

## 4. Review state at cutoff

No C12-scoped review has landed since 17:57:00Z (the five new reviews 17:57→18:03 are c6/c7/c9/c15/p6-c2). The
three approvals that bind the C12 claim documents remain the newest word: canonical-check **APPROVED** 17:01:48Z,
claims **APPROVED** 17:37:10Z, latest-facts **APPROVED** 17:21:49Z.

## 5. Verdict

**The C12 canonical evidence rechecks exact at 18:03:38Z: 6,875 B, 107 newline-terminated lines, SHA-256
`743c2444…76fe79`, final line `# C12-VERDICT=PASS`, zero FAIL markers, tracked and porcelain-clean, with a
7-row raw `results.tsv` all exit 0 behind it.** What remains is documentary only: refresh `INDEX:22`, fix the two
manifest `origin` fields, and relabel the 10,917 B snapshot copy. Caveat as always: this is a re-measurement of
recorded evidence, not a fresh execution of the five-check loop; the PASS is the recorded verdict at `e1b9066`.
