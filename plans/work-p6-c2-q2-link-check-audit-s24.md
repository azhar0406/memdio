# P6 C2 Q2 — link-check audit (session 24)

**Date:** 2026-12-17 UTC · **Capture window:** `08:19:53Z`–`08:26Z` · **Branch/HEAD:**
`phase5-parity` @ `64fae9be3e4e729893fcbe87dc66d3e42e71062e`
**Mode:** READ-ONLY. This file is the only artifact written. No source, evidence, plan, or tracked
document was edited; no Git-mutating command, test, build, or benchmark was run.

**Inputs read**

| Input | Lines / size | Role |
|---|---:|---|
| `plans/phase6-c2-q2-memdio-issues-options-fix2-s24.md` | 123 lines / 7,737 B | document under audit; link-check step at `:52–59` and `:99–108` |
| `plans/review-phase6-c2-q2-memdio-issues-options-fix2-s24.md` | 13 lines | required change 2 (invalid link check) |
| `plans/phase6-c2-disposition-analysis-fix3-s24.md` §5.1 | — | existing valid target-aware scan (1,945 md, 0 hits) and repo-checker decomposition §5.2 |
| `plans/phase6-c2-disposition-analysis-fix-s24.md:69,417` | — | prior record that the `grep '\]\('` form fails under BRE |
| `plans/phase6-c2-q2-memdio-issues-recheck-s24.md` (quoted in `plans/review-p6-c2-q2-memdio-issues-recheck-s24.md:35`) | — | reproduces the invalid command as "0" |
| `plans/phase6-c2-disposition-analysis-s23.md:16,260` | — | origin of the pattern |

---

## 1. The link-check step as published

`plans/phase6-c2-q2-memdio-issues-options-fix2-s24.md:52–59`:

> - **Reference impact:** there are **0 Markdown link targets** to
>   `memdio-issues` (`git grep -n 'GEMINI\|memdio-issues' | grep '\]\('` → 0;
>   fix3 §5.1). A move would break no links. …

and `:99`:

> | **A — keep at root …** | **Selected.** … no move; 0 link targets; the 37 tracked mentions remain accurate; …

Two claims are being made: (a) a measured **0 Markdown link targets**, and (b) the unqualified
conclusion **“A move would break no links.”** Claim (a) is attributed to the pipeline
`git grep -n 'GEMINI\|memdio-issues' | grep '\]\('`; claim (b) is wider than anything that command
measures.

---

## 2. Broken logic, with reproduced evidence

### D1 — The second-stage regex is invalid and aborts; it never tests a line

In POSIX/GNU basic regular expressions `\(` opens a group and `\)` closes it. The published pattern
`'\]\('` has an unmatched group opener, so GNU grep 3.8 exits **2** before examining input:

```text
$ printf 'x ](memdio-issues.md)\n' | grep '\]\('
grep: Unmatched ( or \(
rc=2
```

The literal link text above — a genuine inline link — is therefore **not** matched by the published
pattern; the pattern cannot match anything. Reproduced at `2026-12-17T08:19:53Z` and again at
`08:22:03Z`.

### D2 — Pipeline exit status and output are misread as “zero”

`git grep` does find lines (83 tracked lines match `GEMINI\|memdio-issues` at this capture: 64 `GEMINI`, 38 `memdio-issues`, 19 lines containing both).
The failure happens in stage 2, and the pipeline's status is stage 2's:

```text
$ git grep -n 'GEMINI\|memdio-issues' | grep '\]\('
grep: Unmatched ( or \(
rc=2

$ git grep -n 'GEMINI\|memdio-issues' | grep '\]\(' | wc -l; echo st=${PIPESTATUS[*]}
0
grep: Unmatched ( or \(
st=141 2 0
```

The `0` is produced by `wc` counting zero stdout lines while grep errored; the three statuses show
`141` (git grep killed by SIGPIPE), `2` (grep error), `0` (wc). The pattern used by
`review-p6-c2-q2-memdio-issues-recheck-s24.md:35` (`… | grep '\]\(' | wc -l` → **0**) has exactly
this false-zero shape: a “reproduction” of an error, not of a measurement.

### D3 — Even with the group closed, the pattern matches the wrong text

The natural “fix” — appending `\)` to close the group, i.e. `grep '\]\([^)]*\)'` — still does not
search for `](`. Because `\(`/`\)` are group delimiters, the pattern means “a `]`, then any run of
non-`)` characters, then `)`”, i.e. `] … )` anywhere on the line. Reproduced at `08:20Z`:

