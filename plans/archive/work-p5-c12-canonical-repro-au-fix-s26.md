# P5-C12-CANONICAL-REPRO-AU-FIX-S26 — C12 canonical evidence: size / sha / lines / verdict, re-measured (review-corrected)

**Capture cutoff: 2026-12-17 17:29:27Z–17:55:05Z** (re-reads at 17:40:39Z and 17:55:05Z). Read-only: only this file
written; no source/plan/evidence edit, no Git mutation, no benchmark, no re-run of the loop.
Repo `phase5-parity`. Two HEADs are in play:

- **Recorded-run HEAD `64fae9b`** (`64fae9be3e4e729893fcbe87dc66d3e42e71062e`), dirty worktree — this is what the
  canonical record itself states (`phase5-results/c12-rust-verification-loop.txt` L2–3), and it is what the
  `# C12-VERDICT=PASS` refers to.
- **Inspection/verification HEAD `e1b9066`** (`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`), the current branch tip at
  which this report re-measured the canonical object.

The `C12-VERDICT=PASS` is the **recorded** verdict from the `64fae9b` run; this report did not re-run the loop.

## Review basis

`review-work-p5-c12-canonical-repro-au-s26.md` (CHANGES_REQUESTED). Four corrections applied:

1. The recorded run was at HEAD `64fae9b` with a dirty worktree (canonical L2–3), **not** at `e1b9066` (the later
   inspection HEAD).
2. The manifest's `origin: "untracked"` fields are qualified as a **time-dependent** tracking status (capture-time),
   not labelled wrong solely because the paths are tracked at the later HEAD.
3. The pre-toolchain characterization is corrected: the 10,917 B copy records Rust 1.79 and predates the toolchain
   fix, and the existence of a distinct 23,812 B pre-toolchain canonical does not make the earlier copy post-fix; its
   label is not presented as a defect.
4. The sweeping claims (:23–27, :71–72) are bounded to actually-checked sources and historical recorded results; the
   separate C13 report is identified and scoped out.

## 1. Canonical object (re-measured at `e1b9066`, values unchanged)

`phase5-results/c12-rust-verification-loop.txt` — the C12 canonical Rust-verification-loop record.

| Property | Live value | How measured |
|---|---|---|
| Size | **6,875 B** | `wc -c` |
| Lines | **107** | `wc -l` = 107 (newline-terminated) |
| SHA-256 | **`743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`** | `sha256sum`, 64 hex |
| Verdict | **`# C12-VERDICT=PASS`** at L107, the final line | live read |
| Verdict hygiene | 1 PASS marker, **0** `C12-VERDICT=FAIL` markers | live read |
| Git state | tracked (`git ls-files` → 1); at `e1b9066` the only WT-local mods are `memdio-issues.md`, `status.md` (non-C12) | read-only git |
| Supersession | L101–102 name the previous canonical `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` — **23,812 B**, 531 L, sha `d32760b8…`, mtime 07:44:35Z | `stat`/`sha256sum` (re-measured; matches) |

The three sub-claims this report independently re-measured — byte size (6,875 B), line count (107), and SHA-256
(`743c2444…76fe79`) — agree with the canonical file's own recorded values. The peer documents cited in the original
report (`work-p5-c12-file-lines-s26.md`, `work-p5-c12-canonical-check-s26.md`, `work-p5-c12-claims-s26.md`,
`work-p5-c12-latest-state-s26.md`) historically report the same 107 L / 6,875 B / `743c2444…` / VERDICT=PASS and the
first two carried APPROVED reviews; they were **not** re-measured here.

## 2. The verdict is supported by its own raw run (re-measured)

The cited raw directory `phase5-results/c12-raw-final-s24-fix2/` (canonical L99 names it) holds `results.tsv` with
**7** method rows and an exit column of `0,0,0,0,0,0,0` (all zero). Methods: `fmt, clippy, test, machete, deny,
maturin, pytest`; window `start_utc 07:45:57Z → end_utc 07:46:11Z`. Supporting records `input-hashes.txt` (12 lines),
`native-provenance.txt` (`.so` sha `d70bd1e9…`, size 9,188,200 B, Build ID `142fc95a…`), and `versions.txt` are
present. So the recorded `C12-VERDICT=PASS` is consistent with the loop's own per-command evidence at the same
capture. (The copies of the loop file recorded inside `source-snapshot-*/manifest.json` are **absent** from the tree
at the inspection HEAD, so their four hashes are taken from the capture-time records / the review's verification, not
re-measured here.)

