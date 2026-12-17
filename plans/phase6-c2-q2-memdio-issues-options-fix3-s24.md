# Q2 `memdio-issues.md` — options document, fix 3 (session 24)

**Task:** close every required change in `plans/review-phase6-c2-q2-memdio-issues-options-fix2-s24.md`
(CHANGES_REQUESTED) on top of `plans/phase6-c2-q2-memdio-issues-options-fix2-s24.md`, while retaining
the closures of `plans/review-phase6-c2-q2-memdio-issues-options-fix-s24.md` (CHANGES_REQUESTED).
**Mode:** READ-ONLY. No source, test, tracker or plan file was edited; no `git add`/`commit`/`push`/
`tag`, no move, no benchmark, no network. The only write is this document.
**Capture:** 2026-12-17T08:20:43Z–08:22:02Z, branch `phase5-parity` @
`64fae9be3e4e729893fcbe87dc66d3e42e71062e` (commit date 2026-12-16T13:25:25+00:00).
**Verdict of this document:** a **recommendation**, not a ruling. Q2 remains an **open user
decision**; nothing here authorises a move or a keep.

---

## 0. Review-change closure map

| Required change (fix2 review) | Closed in |
|---|---|
| 1. Do not present Q2 as decided; A is recommended; retain the decision/recording gate and outside-C2 ownership; supervisor acceptance does not authorise a move | **§5** (labels removed: A is *recommended*, Q2 **OPEN**), **§6** (gate), §0 note |
| 2. Replace the invalid link-check command; give exit semantics and real file scope; distinguish tracked Markdown from the wider tree; no unqualified “no links break” | **§3** (invalid pipeline reproduced with rc 2 and cause; four valid grep checks + parser over two scopes with rc; positive control) |
| 3. Refresh live counts with timestamps; keep 37 as historical capture only; separate matches from required edits | **§1** (38/15 working tree at 08:20:43Z; 33/14 index & HEAD; 37/15 labelled historical), **§2** (match footprint vs edit cost) |

Retained from the first review: CRC analysis (§4), options with consequences (§5), removal of the
stale “75” figure, reproducible counting incl. self-exclusion (§1), and the reference/impact split
(§2). Fix2's two withdrawn defects are quoted in §5.4 and §2.4 so the record shows what changed.

---

## 1. Live counts — time-stamped, and deliberately scope-labelled

`git grep` searches **files in the working tree for tracked paths**; it is **not** a HEAD-tree count.
That distinction is the reason the number moved, and it is stated in every row below.

| Scope | Command | Exit | Value | Captured |
|---|---|---:|---|---|
| working tree, tracked paths | `git grep -n memdio-issues \| wc -l` | 0 | **38 lines** | 2026-12-17T08:20:43Z (re-checked 08:22:02Z: 38) |
| working tree, tracked paths | `git grep -l memdio-issues \| wc -l` | 0 | **15 files** | same |
| working tree, Markdown only | `git grep -n memdio-issues -- '*.md' \| wc -l` | 0 | 38 | same |
| working tree, non-Markdown | `git grep -n memdio-issues -- ':!*.md' \| wc -l` | 0 | **0** | same |
| self-file exclusion | `git grep -n memdio-issues -- memdio-issues.md \| wc -l` | 0 | **0** (no self-match; exclusion is immaterial but run anyway) | same |
| index (staged) | `git grep --cached -n memdio-issues \| wc -l` | 0 | **33 lines / 14 files** | 08:22:02Z |
| HEAD tree | `git grep -n memdio-issues HEAD \| wc -l` | 0 | **33 lines / 14 files** | 08:22:02Z |
| whole working tree (all files, `.git` excluded) | `grep -rn memdio-issues --exclude-dir=.git . \| wc -l` | 0 | 866 lines / 213 files | 08:20:43Z |

**Why 38 ≠ 33, and why 37 was already stale.** `git status --porcelain` at 08:22:02Z shows
` M status.md` and ` M plans/phase6-execution-plan.md` (modified in this shared worktree by
concurrent work, not by this task). The 38th working-tree line is `status.md:989`, an 08:13Z
append-only status entry that names this file; it exists only in the working tree, not in the index
or HEAD. The earlier “37” in fix2 was a genuine capture at 08:12Z, one entry before that line.
Other recorded figures are snapshots at other times and scopes: s23 audit 35/15; disposition
`fix-s24` 36/15 at 04:33Z. **None of these is “current” or indefinitely reproducible** — each is a
capture-time measurement; the commands above are the reproduction recipe, not the number.

