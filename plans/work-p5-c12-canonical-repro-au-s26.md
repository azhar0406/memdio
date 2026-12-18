# P5-C12-CANONICAL-REPRO-AU-S26 — C12 canonical evidence: size / sha / lines / verdict, re-measured

**Capture cutoff: 2026-12-17 17:29:27Z–17:55:05Z** (re-reads at 17:40:39Z and 17:55:05Z). Read-only: only this file
written; no source/plan/evidence edit, no Git mutation, no benchmark, no re-run of the loop.
Repo `phase5-parity` @ `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`; dirty tracked files only `memdio-issues.md`, `status.md`.

## 1. Canonical object

`phase5-results/c12-rust-verification-loop.txt` — the C12 canonical Rust-verification-loop record.

| Property | Live value | How measured |
|---|---|---|
| Size | **6,875 B** | `stat -c %s` and `wc -c` agree |
| Lines | **107** | `wc -l` = 107; `awk END{NR}` = 107 → newline-terminated |
| SHA-256 | **`743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`** | `sha256sum`, 64 hex |
| Verdict | **`# C12-VERDICT=PASS`** at L107, the final line, followed by `\n` (`od` tail = `… A S S \n`) | line + `od -c` |
| Verdict hygiene | 1 PASS marker, **0** `C12-VERDICT=FAIL` markers anywhere in the file | `grep -c` |
| Capture stamps | `# Evidence generated: 2026-12-17T07:46:29Z` (L104); `mtime` 07:46:33Z | header + `stat` |
| Git state | tracked (`git ls-files` → 1), `git status --porcelain` **empty**, not gitignored | read-only git |
| Input pinning | L25–30 record sha256 of the 12 inputs "taken immediately before the checks; re-checked unchanged after" | header |
| Supersession | L101–102 name the previous canonical `c12-rust-verification-loop-pre-toolchain-fix-s24.txt`, "23,812 B, generated 2026-12-17T04:36Z … preserved" — that file exists, **23,812 B**, 531 L, sha `d32760b87a10cf85f102f771899393cc908d37388e3a32c76106ea2f820946e0`, mtime 07:44:35Z | `stat`/`sha256sum` |

**Every claim the C12 documents make about the canonical file is true live**: `work-p5-c12-file-lines-s26.md:14,22,29`,
`work-p5-c12-canonical-check-s26.md:15–16,99`, `work-p5-c12-claims-s26.md:12,14` and
`work-p5-c12-latest-state-s26.md:17–19,33–35,137–141` all state 107 L / 6,875 B / `743c2444…` / VERDICT=PASS, and the
first two of those documents were **APPROVED** (`review-work-p5-c12-canonical-check-s26.md` 17:01:48Z,
`review-work-p5-c12-claims-s26.md` 17:37:10Z, `review-work-p5-c12-latest-facts-s26.md` 17:21:49Z).

## 2. The verdict is supported by its own raw run

The cited raw directory `phase5-results/c12-raw-final-s24-fix2/` holds **13 files** (loop L99 names it) and its
`results.tsv` has **7 rows**, exit column `0,0,0,0,0,0,0` (0 non-zero rows), methods `fmt, clippy, test, machete, deny,
maturin, pytest`, window `start_utc 07:45:57Z → end_utc 07:46:11Z`, per-step 07:46:04Z→07:46:11Z. Supporting records:
`input-hashes.txt` (12 lines, `<64hex>␣␣<path>`), `native-provenance.txt`
(`.so` sha `d70bd1e9…`, size 9,188,200 B, Build ID `142fc95a3dfc257c9e60c4d83a6d8b58426d1da6`), `versions.txt`. So
`C12-VERDICT=PASS` is consistent with the loop's own per-command evidence at the same capture.

## 3. Copies, manifest and the two labels that are wrong

Four on-disk copies of the loop file exist, of **two** distinct versions:

| Copy | Size | Lines | SHA-256 |
|---|---|---|---|
| `phase5-results/c12-rust-verification-loop.txt` (canonical) | 6,875 | 107 | `743c2444…` |
| `source-snapshot-final-s24/tree/phase5-results/…` | 6,875 | 107 | `743c2444…` (byte-identical) |
| `source-snapshot-s24/tree/phase5-results/…` | 10,917 | 247 | `656002ca1a00ef21…` |
| `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/…` | 10,917 | 247 | `656002ca…` |

`source-snapshot-final-s24/manifest.json` carries `size: 6875`, `sha256: 743c2444…`, `mode: 0o644` for the canonical
path ✓ — the size/sha cross-reference in `work-p5-c12-file-lines-s26.md:37` is correct. Two labels are not:

1. **`"origin": "untracked"`** in the manifest for a file that *is* tracked at HEAD (the recurring origin mislabel —
   it also appears for the 10,917 B copy). Harmless for identity, wrong as provenance.
2. `work-p5-c12-latest-state-s26.md:128–130` calls the 10,917 B / `656002ca…` copy the "**pre-toolchain** variant".
   The preserved pre-toolchain canonical is a third artefact, 23,812 B / `d32760b8…`. The 10,917 B copy is an
   intermediate s24-era snapshot, not the pre-toolchain file.

## 4. Index staleness (does not affect the verdict)

`phase5-results/INDEX.md:22` row 12 still reads "**PRESENT (fmt/test PASS, clippy/machete/deny BLOCKED)** … criterion
requires all five exit 0" — a pre-toolchain-fix state. The canonical file it points at records all **seven** methods
exit 0 and `C12-VERDICT=PASS`. `INDEX:30–32` (old raws "not to be used") sizes verify exactly: `c12-raw-clippy.txt`
299 B, `c12-raw-extra.txt` 740 B, `c12-raw-fmt.txt` 3,601 B (also measured: `c12-raw-test.txt` 25,155 B/642 L,
`c12-raw-machete-deny.txt` 442 B/17 L, `c12-raw-versions.txt` 835 B/28 L). `INDEX:50` "Entirely missing (5): c5, c6,
c7, c13, c16" correctly excludes c12.

## 5. Verdict

**C12's canonical evidence is intact and self-consistent: 6,875 B, 107 newline-terminated lines, SHA-256
`743c2444…76fe79`, ending `# C12-VERDICT=PASS`, tracked, clean, backed by a 7-command raw run with all exit codes 0.**
The remaining work is documentary, not evidential: refresh `INDEX:22`, fix the manifest `origin` fields, and relabel
the 10,917 B snapshot copy. Note this report re-measured files only — the loop was **not** re-run, so the PASS is the
recorded verdict at `e1b9066`, not a fresh execution.
