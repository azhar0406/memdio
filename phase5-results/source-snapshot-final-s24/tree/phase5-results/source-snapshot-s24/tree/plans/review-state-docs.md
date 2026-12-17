# Review — supervisor state docs at restart (2026-12-11)

Verdict: **FIX_REQUIRED**

Scope audited: `status.md`, `backlog.md`, `decisions.md`,
`.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md`, with
`plans/phase-plan.md` checked only where the other docs reference it as the plan.
Ground truth checked live: `git`, `cao-ctl workers/roster`, `cao-ctl strike list`,
`cao-ctl inbox count`, `~/.cao-profiles/models.conf`, and the D4/C/D evidence files
(existence + byte size + key content lines).

## 1. What is CORRECT (verified)

- **Git state** matches `HANDOFF` §3 (lines 27–31) and `status.md` (lines 146, 159):
  `phase0-commit = phase0-ci-verify = 62096dd`; `origin/phase0-commit =
  origin/phase0-ci-verify = 6f7ba48`; `main = c1c4848`; HEAD checked out on
  `phase0-ci-verify`; ahead of origin by 1. Verified live.
- **D4 commit** `62096dd` = 22 insertions, `.gitignore` only, parent `6f7ba48`
  (`HANDOFF` line 35, `status.md` line 133) — verified via `git show --stat`.
- **D5**: the 3 root files are absent; task-dir copies are 2197/2047/768 B
  (`HANDOFF` line 44, `status.md` line 132) — verified.
- **C**: `e4-a37-buildtree-md5.md` exists, 5,543 B (`HANDOFF` line 46, `status.md`
  line 134); `rust.yml` MD5 = `f93482fbde4ba91d2295b79b3b943a2a` = MATCH (file lines
  38/48–49). Verified.
- **D**: `postfix-preflight-a37.txt` 13,596 B and `postfix-preflight-mac.txt` 7,826 B
  both GREEN, 18/18 + 3/3, 0 BLOCKED; Mac run 1 rc 1 (BOX 3.1(c) locale collation),
  run 2 `LC_ALL=C sort` rc 0 (`HANDOFF` lines 47/56, `status.md` line 135). Verified
  in file headers.
- **Fleet count + roster**: 16 deployed workers = 12 developers + 4 reviewers.
  `status.md` lines 166–167 list IDs and models; every one matches the live
  `cao-ctl roster` (12 dev + 4 reviewer) and the 17 non-comment lines of
  `~/.cao-profiles/models.conf` (supervisor + 12 dev + 4 reviewer).
- **E held**: consistent everywhere (`HANDOFF` §4 row 5 + §6.1, `status.md` line 136,
  `backlog.md` line 12, `decisions.md` D-001 line 18).
- **D-001 locale options (a)/(b)**: identical wording across `HANDOFF` §6.1 (line 66),
  `decisions.md` D-001 (lines 13–16), `status.md` line 147. Consistent.
- **Strike list empty**: docs claim it (`HANDOFF` line 90, `status.md` line 168);
  verified live.

## 2. Contradictions (require fixing)

### status.md — stale header block vs its own session-3 section
1. **Supervisor identity** — line 7 "Supervisor: `18870f4f` … idle" contradicts
   line 163 "Supervisor: `19c29b58`" and the live roster (supervisor `19c29b58`).
   Header is stale.
2. **Fleet state** — lines 8 "Developers running: NONE" and 10 "Fleet deployment:
   HELD" contradict lines 161–168 "FLEET DEPLOYED … 16/16 HTTP 201, zero FAILED" and
   the live 16-worker roster. Header is stale.
3. **models.conf state** — line 20 "reduced to `supervisor + crowllm/qwen4-max`" vs
   line 149 "`supervisor + martllm/z-ai/glm-5.3-flash`" vs line 165 "full
   `~/.cao-profiles/models.conf`". Only line 165 matches reality (full roster now).
   Header (line 20) is stale.

