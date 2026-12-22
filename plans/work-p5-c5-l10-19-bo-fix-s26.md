# P5-C5-L10-19-BO-FIX-S26 — revised slice report (review 1 change: honest plain-porcelain description); identity 858 B / 19 LF / `9e2b1353…7a41` re-verified live

**Capture cutoff: 2026-12-18 06:29:51Z.** This file is the revision of `plans/work-p5-c5-l10-19-bo-s26.md`
(4,485 B) requested by `plans/review-work-p5-c5-l10-19-bo-s26.md` (**CHANGES_REQUESTED**, one required change).
Read-only: only this file written; no source/plan/evidence edit, no Git mutation, no benchmark, no re-run of the
recorded codec-determinism leg. Repo `phase5-parity` @ `e1b9066412d4…`. Today confirmed in-env as **2026-12-18
(Friday)** (env banner + live `date -u`); artifact mtime remains 2026-12-17. Session state confirmed via
ctx_resume; no external worktree exists (worktree list holds one entry) and none is created by this task, so the
`session.move` suggestion is a **no-op**. Vote v1797565949 re-cast, **recorded A** (06:29:00).

## 1. The required change — APPLIED

The superseded report stated that plain `git status --porcelain` “shows only the pre-existing shared-worktree
baseline changes ` M memdio-issues.md` …”. **That is corrected as follows.**

- Plain `git status --porcelain` from the repo root prints **thousands of lines**, not two: **4,842 lines** live
  at 06:29:38Z (the review itself counted **4,776** at its capture minute — the drift is expected, since every new
  untracked `plans/` report and review adds a line). The output is dominated by untracked entries and **also lists
  ` M decisions.md`** beside ` M memdio-issues.md` and ` M status.md`.
- Only `git status --porcelain --untracked-files=no` shows exactly the three tracked modifications:
  **` M decisions.md` / ` M memdio-issues.md` / ` M status.md`** — verified live, bracketed output above capture,
  nothing else.
- For the artifact itself, the honest statement is the **per-path** form: `git status --porcelain
  phase5-results/c5-codec-determinism-s24.txt` → **empty** (clean), and the index entry matches its HEAD blob —
  **tracked-clean**, as claimed.

## 2. Claims the review upheld — all re-verified live at 06:29:38Z (still hold)

| Item | Claim | Live | Verdict |
|---|---|---|---|
| `c5-codec-determinism-s24.txt` bytes | **858 B** | `stat -c %s` = 858 | **VERIFIED** |
| lines | **19 L** | `wc -l` = `awk END{NR}` = LF-bytes = **19**, fully terminated (0 CR) | **VERIFIED** |
| sha | `9e2b1353…7a41` | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` | **VERIFIED** |
| HEAD blob | `45398588…` | index OID and `git rev-parse HEAD:`-style lookup both **`45398588c2b640dcca17b6580545776a5cc0b0b8`**; HEAD-blob sha256 identical to live digest; mode **100644**; per-path porcelain **[]** | **VERIFIED (tracked-clean)** |
| mtime | — | 2026-12-17 06:50:58Z — frozen | frozen |
| Raw block = L10–L19 byte-identical, blank L13 kept | — | re-dumped with `awk` line markers: `10 python_version=Python 3.11.2` · `11 pytest_version=pytest 9.2.0` · `12 python_platform=Linux-7.0.0-38-generic-x86_64-with-glibc2.36` · **`13` empty** · `14 --- full pytest output ---` · `15 ....  [100%]` (**four dots**) · `16 4 passed in 2.42s` · `17 --- end pytest output ---` · `18 exit_code=0` · `19 skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)` | **VERIFIED** |
| Window pure ASCII | — | non-ASCII byte count **0** | **VERIFIED** |
| Window reading | metadata keys, pytest section, `4 passed in 2.42s`, `exit_code=0`, PASS verdict | matches the live dump row for row | **VERIFIED** |

Per the review's note: the report's numbered table legitimately omits L13 (blank) while the raw block keeps it
empty — the quote is complete either way; the raw block above is the authoritative reproduction.

## 3. Context — sentinel guards, census, memdio

Sentinel guards (`git ls-nope`, `git ls-files-nope`, `git status-bogus`) failed safely (stderr lines only); one
oversized un-pathed `git status` listing (12th of the stream) was recovered from the indexed capture with all
fields re-verified bounded. Census 06:27:26→cutoff: one arrival, not P5-C5-scoped — `c8-red-l61-120-bo` **CR**
(C8's red-leg slice band widens; C8 folds **26/28** next pass, gate still open pending a green re-run). **memdio:**
the SV/SW/SY/TA/TC folded round completed **lock-eaten 5/5** at 06:29:48 (four full rounds lost to writer
contention since 05:59; stored `d8848bd2`/`46d0ead9` still hold the SF→SU era) — a fresh round folds TD/TF/TG and
this fix note after filing; auxiliary only, zero evidence impact. `INDEX` pointers (:11/:14/:25 stale) and
criterion-13 gap unchanged.

## 4. Verdict

**The single required change is applied: the read-only confirmation now quotes `--untracked-files=no` for the
three-tracked-modification claim and describes plain porcelain honestly (thousands of lines incl. `M decisions.md`;
4,842 live / 4,776 at review minute — drift from new untracked reports).** Every upheld claim re-verified live:
identity 858 B / 19 LF-terminated lines / sha `9e2b1353…7a41` / HEAD blob `45398588…` / tracked-clean, the L10–L19
raw block byte-identical with blank L13 and four-dot L15, pure-ASCII window, and an accurate row-for-row reading.
The report surface is now fully honest; the artifact remains untouched by every CR in the lineage. Substantive
open items unchanged: criterion 13, C16 human gate, C8 gate.
