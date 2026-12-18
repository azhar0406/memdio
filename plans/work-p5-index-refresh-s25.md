# P5 evidence INDEX refresh — stale rows vs live evidence (s25)

**Task:** fresh, read-only audit of `phase5-results/INDEX.md` claims against live evidence files at
the current HEAD, with reproducible commands. `INDEX.md` was **not** modified.

**Mode:** READ-ONLY. Only this report file was written; no source, evidence, INDEX, plan or decision
edit; no Git mutation; no network, benchmark or credential action.

**Capture:** 2026-12-17T11:39:24Z · **Branch:** `phase5-parity` ·
**HEAD:** `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

**Target identity:** `phase5-results/INDEX.md` is 83 lines / 8,095 B, SHA-256
`d4801f33c4d9f9b9d68f9483da72fc932c35bf5e12d96908befcf6f40f9555cb`, `git status` clean, last
changed in `dfdef82` (2026-12-17T08:28:07Z). Paths below are repo-relative unless prefixed.

**Continuity check:** `git diff --stat 868db9a HEAD -- phase5-results` is **empty** and
`git log --oneline 868db9a..HEAD -- phase5-results` is empty: the live evidence tree is byte-identical
to the s24 stale-row audit (`plans/work-p5-evidence-index-stale-rows-s24.md`, captured at
`868db9a`). This refresh therefore **re-verifies** those findings at the current tip rather than
reporting new file changes.

## Reproducible commands (all run read-only from the repo root)

```bash
git rev-parse HEAD
sha256sum phase5-results/INDEX.md && wc -l -c phase5-results/INDEX.md
git status --short -- phase5-results/INDEX.md          # empty => untouched
git log -1 --format='%h %ad %s' --date=iso-strict -- phase5-results/INDEX.md
git diff --stat 868db9a HEAD -- phase5-results          # empty => no change since s24 audit

find phase5-results -maxdepth 1 -type f | wc -l        # 37
find phase5-results -maxdepth 1 -type d -mindepth 1 | wc -l   # 8
git ls-files phase5-results | wc -l                    # 2310 (includes snapshot trees)
git ls-files phase5-results | grep -v '/' | wc -l      # 37 root files tracked

# precise absence checks (scope maxdepth 1: snapshots contain plan files named *c13*)
find phase5-results -maxdepth 1 \( -name '*c13*' -o -name '*macos*' \) -print   # none
find phase5-results -name 'c13-parity-ci-run.json' -print                        # none
find phase5-results -name 'c2-byte_parity-macos*.txt' -print                     # none
find phase5-results -maxdepth 2 -type d -name ci -print                          # none

# row-by-row evidence lines
grep -n '^|' phase5-results/INDEX.md
grep -nE '! grep|Exit code|VERDICT|Verdict|SET EQUALITY|NativeExtensionRequired' \
  phase5-results/c9-no-tolerance-grep.txt phase5-results/c10-no-pymc-grep.txt \
  phase5-results/c11-no-conditional-ecc-grep.txt \
  phase5-results/c12-rust-verification-loop.txt \
  phase5-results/c15-parity-doc-set-equality.txt