**Drift is expected and will continue.** `status.md` is append-only and every report that names
`memdio-issues` adds one line, so a later run will legitimately return 39, 40, … . The count must
always be quoted with its capture time and scope, e.g. “38 tracked working-tree lines / 15 files at
2026-12-17T08:20:43Z”, never as a standing fact.

**Reproduction block (exact, from the repository root):**

```bash
git grep -n memdio-issues | wc -l                          # working tree lines
git grep -l memdio-issues | wc -l                          # working tree files
git grep -n memdio-issues -- memdio-issues.md | wc -l      # self-match: 0
git grep --cached -n memdio-issues | wc -l                 # index lines (not HEAD)
git grep -n memdio-issues HEAD | wc -l                     # HEAD-tree lines
```

---

## 2. Reference footprint vs required update cost

A grep match is **not** a link and **not** an edit. The 38 working-tree lines split as follows
(per-file counts from `git grep -c memdio-issues` at 08:21Z; sum 38 / 15 files):

| Class | Files (line count) | Lines | Edits required under Option B? |
|---|---|---:|---|
| **Active operative instructions** | `plans/phase6-execution-plan.md` (7), `plans/phase6-docs-consolidation-plan.md` (5), `plans/phase6-consolidation-dryrun.md` (3), `plans/phase6-chunk-precheck.md` (3), `plans/phase6-docs-merge-map.md` (2) | **20** | **Yes** — the move would make these instructions name a root path that no longer exists; they must be superseded/updated by an owner outside C2 (§5.3, §6). |
| **Append-only status log** | `status.md` (5) | **5** | No rewrite. A *new* status note would be appended after a ruling; existing lines stay byte-exact. |
| **Historical / review records** | `plans/phase-plan-r3.md` (2), `plans/phase-plan-r4.md` (1), `plans/phase-plan-r5.md` (1), `plans/phase6-stale-claims-20261212.md` (2), `plans/review-phase6-consolidation-20261212.md` (2), `plans/review-phase-plan-r4-staleness-20261212.md` (2), `plans/review-r11-phase-plan-r3.md` (1), `plans/review-r12-phase-plan-r4.md` (1), `plans/review-phase6-chunk-precheck-20261212.md` (1) | **13** | **No** — historical docs are never rewritten (`plans/phase6-ops-docs.md` L101); they remain accurate as records of what was true when written. |
| **Total** | 15 files | 38 | — |

**So the update cost is not 38, not 15, and not 8.** It is **0 edits under Option A** (keep at root:
every mention stays accurate), and under Option B it is the `git mv` plus **20 active instruction
lines in 5 planning files**, with 5 log lines and 13 historical lines left untouched. The merge
map’s “update **8** refs in `plans/phase6-docs-consolidation-plan.md` L36, L151, L250, L409”
(`plans/phase6-docs-merge-map.md:48`) understates the inventory: it names four consolidation-plan
lines and arrives at “8” by a method it does not show, while the live count finds **20 active lines
across 5 files** (§2.4). Treat “8” as an unverified planning estimate, not an update budget.

**Fix2’s remaining defect, quoted and replaced:** fix2 §1 said the 37/15 figure was “the
reproducible reference figure for Q2” and that “a move would break no links” using the invalid
pipeline. Both statements are withdrawn: the number is a capture-time working-tree measurement (§1),
and the link claim is now made only for the scopes the checks actually cover (§3).

Two further facts bound this section:

- **Zero tracked Markdown link targets** to `memdio-issues` were found by every valid check in §3.
  That is a statement about *links*, not about prose mentions; the 20 active prose lines above would
  still be stale after a move.
- **C2’s allowed edit scope** does not include these plan files or `status.md`. Under Option B the
  move itself would sit with C2 only if the user’s ruling authorises it; recording the ruling and
  superseding the active instructions is **outside C2** (disposition `fix3` §3.3/§6).

---

## 3. Link check — invalid command replaced, scope stated

### 3.1 The invalid command and why it proves nothing

```
$ git grep -n 'GEMINI\|memdio-issues' | grep '\]\('
rc=2
```

