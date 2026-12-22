# P6 C4 — rewrite fix 3, live verification (session 24)

**Task:** read `plans/phase6-c4-execution-checklist-rewrite-fix3-s24.md` and the review that preceded
it (`plans/review-phase6-c4-execution-checklist-rewrite-fix2-s24.md`), then verify read-only each
factual claim against the live criterion/checklist files — L1 non-strict `FAIL=0, WARN=100`, strict
`531/0/359`, unchanged `--strict` criterion — and list any drift with exact lines.
**Mode:** READ-ONLY. The repository was not edited: no source, plan, checklist, checker, decision or
evidence file changed; no git mutation; no test or benchmark. Scratch output was written only under
`/tmp/opencode/` (checker JSON, a throw-away fixture, command captures). This file is the only write
inside the repository.
**Capture:** 2026-12-17T10:05:55Z · branch `phase5-parity` · HEAD `348427a` (fix3 itself recorded HEAD
`a10cb34` at 09:40–09:42Z; the tree drifted between the two reads, see §5).

---

## 1. Verdict

**CONSISTENT — no factual drift in the three named claims; two time-bound figures moved, and one
claim is a projection rather than a measurement.**

| Claim under test | Result |
|---|---|
| Strict link gate = `OK=531 WARN=0 FAIL=359`, exit 2 | **VERIFIED** live at 10:05:55Z, byte-for-byte the same totals as the 08:56Z capture; only the scanned-file count moved (2,111 → 2,272) |
| L1 policy outcome = `FAIL=0, WARN=100`, passing only non-strict | **ARITHMETIC VERIFIED / PROJECTION** — 359 − 258 − 1 = 100 is exact; no L1 change exists on disk, so the `FAIL=0, WARN=100` run cannot be (and was not) produced live; the exit-code difference is proved by the checker's own code and a fixture probe |
| `--strict` criterion unchanged | **VERIFIED** — checklist gate 5 at `plans/phase6-c4-execution-checklist-rewrite-fix-s24.md:135–142` still requires zero broken links, names `--strict`, and rejects warnings; the file is tracked (`dfdef82`), mtime 08:23:17Z, and `git status --porcelain` reports no modification |

No claim in fix3 was found to be false. The drift list is §5; the one wording risk is that the L1
figure must be read as "what the proposed policy would produce", not as an executed measurement —
fix3 does present it that way (§2.2 "the result after L1a+L1b is `FAIL=0, WARN=100`").

## 2. Method (exact read-only commands)

```bash
cd /home/node/work/memdio
# strict and non-strict scans (JSON + human output under /tmp only)
.venv/bin/python scripts/check_relative_links.py --root . --strict --json /tmp/opencode/c4verify_strict.json
.venv/bin/python scripts/check_relative_links.py --root . --json /tmp/opencode/c4verify_nonstrict.json
# retained fix-2 capture the review verified
python3 -c 'import json;d=json.load(open("/tmp/opencode/c4link.json"));print({k:v for k,v in d.items() if not isinstance(v,list)})'
# criteria and commands
sed -n '135,142p' plans/phase6-c4-execution-checklist-rewrite-fix-s24.md
sed -n '170p;163p;181p;183p;191p' plans/phase6-execution-plan.md
grep -n 'strict\|sys.exit\|return 2' scripts/check_relative_links.py
# exit-code probe on a throw-away fixture (warnings only, then warning + broken)
```

Files read for the claims: `plans/phase6-c4-execution-checklist-rewrite-fix3-s24.md` (234 lines),
`plans/review-phase6-c4-execution-checklist-rewrite-fix2-s24.md` (16 lines),
`plans/phase6-c4-execution-checklist-rewrite-fix2-s24.md:117–131`,
`plans/phase6-c4-execution-checklist-rewrite-fix-s24.md:135–142`,
`plans/phase6-execution-plan.md:163,170,181,183,191`, `scripts/check_relative_links.py` (280 lines),
`plans/phase3-linux-targets.md:320`, `plans/phase-plan.md:63`, `status.md:159`, `decisions.md:44`.

## 3. Claim-by-claim verification

### 3.1 Strict measurement `531/0/359`

