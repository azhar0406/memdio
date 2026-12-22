# P5-C6-L1-9-FACTS-AZ-S26 — verbatim L1–L9 of c6-loader-pipeline-parity-s24.txt, with hashes

**Task:** Quote lines 1–9 of `phase5-results/c6-loader-pipeline-parity-s24.txt` verbatim (byte-exact)
with hashes (whole-file SHA-256 and each line's own SHA-256).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
or decision file was edited; no Git mutation; no network; no benchmark. The C6 command was **not**
re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| **Lines (`wc -l`)** | **24** |
| **Bytes (`wc -c`)** | **1,895 B** |
| **SHA-256 (whole file)** | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` |
| Git | tracked, clean |
| mtime | 2026-12-17 07:xxZ |
| Final byte | `\n` (newline-terminated; 24 `\n` bytes = 24 physical lines) |

The identity (24 L / 1,895 B / sha `f157e654…`) matches the earlier C6 header-check task this session
(`work-p5-c6-header-check-an-s26.md`) — **live re-measure confirms 0 drift**.

## 2. Lines 1–9 verbatim, with per-line SHA-256 (byte-exact, `cat -A`)

Hashes below are the SHA-256 of each line's raw UTF-8 bytes + its terminating `\n` (line hash =
`sha256(line bytes incl. LF)`).

| Line | Content (byte-exact) | chars | bytes | SHA-256 (line + LF) |
|---:|---|---:|---:|---|
| **L1** | `================================================================================` (80 `=`) | 80 | 80 | `df50ccafc9d6bac911bbdf9a3cfe7c727729f470af7af36b5dfb9ed6307b56de` |
| **L2** | `Criterion 6 evidence: loader pipeline parity passes in required native parity mode` | 82 | 82 | `ec676ce4adfc148389b938b9782da69066f68f40f0892e68a339f481d888ebd4` |
| **L3** | `================================================================================` (80 `=`) | 80 | 80 | `df50ccafc9d6bac911bbdf9a3cfe7c727729f470af7af36b5dfb9ed6307b56de` |
| **L4** | `Command                  : MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py` | 117 | 117 | `82e367ea0b47b5a184fad8c2de3a72a3cff3b3ad6f7bf66feddee70d42d3aafa` |
| **L5** | `Working directory        : /home/node/work/memdio` | 49 | 49 | `a63690994a4bf7ee883b7bcb61be05e368f7100eed0f6619592b1cb96a47caad` |
| **L6** | `UTC start                : 2026-12-17T07:14:38Z` | 47 | 47 | `cbe19109306d476a342ff130cc66e3a6d05a8bf4c3df97d1edfa47735fa86d29` |
| **L7** | `UTC end                  : 2026-12-17T07:14:50Z` | 47 | 47 | `891bfa8fa245bb3d87b97011406c8bce755b106ce918d543e01512022c1b4e03` |
| **L8** | `HEAD                     : 64fae9be3e4e729893fcbe87dc66d3e42e71062e` | 67 | 67 | `2b6e08f2a9f5acdbc4fdcffd6b08063053310fe7b75b916c29fc2935f1d23cdc` |
| **L9** | `Snapshot manifest sha256 : dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` | 91 | 91 | `593ab6b3abda8f2bdb9eec79de0eac03940c46110d18531dc2099cc9c070da32` |

All lines are pure ASCII (chars == UTF-8 bytes on every line); every line is newline-terminated.

## 3. Line-level reading

- **L1 / L3** — the matching **80-`=` border lines** (identical content, hence identical line hash
  `df50ccaf…`). Top/bottom frame of the header block.
- **L2** — the **banner**: "Criterion 6 evidence: loader pipeline parity passes in required native
  parity mode." (82 chars).
- **L4** — the **exact command**: `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q
  tests/test_loader_pipeline_parity.py` (117 chars), with env-assignment prefix — the criterion-6
  proof run.
- **L5** — the **working directory**: `/home/node/work/memdio` (the repo root).
- **L6 / L7** — the **UTC capture window**: start `2026-12-17T07:14:38Z`, end `2026-12-17T07:14:50Z`
  (a 12-second run window).
- **L8** — the capture **HEAD**: `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (`64fae9b`) — the historical
  capture HEAD recorded in this evidence (distinct from the current live HEAD `e1b9066`; earlier C6
  tasks already noted the evidence is a historical record).
- **L9** — the **snapshot manifest sha256**: `dbaf5a1d…a5cd91` — matches the pre-toolchain s24 source
  snapshot manifest (`source-snapshot-s24/manifest.json`, sha `dbaf5a1d…`, 691 entries), tying this
  evidence file to that snapshot.

## 4. Cross-check

- Whole-file identity (24 L / 1,895 B / sha `f157e654…`) and the L1–L5 content are the same already
  recorded in `work-p5-c6-header-check-an-s26.md` (the earlier P5-C6 header-check task) — live
  re-measure confirms **0 drift**; L6–L9 are newly quoted in this report.
- The evidence header (command, wd, UTC window, HEAD, snapshot-manifest sha) is exactly the header
  block the earlier header-check task described (borders at L1/L3, banner at L2, command at L4, wd at
  L5); L6–L9 add the UTC window, HEAD `64fae9b`, and the s24 manifest sha pin.

## 5. Conclusion

`phase5-results/c6-loader-pipeline-parity-s24.txt` is **24 L / 1,895 B**, SHA-256
**`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`**, tracked, clean,
newline-terminated. **Lines 1–9** are quoted byte-exact above, each with its own SHA-256 (incl. LF) —
80-`=` borders (L1/L3, shared hash), the banner (L2), the exact criterion-6 command (L4), the working
dir (L5), the UTC start/end window `07:14:38Z → 07:14:50Z` (L6/L7), capture HEAD `64fae9b` (L8), and
the snapshot-manifest sha pin `dbaf5a1d…` (L9). **0 discrepancies; no file was modified; no command
re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C6 command was not re-executed.*