GNU `grep` without `-E` is BRE. In BRE, `\(` **opens a group**, and the pattern has no closing `\)`,
so grep fails with “Unmatched ( or \(” and exits **2** (error) — not 1 (no match). Empty output with
rc 2 therefore says nothing about links. Recorded at 08:21:49Z.

### 3.2 Valid checks, with exit semantics

`grep` rc: **0** = at least one match, **1** = no match (clean here), **2** = error. All runs from
the repository root, 2026-12-17T08:21:36–08:21:49Z.

| # | Command (literal) | rc | Interpretation |
|---|---|---:|---|
| 3 | `git grep -n -F '](' -- '*.md' \| grep -F 'memdio-issues'` | **1** | no tracked Markdown line contains both an inline-link opener and the filename |
| 4 | `git grep -n -E '\]\([^)]*memdio-issues' -- '*.md'` | **1** | no tracked Markdown inline link whose target contains the filename |
| 5 | `git grep -n -E '^\s*\[[^]]+\]:\s*\S*memdio-issues' -- '*.md'` | **1** | no reference-style definition pointing at it |
| 6 | `git grep -n -E 'href="[^"]*memdio-issues' -- '*.md'` | **1** | no raw HTML `href` to it |
| 7 | `python3 /tmp/opencode/c2q2fix3/links.py` | **0** | parser: **0** inbound targets in both scopes (below) |

### 3.3 Parser check (both scopes) and its positive control

`/tmp/opencode/c2q2fix3/links.py` (read-only; source in the appendix) strips fenced code blocks and
inline code spans, then resolves inline links `[t](target)`, reference definitions `[id]: target`,
`href="…"` and `[[wiki]]` targets relative to the containing file and compares them with the
absolute path of `memdio-issues.md`. Exit **0** = check ran, zero inbound targets; **1** = at least
one target found; **2** = IO/usage error.

```
$ python3 /tmp/opencode/c2q2fix3/links.py
scope=tracked *.md (git ls-files) files=281 inbound_targets=0
scope=working-tree **/*.md (excl .git, node_modules, dot-dirs) files=2015 inbound_targets=0
target=/home/node/work/memdio/memdio-issues.md
links_exit=0
```

Positive control (proves the parser can see a link):

```
$ LINK_TARGET=decisions.md python3 /tmp/opencode/c2q2fix3/links.py
scope=tracked *.md (git ls-files) files=281 inbound_targets=1
  inline /home/node/work/memdio/plans/release-cut-workflow.md:67 -> ../decisions.md#L6
control2_rc=1
```

(`LINK_TARGET=README.md` returned 0 in both scopes, i.e. root docs do not link to `README.md`; the
`decisions.md` control supplies the positive signal.)

### 3.4 Scope qualification — what this does and does not prove

- **Tracked scope:** 281 tracked `*.md` files. **Working-tree scope:** 2,015 `*.md` files, which
  includes untracked plan drafts; it excludes `.git`, `node_modules` and dot-directories (so
  `.cao-tasks/` is **not** scanned).
- Covered: Markdown inline links, reference definitions, raw `href`, wiki links, in `*.md` only,
  with fenced/inline code ignored (so examples inside code blocks are not counted as links).
- **Not** covered: non-Markdown files (none contain the string — §1 “non-Markdown: 0”),
  generated HTML/site output, symlinks, external consumers of these docs, and any file outside the
  two scopes above.
- The repo’s own `scripts/check_relative_links.py` checks **outbound** relative links per file; it
  says nothing about inbound references, so it is not a substitute.
- **Accurate claim:** in these two scopes, no Markdown link (inline, reference-style, HTML `href`,
  wiki) resolves to `memdio-issues.md`. It is **not** a universal “no link anywhere can break”.
  Since the working-tree scope is broader than tracked and still returns zero, the narrow claim
  holds for all Markdown in the checkout, subject to the exclusions above.

---

## 4. CRC item — the open follow-up (retained)

`memdio-issues.md` is **376 B, 4 lines**, tracked and clean at HEAD, with one dated entry:

```
# memdio issues log
## 2026-12-11 (session 4)
- Worker `8de604c6` reported `memdio decode 35087515` (prior E6 review record) fails with a **CRC mismatch**. New records encode/decode fine (`275d5431`, `26646fe3`). Possible corruption in that one stored object; not reproduced by the supervisor. No secrets involved.
- Not a blocker; flagged for a future store-integrity check.
```

The mismatch concerns **one 376-byte-era stored object**, was **not reproduced** by the supervisor,
and is recorded as an **open** follow-up (“future store-integrity check”) with no closure line. It
is not absent from the audit — the disposition analyses cover it:

- `plans/phase6-c2-disposition-analysis-s23.md` §2.1–§2.3 (**L99–133**): live entry, open CRC
  follow-up; Option B’s archive precondition is that the item is genuinely closed.
- `plans/phase6-c2-disposition-analysis-fix-s24.md` §2.1–§2.3 (**L219–260**): same open item; close it
  before re-presenting Option B.
- `plans/phase6-c2-disposition-analysis-fix3-s24.md` §3.1–§3.3 (**L256–288**): current counts, open
  item, and the ordering rule — if the supervisor rules it closed, close it **in the log first**,
  then re-present Option B with evidence.

Fix1’s “CRC handling is not mentioned / absent” claim stays withdrawn.

---

## 5. Options, consequences, and a recommendation that is not a ruling

Live facts (2026-12-17, §1/§4): root file, tracked, clean at HEAD, 376 B, one dated entry, open CRC
follow-up, 0 inbound Markdown links, 20 active prose mentions in 5 planning files.

| Option | Consequences |
|---|---|
| **A — keep at root as the live issues log** | **Recommended.** Keeps the open CRC item discoverable in the root tracker; consistent with D-006, which archives **superseded** artifacts and this file is not superseded; no move, no link breakage, no stale active prose (0 edits); C2 needs no byte edit. Residual work: record the ruling and leave the open item visible. |
| **B — `git mv memdio-issues.md docs/history/`** | Files a **live** tracker as history and invites D-006 misapplication while the CRC item is open. Requires: (i) the CRC item genuinely closed or explicitly accepted by the user; (ii) the move itself, authorised by the ruling; (iii) supersession of **20 active instruction lines in 5 planning files** (not “8 refs”); (iv) an appended status note. Historical records stay byte-exact. |
| **C — consolidate into `backlog.md` / `decisions.md`** | Still has to dispose of the open CRC follow-up and the live log; no governing analysis selects it; not an authorised C2 edit on this record. Not recommended. |

### 5.1 Why A is recommended

The reason is the **content**: a 376-byte live tracker whose single entry carries an **open**
store-integrity follow-up that must stay discoverable. It is not superseded or static, so D-006
gives no basis to archive it; a move would fix **zero** links and create 20 stale instruction lines.
“Minimal disruption” is not the argument and is not relied on.

### 5.2 What this recommendation is not

It is **not** a decision, ruling, selection, approval or authorisation. **Q2 is an open user
decision**: `plans/phase6-execution-plan.md` §5 item 2 lists “`memdio-issues.md` keep-or-move: keep
at root as live tracker **or** move to `docs/history/`”; `plans/phase6-chunk-precheck.md:30` records
C2 as gated behind Q2; `plans/phase6-c2-disposition-analysis-fix3-s24.md` §6.3
(**L517–521**) states the analyses “recommend; Q1/Q2/Q5 remain user decisions”. Supervisor
acceptance of this document records a recommendation; it does **not** authorise a keep, a move, a
deletion, or any C2 edit of the tracker.

### 5.3 After the ruling (owner split, order matters)

- **Recording the ruling** is outside C2 and must precede execution.
- **Option A:** no C2 byte edit. The open CRC item stays as written; a status entry records the
  ruling. No active instruction is made false by keeping the file.
- **Option B:** close the CRC item in the log first if that is the ruling’s basis, then move; update
  the 20 active instruction lines in the 5 planning files (outside C2); append a status note;
  historical records stay untouched.
- **Either way:** this document does not execute, and does not claim the tracker is closed.

### 5.4 Fix2 language withdrawn

Fix2 §3 labelled Option A “**Selected**” and headed its paragraph “**Decision — keep at root**”.
Both labels are withdrawn: A is **recommended** only, and the decision/recording gate (§5.2, §6)
governs. The substantive rationale (live 376 B tracker, open CRC item, D-006, zero links, outside-C2
follow-ups) is unchanged and is retained.

---

## 6. Gate status

| Item | Status |
|---|---|
| Q2 (`memdio-issues.md` keep-or-move) | **OPEN — user decision.** Recommendation: A (keep at root). |
| C2 edits to `memdio-issues.md` | **None authorised.** No byte edit, move, or deletion was performed. |
| Recording the ruling | **Pending, outside C2.** |
| Active-instruction supersession (only if B) | **Pending, outside C2**; 20 lines / 5 files (§2). |
| CRC store-integrity follow-up | **Open** in the log; not a blocker; no closure recorded (§4). |
| Link check | **PASS for Markdown in the checkout** — 0 inbound targets in both scopes, exit 0, positive control exits 1 (§3). |

---

## 7. Read-only confirmation and non-claims

- Only this file was written. `memdio-issues.md` is unchanged (376 B, `git status --porcelain` empty
  for it); no source, plan or tracker edit; no Git-mutating command; no benchmark.
- `plans/phase6-execution-plan.md` and `status.md` show pre-existing worktree modifications made by
  concurrent work, not by this task; they are reported, not altered.
- Counts are capture-time working-tree measurements (§1). No claim is made about future counts,
  other machines, or moments without a recorded capture.
- The absence of inbound Markdown links is asserted only for the two scopes in §3.4, not universally.
- Nothing here rules on Q2, closes the CRC item, or authorises a move.

---

## Appendix — link-check parser source

`/tmp/opencode/c2q2fix3/links.py` (read-only; the target name is overridable with `LINK_TARGET` for
the positive control; abridged here for readability — the on-disk copy adds the IO-error path that
exits 2):

```python
#!/usr/bin/env python3
import os, re, subprocess, sys
from pathlib import Path

ROOT = Path(".").resolve()
TARGET = (ROOT / os.environ.get("LINK_TARGET", "memdio-issues.md")).resolve()

INLINE = re.compile(r"(?<!!)\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
REFDEF = re.compile(r"^\s{0,3}\[[^\]]+\]:\s*<?(\S+?)>?(?:\s+\".*\")?\s*$")
HREF   = re.compile(r"href\s*=\s*[\"']([^\"']+)[\"']")
WIKI   = re.compile(r"\[\[([^\]]+)\]\]")
CODE   = re.compile(r"`[^`]*`")

def strip_code(text):
    out, fence = [], None
    for line in text.splitlines():
        m = re.match(r"^\s{0,3}(`{3,}|~{3,})", line)
        if fence is None and m:
            fence = m.group(1)[0] * 3; out.append(""); continue
        if fence is not None:
            if line.strip().startswith(fence): fence = None
            out.append(""); continue
        out.append(CODE.sub("", line))
    return "\n".join(out)

def resolves_to_target(target, src_file):
    if target.startswith("#") or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target):
        return False
    try:
        p = (src_file.parent / target.split("#", 1)[0]).resolve()
    except OSError:
        return False
    return p == TARGET

def scan(files, label):
    hits = []
    for f in files:
        text = strip_code(Path(f).read_text(encoding="utf-8", errors="replace"))
        fp = Path(f)
        for n, line in enumerate(text.splitlines(), 1):
            for kind, rx in (("inline", INLINE), ("refdef", REFDEF), ("href", HREF)):
                for m in rx.finditer(line):
                    if resolves_to_target(m.group(1), fp):
                        hits.append((kind, f, n, m.group(1)))
            for m in WIKI.finditer(line):
                if m.group(1).strip() in ("memdio-issues", "memdio-issues.md"):
                    hits.append(("wiki", f, n, m.group(1)))
    print(f"scope={label} files={len(files)} inbound_targets={len(hits)}")
    for kind, f, n, t in hits:
        print(f"  {kind} {f}:{n} -> {t}")
    return hits

tracked = [p for p in subprocess.run(["git", "ls-files", "-z", "--", "*.md"],
           capture_output=True, text=True, check=True).stdout.split("\0") if p]
wt = sorted(str(p) for p in ROOT.rglob("*.md")
            if ".git" not in p.parts and "node_modules" not in p.parts
            and not any(part.startswith(".") for part in p.relative_to(ROOT).parts[:-1]))
h1 = scan(tracked, "tracked *.md (git ls-files)")
h2 = scan(wt, "working-tree **/*.md (excl .git, node_modules, dot-dirs)")
print(f"target={TARGET}")
sys.exit(0 if not (h1 or h2) else 1)
```

*Read-only options correction; recommendation only. Q2 remains a user decision.*