| Source | Scanned | Targets | OK | WARN | FAIL | Exit |
|---|---:|---:|---:|---:|---:|---:|
| Retained capture `/tmp/opencode/c4link.json` (mtime 08:56Z, the one the review re-checked) | 2,111 | 890 | 531 | 0 | 359 | 2 |
| **Live strict run, 10:05:55Z, HEAD `348427a`** | **2,272** | **890** | **531** | **0** | **359** | **2** |
| Live non-strict run, same capture | 2,272 | 890 | 531 | 0 | 359 | 2 |

Live output, verbatim:

```
Scanned 2272 Markdown files, 890 relative link(s).
OK=531  WARN=0  FAIL=359
```

The non-strict run also exits 2 **because `FAIL>0`**, not because of warnings — the checker returns 2
when `result.broken` is non-empty regardless of `--strict` (`scripts/check_relative_links.py:274–276`).
This is consistent with fix3 §2.2 ("non-strict exits 0" applies only to the post-L1 state, where the
broken set is empty).

### 3.2 Failure composition 258 + 100 + 1

Computed from the live strict JSON (`/tmp/opencode/c4verify_strict.json`, 359 `broken` entries):

| Group | Count | Live detail | Fix3 claim |
|---|---:|---|---|
| Committed evidence snapshot trees | **258** | 86 in `source-snapshot-s24/tree`, 86 in `source-snapshot-final-s24/tree`, 86 in the nested `source-snapshot-final-s24/tree/source-snapshot-s24/tree` | 258 (86 × 3) ✔ |
| Links to absent `../.cao-tasks/**` targets in live plans | **100** | 21 distinct targets across **8** tracked `plans/` files (`e6-acceptance-checklist`, `e6-verify-completion`, `phase3-abi3-decision`, `phase3-linux-targets`, `phase3-remote-runbook-mac`, `phase3-wheel-matrix`, `release-cut-workflow`, `work-p5-master-evidence-index-s24`), all confirmed tracked by `git ls-files --error-unmatch` | 100 / 21 / 8 ✔ |
| One real broken link | **1** | `plans/phase3-linux-targets.md:320` → `phase3-wheel极matrix.md`; the real file `plans/phase3-wheel-matrix.md` exists | 1 at that line ✔ |

(The snapshot copies also contain `.cao-tasks` targets; the 258 are counted by their own path first,
which is why the two groups do not double-count.)

The additional clean-file claim is also true live: 0 broken entries under `README.md`, `docs/`,
`plans/phase-plan.md` and `plans/stale-claims-recheck.md`.

### 3.3 L1 outcome `FAIL=0, WARN=100` and the exit-code difference

- **Arithmetic:** after L1a (fix the one typo) + L1b (skip the 258 snapshot-tree links, classify the
  100 `.cao-tasks` targets as `WARN`), the live composition gives `FAIL = 359 − 258 − 1 = 0` and
  `WARN = 100` over the same 890 targets. Exact.
- **Status:** this is a **projection**. No L1 change is on disk: `git status --porcelain --
  scripts/check_relative_links.py` is empty, and the checker's skip list contains no `phase5-results`
  entry (`SKIP_DIRS`/`SKIP_PREFIXES` at `:30–32`), so snapshot trees are still scanned today.
- **Exit-code semantics, proved twice:**
  1. *Code:* `if result.broken or (args.strict and result.warnings): return 2` (`:274–275`) — warnings
     matter only under `--strict`; broken links always fail.
  2. *Probe* (`/tmp/opencode/l1probe`, a throw-away fixture): a root-level Markdown link to
     `docs/history/legacy-plans/not-yet.md` yields `OK=0 WARN=1 FAIL=0`; **non-strict exit 0**,
     **strict exit 2**. Adding one broken link yields `OK=0 WARN=1 FAIL=1`, strict exit 2.

Therefore `FAIL=0, WARN=100` exits 0 only in the non-strict form and 2 under `--strict` — fix3 §2.2
and §3's gate-5 text state exactly this, and the review's objection (the governing criterion is the
strict one) is a policy point, not a factual error.

### 3.4 `--strict` criterion unchanged

- `plans/phase6-c4-execution-checklist-rewrite-fix-s24.md:135–142` (verbatim read at 10:05Z): gate 5
  "**Strict link gate:** C4's governing verification requires **zero broken relative links**; the
  strict checker additionally rejects warnings. Record a contemporaneous run of
  `python3 scripts/check_relative_links.py --root . --strict`. … Reporting RED or recording the result
  is not passing the gate. … keep C4/phase signoff blocked until the applicable strict gate passes or
  a separately authorized waiver changes the gate."
