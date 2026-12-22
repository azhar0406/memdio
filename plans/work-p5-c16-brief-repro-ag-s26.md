# P5-C16-BRIEF-REPRO-AG-S26 — live reproduction of the C16 brief-pinned identities

**Task:** independently re-measure the C16 brief-pinned facts from live files and record exact commands, results and line numbers.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-18T02:31:26Z, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Source of the pinned claims

The brief-pinned identities are the ones stated in `plans/work-p5-c16-brief-s26.md` (L51-58 of that file): C16 INDEX status, the absence of a C16 decision, and the evidence-file identity.

## 1. Evidence file identity

```
$ F=phase5-results/c16-divergence-review.md
$ ls -l $F
-rw-r--r-- 1 root root 15496 Dec 17 04:28 phase5-results/c16-divergence-review.md
$ wc -l -c $F
  243 15496 phase5-results/c16-divergence-review.md
$ sha256sum $F
f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da  phase5-results/c16-divergence-review.md
$ tr -cd '\n' < $F | wc -c
243
$ awk 'END{print NR}' $F
244
$ git status --porcelain -- $F      # no output -> clean
$ git ls-files --error-unmatch $F   # tracked
```

Python byte-level check (`open(path,'rb')`):

| Measure | Value |
|---|---|
| Size | 15,496 bytes |
| LF bytes | 243 |
| Ends with LF | False (last byte is `[`) |
| `split(b'\n')` parts | 244 (243 terminated lines + 1 unterminated final line) |
| `splitlines()` | 244 physical lines |
| Last line | 35 bytes, ends `...`memdia-rs/src/lib.rs:641-735` (`#[` |

**Verdict: reproduced.** 15,496 B, 243 LF bytes vs 244 physical lines (L244 unterminated, last byte `[`), SHA-256 `f8c77bdc…c1da`, tracked and clean at HEAD `e1b9066`. The brief said "last byte `[`"; reproduced.

## 2. INDEX.md row 16

```
$ grep -n "| 16 |" phase5-results/INDEX.md
26:| 16 | No divergent shipped path / exception | `c16-divergence-review.md` | **PENDING** | Manual review, each deviation with `decisions.md` id. Needs rerun after source fixes land. |
```

**Verdict: reproduced.** Row 16 is at `phase5-results/INDEX.md:26` and records **PENDING** for `c16-divergence-review.md`.

## 3. No C16 decision in decisions.md

```
$ grep -nE '\bE7\b|\bE8\b' decisions.md; echo "exit=$?"
exit=1
```

0 hits. The file's last entries are the Phase 5 C12 MSRV exception (pyo3 0.29 / Rust 1.85.0), unrelated to C16, matching the brief's statement that `decisions.md` ends with the Phase 5 C12 MSRV exception.

**Verdict: reproduced.** No C16 exception entry exists in `decisions.md` at capture.

## Summary

| Brief claim | Live result |
|---|---|
| 15,496 bytes | 15,496 B |
| 243 LF bytes vs 244 physical lines | 243 LF; 244 `splitlines`; final line unterminated, last byte `[` |
| sha256 `f8c77bdc…c1da` | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |
| tracked/clean | tracked, `git status --porcelain` empty |
| INDEX row 16 PENDING | `INDEX.md:26`, PENDING |
| No C16 decision | `grep E7/E8` 0 hits (exit 1) |

All checkable brief claims reproduced. LIMITS: this task verified only the identities above; it does not re-audit the C16 review's content or decide C16.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c16-brief-repro-ag-s26.md` | created (this report) |
