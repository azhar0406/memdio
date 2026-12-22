# P5-C10-CLAIMS-S26 — Verify C10 claims in `work-p5-c10-header-facts-s26.md` (live)

**Task:** Verify, live and read-only, the claims made in `plans/work-p5-c10-header-facts-s26.md`
regarding criterion-10 (`No _PyMC framing authority remains`).
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, index or evidence
file was edited; no Git-mutating command; no benchmark. Reads used `wc`, `sha256sum`, `git`,
`nl`, `sed`, `grep`, and a `bash -c` re-run of the recorded command (read-only scan).
**Capture:** 2026-12-17 (UTC), root `/home/node/work/memdio`, branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Verdict

**Every claim in `work-p5-c10-header-facts-s26.md` reproduces live.** The evidence file
`phase5-results/c10-no-pymc-grep.txt` is 447 B with SHA-256 `311b2b00…07a4c`, tracked and clean, and
its header contains all four required fields. Its recorded command is byte-identical to criterion 10 at
`plans/phase5-exit-criteria.md:14`. Running the recorded command, the two raw `_PyMC` hits are both
DSP cross-checks filtered by `grep -v 'DSP'`, so the inverted (`!`) grep — the criterion-10 proof —
exits **0** with an empty match set.

## 1. Evidence file identity

| Claim (facts report §1) | Live value | Match |
|---|---|:---:|
| Path `phase5-results/c10-no-pymc-grep.txt` | same | ✓ |
| 447 B | 447 B (`wc -c`) | ✓ |
| SHA-256 `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` | identical | ✓ |
| Tracked, unmodified | `git ls-files` returns it; `git status --porcelain -- <path>` empty | ✓ |

## 2. Header — all four required fields present

| Field (facts report §2) | Recorded value | Live match |
|---|---|:---:|
| `Exact command:` | `! grep -rn '_PyMC' … | grep -v 'DSP'` | ✓ |
| `Tool version:` | `grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` | ✓ |
| `Host OS:` | `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` | ✓ |
| `UTC timestamp:` | `2026-12-16T18:45:09Z` | ✓ |

All four fields are present (the header spells it `Tool version:` singular; the facts report notes this
is the same field).

## 3. Command identity vs criterion 10

The recorded command on line 2 of the evidence file is byte-identical to `plans/phase5-exit-criteria.md:14`:

```
`! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` exits 0
```

Local-only; the DSP file `tests/test_rust_dsp_cross_language.py` (out of scope per `decisions.md`) is
excluded by the `grep -v 'DSP'` filter, as the facts report states.

## 4. Content check — inverted-grep exit 0, zero remaining lines (facts report §3)

Re-run live (in a `bash -c` with history expansion disabled so `!` behaves as the negation operator):

| Form | Exit | Output |
|---|---:|---|
| Non-negated `grep -rn '_PyMC' … \| grep -v 'DSP'` | 1 | 0 bytes (two raw `_PyMC` matches, both DSP, filtered) |
| Negated `! grep -rn '_PyMC' … \| grep -v 'DSP'` (criterion-10 proof) | **0** | 0 bytes |

The two raw `_PyMC` matches are both in `PARITY.md`:
- `PARITY.md:20` — `_PyMC` referenced as a DSP-signal cross-check in `tests/test_rust_dsp_cross_language.py` (L163–171).
- `PARITY.md:46` — `N5` DSP sub-reference row.

Both contain `DSP`, so `grep -v 'DSP'` removes them, leaving an empty match set. The inverted grep
(criterion 10 proof) therefore exits **0**, matching the evidence file's `Exit code: 0` and the facts
report's claim.

## 5. Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No new tracked-file change; the only new artifact is this report.
No source, plan, decision, index or evidence file was modified; no Git-mutating command was run; no
test or benchmark was executed.

## 6. Conclusion

The C10 claims in `work-p5-c10-header-facts-s26.md` are confirmed live: the evidence file is 447 B with
SHA-256 `311b2b00…07a4c`, tracked and clean, its header carries all four required fields, and its command
matches criterion 10 verbatim. The recorded command, run live, yields an inverted-grep exit of **0** with
zero remaining lines (the only two `_PyMC` hits are DSP cross-checks filtered by `grep -v 'DSP'`). All
facts in the source report reproduce exactly.
