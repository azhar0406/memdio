# REVIEW — work-p5-index-refresh-s25.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only against the live tree (HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb, branch phase5-parity). No source, plan or evidence files edited; this review file is the only write.

## Verified correct

- **Target identity:** `phase5-results/INDEX.md` = 83 lines / 8,095 B, SHA-256 `d4801f33…f9555cb`, `git status` clean, last changed in `dfdef82` (2026-12-17T08:28:07Z). All confirmed.
- **Continuity:** `git diff --stat 868db9a HEAD -- phase5-results` empty; `git log --oneline 868db9a..HEAD -- phase5-results` empty; `868db9a` exists. Confirmed.
- **Root census:** 37 root files, 8 root dirs, 2,310 tracked paths. All 37 root files are tracked (0 untracked). Confirmed.
- **L5 staleness:** the six named files (c9/c10/c11/c12/c14/c15) plus `local-evidence.md` and `INDEX.md` are all tracked. Confirmed.
- **Absence checks:** no `*c13*`/`*macos*` at root, no `c13-parity-ci-run.json`, no `c2-byte_parity-macos*.txt`, no `ci/` dir at depth ≤2. Confirmed.
- **Per-file size/line facts:** c5 858 B/19, c6 1,895 B/24, c7 1,256 B/16, c9 720 B/13, c10 447 B/9, c11 399 B/9, c12 6,875 B/107, c15 2,342 B/41. All exact.
- **Line-level citations:** c5 L18–19; c6 L20/L23/L24; c7 L14/L16; c9 L2/L11; c10 L2/L7; c11 L2/L3–5/L7; c12 L63–67 all exit 0 and L107 `C12-VERDICT=PASS`; c12-fix2 results.tsv L1–5 all `0`; c15 L1/L21/L23–25/L33/L34/L36–38/L40–41; c16 15,496 B, 244 lines, no trailing newline, sha `f8c77bdc…`, L244 unterminated fragment ending `` `#[ ``; c8 35,134 B/634 lines, L51 `NativeExtensionRequired`, L622–625 red grep PASSes, L629 `11 passed`, green-run 1,212 B with `81 passed`; c2-ubuntu 4,538 B/92 lines, L31 `Exit code: 0 → PASS`. All confirmed.
- **C13 method note:** `gh` is not installed; `curl` is; `plans/work-p5-c13-ci-status-s25.md` exists. Confirmed.

## Required change

1. **One reproducible command has a wrong commented output.** In the "Reproducible commands" block, `git ls-files phase5-results | grep -v '/' | wc -l   # 37 root files tracked` prints **0**, not 37: every tracked path begins with `phase5-results/`, so `grep -v '/'` excludes all of them. The substantive fact (37 root files, all tracked) is correct and already shown elsewhere, but the command is wrong as written. Fix it, e.g. `git ls-files phase5-results | sed 's|phase5-results/||' | grep -v '/' | wc -l` (yields 37), or replace it with `find phase5-results -maxdepth 1 -type f | wc -l` cross-checked against `git status`.

## Note (not a defect)

- The INDEX row verdicts are a point-in-time read at 2026-12-17T11:39:24Z; the plan correctly time-scopes its numbers and does not assert criterion acceptance from presence.
