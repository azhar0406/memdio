# P5-TRACKED-DIFF-REVERIFY-S27 — read-only re-verification of the dirty worktree

**Capture: 2026-12-18T09:50:00Z.** READ-ONLY: `git status --porcelain`, `git diff --stat`,
`git diff --name-only`, `git diff --cached --name-only`, `git diff --check`, `stat` and `sha256sum`
only. No source, doc, evidence or Git change; no commit, build or benchmark. Repo
`/home/node/work/memdio`, branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Only this report was written.

## 0. Result

**Claim 1 — CONFIRMED:** exactly the seven named files are the only modified tracked files; there
are **no staged changes** and `git diff --check` is clean.
**Claim 2 — NOT CONFIRMED:** untracked files are **not** exclusively `plans/`, `tests/` and the
companion. Of 4,996 untracked paths, 4,984 are under `plans/`, one is `tests/test_ecc_decode_contract.py`,
one is `phase5-results/c16-divergence-review-completion-s24.md`, and **10 are root-level scratch
files outside those categories** (§4). No file is Git-ignored.

## 1. Modified tracked files — live sha256

| File | Bytes | **Working-tree sha256** | HEAD blob sha256 | Diff |
|---|---:|---|---|---|
| `PARITY.md` | 14,726 | `92e07106e7b234f534a2e3c825755da5fe3edf1c6e34c83abdcd76cf3071e9e4` | `bc324e92e2c09970e26d7817e853e7879f86b4048a71c488ede4752133e7b1ea` | +1 |
| `memdio-rs/README.md` | 3,543 | `2f99c7adf722d2f0b97b7f249490cfe73948ded58b11a87873b2c6e218d284c8` | `fbf6e9ee8eac2390bfd0f226dd2892fc83473f70eb5df6ad831d1d9014449896` | +12 / −4 (16 changed) |
| `memdio_rs/__init__.py` | 20,568 | `79db5302d717408522ef5eb175b138a88ba2541740e6dc330f806a0a784e6ee4` | `3ba5d3b04489751adc3448d76279abbd90683f6e4f54508e8cc08d746c8e0fdd` | +198 / −13 (211 changed) |
| `decisions.md` | 35,536 | `ca76a4978655ddadf755b136d87e41bac0729f363224365769ff85b3ec874164` | `e0b8fdf79d1261bdeb9d9c657deb47fca20d70d06b3de097296f2e7b2c86da42` | +26 |
| `plans/phase5-exception-ledger.md` | 4,401 | `4d4b97d3590d00a1f6f0065004240e51f179ab919858e3ea142313522a0f3f1c` | `337e32dc48c81f4ea8caabd7102380948bbfcb0454403ac47adf85e7914b8f2c` | +4 / −4 (8 changed) |
| `memdio-issues.md` | 680 | `d6534d59c69033a263946d6fa2f6caa84efb7f4b3d0553eedb10ce8b685ce8a5` | `dacc93c80d54e85ad667a11f4ffb3b4f727799974f94c025cb21f37b474e6b0f` | +2 |
| `status.md` | 1,192,388 | `edb56db8c8ac25fd4273f372d9a930532fad88f6727a97b196638c9bbe928faa` | `24b71cf202ffcbda0b9e8852fdfeded41d046245e7874c3d6ef3ea1442b76e30` | +2,484 |

`git diff --name-only` returned **exactly** these seven paths (sorted: `PARITY.md`, `decisions.md`,
`memdio-issues.md`, `memdio-rs/README.md`, `memdio_rs/__init__.py`,
`plans/phase5-exception-ledger.md`, `status.md`) — no eighth tracked modification.
`git diff --cached --name-only` returned **empty** (nothing staged). `git diff --check` returned
exit 0 with no output (no whitespace errors).

## 2. Full `git diff --stat`

```
 PARITY.md                        |    1 +
 decisions.md                     |   26 +
 memdio-issues.md                 |    2 +
 memdio-rs/README.md              |   16 +-
 memdio_rs/__init__.py            |  211 +++-
 plans/phase5-exception-ledger.md |    8 +-
 status.md                        | 2484 ++++++++++++++++++++++++++++++++++++++
 7 files changed, 2728 insertions(+), 20 deletions(-)
```

## 3. `git status --porcelain` summary

- Modified tracked (` M`): **7** — the exact set in §1.
- Staged (`M ` / `A ` / `D `): **0**.
- Untracked (`??`): **4,996**.

## 4. Untracked inventory — the discrepancy

| Category | Count | Detail |
|---|---:|---|
| `plans/` | 4,984 | new planning/review reports from the s24–s27 authoring sessions |
| `tests/` | 1 | `tests/test_ecc_decode_contract.py` (11,579 B, sha `2c1127cc5bfeffc2382e96f1ba8572e6736c8ba35cb07981c2f2112eb8ff22dd`) |
| companion | 1 | `phase5-results/c16-divergence-review-completion-s24.md` (10,716 B, sha `7695b39716a156d43d91ca829e8d7e42e3e6950b4639116c4488621f311116a4`) |
| **other (root-level)** | **10** | listed below — **outside** the stated plans/tests/companion categories |

The 10 exceptions (all untracked, all confirmed **not** Git-ignored by `git check-ignore`):

| Path | Bytes | Type |
|---|---:|---|
| `.memq-batch2.sh` | 2,363 | Bash script |
| `.memq-pending.sh` | 1,404 | Bash script |
| `memdio-rs-init-head.py` | 12,748 | Python source snapshot |
| `memdio-rs-lib-head.rs` | 40,567 | Rust source snapshot |
| `tmp_c4_0.txt` | 2,818 | text scratch capture |
| `tmp_c4_1.txt` | 2,817 | text scratch capture |
| `tmp_c4_rust0.txt` | 2,818 | text scratch capture |
| `tmp_c4_rust1.txt` | 2,817 | text scratch capture |
| `tmp_c8_red_60.txt` | 4,765 | text scratch capture |
| `verdict-tally-s26.txt` | 18,726 | text tally |

These are scratch/capture artifacts left at the repository root. They do not affect the seven-file
tracked modification set, but they do make the "all untracked files are plans/tests/companion"
claim factually wrong at this capture. They are **not** evidence files under `phase5-results/`
and were left untouched by this read-only task.

## 5. Consistency notes

- The hashes in §1 agree with those recorded in earlier s27 reports: `memdio_rs/__init__.py`
  `79db5302…` (ECC fix), `PARITY.md` `92e07106…` (one-line §4 addition), `decisions.md`
  `ca76a497…` (vote `v1797581928`), `phase5-exception-ledger.md` `4d4b97d3…`, `memdio-issues.md`
  `d6534d59…`, `memdio-rs/README.md` `2f99c7ad…` (D5 fix2), and the C16 original evidence
  `f8c77bdc…` remains unmodified (not in the dirty set).
- `status.md` is an append ledger under concurrent authorship (now 1,192,388 B); its size/hash
  are capture-scoped and will drift.
- No native `.so` or Rust source appears in the tracked diff, consistent with the D3-ECC fix
  being a pure-Python fallback change only.

## 6. Conclusion

The tracked-diff half of the request is fully confirmed: seven modifications, exactly the named
set, no staging, no whitespace errors, with sha256 values recorded above. The untracked half needs
correction: beyond the 4,984 `plans/` reports, the single test and the C16 companion, ten root-level
scratch files remain untracked. No file was modified and no Git-mutating command was run.