cat phase5-results/c12-raw-final-s24-fix2/results.tsv
python3 -c "b=open('phase5-results/c16-divergence-review.md','rb').read(); \
print(len(b),len(b.splitlines()),b.endswith(b'\\n'),repr(b[-90:]))"
```

*`xxd` is unavailable on this host; the last command is the byte-level substitute used for the C16
truncation check.*

## Live root census (corrects INDEX L5)

| Quantity | Live value |
|---|---:|
| Root files | 37 (all **tracked**) |
| Root directories | 8 |
| Tracked paths under `phase5-results/` | 2,310 (includes snapshot trees) |
| Untracked root files | 0 |
| Ignored root names | 0 |

INDEX L5 says `git ls-files phase5-results` shows "only `local-evidence.md` and `INDEX.md`
committed; c9/c10/c11/c12/c14/c15 are untracked". This is **stale**: all six named files are tracked
and all 37 root files are tracked.

## Stale / partially stale rows

| INDEX lines | Claim | Live fact at `e1b9066` | Verdict |
|---|---|---|---|
| L15, L50, L55, L79 | C5 PENDING / entirely missing; 16 matrix files | `c5-codec-determinism-s24.txt` present, tracked, 858 B / 19 lines; L1 command, L3–4 UTC, L18 `exit_code=0`, L19 `PASS (4 passed, 0 skipped, 0 failed)` | **stale presence** |
| L16, L50, L55, L79 | C6 PENDING / entirely missing | `c6-loader-pipeline-parity-s24.txt` present, tracked, 1,895 B / 24 lines; L4 command, L5–7 dir/UTC, L12 host, L20 `12 passed`, L23 `Exit code: 0`, L24 no skips/fails | **stale presence** |
| L17, L50, L55, L79 | C7 PENDING / entirely missing | `c7-optout-leg-s24.txt` present, tracked, 1,256 B / 16 lines; L1 command, L4 UTC, L14 `16 passed`, L16 `Exit Code: 0` | **stale presence** |
| L19, L40, L51, L66, L79 | C9 wrong command (no inverted `!`, wrong file set), untracked, no header | `c9-no-tolerance-grep.txt` tracked, 720 B / 13 lines; **L2 `! grep -rnE 'pytest\.approx\|max_diff *<\|1e-[0-9]'`** over parity tests + `byte_parity.rs`; L3 tool, L4 host, L5 UTC, L11 `Exit code: 0`, L13 empty output | **stale** |
| L20, L41, L51, L67, L80 | C10 incomplete header / untracked | `c10-no-pymc-grep.txt` tracked, 447 B / 9 lines; L2 exact inverted `! grep -rn '_PyMC' …`, L3 tool, L4 host, L5 UTC, L7 `Exit code: 0` | **stale** |
| L21 + L68 | C11 "No header (untracked)" | `c11-no-conditional-ecc-grep.txt` tracked, 399 B / 9 lines; L2 `! grep -n 'except ImportError' memdio/core/encoder.py`, L3–5 header, L7 exit 0. L21's PRESENT is fine; L68 is stale | **stale (L68)** |
| L22, L30–35, L46, L52, L63, L82 | C12 clippy/machete/deny BLOCKED, tools not installed; raw `c12-raw-*.txt` "to be removed/deleted" | Canonical `c12-rust-verification-loop.txt` tracked, 6,875 B / 107 lines: L63–67 fmt/clippy/test/machete/deny **all exit 0**, L107 `# C12-VERDICT=PASS`; `c12-raw-final-s24-fix2/results.tsv` L1–5 all `0` (and `toolchain-fix` likewise). Raw roots are historical evidence, not delete targets | **stale** |
| L25, L42, L51, L70, L80 | C15 incomplete header / untracked | `c15-parity-doc-set-equality.txt` tracked, 2,342 B / 41 lines; L1/L21 two exact commands, L23 tool, L24 host, L25 UTC, L33 `SET EQUALITY: PASS`, L34 exit 0, L36–38 forbidden-wording grep, L40–41 `Verdict: PASS` | **stale** |
| L26, L50, L55, L79 | C16 entirely missing / PENDING rerun | `c16-divergence-review.md` present, tracked, 15,496 B, SHA-256 `f8c77bdc…`, **244 lines, no trailing newline**; L244 is an unterminated fragment `` `memdia-rs/src/lib.rs:641-735` (`#[ ``. Presence claim stale; **truncation and old captured HEAD remain real defects** | **stale presence, real quality defect** |
| L53 (C8) | "Partial: c8 (verify native-import failure & nonzero exit)" while L18 says PRESENT | `c8-red-leg-scratch-venv.txt` tracked, 35,134 B / 634 lines; L51 `NativeExtensionRequired`, L622–625 red grep PASSes, L629 green `11 passed`; `c8-native-green-run.txt` (1,212 B) `81 passed`. Rerun already verified it | **stale wording** |
| L28–35, L82 | Six root `c12-raw-*.txt` files listed as "stale / deprecated (to be removed or ignored)" + delete instruction | All six exist at exactly the listed sizes (299/740/3,601/442/25,155/835 B) and are tracked; canonical c12 is PASS, so "remove/delete" framing conflicts with evidence-preservation policy | **stale framing** |

## Rows that remain accurate (do not "fix" these)

- **C2 / macOS (L12, L39, L53, L83):** `c2-byte_parity-ubuntu.txt` exists (4,538 B, 92 lines,
  L31 `Exit code: 0 → PASS`); no `c2-byte_parity-macos*.txt` exists anywhere under
  `phase5-results/`. The macOS gap is genuine — not a header defect.
- **C13 (L23, L50, L54, L81):** no `c13-parity-ci-run.json`, no `ci/<run-id>/matrix-jobs.json`, no
  `ci/` directory. The artifact is genuinely absent, so CI-ONLY status is correct. One method note
  is out of date: L54 says it "needs `gh`", but `gh` is not installed here while read-only REST via
  `curl` works (demonstrated in `plans/work-p5-c13-ci-status-s25.md`). No credential was used or
  stored there, and no c13 artifact was produced — the hold stands.
- **C1 / C3 / C4 / C11(PRESENT) / C14 (L9, L13, L14, L21, L24):** the referenced files are present
  and tracked; no stale "missing" claim applies. C4 is correctly recorded as local-only Debian
  evidence. (Newer variants `c1-goldens-check-{s24,final-s24}.txt`, `c2-byte-parity-{s24,final-s24}.txt`
  and `c3-native-python-byte-parity-{s24,final-s24}.txt` also exist; INDEX pointing at the older
  canonical names is not stale.)

## Next-step rows (L79–L83)

L79 "Rerun c5, c6, c7, c9, c16", L80 "Add headers c10/c15" and L82 "Delete raw files" no longer
describe current presence/header state. L81 (CI access for c13) and L83 (macOS run for c2) remain
valid. Any INDEX update is a separate authorized task; this audit performed none.

## Disposition

At current HEAD the INDEX has **numerically stale presence/header/tracking claims for C5, C6, C7,
C9, C10, C11(L68), C12, C15, C16 and C8**, plus the L5 census and the L28–35/L82 delete framing;
the C13 and C2-macOS gaps are accurate and must not be closed by an INDEX-only edit. No criterion
acceptance verdict is asserted here — presence is not acceptance. **`INDEX.md` was read only and
remains clean (SHA-256 `d4801f3…`).**

*Read-only audit; numbers time-scoped to 2026-12-17T11:39:24Z. This report lives in `plans/`, not
`phase5-results/`, so it does not alter the root census above.*