## 3. Copies, manifest and the two labels re-characterized

Four on-disk copies of the loop file existed, of **two** distinct versions (as recorded at capture):

| Copy | Size | Lines | SHA-256 |
|---|---|---|---|
| `phase5-results/c12-rust-verification-loop.txt` (canonical) | 6,875 | 107 | `743c2444…` |
| `source-snapshot-final-s24/tree/phase5-results/…` | 6,875 | 107 | `743c2444…` (byte-identical) |
| `source-snapshot-s24/tree/phase5-results/…` | 10,917 | 247 | `656002ca1a00ef21…` |
| `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/…` | 10,917 | 247 | `656002ca…` |

`source-snapshot-final-s24/manifest.json` records `size: 6875`, `sha256: 743c2444…`, `mode: 0o644` for the canonical
path. Two labels are re-characterized below (neither affects identity or the verdict):

1. **manifest `origin: "untracked"` — time-dependent, not a mislabel.** At snapshot capture the copies were
   untracked (they are now absent from the tree at `e1b9066`, consistent with never having been committed); the
   manifest's `origin: "untracked"` therefore matches capture-time status. At the later inspection HEAD `e1b9066` the
   canonical path *is* tracked (`git ls-files` → present). Whether `untracked` is correct depends on the point in
   time, so it is not wrong *solely because the file is tracked at the later HEAD*. It recurs for both the 6,875 B and
   the 10,917 B copies (capture-time tracking status) and is harmless for identity.
2. **the 10,917 B copy and "pre-toolchain".** The 10,917 B / `656002ca…` copy records **Rust 1.79** and predates the
   toolchain fix. Its "pre-toolchain" label is not a defect, and it must not be dismissed as wrong merely because
   a distinct 23,812 B `d32760b8…` pre-toolchain canonical is also preserved — the existence of that separate artifact
   does not make the earlier copy post-fix. The 10,917 B copies are byte-identical in both nesting locations; their
   toolchain-era placement is as recorded at capture.

## 4. Scope and handoff (C13 is separate)

This is the **assigned C12 deliverable** (`work-p5-c12-canonical-repro-au-s26.md`, corrected here). Its findings are
limited to the C12 canonical Rust-verification loop: canonical object intact (6,875 B / 107 L / `743c2444…` /
`C12-VERDICT=PASS`), manifest `origin` capture-time status, the 10,917 B copy's pre-fix toolchain era, and a stale
`INDEX:22`. The prior C12 assignment context (per `work-p5-c12-latest-state-s26.md`) notes the assignment was
initially mis-attributed to an unrelated P6-C2 file; **criterion 13 is handled by a separate report**
(`work-p5-c13-evidence-absence-z-s26.md`), which is out of scope for this C12 canonical-repro check.

## 5. Verdict (corrected)

**C12's canonical evidence is intact and self-consistent: 6,875 B, 107 newline-terminated lines, SHA-256
`743c2444…76fe79`, ending `# C12-VERDICT=PASS`, tracked, backed by a 7-command raw run with all seven exit codes 0.**
This is the **recorded** verdict from the run at HEAD `64fae9b` (dirty worktree, canonical L2–3); the loop was **not**
re-run, so this report re-measured files only. Open items flagged here are **scoped** to the C12 corpus actually
checked: refresh `INDEX:22` (pre-toolchain-fix state), reconcile the capture-time manifest `origin` fields, and
relabel the 10,917 B s24-era copy. A recorded PASS and these documentary fixes alone do **not** by themselves establish
that all remaining C12-related work is documentary; items outside the canonical loop and its raw records (e.g. the
separate C13 evidence report) are out of scope and are not asserted to be documentary here.
