# P5-C9-EVIDENCE-HEADER-B-S26 — verify C9 evidence header/exit live

**Task:** verify the header command/tool/host/UTC and exit line of `phase5-results/c9-no-tolerance-grep.txt` live.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision, index or evidence file edited; no Git mutation; no benchmark. The recorded grep was re-run read-only.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity (live)

| Item | Live value |
|---|---|
| Path | `phase5-results/c9-no-tolerance-grep.txt` |
| Size / lines | 720 B / 13 lines |
| SHA-256 | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` |
| Tracked | `git ls-files --error-unmatch` succeeds; porcelain empty (clean) |
| mtime | `2026-12-16 18:45:20Z` |

## Header fields (L1-L5)

| Field | Recorded | Live match |
|---|---|:---:|
| Command label | `Exact command (run from /home/node/work/memdio):` (L1) | ✓ present |
| Command | L2, 4-space indent, see below | ✓ |
| Tool version | `grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` (L3) | ✓ |
| Host OS | `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` (L4) | ✓ |
| UTC timestamp | `2026-12-16T18:45:09Z` (L5) | ✓ |

All four semantic fields (command, tool, host, UTC) are present. Against the literal recipe labels only 2/4 match exactly: `Exact command:` (header has `Exact command (run from …):`) and `Tool versions:` (header has `Tool version:` singular) are False; `Host OS:` and `UTC timestamp:` are True.

## Command vs criterion 9

The L2 command (after the indent) is **byte-identical** to the criterion-9 command at `plans/phase5-exit-criteria.md:13`:

```
! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs
```

The file set is exactly the criterion-9 set, which the criterion's scope note (supervisor decision 2026-12-13, `decisions.md`) fixes verbatim; L7-L9 record that scope and that `tests/test_rust_dsp_cross_language.py` was not scanned.

## Exit line and re-run

| Item | Live |
|---|---|
| L11 | `Exit code: 0 (expected: inverted grep found no matches)` |
| L13 | `(no output — empty match set)` |
| Re-run, non-negated grep | exit **1**, 0 bytes |
| Re-run, negated (`!`) grep | exit **0** |

The recorded exit 0 is the criterion-9 proof (inverted grep found nothing) and reproduces live.

## INDEX row 9 (out of scope, noted)

`phase5-results/INDEX.md:19` calls the file "Untracked" with the wrong command and "Re-run needed". The file is tracked, and its command now reproduces; the row is stale. (Not part of the assigned header/exit check.)

## Result

Header command/tool/host/UTC values and the exit line all verify live; the command is byte-identical to criterion 9 and the inverted grep exits 0. Literal recipe labels 2/4 (semantic 4/4). INDEX row 19 is stale.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c9-evidence-header-b-s26.md` | created (this report) |
