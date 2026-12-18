# P5-C8-STATUS-FACTS-FIX-S26 — annotation of `plans/work-p5-c8-status-live-s26.md` §§1–3

**Task (assigned source):** annotate and verify the claims of **`plans/work-p5-c8-status-live-s26.md`**
(§§1–3: missing-file checks, nearest documents, options, file list) — *not* an audit of
`work-p5-c8-status-fix2-s25.md`. Then record which of the source's statements are historically
supported, currently false, not reconstructable, or unsupported inferences.
**Supersedes:** `plans/work-p5-c8-status-facts-s26.md` (8,783 B, 105 lines, SHA-256
`00603380a665115468d4f4102444c13b3309b637202e8339f2d37e8f33543b7c`), whose body audited
`work-p5-c8-status-fix2-s25.md:1–42` instead of the assigned source and therefore answered a different
question. This revision does not re-adjudicate anything in fix2.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan, review or INDEX file was
edited; no Git mutation; no benchmark, build or test suite; no network call.
**Capture:** **2026-12-17T16:19:56Z** (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

---

## 0. Bottom line

1. **The assigned source is `status-live`, and its central absence claim is now stale history.**
   `status-live:9` ("`plans/work-p5-c8-status-fix2-s25.md` does not exist, so there are no claims to
   verify") was true at that file's own creation instant — birth **13:54:14.375Z** — but the target
   was created **6 m 07.192 s later at 14:00:21.567Z** (11,252 B, 198 lines, SHA-256
   `e7c42245f8d95ddc45b0714e5d07f98ed4329c5741ba536fe75ac3f4c0af221a`, **untracked**). It exists now
   and existed before the earlier facts report was written (that report's birth 14:01:08.834Z; declared
   capture 14:34–14:36Z).
2. **The source's five evidence rows are capture-bound.** I ran the same commands at capture time
   (16:19:56Z, before this revision existed) and report those outputs; I did **not** reproduce the
   13:54Z `cat` / `find` / `grep` results, and nothing here
   should be read as a re-execution of them. Their historical values are *consistent* with the birth
   times in §2 but cannot be reconstructed.
3. **`status-live:17`'s parenthetical is an unsupported inference.** `git log --all` returning no
   commits proves only that **no reachable commit touches that path**; it does not prove the file
   "never existed in any branch or history". The file demonstrably exists in the working tree today as
   an untracked file while the same log command stays empty — committed-history absence and
   working-tree existence are different facts.
4. **The other sections check out historically:** the three "nearest documents" exist and match their
   descriptions; option 1's premise is verified; option 3's two paths exist; the §3 self-entry is
   accurate.

---

## 1. Row-by-row annotation of the source's §1 table (`status-live:13–19`)

The source's table verbatim (`status-live:15–19`), the current live state, and the classification:

| Row | Source statement (`status-live`) | Live state at 16:19:56Z | Classification |
|---:|---|---|---|
| `:15` | `` `cat plans/work-p5-c8-status-fix2-s25.md` `` → "`No such file or directory`" | File **exists**: 11,252 B / 198 lines / sha `e7c42245…221a` / mode 644 / birth 14:00:21.567Z / untracked | **Historically consistent with the 13:54:14Z birth of the source** (the target was created 6 m 07 s later); **currently false**; the 13:54Z `cat` result is **not reconstructable** |
| `:16` | `` `find . -path ./.git -prune -o -name '*p5-c8-status*' -print` `` → "only `…status-s25.md`, `…status-verify-s26.md`, `…review-…-status-s25.md`" | Same command returns **9** paths at capture (see §3; 10 once this revision exists) | **Historically consistent**: at 13:54:14Z exactly those three existed (births 11:46:30 / 13:03:36 / 13:08:58); the five others were created 14:00:21–16:11:33Z. **Currently false** (superseded set); the 13:54Z result is **not reconstructable** |
| `:17` | `` `git log --all --oneline -- plans/work-p5-c8-status-fix2-s25.md` `` → "no commits (the file never existed in any branch or history)" | Log still returns **0 lines**; `git grep … HEAD` finds **no** committed reference (rc 1). The file is untracked and exists | **Observation still true** ("no commits"); **parenthetical inference unsupported** — see §5 |
| `:18` | `` `grep -rln 'work-p5-c8-status-fix2-s25' plans/` `` → "no references" | **11** files contained the string at capture (see §3; 12 once this revision exists), the earliest being `status-live` itself (13:54:14.375Z) | **Historically consistent only as a pre-write run** (the source's own text contains the string, so the grep must have run before that file existed); **currently false**; not reconstructable |
| `:19` | `` `ls plans/archive \| grep -i p5-c8` `` → "nothing" | Still **nothing** (grep rc 1); `plans/archive/` holds one unrelated file | **Still true and reproducible** today |

Note on `:16`/`:18`: the source's own file matches its own `find` pattern and contains its own `grep`
needle, yet neither row lists it. That is self-consistent with both checks having been executed
**before the report file was written** at 13:54:14.375Z — not evidence about the target's history.

The sentence at `status-live:9` ("does not exist, so there are no claims to verify") is therefore a
**true-then / false-now** statement about the target, not a live fact.

---

## 2. Chronology that explains the staleness (all birth times, `stat -c %w`)

| Instant (UTC, 2026-12-17) | Event | Delta to `status-live` birth |
|---|---|---|
| 11:46:30.739 | `plans/work-p5-c8-status-s25.md` created (9,152 B) | −2 h 07 m 43 s |
| 13:03:36.904 | `plans/work-p5-c8-status-verify-s26.md` created (15,907 B) | −50 m 37 s |
| 13:08:58.504 | `plans/review-work-p5-c8-status-s25.md` created (2,820 B) | −45 m 15 s |
| **13:54:14.375** | **`plans/work-p5-c8-status-live-s26.md` created** (the absence capture) | — |
| **14:00:21.567** | **`plans/work-p5-c8-status-fix2-s25.md` created** (11,252 B, untracked) | **+6 m 07.192 s** |
| 14:01:08.834 | `plans/work-p5-c8-status-facts-s26.md` created (the superseded report) | +6 m 54.459 s |
| 14:06:41.107 | `plans/work-p5-c8-status-check-s26.md` created | +12 m 26.732 s |
| 14:36:09.311 | `plans/work-p5-c8-status-check2-s26.md` created | +41 m 54.936 s |
| 14:36:44.328 | `plans/work-p5-c8-status-facts-s26.md` last modified (mtime) | +42 m 29.953 s |
| 16:11:33.506 | `plans/review-work-p5-c8-status-facts-s26.md` created (the review being answered) | +2 h 17 m 19 s |

Consequences, stated precisely:
- At the source's own capture instant the target genuinely did not exist, so `:9`/`:15` were accurate
  **then**. That is a historical reading, not a live verification.
- The target existed **47.267 s before** the superseded facts report was created and **~33 m 38 s
  before the start (14:34Z)** of the facts report's declared 14:34–14:36Z capture window. Any statement that the file
  "is absent" written after 14:00:21.567Z is stale, and the old report's own summary phrasing to that
  effect is withdrawn here.
- Five of the nine `*p5-c8-status*` documents postdate the source, which is why its `find` row lists only
  three.

---

## 3. Live outputs of the source's commands (capture-time 16:19:56Z, **not** reproductions of the 13:54Z results)

**Self-reference caveat:** this revision is itself named `work-p5-c8-status-facts-fix-s26.md` (it matches
the `*p5-c8-status*` pattern) and it quotes the fix2 path (so it matches the grep needle). Both commands
were run **before this file existed**; a run made after its creation returns **10** paths and **12**
files, i.e. exactly the lists below plus this report. That is the same capture-bound effect documented
for the source's own rows.

**(a) `find . -path ./.git -prune -o -name '*p5-c8-status*' -print` — 9 paths at capture, with birth times:**

```
2026-12-17 16:11:33.506  plans/review-work-p5-c8-status-facts-s26.md
2026-12-17 13:08:58.504  plans/review-work-p5-c8-status-s25.md
2026-12-17 14:06:41.107  plans/work-p5-c8-status-check-s26.md
2026-12-17 14:36:09.311  plans/work-p5-c8-status-check2-s26.md
2026-12-17 14:01:08.834  plans/work-p5-c8-status-facts-s26.md
2026-12-17 14:00:21.567  plans/work-p5-c8-status-fix2-s25.md
2026-12-17 13:54:14.375  plans/work-p5-c8-status-live-s26.md
2026-12-17 11:46:30.739  plans/work-p5-c8-status-s25.md
2026-12-17 13:03:36.904  plans/work-p5-c8-status-verify-s26.md
```

**(b) `grep -rln 'work-p5-c8-status-fix2-s25' plans/` — now 11 files:**

```
plans/review-work-p5-c8-status-facts-s26.md          (16:11:33.506)
plans/work-p5-c8-approval-status-check-s26.md        (14:36:18.163)
plans/work-p5-c8-approval-status-fix-s26.md          (14:52:17.171)
plans/work-p5-c8-approval-status-s26.md              (14:15:30.032)
plans/work-p5-c8-latest-facts-s26.md                 (14:24:47.322)
plans/work-p5-c8-status-check-s26.md                 (14:06:41.107)
plans/work-p5-c8-status-check2-s26.md                (14:36:09.311)
plans/work-p5-c8-status-facts-s26.md                 (14:01:08.834)
plans/work-p5-c8-status-fix2-s25.md                  (14:00:21.567)  [self-reference at :182,:196]
plans/work-p5-c8-status-live-s26.md                  (13:54:14.375)  [self-reference at :3,:9,:15,:17,:18]
plans/work-p5-low-c8-lines-s26.md                    (15:12:39.706)
```

**(c) `git log --all --oneline -- plans/work-p5-c8-status-fix2-s25.md`** → 0 lines; the same for
`…-status-live-s26.md` and `…-status-facts-s26.md` (0 lines each). **`git grep -n
'work-p5-c8-status-fix2-s25' HEAD -- .`** → no matches (rc 1), i.e. no *committed* reference either.

**(d) `ls plans/archive | grep -i p5-c8`** → no output, `rc=1`; `plans/archive/` contains a single
unrelated file (`CONSOLIDATION-SUMMARY.md`, 2,453 B, mtime 2026-12-16 18:21).

Rows (a)–(d) are today's values. They differ from the source's values exactly where content has been
added after 13:54:14Z; they are not evidence that the source's checks were wrong when made.

---

## 4. The "nearest existing documents" (`status-live:21–24`)

| Source description | Live identity | Verdict |
|---|---|---|
| `plans/work-p5-c8-status-s25.md` — "the s25 status refresh" | 9,152 B / 175 lines / sha `1bef26bb052d411a6bcb64fc82d81271624bd8524c9d81f7572a6ea40fc8f9f7` / mtime+birth 11:46:30.739Z; title `# P5-C8-READY-STATUS-S25 (read-only)` | ✅ exists; description accurate |
| `plans/work-p5-c8-status-verify-s26.md` — "my s26 verification of that s25 doc: CHANGES_REQUESTED, 3 major + 5 minor" | 15,907 B / sha `c24d3d002aec43819b0eb468613db54e1bd7553594adc9ac22f737a7a21ab3af` / birth 13:03:36.904Z; title `P5-C8-STATUS-VERIFY-S26 — Verification of plans/work-p5-c8-status-s25.md`; `:10` "**Verdict: CHANGES REQUESTED** — 3 major, 5 minor defects" | ✅ exists; all three description elements match |
| `plans/review-work-p5-c8-status-s25.md` | 2,820 B / sha `3d853ceac518e6581e6d4fd81a5de1ecf83968045ad9ebbc676dae2aba2acf4a` / birth 13:08:58.504Z; `# REVIEW — work-p5-c8-status-s25.md`, Verdict `CHANGES_REQUESTED` | ✅ exists; is a review of the s25 doc |

At 13:54:14Z these were indeed the only three `*p5-c8-status*` documents besides the source itself; the
list was correct then and is incomplete now (see §3a).

---

## 5. The options (`status-live:26–30`) — premise check, and current resolution

| Option (quoted) | Premise verified live? | Status |
|---|---|---|
| 1. "Confirm the intended file is `plans/work-p5-c8-status-s25.md` (then the existing verification `plans/work-p5-c8-status-verify-s26.md` already covers it; I can redo it under the new name if wanted)." | **Yes** — `status-verify-s26`'s task and title are literally verification of `work-p5-c8-status-s25.md` (§4) | Open supervisor choice |
| 2. "Provide the real path or content of the intended `fix2` document." | **Premise resolved by chronology** — the intended document now exists at `plans/work-p5-c8-status-fix2-s25.md` (created 14:00:21.567Z, 11,252 B, sha `e7c42245…221a`, untracked) | **Answered by later history**; verifying its contents is a separate task |
| 3. "Confirm the task was meant to verify `plans/work-p5-c8-status-verify-s26.md` or `plans/review-work-p5-c8-status-s25.md` instead." | **Yes** — both paths exist (15,907 B / `c24d3d00…`; 2,820 B / `3d853cea…`) | Open supervisor choice |

No option in the source is factually defective; option 2 simply became answerable ~6 minutes after the
source was written.

---

## 6. The file list (`status-live:32–36`)

| Source claim | Live identity | Verdict |
|---|---|---|
| `plans/work-p5-c8-status-live-s26.md` — "created (this report)" | 1,912 B / 36 lines / SHA-256 `5dde243f35283c060e6275f65beb9ecd36b3e9578f3797ba46445675b6d71be8` / MD5 `d0b97f7eb2799ab529fd2857aebbc7d9` / mode 644 / birth = mtime 13:54:14.375Z / `git status --porcelain` = `??` (untracked) | ✅ accurate; it is the only entry the source lists |

---

## 7. Git-history qualification (`status-live:17`)

What was observed (live, read-only):
- `git log --all --oneline -- plans/work-p5-c8-status-fix2-s25.md` → **0 lines**.
- `git grep -n 'work-p5-c8-status-fix2-s25' HEAD -- .` → **no matches** (rc 1).
- The file itself is **untracked** (`??`) and present: 11,252 B, birth 14:00:21.567Z.

What that **proves**: no commit reachable from any ref (`--all`) contains a change to that path, and the
committed tree at HEAD contains no reference to the string. That is **committed-history absence**.

What that does **not** prove: that the file "never existed in any branch or history" (`:17`'s
parenthetical). Counter-considerations, all observable or structural:
- The path **does exist now** in the working tree without any commit — existence does not require
  history.
- `git log --all` covers reachable refs only; dangling/unreachable commits, reflog-only states,
  stashes, or refs outside the enumerable set would not appear. A previously committed-then-discarded
  version could therefore leave the command empty.
- The empty log is equally explained by the simplest hypothesis: the file was created untracked at
  14:00:21.567Z, after the source's own creation.

Correct phrasing: "no reachable committed version of this path was found at capture; the file exists
today as an untracked working-tree file." The source's inference should be read as **unsupported**, not
as a demonstrated fact.

---

## 8. Classification of every §1–§3 statement in the assigned source

| Source line(s) | Statement | Class |
|---|---|---|
| `:1` | Title says "BLOCKED (source document missing)" | **Historically accurate at 13:54:14Z; now false** — the source document exists from 14:00:21.567Z |
| `:3` | Task = verify claims in fix2 | **Accurate as a record of the assignment**; the target now exists |
| `:9` | "does not exist, so there are no claims to verify" | **True-then / false-now** (stale history); "no claims to verify" no longer holds |
| `:15` | `cat` → `No such file or directory` | **True-then (consistent with birth times); currently false; not reconstructable** |
| `:16` | `find` → only three documents | **True-then (three docs predate the source); currently 9; not reconstructable** |
| `:17` | `git log --all` → no commits; parenthetical "never existed in any branch or history" | **Observation still true; parenthetical inference unsupported** (see §7) |
| `:18` | `grep -rln` → no references | **True only as a pre-write run** (the source's own text matches the needle); **currently 11 matches**; not reconstructable |
| `:19` | `ls plans/archive \| grep -i p5-c8` → nothing | **Still true and reproducible** |
| `:21–24` | Nearest documents: three names + descriptions | **Verified accurate** |
| `:26–30` | Options 1–3 | **Premises verified**; option 2 now answered by the target's creation at 14:00:21.567Z |
| `:32–36` | File list: only itself, "created" | **Verified accurate** |

Nothing in §§1–3 is fabricated; the problem is temporal drift after 14:00:21.567Z plus the
one unsupported historical inference at `:17`.

---

## 9. Relationship to the superseded report and to `fix2`

- `plans/work-p5-c8-status-facts-s26.md` (sha `00603380…`, 105 lines) audited
  `work-p5-c8-status-fix2-s25.md` §§0–9. Its manifest re-hash, native `.so` check, script-range and
  test-count results concern fix2's claims, not the assigned source's §§1–3. They are **not**
  re-adjudicated, adopted or contradicted here; a fix2 audit would be a separately scoped task.
- The earlier report's framing was internally inconsistent with the assigned scope (fix2 audit vs. a
  source that reports fix2 missing). This revision resolves that by (a) naming the assigned source
  explicitly, (b) treating the absence as chronology, and (c) separating committed-history absence from
  working-tree existence.
- `fix2` metadata used above (identity only, not content review): 11,252 B / 198 lines / sha
  `e7c42245f8d95ddc45b0714e5d07f98ed4329c5741ba536fe75ac3f4c0af221a` / MD5 `7916c829…` / untracked /
  birth = mtime 14:00:21.567Z.

---

## 10. Scope and method

- Read-only commands: `cat`, `stat -c '%w %y %s %a'`, `wc -l -c`, `sha256sum`, `md5sum`, `find`,
  `grep -rln`, `ls plans/archive`, `git log --all --oneline -- <path>`, `git grep … HEAD -- .`,
  `git status --porcelain -- <paths>`, `git rev-parse --short HEAD`, `git branch --show-current`,
  plus line/byte extraction with `.venv/bin/python`. One `wc -l` on the source and a `sed -n` of
  `status-verify-s26:1–30` / `review-work-p5-c8-status-s25:1–16` supplied the description checks.
- Scope is the live worktree at HEAD `e1b9066`; no external archives or backups consulted.
- **No** reproduction of the 13:54Z `cat`/`find`/`grep` outputs is claimed; §3 reports today's outputs
  of the same commands and labels them as current.
- No `pytest`, no `cargo`, no build, no benchmark, no network call; no evidence or snapshot file was
  re-hashed or executed.

## 11. Read-only statement

Only `plans/work-p5-c8-status-facts-fix-s26.md` was written. No source, evidence, plan, review or INDEX
file was edited; no Git-mutating command was run; all files named above were read only.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T16:19:56Z; birth/mtime values are filesystem capture-time
facts, and the 13:54Z check outputs remain unreconstructed by design.*