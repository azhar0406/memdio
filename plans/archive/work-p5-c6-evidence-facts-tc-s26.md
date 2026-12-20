# P5-C6-EVIDENCE-FACTS-TC-S26 — c6-loader-pipeline-parity-s24.txt 1,895 B / 24 L / sha f157e654…, live (6th pass)

**Capture cutoff: 2026-12-18 06:18:38Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded loader-pipeline pytest leg. Repo `phase5-parity` @
`e1b9066412d4…`. **Sixth dedicated evidence-facts pass on the C6 artifact** (lineage: five prior passes; most
recent SB 05:25Z-era 26/19) — byte-identical at all six. Today confirmed in-env as **2026-12-18 (Friday)** (env
banner + live `date -u`); artifact mtime remains 2026-12-17. Session state confirmed via ctx_resume; no external
worktree exists and none is created by this task, so the `session.move` suggestion is a **no-op**. Vote
v1797565949 re-cast, **recorded A** (06:18:35).

## 1. Requested identity — all claims VERIFIED (sixth consecutive time)

| Item | Claim | Live at 06:18:35Z | Verdict |
|---|---|---|---|
| `c6-loader-pipeline-parity-s24.txt` bytes | **1,895 B** | `stat -c %s` = 1,895 | **VERIFIED** |
| lines | **24 L** | `wc -l` ×2 = `awk END{NR}` = LF-bytes = **24**, fully terminated (0 CR) | **VERIFIED** |
| sha | `f157e654…` | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` — full tail `…800c08c0`; **HEAD blob digest identical** | **VERIFIED** |
| Git | — | sentinel guard (`git ls-nope`, `git status-bogus`) failed safely (stderr lines only); per-path porcelain → **[]**; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | 2026-12-17 07:15:00Z — 10 s after recorded `UTC end 2026-12-17T07:14:50Z`, self-consistent; frozen | frozen |

## 2. Content / provenance — VERIFIED verbatim (6th time; whole 24-line file re-read)

Banner + subject line (`Criterion 6 evidence: loader pipeline parity passes in required native parity mode`);
command `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loa…` (native-required parity mode);
cwd `/home/node/work/memdio`; **UTC window 07:14:38Z → 07:14:50Z**; `HEAD: 64fae9be…` (1×); snapshot manifest
**`dbaf5a1d…db1a5cd91`** (1× — the same digest shared with the c7 opt-out record); Python 3.11.2 / pytest 9.2.0 /
Debian 12 / host token `a7yr9xquq7` (protected instance, read as data only). Test block verbatim: one
pytest-asyncio deprecation notice, progress `………… [100%]`, **`12 passed in 11.59s`**, then **`Exit code: 0`**
and **`0 skipped, 0 failed`** — the green trio intact for the sixth pass.

## 3. Review state — strict C6 net 26 AP / 19 CR → **29 AP / 19 CR / 0 BLOCKED** (best position; four straight approvals); census 1 arrival, not strict C6

Strict P5-C6 tally (counted 2× identically at 06:18:35Z): **29 APPROVED / 19 CHANGES_REQUESTED**, 0 BLOCKED, 48
records. Since SB the endorsements stacked three deep — `l1-24-bk` **AP 05:23:47** (third whole-file approval),
`l10-24-bm` **AP 05:46:05** (tail-band slice) and **`l1-9-bn` AP 06:05:15 (newest)** (header band) — so every band
of the 24-line file now sits under at least one approval and the whole file under three. No CR has ever disputed
1,895 B / 24 L / `f157e654…`. Tail: bj AP 04:57:04 · bk AP 05:23:47 · bm AP 05:46:05 · **bn AP 06:05:15**.

Census 06:17:10→cutoff: one arrival, not P5-C6-scoped — `c12-l1-44-bo` **CR** (the BO wave turns to C12's header
band; C12 folds **32/45** next pass; quotes `743c2444…` unchanged). **memdio:** the SV+SW+SY round
(`sh_287ca065…`) was still mid-retry at this capture (tries 1–4 lock-eaten, 06:18:35); the TC note joins its
fold-forward — prior notes `d8848bd2`/`46d0ead9` remain stored, auxiliary only, zero evidence impact. `INDEX`
pointers (:11/:14/:25 stale) and criterion-13 gap unchanged.

## 4. Verdict

**All requested facts verify exactly for the sixth consecutive pass — 1,895 B, 24 fully-terminated LF lines,
SHA-256 `f157e654…800c08c0` identical to its HEAD blob, tracked mode 100644, porcelain-clean, mtime frozen with a
self-consistent 10-second provenance gap — with the native-parity command, shared manifest/HEAD provenance and the
green `12 passed in 11.59s` / `Exit code: 0` / `0 skipped, 0 failed` trio verbatim.** Net 29/19 — C6's strongest
position of the stream, whole file thrice endorsed. Substantive open items unchanged: criterion 13, C16 human
gate, C8 gate.
