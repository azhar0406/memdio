# P5-C5-L1-9-BR-S26 — verbatim L1–L9 of c5-codec-determinism-s24.txt

**Task:** Quote lines 1–9 of `phase5-results/c5-codec-determinism-s24.txt` verbatim (byte-exact).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
or decision file was edited; no Git mutation; no network; no benchmark. The C5 determinism command
was **not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c5-codec-determinism-s24.txt` |
| **Lines (`wc -l`)** | **19** |
| **Bytes (`wc -c`)** | **858 B** |
| **SHA-256** | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` |
| Git | tracked, clean |
| Final byte | `\n` (newline-terminated; 19 `\n` bytes = 19 physical lines) |
| Non-ASCII | **none** — the entire file (L1–L9 in particular) is pure ASCII |

The file is exactly 19 lines; **L1–L9** is the **9-line leading window** (the key=value header block,
ending at L9). All 9 lines are pure ASCII.

## 2. Lines 1–9 verbatim (byte-exact)

| Line | Content (byte-exact) |
|---:|---|
| **L1** | `command=MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py` |
| **L2** | `cwd=/home/node/work/memdio` |
| **L3** | `utc_start=2026-12-17T06:50:49Z` |
| **L4** | `utc_end=2026-12-17T06:50:52Z` |
| **L5** | `HEAD=64fae9be3e4e729893fcbe87dc66d3e42e71062e` |
| **L6** | `snapshot_manifest=phase5-results/source-snapshot-s24/manifest.json` |
| **L7** | `snapshot_manifest_sha256=dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` |
| **L8** | `host=a7yr9xquq7` |
| **L9** | `uname=Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` |

Every line is newline-terminated (each carries a trailing `$` in the `cat -A` capture).

## 3. Line-level reading

- **L1** — the **exact command** (key=value form): `command=MEMDIO_PARITY_REQUIRE=1 .venv/bin/python
  -m pytest -q tests/test_codec_determinism.py` — the **criterion-5 codec-determinism** proof: the
  parity gate (`MEMDIO_PARITY_REQUIRE=1`) plus a `-q` single-module run of `test_codec_determinism.py`.
  (No `MEMDIO_USE_RUST` token — this is the **default / native-required** leg of C5, distinct from
  the C4 `USE_RUST=0/1` pair and the C7 `USE_RUST=0` opt-out leg.)
- **L2** — the **working directory**: `cwd=/home/node/work/memdio` (the repo root).
- **L3–L4** — the **UTC window**: `06:50:49Z` → `06:50:52Z` (a ~3-second run).
- **L5** — the capture **HEAD**: `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (`64fae9b`) — the
  historical s24 capture HEAD (distinct from the current live HEAD `e1b9066`).
- **L6–L7** — the **snapshot manifest** this evidence is tied to:
  `phase5-results/source-snapshot-s24/manifest.json`, sha256 `dbaf5a1d…a5cd91` — the same
  **pre-toolchain s24** snapshot pin seen in the C6 and C7 evidence files (not the final-freeze
  manifest).
- **L8** — the **host short name**: `a7yr9xquq7`.
- **L9** — the **full `uname -a`**: `Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC
  Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` — the kernel line with the `#38-Ubuntu` build tag
  (a kernel-build detail, not the distro; the distro is Debian 12 bookworm).

## 4. Cross-check

- Identity (19 L / 858 B / sha `9e2b1353…`) and every line match the earlier C5 tasks this session
  (`work-p5-c5-l1-19-bj-s26.md`, which quoted the whole 19-line file; `work-p5-c5-l10-19-bm-s26.md`,
  which quoted the L10–L19 tail; and `work-p5-c5-l1-9-bo-s26.md`, which quoted this same L1–L9
  window) — **live re-measure confirms 0 drift**. This window (L1–L9) is the **header half** of that
  19-line file (L1–L19 = header L1–L12 + blank L13 + output L14–L19).
- The **HEAD `64fae9b`** (L5) and **UTC 06:50:49Z** (L3) are consistent with the file being a
  **historical s24** capture (pre-final-freeze), matching the s24 lineage of the C6 (06:50Z) and C7
  (06:51Z) evidence files.
- The **snapshot-manifest sha `dbaf5a1d…`** (L7) is byte-identical to the C6 evidence pin (L9 of
  `c6-loader-pipeline-parity-s24.txt`), tying this C5 record to the same pre-toolchain s24 snapshot.
- The absence of a `MEMDIO_USE_RUST` token on L1 is the distinguishing marker of this record — it is
  the **default-configuration** C5 determinism run.

## 5. Conclusion

`phase5-results/c5-codec-determinism-s24.txt` is **19 lines / 858 B**, SHA-256
**`9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`**, tracked, clean,
newline-terminated, **entirely pure ASCII**. **Lines 1–9** (the 9-line leading key=value header
window) are quoted byte-exact above: the exact criterion-5 command (L1, `MEMDIO_PARITY_REQUIRE=1
pytest -q test_codec_determinism.py` — the default / native-required leg), the cwd (L2), the UTC
window (L3–L4, 06:50:49→06:50:52Z), the capture HEAD `64fae9b` (L5), the s24 snapshot-manifest pin
(L6–L7, sha `dbaf5a1d…`), the host short name (L8), and the full `uname -a` (L9). The remaining
lines (L10–L19: runtime versions, platform, the pytest output frame, `4 passed in 2.42s`,
`exit_code=0`, `skip_or_failure_check=PASS`) lie just beyond this window and are quoted by the
earlier C5 tasks. **0 discrepancies; no file was modified; no command re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C5 determinism command was not re-executed.*