```text
$ git grep -n 'GEMINI\|memdio-issues' | grep '\]\([^)]*\)'
plans/phase6-docs-consolidation-plan.md:150:- [ ] Decide on `GEMINI.md` (Option A: delete; …)
plans/phase6-docs-consolidation-plan.md:151:- [ ] Evaluate `memdio-issues.md` — consider move …
plans/phase6-docs-consolidation-plan.md:248:- [ ] **C1.4:** Decision from operator on `GEMINI.md`: delete OR banner …
plans/phase6-docs-consolidation-plan.md:249:- [ ] **C1.5:** If `GEMINI.md` is deleted, verify no references exist …
plans/phase6-docs-consolidation-plan.md:250:- [ ] **C1.6:** Evaluate `memdio-issues.md`: if static, move …
plans/phase6-docs-consolidation-plan.md:336:- [ ] **C5.1:** Verify root has only: README.md, … [GEMINI.md if retained], …
plans/phase6-docs-consolidation-plan.md:420:- [ ] Root contains exactly one agent pointer (`AGENTS.md`) OR two …
rc=0
```

Seven false positives, and **none of those lines contains `](`** (checked with
`grep -o -F ']('` → 0 on lines 150 and 336). They match only because `[ ]` supplies a `]` and a later
`)` ends the group. The filter is a line co-occurrence test, not link extraction.

### D4 — A line filter cannot decide link presence

Even a correct `](` filter only tests “this line contains a link-ish token”. It cannot:
- see **reference-style definitions** (`[x]: ./memdio-issues.md`) whose body is on a different line
  than the citation;
- see HTML anchors (`<a href="memdio-issues.md">`);
- see autolinks (`<memdio-issues.md>`);
- exclude links that point at a *different* target while the filename appears elsewhere in the line;
- ignore illustrative examples: without stripping fenced blocks and inline code spans, a naive
  parser reports today's 1 hit, which is this audit's own `href` example.

So the step never measured “link targets” in the first place.

### D5 — Scope is tracked Markdown only; the conclusion is not

`git grep` searches tracked files in the working tree: **281 `*.md` files** at this capture. The
working tree also holds **1,731 untracked `*.md` files** at that capture (1,392 of them inside the
`phase5-results/source-snapshot-*/tree/` copies) and all non-Markdown files. The document's “A move would break no links” is stated without that
boundary, so it is unqualified evidence. (At this capture the broader scan also finds zero — see §3 —
but that is a *new* measurement, not what the document published.)

### D6 — Case and encoding

Default `grep` is case-sensitive and does no percent-decoding, so `Memdio-Issues.md`,
`memdio%2Dissues.md`, or a path with an anchor/query would be missed. A case-insensitive scan at
this capture also returns zero, so today's result is unaffected — but the method is fragile and the
audit should say which form it tested.

### D7 — The document contradicts its own corpus

`plans/phase6-c2-disposition-analysis-fix3-s24.md` §5.1 already publishes a working target-aware
parser (1,945 Markdown files, inline + reference definitions, 0 hits), and
`plans/phase6-c2-disposition-analysis-fix-s24.md:69,417` already records that the `grep '\]\('` form
**fails under BRE**. The fix2 document cites “fix3 §5.1” as its source but reprints the known-broken
pipeline instead of the parser, so the review's change 2 reopened a defect that had already been
documented and fixed elsewhere.

---

## 3. Corrected commands and expected output

All commands below were executed from `/home/node/work/memdio` at `2026-12-17T08:19:53Z`–`08:26Z`
with GNU grep 3.8 and GNU bash 5.2.15. Exit-code semantics:
**1 = no match (claim supported) · 0 = match found (inspect it) · 2 = error (claim unsupported)**.

### C1 — Tracked Markdown inline links/images (the primary replacement)

```bash
git grep -nE '\]\([^)]*(memdio-issues|GEMINI)' -- '*.md'; echo "rc=$?"
```

Observed output (exactly):

```text
rc=1
```

No stdout. No tracked Markdown inline link or image destination contains either name.

### C2 — Tracked Markdown reference definitions

```bash
git grep -nE '^[[:space:]]{0,3}\[[^]]+\]:[[:space:]]*<?[^[:space:]>]*(memdio-issues|GEMINI)' -- '*.md'; echo "rc=$?"
```

Observed output: `rc=1` (no matches).

### C3 — Whole-working-tree Markdown inline links (tracked + untracked + snapshots)

```bash
grep -rnE '\]\([^)]*(memdio-issues|GEMINI)' --include='*.md' \
  --exclude-dir=.git --exclude-dir=target --exclude-dir=.venv --exclude-dir=.venv_d2test \
  --exclude-dir=node_modules --exclude-dir=.cao-tasks . ; echo "rc=$?"
```

Observed output at `08:20Z`, before this audit existed: `rc=1`, no stdout.

