# P5-C8-EVIDENCE-VERIFY-BV-S26 — c8 green/red evidence facts (1,212 B / 35,134 B), live

**Capture cutoff: 2026-12-17 19:02:51Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest invocations. Repo `phase5-parity` @ `e1b9066412d4…`.

## 1. Requested facts — verified exactly (9th identity pass today)

| Artifact | Claim | Live at 19:02:51Z | Verdict |
|---|---|---|---|
| `c8-red-leg-scratch-venv.txt` | **35,134 B** | `stat -c %s` = 35,134 | **VERIFIED** |
| | 634 L | `wc -l` = `awk END{NR}` = **634**, fully terminated | **VERIFIED** |
| | sha `c2c29cfb…` | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` | **VERIFIED** |
| `c8-native-green-run.txt` | **1,212 B** | `stat -c %s` = 1,212 | **VERIFIED** |
| | 11 L | `wc -l` = `awk END{NR}` = **11**, fully terminated | **VERIFIED** |
| | sha `49e12730…` | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` | **VERIFIED** |

Both files tracked (`git ls-files` → path), `git status --porcelain` empty for each, mtimes 03:45:28Z / 03:35:21Z,
and `git show HEAD:<path> | sha256sum` returns **the same two SHA-256s** — byte-identical to the `dfdef82`
commits, untouched since capture.

## 2. Result markers re-checked line-exact

* Red file: `:107` `# exit: 1 (red_single_rc=1; nonzero as required)` · `:420` `3 passed, 1 warning, 8 errors in
  1.06s` · `:421` `# exit: 1 (red_full_rc=1; nonzero as required)` · `:422` assessment (3 non-fixture tests pass,
  8 setup errors) · `:437` `# exit: 0 (neg_rc=0; 1 skipped)` negative control · `:449` paired green leg
  `# exit: 0 (green_rc=0; 11 passed)` · summary block `:457` `red_full_rc=1`, `:460` `green_rc=0`. The
  **required red-leg failure and the required green pairing are both recorded**.
* Green file: `:10` `81 passed in 38.12s`, `:11` `# exit: 0` — the standalone native-wheel green run.

## 3. Review state — steady

18 C8-scoped reviews: **9 APPROVED / 9 CHANGES_REQUESTED**, 0 BLOCKED, unchanged since 18:44:55Z. The newest four
verdicts remain the approval run: 16:55:13 · 17:43:03 · 18:24:55 (status-facts, in-place replacement of the
16:11:33Z CR) · **18:39:26 `review-work-p5-ev-c8-identity-s26.md`**. Census 19:02:20→cutoff: `index-c2-row` and
`c12-rust-loop-facts` reviews landed; **no new C8 review**. Standing blemishes: the 35,840 B claim in
`work-p5-c8-evidence-exist-s26.md` (706 B high, corrected 14:59:03Z but the doc itself still unedited) and the
mutable-review-file governance point (verdict history destroyed by overwrite) from the 18:31Z/18:44Z reports.

## 4. Verdict

**Both requested facts verify exactly at 19:02:51Z — green 1,212 B / 11 L / `49e12730…`, red 35,134 B / 634 L /
`c2c29cfb…` — tracked, porcelain-clean, byte-identical to their HEAD blobs, with the full marker set intact
(exit 1 red legs `:107`/`:421`, negative control `:437`, paired green `:449`, standalone 81-passed green at
`:10–11`).** C8's evidence position is stable under a 9/9 review split with four consecutive approvals; the
criterion itself remains **not certified** for the on-record reasons (gate script unapproved, c3 pairing
partial, B2 open), and the 35,840 B straggler is still the only known numeric defect in the C8 report corpus.
