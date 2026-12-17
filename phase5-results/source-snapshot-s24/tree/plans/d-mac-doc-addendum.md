# D-Mac review follow-up — documentation addendum for `postfix-preflight-mac.txt`

- **Author:** P-series worker (documentation-only follow-up to D-Mac)
- **Supervisor follow-up to:** `plans/review-verification-d-c.md` (independent verification review of actions C and D, R-now1; reviewer Claude Sonnet 5.5, 2026-12-11 ~12:12Z)
- **Verdict addressed:** D (Mac) `postfix-preflight-mac.txt` = **CHANGES_REQUESTED** (documentation fixes only; reviewer states none require a re-run). C and A37 = PASS (A37's three non-blocking notes are out of scope here beyond note 1, which is the wording template for fix 5).
- **This file changes nothing.** The evidence file `.cao-tasks/20261205-phase0-resume/postfix-preflight-mac.txt` (7,826 B, 133 lines, mtime 11 Dec 16:51 IST) is **not** to be edited, per the task instruction. Every "replacement" below is reference text the supervisor (or an authorized operator) may apply to the artifact and the runbook later. Nothing here lifts the E6 hold; D-001 (`decisions.md` L6–L18) still awaits a USER ruling (option (a) accept run 2 with `LC_ALL=C`; option (b) re-verify without the locale change). This addendum does not make that ruling.
- **Line numbers** mean lines of `postfix-preflight-mac.txt` unless stated otherwise.

## 1. Ground truth (re-verified for this pass)

- **Run 1** — launched 2026-12-11T11:13:52Z; rc 1 at BOX 3.1(c). Failure line:
  `FAIL: unexpected ext/ entries: memdio_rs_native memdio_rs-0.1.0.dist-info` (quoted in the
  capture's NOTE, L36–L37). Cause: the macOS host locale's `sort` collation ordered
  `memdio_rs_native` before `memdio_rs-0.1.0.dist-info` (underscore sorts before hyphen under
  host collation), tripping the byte-exact comparison against the literal expected string
  `"memdio_rs-0.1.0.dist-info memdio_rs_native "` (`e5-preflight-runbook.md` L319; the A37
  twin at L574). The extracted ext/ **content set was exactly correct**; the failure was
  collation, not content. Run 1 stopped at 3.1(c): the script is first-FAIL-stop
  (`set -euo pipefail` plus explicit `exit 1` on every FAIL; runbook L237–L241 prose, L429–430),
  so boxes 3.2–3.7 never ran in run 1, and 3.0, 3.1(a), 3.1(b) must have passed to reach 3.1(c).
- **Run 2** — launched 2026-12-11T11:18:52Z, finished 2026-12-11T11:20:42Z, launcher rc 0;
  `PREFLIGHT MAC: ALL BOXES GREEN (3.0-3.7)` (L133), 0 `FAIL` lines, 18/18 `ok md5`
  (L61–L78), `32 passed, 2 warnings in 2.68s` (L132). The raw transcript in the artifact
  (L53, banner "verbatim on-host output, run 2") is **run 2's output only**; the pip upgrade
  notices at L57–L58 prove the box 3.0 of that run executed into the shared venv.
- **The only behavioral difference between the two runs** is one token in one pipeline:
  box 3.1(c)'s bare `sort` became `LC_ALL=C sort`. The comparison stays byte-exact against
  the same expected string, so **check strength is unchanged**; workspace `/tmp/e5mac` was
  removed and re-created fresh before run 2 (capture NOTE, L39–42). This is reviewer finding
  10, which reproduced the failure on the local machine (`LANG=en_IN.UTF-8`).
- **Which numbers are verdict-bearing:** everything in the transcript (L53–L133) — the 18 md5
  rows, the two `ok sha256` wheel lines (L79–L80), `.so` size 673432 B (L81), 77 undefined
  `Py` symbols (L89 region), the parity rows, pytest 32 passed — belongs to run 2. Run 1
  contributed exactly two facts to this file: the rc-1 launch line (L4) and the single quoted
  FAIL line (L36–L37). Nothing in the transcript may be read as run-1 evidence.
- **Script-deviation state today:** the frozen runbook still ships the bare `sort` at
  `e5-preflight-runbook.md` L318 (Mac leg §4.2; A37 leg §5.2 at L573). Neither the as-run
  `/tmp/e5inbox/preflight-mac.sh` nor `/tmp/e5inbox/launcher-mac.sh` is archived anywhere in
  the repo. The as-run command exists only as prose (capture L48–L51), with one deviation
  from prose to runbook path: runbook §4.2 says save as `/tmp/e5stage/preflight-mac.sh`
  (L235), the transfer step copies `e5stage → e5inbox` (runbook §4.1 L220–L222; §4.3 L437),
  and the capture records the on-host copy at `/tmp/e5inbox/preflight-mac.sh` (L50). The §4.3
  pull command (L441) pulls `/tmp/e5inbox/postfix-preflight-mac.txt` — this artifact.
- **Runbook map used below:** §4.1 = transfer; §4.2 = Mac host preflight script (boxes 3.0–3.7,
  heredoc L236–L429); §4.3 = launch/poll/pull; §3 = operator-side staging (Gate 1, 18/18 md5
  L146; Gate 2, "3/3" SHA256 over staging set L175); §5.x = the A37 twins.

## 2. What must be stated (canonical run 1 vs run 2 text)

The following block is the required addition. It must state, in one place: (i) run 1's
failure location and cause, (ii) why run 1's evidence is exactly two quoted lines, (iii) that
run 2 is the authoritative record and the only thing the transcript contains, (iv) the
complete deviation between the two runs' scripts, and (v) the self-checking property that
makes the deviation verifiable from the capture alone.

**Suggested wording (verbatim, drop-in):**

> **RUN HISTORY AND AUTHORITATIVENESS (run 1 vs run 2).** Run 1 (2026-12-11T11:13:52Z)
> exited **rc 1** at BOX 3.1(c): `FAIL: unexpected ext/ entries: memdio_rs_native
> memdio_rs-0.1.0.dist-info`. Root cause: the host locale's `sort` collation (reviewer finding 10 reproduced the identical failure string locally under `LANG=en_IN.UTF-8` - a UTF-8 locale; C order sorts the hyphen entry first) ordered `memdio_rs_native` before `memdio_rs-0.1.0.dist-info`, tripping the
> byte-exact set comparison against the literal expected string
> `"memdio_rs-0.1.0.dist-info memdio_rs_native "`. The extracted ext/ **content set was
> exactly correct**; the failure was collation of the comparison, not content.
>
> **Run 1's evidence in this file is exactly two quoted fragments and nothing else:** the
> launch/rc line (L4) and the single FAIL line (this block's preceding sentence, quoted from
> the rc-1 output). No run-1 transcript file or rc file was not retained: the re-launch re-ran the capture process into the same fixed on-host path (runbook §4.3 pull target), i.e. it overwrote `/tmp/e5inbox/preflight-mac.txt` and `.rc`; run-1 raw output is unrecoverable.
> That fact is stated here so a sibling reviewer does not hunt for a file that does not
> exist. What run 1's facts *do* pin down: first-FAIL-stop semantics
> (`set -euo pipefail`; every FAIL emits and exits 1; runbook §4.2 L238–L241) make the pair
> "rc 1 + one FAIL line from 3.1(c)" the **complete** run-1 record — an rc-exit
> immediately after 3.1(c) is impossible unless 3.0, 3.1(a), 3.1(b) passed and 3.2–3.7 did
> not run. So the claim "run 1 failed at 3.1(c) and not elsewhere" is stated, not merely
> asserted.
>
> **Run 2 is authoritative.** Everything in the raw transcript below (L53–L133: the 18
> md5 rows, the 2 `ok sha256` wheel lines, `.so` 673432 B, 77 undefined `Py` symbols,
> parity, pytest 32 passed 2 warnings, the GREEN marker L133) is run-2 output and alone
> supports the header's VERDICT, 18-row gate and Other-gates lines. No run-2 number is
> shared with run 1.
>
> **The only difference between the two runs** is one token in one pipeline: in box 3.1(c),
> `sort` → `LC_ALL=C sort` (`LC_ALL=C` pins byte/C collation; the expected string and the
> comparison stay byte-identical, so **check strength is unchanged**). Workspace
> `/tmp/e5mac` was removed and re-created fresh before run 2; no other line changed.
> Re-running the whole script (not patching the check in place) was forced by the script's
> own design: 3.1(c) is unreachable without re-running boxes 3.0–3.1(b) (first-FAIL-stop),
> and box 3.0 refuses a pre-existing workspace (`[ ! -e "$WORK" ] || fail`, runbook L259
> region), so isolating the locale fix touched no other check.
>
> **Self-check:** the 3.1(c) line prints the observed entry order, so two top-level
> directories in C-vs-host collation order are distinguishable from the capture alone —
> the quoted run-1 string (underscore entry first) proves run 1 used the frozen script's
> bare `sort`, and the run-2 `ok ext content discipline` line proves run 2 saw C order.
> The as-run script itself was **not archived**; this one-token diff is the authoritative
> deviation record (see the AS-RUN DEVIATION note in the runbook §4.2 prologue).
>
> **Status for downstream work:** run 1 is a recorded, explained deviation — not evidence
> against the build, and not an independent green. All E5 status and the E6 baseline rest on
> run 2. The D-001 ruling (decision (a) vs (b)) applies to run 2 specifically; see
> `plans/review-e6-runbook.md` and `plans/e6-locale-ruling-analysis.md`.

**Supporting one-liner** (for the checklist "what counts" row, mirrors fix 5):

> Count only what the cited run actually executed: run 1 = rc 1 at 3.1(c) (L4) plus the one
> quoted FAIL line (L36–L37); run 2 = the full raw transcript (L53–L133). Header VERDICT /
> 18-row / Other-gates lines are run-2 facts.

## 3. Fix-by-fix disposition (reviewer's 5 required fixes, in its order)

### Fix 1 — "Corrupted host line" → **STATUS: STALE (review-side artifact; no change to the evidence file)**

The on-disk bytes of L2 (re-verified for this pass) read:

```
# Host: qoneqts-mac-mini (qoneqttesting@100.109.161.3, macOS arm64, Python 3.12.13 venv
```

The file already carries the stable alias **and** the Tailscale address in full. The
`[PHONE_1]` placeholder occurs exactly once in the whole tree — inside the review itself
(`plans/review-verification-d-c.md` L110). A redaction filter mangled the host ident between
the artifact and the reviewer's read (the trailing `.3` survived because the filter treated
the leading octets of the dotted quad as a phone-like token), not the artifact. The host is
identifiable from the file as written; there is nothing to restore in evidence.
**Canonical host ident** (use if the line is ever rewritten, or for any future artifact):
- Tailscale name: `qoneqts-mac-mini` (`target-preflight-result.md` L36, L46)
- Local name / user / address: `Qoneqts-Mac-mini.local`, `qoneqttesting`, `100.109.161.3`
  (`benchmark-refresh-result.md` L80; `benchmark-result.md` L48; `phase0-resume-plan.md` L12)
- `100.109.161.3` sits in the Tailscale CGNAT space (100.64.0.0/10) — consistent with the
  redaction mechanism above.
Recommendation to the supervisor: close fix 1 in the review reply by quoting the on-disk
bytes (above) — no edit, no re-review gap, and no reason to touch a PASS-adjacent artifact
for nothing.

### Fix 2 — "Executed script not reproducible from the repo" → **resolved by recording the one-line diff; archiving the script optional**

- **Where:** runbook §4.2 prologue (insert after `set -euo pipefail`, before BOX 3.0);
  mirrored as a checklist bullet under §4.1 of the runbook (transfer — "before launching,
  diff the staged script against this section and note deviations in the capture NOTE").
- **Suggested wording (runbook §4.2 prologue, verbatim):**
  > **AS-RUN DEVIATION ledger (action D, 2026-12-11).** As-run script = this section +
  > **exactly one token**: box 3.1(c), `sort` → `LC_ALL=C sort`. No other line differed.
  > The on-host copy at `/tmp/e5inbox/preflight-mac.sh` (scp'd from this section's staging
  > copy `/tmp/e5stage/preflight-mac.sh`) was **not archived** before workspace teardown;
  > this one-token diff, cited verbatim in the capture's RUN HISTORY block, is the
  > authoritative deviation record. Any future run: archive the staged script into the
  > capture (copy it into `/tmp/e5inbox/` and pull it alongside the transcript) so the
  > as-run text itself, not a diff, is on record.
- **Why the diff is verifiable without the script:** see the **Self-check** paragraph in the
  §2 block. The 3.1(c) line runs `tops=$(find … | sort | …)` then compares against the
  literal C-order string; the failure string it prints *is the observed collation order*, so
  the capture alone distinguishes the frozen script (bare `sort`, run 1) from the as-run
  variant (`LC_ALL=C sort`, run 2).
- **Forward closure for future runs:** `plans/phase0-risk-register.md` L64 already proposes
  fixing the runbook to use `LC_ALL=C` for all set/string comparisons in box 3.1. When the
  runbook is next (re-)frozen, land that edit **and** re-freeze the runbook's own sha256 in
  the same pass so "frozen runbook" and "as-run script" stop diverging by token. The §4.2
  path-text should be tightened in the same pass: L235 says save to `/tmp/e5stage/preflight-
  mac.sh` while §4.3 runs the `/tmp/e5inbox` copy — say both in one place (this is a prose
  inconsistency, not a behavioral one; the freeze gate hashes the runbook text, not paths).

### Fix 3 — "Run 1 evidence is narrative only" → **resolved by stating non-retention + the first-FAIL-stop completeness argument**

- **Where:** the RUN HISTORY AND AUTHORITATIVENESS block (§2), third and fourth paragraphs —
  two of its six assertions exist only to close this finding.
- **What it must state (already in the §2 block, verbatim):**
  1. "No run-1 transcript file or rc file was retained: the re-launch re-ran the capture process on the same single output path and overwrote it
     `/tmp/e5inbox/preflight-mac.txt` and `.rc`, so run-1 raw output is unrecoverable." —
     i.e. the reviewer's second alternative ("state it was not retained") is chosen, and the
     reason (run-2 pull overwrote the same filename, per §4.3 L441) is stated so the
     non-retention is intentional practice (each run's capture file is overwritten by the
     next run against the same host before pull) rather than an oversight the next run will
     repeat but now with an archived-script obligation (fix 2's last sentence).
  2. "rc 1 + one FAIL line from 3.1(c) is the **complete** run-1 record" — backed by
     first-FAIL-stop (`set -euo pipefail` + explicit `exit 1`) at runbook L237–L241. A
     sibling reviewer offline can check: rc 1 with the sole FAIL string emitted at 3.1(c)
     implies 3.0/3.1(a)/3.1(b) passed (execution reached 3.1(c)) and 3.2–3.7 never ran
     (execution stopped). The claim "run 1 failed at 3.1(c) **and not elsewhere**" is thus
     derivable from the two quoted lines + the script's control flow, which the review found
     correct (its "Could not verify" list omits anything about reachability). Combined with
     review finding 10's local reproduction (same failure string on the same collation), the
     offline picture is: correct location, correct cause, correct set of unaffected boxes.
- **Residual (honest, state it):** the quote at L36–L37 was transcribed by the operator
  from terminal output while constructing the NOTE/L4 header lines, not machine-copied from
  a file; if the USER ever rules (b) and a re-verification runs, capture run-N transcripts
  to *new* filenames (e.g. per-attempt suffix) so this class of finding cannot recur.

### Fix 4 — "Imprecise: `~/memdio` untouched" → **reword to "git checkout untouched; venv shared and mutably read"**

- **Where:** capture header continuation L3 (reword); runbook L54 note (tighten); checklist
  bullet under the host line in `e5-preflight-checklist-draft.md` §3.1.
- **Suggested wording (capture L3 replacement, verbatim):**
  > `#       /Users/qoneqttesting/memdio/.venv/bin/python; the git checkout
  > #       ~/memdio (branch pref_v3_rebased) was read-only — no source, branch or
  > #       working-tree edit — but the shared venv under it (same path) is the script's
  > #       sqliteai-vector pytest into it (idempotent: pip keeps already-satisfied
  > #       versions), so the venv's package set is mutable shared state; the pip upgrade
  > #       notice at L57-L58 shows box 3.0 of run 2 reached it.
- **Suggested wording (runbook L54 note, replacing "Never touch ~/memdio on the Mac Mini"):**
  > Never **edit** ~/memdio's git checkout (branch pref_v3_rebased): boxes 3.1-3.7 read only a
  > fresh $WORK=/tmp/e5mac staging copy. The one place under ~/memdio that this script
  > **mutates by design** is the venv (same directory tree): "$PY" -m pip install ... in
  > box 3.0 (idempotent; pip keeps already-satisfied versions). Record the venv install
  > count in the capture NOTE ("box 3.0 installed 0 new packages" is a complete statement).
- **Accuracy bound (keep this sentence in the runbook change so the claim cannot be over-read):**
  "read-only" is asserted at the *script* level. fastembed and peers download model checkpoints
  into a **home-level cache outside ~/memdio** on a cold fetch (runbook 4.3: preflight time
  includes "first fastembed model fetch"). Those caches were warm for this capture (run 1's
  box 3.0 returned deps ok inside its run window (L4 launch 11:13:52Z); run 2 printed a no-op pip upgrade notice only),
  so the runs populated neither the checkout nor new home-cache content - but the defensible
  statement is the narrow one: git checkout untouched; venv shared and mutably read.

### Fix 5 - "Gate-count wording: 3/3 wheel sha256" -> **reword to on-host 2/2 + transfer-staged 3/3**
- **Where:** capture L8 only (the "18-row gate" header line). The L42 line in the NOTE
  ("Run 2: 18/18 + 3/3 + GREEN, rc 0") and the Commands block L43-L45 (staging, "wheels 3/3")
  stay: they are staging-scoped and label themselves as such, matching runbook 3 Gate 2
  (L175), which counts tarball + native + pure wheel = 3 at staging. Only L8 is imprecise:
  it couples "3/3 wheel sha256" to "(raw transcript below)", yet the transcript (L79-L80)
  holds exactly 2 ok sha256 lines.
- **Suggested wording (capture L8 replacement, verbatim - same shape as the A37 note 1 ask):**
  > # 18-row gate: 18/18 ok md5 + 2/2 on-host wheel sha256 (L79-L80); staging set was 3/3
  > # (tarball + 2 wheels, verified pre-transfer; tarball
  > # b5e5dfcfa0002cd34509a89bb7fd9458df685a26c70ea0f328eb57224d4cd364 verified
  > # on-host after transfer per Commands block below). Raw transcript below = run 2.
- **Twin obligation (goes in the review reply, not any file):** postfix-preflight-a37.txt L6
  carries the same phrase under a PASS verdict with non-blocking note 1. That artifact is not
  touched in this pass; the very next time either twin's header is touched for any reason,
  apply the identical sentence to A37's L6 so the two twins cannot drift apart.
- **What stays (do not over-correct):** runbook 3 Gate 2 "3/3" (staging set - true); capture
  L42 and L43-L45 staging-scoped "3/3" (label their scope - true). The single imprecision was
  a staging-era count presented as a same-run transcript count.

## 4. Where this text lives - placement map (runbook / checklist)

No standalone "checklist" document gates these runs; the checklist text lives in (a)
e5-preflight-runbook.md - 4.2 (Mac host preflight script) prologue and 4.3 (operator
launch/poll/pull) - and (b) e5-preflight-checklist-draft.md, section 3.1 "Workspace &
provenance", the section covering on-host boxes 3.0-3.1 and therefore the right home for
locale and venv-state bullets. Five edit sites, all documentation-only; none touches the
PASS artifacts (C, A37) or the frozen hash values:

1. .cao-tasks/20261205-phase0-resume/postfix-preflight-mac.txt (this task's target
   artifact; edits permitted as part of the CHANGES_REQUESTED follow-up):
   - insert the full RUN HISTORY AND AUTHORITATIVENESS block (this file, section 2)
     after L42 and before L43 (i.e., immediately after the NOTE, before the Commands line);
   - replace L3 per fix 4; replace L8 per fix 5;
   - leave the NOTE (L35-L42) and the raw transcript (L53+) byte-identical.
2. e5-preflight-runbook.md, 4.2 prologue (after set -euo pipefail, before BOX 3.0):
   the AS-RUN DEVIATION ledger from fix 2 (one-token diff + future archive mandate).
3. e5-preflight-runbook.md L54 note: the narrowed "git checkout untouched / venv shared
   and mutably read" wording from fix 4, replacing "Never touch ~/memdio".
4. e5-preflight-runbook.md, 4.3 (pull-time operator step): one new bullet - "before
   teardown, cp the staged script next to the capture and pull it too, so the as-run text,
   not a diff, is archived" - closing fix 2 for future runs. Same pass should land the
   phase0-risk-register.md L64 proposal (LC_ALL=C on every BOX 3.1 set/string comparison,
   Mac leg L318 and A37 leg L573) together with whatever re-freeze shas the runbook
   refresh requires, so the frozen text and the as-run text stop diverging.
5. e5-preflight-checklist-draft.md, section 3.1: one bullet - "box 3.1(c) string
   comparisons run under LC_ALL=C (or the host is already C/POSIX); record the as-run
   script or its one-token diff with the capture; state ~/memdio untouched as 'git
   checkout only, venv shared'".

File this addendum itself stays in plans/ as the single source of the suggested wording;
when the edits above land, plans/review-verification-d-c.md gets a one-line follow-up
pointer to this file (no re-review of numbers needed).

## 5. What the reviewer asked that is now stale, moot, or no longer actionable as filed

1. **Fix 1 ("Restored host ... header") - STALE as filed.** The on-disk bytes (re-verified
   in this pass) already read: qoneqttesting@100.109.161.3, alias qoneqts-mac-mini alongside
   it. There is nothing to restore in the artifact: the [PHONE_1] the reviewer quoted is a
   redaction artifact between the file and the review, and it appears exactly once in the
   tree - at the review's own L110. Stale-action consequence: close by citing the on-disk
   bytes, and optionally audit whatever transfer/redaction step produced that reading.
2. **Fix 2 part b (archive scripts pre-teardown) - now closed by the diff ledger, not stale as an open ask.** The
   scripts e5inbox/preflight-mac.sh and launcher-mac.sh live on the Mac Mini in /tmp and the
   runbook 4.3 teardown (runbook L748-L750 region) already ran; no remote re-fetch is
   permitted in this pass (E6 hold + no remote access). The same reproducible value is
   delivered by the one-token diff ledger (fix 2) plus the self-check paragraph of section 2,
   so asking for a second independent archive artifact on top of the diff is redundant for
   this run. Keep the future archive obligation (section 4, item 4).
3. **Fix 3 alternative b ("state that we did not retain it")  - now closed, not stale as an open ask.** Already
   executed in section 2 paragraph 2 ("no raw transcript for run 1 or the rc file was
   retained ... not recoverable"). No further action; the completeness argument (first-FAIL
   stop + L4 + the quoted FAIL at L36-L37) is the offline ceiling and it holds.
4. **Fix 5 ("the tarball hash ... is not in the transcript") - still valid; no rewrite
   needed.** Taken up by the L8 rewording; nothing to withdraw.
5. **A37 notes remain valid** (note 1 wording, note 2 locale capture, note 3 xattr
   noise) - none of them have been stale; they are on a separate artifact that is
   PASS and untouched in this pass.
6. **Line-number audit:** the review cites Mac L2, L4-L6, L8, L36-L42, L43-L45, L46-L47,
   L48-L51, L57-L58, L79-L80, L132, L133 - all verified against on-disk bytes in this pass;
   every line that does not carry the artifacts themselves holds (the text in L2 holds;
   only the review's reading of it does not). No line-cite correction is required in the
   review.

## 6. Suggested review-reply text (one-liner per finding)

1. No change: artifact on disk already contains the full host identifier (bytes cited in
   section 5.1); treat the L110 quote in the review as an artifact of redaction, and close
   fix 1 by citation.
2. Closed by diff ledger + future archive obligation (section 3, fix 2; placement items
   2 and 4).
3. Closed by non-retention stated + first-FAIL-stop completeness argument (section 2;
   section 5.3).
4. Closed by the L3/L54 rewording (section 3, fix 4; placement items 1 and 3).
5. Closed by the L8 rewording (section 3, fix 5); A37 twin flagged for the next header
   touch.

Effect: once these documentation edits land, all of the CHANGES_REQUESTED findings are
addressed without re-running, and the baseline that E6 (phase1-gate-execution.md L41) relies
on is the revised header. This addendum does not lift the E6 hold and does not adjudicate
the D-001 ruling; it only keeps the documentation faithful to the record.

*-End of addendum. File on disk: plans/d-mac-doc-addendum.md. Written by this task; no
source, no artifacts, and no git state touched.*