- Ownership evidence: the checklist is tracked at commit `dfdef82` (wip(s24)), file mtime
  2026-12-17T08:23:17Z, 19,238 B, and `git status --porcelain` reports **no modification** — the
  criterion text has not changed since fix3 cited it.
- The execution plan's non-strict legacy command is at `plans/phase6-execution-plan.md:170`:
  "`python3 scripts/check_relative_links.py` → `missing=0`" (C4's verification line; no `--strict`).
  So fix3's contrast — older plan wording non-strict vs controlling checklist strict — holds, and the
  conflict is real, not manufactured.

### 3.5 Supporting references used by fix3

| Reference | Live result |
|---|---|
| `phase6-execution-plan.md:163` (C3 edit set) | "`plans/README.md` (new) + leaf moves into `plans/archive/` … No other file." → excludes the checker and plans ✔ |
| `phase6-execution-plan.md:181,183,191` (C6) | read-only file set ("none — read-only runs of the §3 acceptance checks"), dependencies C1–C5, DAG `C4 → C5 → C6` ✔ |
| `plans/phase-plan.md:63` | D5 row: delete 3 byte-identical root duplicates (destructive, local), i.e. user-only territory ✔ |
| `status.md:159` | D5 marked "✅ DONE — supervisor-verified" — a completion record, not an approval event ✔ |
| `decisions.md:44` | `## D-006 — Session 4: pending-item round, root .md cleanup, fleet deploy` (the move-not-delete precedent) ✔ |

## 4. What was not verified (and why)

- **No live `FAIL=0, WARN=100` run exists** and none could exist: L1 is a proposal, no checker or plan
  change is authorized or applied. The claim is verified as arithmetic + documented exit semantics,
  not as an executed scan.
- **No policy adjudication.** Whether L1's non-strict form may replace the strict criterion is the
  acceptance-owner question the review raised; this verification only confirms the facts fix3 uses.
- **No gate closure and no status change.** C4 remains BLOCKED per fix3 §2.3/§4.2; the strict checker
  is still red (`FAIL=359`, exit 2) and the typo at `plans/phase3-linux-targets.md:320` is still
  present (expected — L1a is proposed, not done).
- The retained 08:56Z JSON is trusted as the record the review itself re-checked; it was not re-run at
  its historical state (not reproducible after the tree moved).

## 5. Drift list (with exact figures)

| Item | fix3 / review figure | Live figure at 10:05:55Z | Nature |
|---|---|---|---|
| Scanned Markdown files | 2,111 (08:56Z capture; review repeats it) | **2,272** | time-bound; +161 files, same 890 targets |
| Link targets / OK / WARN / FAIL | 890 / 531 / 0 / 359 | 890 / **531 / 0 / 359** | unchanged |
| HEAD | `a10cb34` (fix3 capture, 09:40–09:42Z) | `348427a` | concurrent tree |
| Typo at `plans/phase3-linux-targets.md:320` | present, 1 failure | present, 1 failure | unchanged (L1a not executed) |
| Checklist gate 5 text | strict, zero-broken, warnings rejected | same, `:135–142`, tracked `dfdef82`, unmodified | unchanged |
| Checker strict semantics | exit 2 on broken or warnings-under-strict | same, `:274–276` | unchanged |

No **factual** drift was found in fix3's three named claims. The only number that moved is the
scanned-file count, and fix3 explicitly warns that `531/0/359` is a captured measurement, never a
fixed expectation (§1 "These facts are time-bound"; §3 gate 5 "time-bound, never fixed
expectations"), so the number moving does not contradict the document.

## 6. Read-only statement

All commands in §2 only read; the checker wrote JSON under `/tmp/opencode/`, the exit-code probe used a
throw-away fixture entirely under `/tmp/opencode/l1probe`, and no repository file was created,
modified or deleted. The strict and non-strict scans did write their JSON captures to `/tmp/opencode/`
by explicit `--json` argument; nothing else was written.

*Read-only verification; this file is the only repository write. No source, plan, checklist, checker,
decision or evidence edit; no commit, push, tag or benchmark.*
