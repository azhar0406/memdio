# P5-EV-C9 Identity (s26)

**Task:** Verify size, line count and SHA-256 of `phase5-results/c9-no-tolerance-grep.txt` live, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T14:39:24Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Identity

| Property | Live value |
|---|---|
| Path | `phase5-results/c9-no-tolerance-grep.txt` |
| Size | **720 bytes** |
| Line count | **13** (`wc -l`; the 13th line is newline-terminated) |
| SHA-256 | **`a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`** |
| Git | tracked, unmodified (`git status --porcelain` empty); last commit touching it `dfdef82` (2026-12-17T08:28:07Z) |
| Pinned in final-s24 snapshot manifest | **Yes** — entry `phase5-results/c9-no-tolerance-grep.txt`, `origin: untracked` at capture, size 720, sha256 `a3e5cb74…`, mode 644; both match live |

Content: inverted grep over the criterion-9 file set (`pytest.approx|max_diff *<|1e-[0-9]` in the parity tests, codec matrix/determinism tests and `byte_parity.rs`), GNU grep 3.8 / bash 5.2.15, Debian 12, UTC `2026-12-16T18:45:09Z`, exit 0, empty match set. The manifest's `origin: untracked` is a capture-time fact; the file is tracked now.

## Verdict

Confirmed.
