# P5-C2-EVIDENCE-VERIFY-AX-S26 — FIX: C2 evidence facts (7,551 B / 148 L / `b3edf050…`) and exit lines, live

**Task:** Correct `plans/work-p5-c2-evidence-verify-ax-s26.md` per `plans/review-work-p5-c2-evidence-verify-ax-s26.md` (CHANGES_REQUESTED, 4 changes).
**Capture cutoff (historical, preserved): 2026-12-17 18:07:15Z–18:10:30Z** (same file also measured 17:50:34Z and 18:00:14Z — identical).
Read-only: only this file written; no edits, no Git mutation, no benchmark, **no test re-run**.
Repo `phase5-parity` @ `e1b9066412d4…`. Fix capture: 2026-12-18T04:40:22Z UTC.

## 1. Identity of `phase5-results/c2-byte-parity-final-s24.txt` (re-verified live)

| Property | Live value | Verdict vs task facts |
|---|---|---|
| Size | **7,551 B** (`stat`) | **VERIFIED** — the task's "7551" |
| Lines | **148** (`wc -l` = `awk END{NR}` = 148 → fully newline-terminated) | **VERIFIED** — the task's "148L" |
| SHA-256 | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` | **VERIFIED** — the task's "b3edf050", exact |
| Git | tracked → 1, `git status --porcelain` empty, not ignored; mtime **07:52:13Z** = the file's own `UTC evidence header captured: 2026-12-17T07:52:13Z` | consistent |
| HEAD pin in header | `64fae9be3e4e729893fcbe87dc66d3e42e71062e`; `git merge-base --is-ancestor` at fix time → **ancestor of `e1b9066`** | capture predates current HEAD, ancestry holds |
| Provenance block | snapshot `p5-final-s24-20261217T075112Z-faa149c6`, manifest sha `b3944c7e…`, 1,542 entries (527 tracked + 1,014 untracked + 1 native `.so`), total_bytes 30,602,759, `.so` sha `d70bd1e9…` @ 9,188,200 B | recorded; host `a7yr9xquq7`, Debian 12 |

## 2. Exit lines (every exit/verdict-bearing line, with numbers; re-read live)

* `:60` — run block header: **`exit code: 0`** for `cargo test --locked --test byte_parity` (cwd `memdio-rs`, window 07:52:11Z→07:52:13Z, `env_extra: <none>`).
* `:142` — **`test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s`**.
* `:147` — VERIFY SUMMARY: **`run 1: exit code 0; output_bytes=3010`**.
* `:148` — **`C2-VERDICT=PASS`** (last line). Zero `C2-VERDICT=FAIL` markers in the file.

## 3. The 7,521 vs 7,551 size lineage (correction 1 + 2)

Live `wc -c` of the three C2 records: `c2-byte-parity-final-s24.txt` **7,551** + `c2-byte-parity-s24.txt` 4,249 + `c2-byte_parity-ubuntu.txt` 4,538 = **16,338 B total**.

| Document | State |
|---|---|
| `work-p5-c2-hash-s26.md` (7,606 B, mtime 13:06:44Z) | source of the **7,521 B / 16,308 B** claims (each exactly 30 B low) |
| `review-work-p5-c2-hash-s26.md` (CR, 13:55:12Z) `:17–20` | **corrects 7,521 → 7,551 and 16,308 → 16,338** — matches live |
| `work-p5-c2-evidence-command-y-s26.md` (5,023 B, mtime **16:07:45Z**) | **records 7,551 bytes** (`:22`, `:62`, `:67`, `:74`) — **NOT stale**; its mtime predates this report's capture (18:07–18:10Z), so it cannot be the source of the stale figure |
| `work-p5-c2-final-approval-s26.md` `:33,:61,:83` | uses the corrected **7,551 / `b3edf050…7d757`** — matches live |

Correction 1: the earlier report wrongly listed `work-p5-c2-evidence-command-y-s26.md` as still quoting 7,521; it quotes 7,551 throughout.

Correction 2 (qualification): the earlier report concluded "both sizes in circulation are real measurements of different captures". That is **not established**. `work-p5-c2-hash-s26.md` pairs 7,521 with the same SHA-256 (`b3edf050…`) as the live 7,551-byte file; a same-content digest with a 30-byte-low size is at least as consistent with a counting/transcription error (e.g. excluding 30 newline bytes or a mis-summed total) as with a genuinely different capture. No artifact of a 7,521-byte version of this file has been found. So the defensible statement is: **7,521 is a stale figure of unproven provenance; the 7,551 B / `b3edf050…` measurement is the verified one.** Any doc quoting 7,521 as current is a defect either way.

## 4. Review-state cutoff (historical) and current state

**As of the original capture (cutoff 18:07:15Z–18:10:30Z, preserved):** the newest C2-scoped verdicts were **APPROVED** on `review-work-p5-c2-parity-facts-s26.md` at **18:07:22Z** and **APPROVED** on `review-work-p5-c2-prefinal-shas-s26.md` at 17:55:01Z (an 18:00:03Z CR targeted the P6-C2 link-prep doc, not C2 evidence).

**Current state (fix time, live):** `plans/review-work-p5-c2-parity-facts-s26.md` (4,423 B, mtime **2026-12-17 18:16:36Z**) is now **CHANGES_REQUESTED** and says it "replaces the prior same-path review after independent verification". The 18:07:22Z APPROVED verdict is therefore historical and no longer current.

Correction 3: the earlier report's claim that evidence is settled and only procedural work remains is **bounded to what was actually reviewed** (the tracked, clean, self-consistent final-s24 evidence: 72 tests, exit 0, twice, four exit lines, identity exact). It does not extend past the 18:10 cutoff: the parity-facts report now has open review items (citation line numbers, a C12 `Cargo.lock` citation, provenance wording, per-suite deltas), so "only procedural" is accurate for the *evidence file*, not for *all remaining C2 work*.

## 5. Developer handoff (correction 4)

The assigned task here is **P5-C2-EVIDENCE-VERIFY-AX-S26**, whose deliverable is this report (`plans/work-p5-c2-evidence-verify-ax-fix-s26.md`, revising `plans/work-p5-c2-evidence-verify-ax-s26.md`). Its findings: the final C2 evidence identity (7,551 B / 148 lines / `b3edf050…`), the four exit/verdict lines (`:60`, `:142`, `:147`, `:148`), the three-file 16,338 B total and the HEAD ancestry all verify live; the 7,521 figure is stale and unproven; the parity-facts review is currently CHANGES_REQUESTED. The earlier handoff text that named an unrelated C12 report is superseded by this paragraph.

## 6. Verdict

The four cited exit/result lines, size (7,551 B), 148 lines, SHA-256, three-file total (16,338 B) and historical HEAD ancestry all match live. The stale-size family, the provenance qualification and the review state are corrected above. `C2-VERDICT=PASS` in the evidence is a local-freeze verdict, not a CI run (criterion 13 still has 0 successful runs on the branch).