**Caveat, demonstrated live:** a raw text grep cannot tell a real link from a *command example*.
After this audit file was written it quotes the syntax itself (`:48`, `:190`), so rerunning C3 at
`08:24Z` returns **rc=0** with three matches — two are this file's fenced examples and one is
`plans/phase6-c2-q2-memdio-issues-options-fix3-s24.md:127`, which quotes the same command in its own
table. None is a link. That is why C6 (fence-stripped) is the authoritative measurement and why a
bare `grep` result must never be quoted without a scope statement.

### C4 — Working-tree reference definitions (same scope)

```bash
grep -rnE '^[[:space:]]{0,3}\[[^]]+\]:[[:space:]]*<?[^[:space:]>]*(memdio-issues|GEMINI)' --include='*.md' \
  --exclude-dir=.git --exclude-dir=target --exclude-dir=.venv --exclude-dir=.venv_d2test \
  --exclude-dir=node_modules --exclude-dir=.cao-tasks . ; echo "rc=$?"
```

Observed output: `rc=1`.

### C5 — Fixed-string fallback (no regex at all)

```bash
git grep -nF '](' -- '*.md' | grep -F 'memdio-issues'; echo "rc=$?"
```

Observed output: `rc=1`. This form cannot suffer the BRE defect; use it when a reviewer doubts the
escaping.

### C6 — Self-contained parser (reproducible count, not just an exit code)

Fenced code blocks and inline code spans **must be stripped**. A parser that does not strip them
counts illustrative examples as real links: at `08:26Z` the unstripped scan reported exactly **1**
hit — this audit's own D4 example `<a href="memdio-issues.md">`. The corrected parser below strips
both and returns 0.

```bash
cd /home/node/work/memdio
python3 - <<'PY'
import pathlib, re
targets = ['GEMINI.md', 'AGENTS.md', 'memdio-issues.md']
inline = re.compile(r'!?\[[^\]]*\]\(\s*<?([^)\s>]+)')
refdef = re.compile(r'^\s{0,3}\[[^\]]+\]:\s*<?([^\s>]+)', re.M)
href   = re.compile(r'href\s*=\s*["\']([^"\']+)["\']', re.I)
fence  = re.compile(r'^\s*(```+|~~~+)')
skip = {'.git', 'node_modules', 'target', 'dist', '.cao-tasks', '.venv', '.venv_d2test', '__pycache__'}

def live_text(txt):
    out = []; inblock = False
    for line in txt.splitlines():
        if fence.match(line):
            inblock = not inblock
            continue
        if not inblock:
            out.append(re.sub(r'`[^`]*`', '', line))
    return '\n'.join(out)

n = 0; hits = []; errors = []
for p in pathlib.Path('.').rglob('*.md'):
    if set(p.parts) & skip or any(x.startswith('.venv') for x in p.parts):
        continue
    n += 1
    try:
        txt = live_text(p.read_text(encoding='utf-8', errors='ignore'))
    except OSError as e:
        errors.append((str(p), str(e))); continue
    dests = [m.group(1) for m in inline.finditer(txt)]
    dests += [m.group(1) for m in refdef.finditer(txt)]
    dests += [m.group(1) for m in href.finditer(txt)]
    for d in dests:
        if any(t.lower() in d.lower() for t in targets):
            hits.append((str(p), d))