### status.md / HANDOFF — missing restore files
4. **`models.conf.full.bak` and `models.conf.one-dev.bak` do not exist.**
   Referenced as restorable in `status.md` lines 20–21, 108, 149 and `HANDOFF` lines
   81–82, 85–86. `find ~/.cao-profiles` and the repo found neither. `models.conf`
   (repo root) also does not exist; the live file is `~/.cao-profiles/models.conf`,
   already full. These restore instructions are now false.

### status.md / HANDOFF — worker status wording drift
5. **"idle/0 pending" vs "completed"** — `status.md` line 168 says `cao-ctl workers`
   "confirms all idle/0 pending"; the live output shows all 16 workers as
   **`completed`** / 0 pending (during this audit one worker, `6fe82833`
   deepseek-flash, was transiently `processing` — status fluctuates as planning tasks
   are picked up and finished). The task premise "16 deployed workers" is
   count-correct: 16 are deployed and alive, but the docs' "idle" wording is stale;
   none of them is a permanently-running worker.

### HANDOFF — pre-restart claims now false
6. **§6.4 (line 70)** "`decisions.md` does not exist" — false; `decisions.md` exists
   (1,842 B) and `status.md` line 172 records its creation.
7. **§6.5 (line 71)** "`backlog.md` and `decisions.md` do not exist at repo root" —
   false; both now exist (backlog 3,277 B, decisions 1,842 B).
8. **§7 (line 78)** "`models.conf` is reduced to two lines" — false; it is the full
   roster now.
9. **§7 (line 88)** "Worker `050200cd` … may still be alive/idle" contradicts
   `status.md` line 156 ("`050200cd` … CLOSED at user request"). The restart brief is
   ambiguous on whether that worker survives; it does not (live roster has no `050200cd`).

### phase-plan.md — referenced as the plan, but pre-action stale (gap)
10. `backlog.md` line 6 and `status.md` line 109 point to `plans/phase-plan.md` as the
    plan, but its "what is actually done" table predates the five actions:
    - line 39 "`phase0-commit` = `phase0-ci-verify` = `origin` = **`6f7ba48`**" — now
      the two branches are `62096dd` (origin still `6f7ba48`).
    - line 47 "E5 **NOT STARTED**" — now DONE GREEN 18/18.
    - line 49 "D4 … **uncommitted**" — now committed `62096dd`.
    - line 50 "D5 … **NOT DELETED**" — now deleted.
    - line 59 C "produces `e4-a37-buildtree-md5.md` (still absent)" — file now present
      (5,543 B).

## 3. Gaps / not verified

- I verified evidence-file **existence, byte size, and the key GREEN/MD5/LC_ALL header
  lines**, not every line inside `e4-a37-buildtree-md5.md` (14/14 path rows) or the
  full 18-row preflight transcripts.
- The wheel sha256s in `HANDOFF` line 58 were not independently recomputed.
- `Agent37` instance `qolohnofwe` "still running" (`HANDOFF` line 57, `status.md`
  line 148) was **not** verified — remote hosts are out of scope for this planning task.

## 4. Exact fix items

1. Rewrite `status.md` header (lines 5–10, 18–21) to reflect session-3 state:
   supervisor `19c29b58`, fleet DEPLOYED (16/16), full `~/.cao-profiles/models.conf`.
2. Drop or correct the `models.conf.full.bak` / `models.conf.one-dev.bak` restore
   instructions (`status.md` lines 20–21/108/149, `HANDOFF` lines 81–82/85–86) —
   the files are gone and `models.conf` is already full.
3. Change "all idle/0 pending" (`status.md` line 168) to the live "completed/0 pending".
4. Correct the handoff's stale existence claims (`HANDOFF` §6.4 line 70, §6.5 line 71,
   §7 line 78) and the `050200cd` liveness note (line 88).
5. Refresh `plans/phase-plan.md` Phase 0 table (lines 39, 47–50, 59) to post-action
   state, or add a prominent "superseded by status.md 2026-12-11 session 3" banner,
   since `backlog.md`/`status.md` still cite it as the plan.
