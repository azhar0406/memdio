# P5-C2-EVIDENCE-VERIFY-AX-S26 — C2 evidence facts (7,551 B / 148 L / `b3edf050…`) and exit lines, live

**Capture cutoff: 2026-12-17 18:07:15Z–18:10:30Z** (same file also measured 17:50:34Z and 18:00:14Z — identical).
Read-only: only this file written; no edits, no Git mutation, no benchmark, **no test re-run**.
Repo `phase5-parity` @ `e1b9066412d4…`.

## 1. Identity of `phase5-results/c2-byte-parity-final-s24.txt`

| Property | Live value | Verdict vs task facts |
|---|---|---|
| Size | **7,551 B** (`stat`) | **VERIFIED** — the task's "7551" |
| Lines | **148** (`wc -l` = `awk END{NR}` = 148 → fully newline-terminated) | **VERIFIED** — the task's "148L" |
| SHA-256 | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` | **VERIFIED** — the task's "b3edf050", exact |
| Git | tracked → 1, `git status --porcelain` empty, not ignored; mtime **07:52:13Z** = the file's own `UTC evidence header captured: 2026-12-17T07:52:13Z` | consistent |
| HEAD pin in header | `64fae9be3e4e729893fcbe87dc66d3e42e71062e`; `git merge-base --is-ancestor` at 18:10Z → **ancestor of `e1b9066`** | capture predates current HEAD, ancestry holds |
| Provenance block | snapshot `p5-final-s24-20261217T075112Z-faa149c6`, manifest sha `b3944c7e…`, 1,542 entries (527 tracked + 1,014 untracked + 1 native `.so`), total_bytes 30,602,759, `.so` sha `d70bd1e9…` @ 9,188,200 B | recorded; host `a7yr9xquq7`, Debian 12 |

## 2. Exit lines (every exit/verdict-bearing line, with numbers)

* `:60` — run block header: **`exit code: 0`** for `cargo test --locked --test byte_parity` (cwd `memdio-rs`,
  window 07:52:11Z→07:52:13Z, `env_extra: <none>`).
* `:142` — **`test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s`**.
* `:147` — VERIFY SUMMARY: **`run 1: exit code 0; output_bytes=3010`**.
* `:148` — **`C2-VERDICT=PASS`** (last line). Zero `C2-VERDICT=FAIL` markers in the file.

## 3. The stale-size family: 7,521 vs 7,551 (and 16,308 vs 16,338)

Live `wc -c` of the three C2 records: `c2-byte-parity-final-s24.txt` **7,551** + `c2-byte-parity-s24.txt` +
`c2-byte_parity-ubuntu.txt` = **16,338 B total**. Documents still carrying the pre-correction numbers:

| Document | State |
|---|---|
| `work-p5-c2-hash-s26.md` (7,606 B, 13:06:44Z) | source of the **7,521 B / 16,308 B** claims (each exactly 30 B low) |
| `review-work-p5-c2-hash-s26.md` (CR, 13:55:12Z) `:17–20` | **corrects 7,521 → 7,551 and 16,308 → 16,338** — matches live |
| `work-p5-c2-evidence-command-y-s26.md` | still quotes 7,521 — stale |
| `work-p5-c2-final-approval-s26.md` `:33,:61,:83` | uses the corrected **7,551 / `b3edf050…7d757`** — matches live |

So both sizes in circulation are real measurements of different captures; only the 7,521 lineage is stale at
`e1b9066`, and it was corrected in-channel at 13:55:12Z. Any doc quoting 7,521 as *current* is a defect, not a
discrepancy in the evidence.

## 4. Review state and verdict

Newest C2-scoped verdicts: **APPROVED** `review-work-p5-c2-parity-facts-s26.md` at **18:07:22Z** and **APPROVED**
`review-work-p5-c2-prefinal-shas-s26.md` 17:55:01Z (the 18:00:03Z CR targets the P6-C2 link-prep doc, not C2
evidence). **Verdict: the task's three facts — 7,551 B, 148 lines, sha `b3edf050…` — and all four exit/verdict lines
reproduce exactly at 18:07:15Z; C2's recorded PASS stands on tracked, clean, self-consistent evidence (72 tests,
exit 0, twice). What remains open for C2 is procedural, not evidential: purge the 7,521-lineage numbers from
`work-p5-c2-evidence-command-y-s26.md` (and note the correction wherever `work-p5-c2-hash-s26.md` is cited), and
remember that `C2-VERDICT=PASS` here is a local-freeze verdict, not a CI run (criterion 13 still has 0 successful
runs on the branch).**
