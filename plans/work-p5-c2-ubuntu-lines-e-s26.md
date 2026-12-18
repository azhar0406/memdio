# P5-C2 Ubuntu Lines E (s26)

**Task:** Record size, lines and SHA-256 of `phase5-results/c2-byte_parity-ubuntu.txt` live, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T15:04:35Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Identity

| Property | Live value |
|---|---|
| Path | `phase5-results/c2-byte_parity-ubuntu.txt` |
| Size | **4,538 bytes** |
| Line count | **92** (`wc -l`; final byte is `\n`) |
| SHA-256 | **`f93049874d5ddde46d34bdf87fc20b9f7946040acd9c41c683f5b398812143dd`** |
| Git | tracked, unmodified (`git status --porcelain` empty); last commit touching it `dfdef82` (2026-12-17T08:28:07Z) |

Content: criterion 2 Ubuntu byte-parity evidence (`cargo test --locked --test byte_parity`), opening `# CRITERION 2 — RUST BYTE PARITY, UBUNTU …`, closing with a no-edit attestation line.

## Verdict

Recorded.