print(f'md_files={n} read_errors={len(errors)} target_hits={len(hits)}')
PY
```

Observed output at `2026-12-17T08:26Z`:

```text
md_files=2027 read_errors=0 target_hits=0
```

The file count rises while other tasks write `plans/*.md`, so 2,027 is a timestamped value; the
`target_hits=0` result is stable. At `08:21:42Z` the same method reported `md_files=2019`.

### C7 — Non-Markdown carriers

A byte scan of all non-Markdown files under 2 MB found **0** files containing both `](` and either
needle. If the document wants to say “no links in any file type”, state that this byte scan is what
supports it, not `git grep '\]\('`.

---

## 4. What the options document should print instead

Replace `:52–59` with a claim of this exact shape:

```bash
cd /home/node/work/memdio
git grep -nE '\]\([^)]*(memdio-issues|GEMINI)' -- '*.md'; echo "rc=$?"      # rc=1
grep -rnE '\]\([^)]*(memdio-issues|GEMINI)' --include='*.md' \
  --exclude-dir=.git --exclude-dir=target --exclude-dir=.venv --exclude-dir=node_modules . ; echo "rc=$?"  # rc=1
# expected rc=1 before any document quotes this syntax; otherwise use the fence-stripped §C6 parser
```

with a scope sentence such as:

> **0 Markdown link targets** (2026-12-17T08:20Z, fence-stripped parser §C6): no inline
> link/image destination, reference definition, or HTML `href` in any of the 2,027 `*.md` files in
> the working tree (tracked and untracked, `.git`/`target`/`.venv*`/`node_modules`/`.cao-tasks`
> excluded) contains `memdio-issues` or `GEMINI`; the parser reports `target_hits=0`. The raw grep
> forms exit 1 only before documents quote the syntax themselves — strip fenced code blocks and
> inline code spans before counting. A non-Markdown byte scan also found no carrier.
> This covers Markdown links and HTML `href` in `*.md`; it does not cover wiki-style links or a
> build step that constructs a link at render time. A move therefore rewrites no Markdown links, but
> the 38 tracked mention lines are unaffected by that result.

The final sentence matters: “no links” and “no mention edits required” are different claims
(38 tracked lines mention the file; 15 files). Link impact is nil; active-prose edits are a separate
outside-C2 item already listed at `:111–117`.

---

## 5. Live-count drift (supports review change 3)

| Figure | Command | Capture | Value |
|---|---|---|---:|
| Document's figure | `git grep -n memdio-issues \| wc -l` / `git grep -l … \| wc -l` | 08:12Z | 37 / 15 |
| Live now | same | `08:20:21Z` | **38 / 15** |
| New line | — | — | `status.md:989` (08:13 status entry recording the fix2 document) |

The added line is the 08:13 status entry for this very document, so 37 is a historical capture, not
a current value. The link result is unchanged (0 targets before and after). Publish the fresh
timestamped pair and keep 37 as history, per the review.

---

## 6. Verification log (read-only)

| # | Check | Command | Result |
|---:|---|---|---|
| 1 | Published pipeline exits 2 | `git grep … \| grep '\]\('` | `grep: Unmatched ( or \(`, rc 2 |
| 2 | Disjunction false zero | `… \| grep '\]\(' \| wc -l` | `0`, `PIPESTATUS=141 2 0` |
| 3 | Closed-group pattern false positives | `git grep … \| grep '\]\([^)]*\)'` | 7 matches, none containing `](` |
| 4 | Tracked inline links | C1 | `rc=1` |
| 5 | Tracked reference definitions | C2 | `rc=1` |
| 6 | Working-tree inline links | C3 | `rc=1` at 08:20Z (before this file); `rc=0` after, self-matches only |
| 7 | Working-tree reference definitions | C4 | `rc=1` |
| 8 | Fixed-string fallback | C5 | `rc=1` |
| 9 | Parser, fences stripped | C6 | `md_files=2027 read_errors=0 target_hits=0` |
| 9b | Same scan without fence stripping | C6 variant | `target_hits=1` — this audit's own D4 `href` example |
| 10 | Non-Markdown carriers | byte scan | 0 |
| 11 | `memdio-issues.md` facts | `wc -c -l`, `git ls-files --error-unmatch` | 4 lines / 376 B / tracked, clean |
| 12 | Case-insensitive variants | `git grep -niE`, worktree `grep -rniE` | rc 1 (none) |
| 13 | `GEMINI.md` on disk | `find . -name 'GEMINI.md'` | absent |
| 14 | Move destination occupied? | `ls docs/history/memdio-issues.md` | absent (no collision) |

No command above writes to the repository; the parser runs from stdin and creates no `__pycache__`.

---

## 7. Gaps and limits

1. **Zero Links ≠ zero edits.** The corrected evidence establishes no Markdown link rewrites; it
   does not reduce the 38 tracked prose mentions or the outside-C2 active-reference updates.
2. **Renderer scope.** Wiki-links (`[[memdio-issues]]`), `.mdx`, `.rst`, and generated HTML are not
   covered by the Markdown scans. A grep for `[[memdio-issues` was not run because no wiki-link
   convention exists in this repo; if one is introduced, re-scope.
3. **Snapshots inflate scope but not hits.** Most scanned files are untracked copies: 1,392 of the
   2,027 were snapshot-tree files at this capture. They are included to make the claim broad and
   they add no hits. The scanned total moves upward as other tasks write `plans/*.md` files, so
   treat 2,027 as a timestamped figure.
4. **Counts drift.** 38/15 and the Markdown file count are stamped `2026-12-17T08:20–08:26Z`; rerun
   before quoting.
5. **No repo-wide checker claim.** `scripts/check_relative_links.py` is separately red
   (`OK=528 WARN=0 FAIL=344`, rc=2) for unrelated archive/live reasons recorded in disposition fix3
   §5.2; nothing here changes that gate.

---

## 8. What this task did not do

It did not edit `plans/phase6-c2-q2-memdio-issues-options-fix2-s24.md` or any other document, did
not move or modify `memdio-issues.md`, did not run `git mv`, did not run the repo link checker, any
test, build, or benchmark, and did not run a Git-mutating command. The only write is this audit file.
