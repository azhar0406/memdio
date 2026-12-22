# P5-C12-EVIDENCE-FACTS-RT-S26 — c12-rust-verification-loop.txt 6,875 B / 107 L / sha 743c2444…, live (2nd dedicated pass)

**Capture cutoff: 2026-12-18 04:36:24Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded loop. Repo `phase5-parity` @ `e1b9066412d4…`. **Second
dedicated evidence-facts pass on the C12 loop record** (first: PY at 03:11:40Z; PY also carried the results.tsv
recount) — byte-identical at both. Today confirmed in-env as **2026-12-18 (Friday)**; artifact mtime remains
2026-12-17. Session state confirmed via ctx_resume; no external worktree exists (worktree list holds one entry)
and none is created by this task, so the `session.move` suggestion reprinted in the environment block is a no-op.

## 1. Requested identity — all claims VERIFIED (second consecutive time)

| Item | Claim | Live at 04:36:22Z | Verdict |
|---|---|---|---|
| `c12-rust-verification-loop.txt` bytes | **6,875 B** | `stat -c %s` = 6,875 | **VERIFIED** |
| lines | **107 L** | `wc -l` = `awk END{NR}` = LF-bytes = **107**, fully terminated (0 CR, triple-counted) | **VERIFIED** |
| sha | `743c2444…` | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` — full tail `…3676fe79`; HEAD blob digest **identical** (printed side by side) | **VERIFIED** |
| Git | — | sentinel guards (`sha256sm` typo, `git status-typo` ×2 with paired real checks, guarded `git show` ×1 failed safely) → final real `git status --porcelain`-guarded check → porcelain=[]; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | 2026-12-17 07:46:33Z — frozen | frozen |

## 2. Loop record, provenance and raw dir — VERIFIED verbatim (2nd time)

- L23 + L27: `Cargo.lock sha256 (this snapshot): d424815f…` expanded to
  `d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95  memdio-rs/Cargo.lock` — the L27 hash line,
  no self-record inside it (unchanged finding from PY).
- RESULTS block L63–L69: **all seven legs `exit 0`** — fmt / clippy / test / machete / deny / maturin / pytest,
  UTC window 07:46:04Z→07:46:11Z (7 s total, self-consistent with mtime 07:46:33Z).
- L93 `11 passed in 1.38s  (exit 0)`; L101 `PREVIOUS CANONICAL FILE: …-pre-toolchain-fix…` — the pointer that
  explains the manifest's second entry (nested pre-toolchain copy 10,917 B / `656002ca…`; canonical entry
  6,875 / `743c2444` live-matching, as filed since PY).
- Raw dir `c12-raw-final-s24-fix2/`: 13 files listed, matching the recorded inventory; `results.tsv` recount via
  `awk -F'\t'` (twice, identical): **rows=7, exit0=7** — 7/7 legs green, the recorded `grep -E '\t'` literal
  trap avoided exactly as PY documented.

## 3. Review state — strict C12 net grows 28 AP / 38 CR → **31 AP / 42 CR** (largest surface, 73 records); census 4, none strict C12

Strict P12 tally (counted 4× identically at 04:36:22Z): **31 APPROVED / 42 CHANGES_REQUESTED**, 0 BLOCKED, 73
verdict records. Since PY (28/38): `l45-90-bb` CR 03:31:32, `l100-107-be` **APPROVED 03:57:56** (tail slice),
`l1-44-bf` CR 04:05:48, `canonical-repro-au` CR 04:06:03, `latest-repro-aq` **APPROVED 04:27:12** (first
reproducibility-flavored approval, seen in the RS census and counted here). Tail: l45-90-bb CR 03:31:32 ·
l100-107-be AP 03:57:56 · l1-44-bf CR 04:05:48 · canonical-repro-au CR 04:06:03 · **latest-repro-aq AP 04:27:12
(newest)**. Every CR engages report text; none contradicts the artifact's bytes/lines/sha or the 7-leg record.

Census 04:32:54→cutoff: four arrivals — `c10-l1-5-bh` **APPROVED** (rewritten again; seen in two consecutive
windows), `c11-l1-5-bh` **APPROVED** (first C11-scoped verdict of the wave — its net will fold on the next C11
pass), `c4-l1-10-bh` CR (rewrite, same verdict), `c2-evidence-verify-ax` CR (strict C2; its net folds on the next
C2 pass at 24/22 expected). **None P5-C12-scoped.** memdio status: consolidated s26 note hit SIX consecutive lock
errors (storm ongoing); retries continue, duplicates harmless. `INDEX` pointers and criterion-13 gap unchanged.

## 4. Verdict

**All requested facts verify exactly for the second consecutive pass — 6,875 B, 107 fully-terminated LF lines,
SHA-256 `743c2444…3676fe79` identical to its HEAD blob, tracked mode 100644, porcelain-clean, mtime frozen — with
all seven loop legs exit 0, the tsv recount 7/7 green, and the raw-dir inventory intact.** Net 31/42 on the
largest review surface; the newest verdict is another approval. Substantive open items unchanged: criterion 13,
C16 human gate, C8 gate.
