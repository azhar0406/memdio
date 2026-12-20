# PHASE6-C1-README-REF-INVENTORY-FIX2 — session 24 (2026-12-17)

**Task:** fix `plans/work-phase6-c1-readme-ref-inventory-s23.md` against all four required
changes in `plans/review-phase6-c1-readme-ref-inventory-s24.md` (CHANGES_REQUESTED), and
re-verify every claim against **live** `README.md`, ops documents, source files and the checker.
This file supersedes `plans/work-phase6-c1-readme-ref-inventory-fix-s24.md` (fix1) as the
current, freshly captured response; fix1 is retained as a historical record.

**Mode:** READ-ONLY. No source doc was edited, no file moved, no `git add`/`commit`/`mv` or other
git-mutating command was run in the workspace. Only this report file was written; all test scans
read the workspace and wrote scratch output under `/tmp/opencode` only.

**Capture:** 2026-12-17T08:07:25Z, branch `phase5-parity`, HEAD
`64fae9be3e4e729893fcbe87dc66d3e42e71062e`. All counts below are **capture-time** and drift as
concurrent agents write documents — the commands, not the numbers, are the authority.

**Status:** the executable/publication sections of the s23 file (§§6, 8) are **superseded by §§6
and 8 below and must not be copied or executed as written**. The absolute clean gate remains
open; this document is diagnostic/preparatory only and authorizes no execution, commit, or push.

---

## 0. Review item → resolution map

| review required change | where fixed here |
|---|---|
| 1 — complete, validated fail-closed preflight/rerun (full hashes, `${H[$f]}`, all-source/dest/dir/ownership validation before moves, real index/HEAD rename provenance, exact 4-file set incl. hidden, README guard nonzero on exist) | §6 (validated bash procedure, carried forward from fix1 with live re-verification) |
| 2 — authorized-publication path isolation (all nine old/new paths, exact-path commit, full index review, rename/deletion verification, no unrelated staged changes) | §8 (carried forward with live re-verification) |
| 3 — auditable reference counts/scope: exact commands, exclusions, timestamps, per-name/classified inventory, live targets vs examples/code vs snapshot copies, images/definitions/operational consumers, capture-time not universal, checker identity compare incl. kind/status, safe nonzero status under `set -e` | §2 (corrected scan + **fresh counts**), §5 (corrected checker baseline + **absolute-path normalization + all snapshot roots**) |
| 4 — root README L18–28 context: five perf claims L22–26, L28 disclaimer, two backticked paths, C2-owned not C1, plain paths not links; `docs/README.md` `../` links unambiguous and verified | §3, §4 |

---

## 1. Verified live facts (capture 2026-12-17T08:07:25Z)

### 1.1 Four source files — all exactly match fix1/§7 and review "Independently verified"

| file | lines | SHA-256 (full) | index blob | tracked / clean |
|---|---:|---|---|---|
| `docs/history/IMPLEMENTATION_PLAN.md` | 67 | `325c190d69c3d7da2b3c378a246b35df24aedd21080e0c2e606a136b5bfac343` | `405fb63e1465e06b28398e396d1fccae441f36e7` | yes / clean |
| `docs/history/MVP_PLAN.md` | 77 | `0f373caa7a106493fa759b26d51f15abfaaa7f1921962742f869cdf51556025b` | `10028c2bb0abb0328886395e802b813dc508148e` | yes / clean |
| `docs/history/memdio-complete-plan.md` | 1162 | `1990a375174b56be862914de52efdc633d76b3405687c238b29e829724dc951a` | `a02113c601adb44ceb3d56af00919046cb32dd61` | yes / clean |
| `docs/history/progress-checklist.md` | 89 | `83f0301e31b57404ea68a11f890331238cb92abf19be2ce6dc2a6aa1fb59d17c` | `a5b792a1103b248f2f371886defecdfc86fc1628` | yes / clean |

`docs/history/` top-level contains **exactly** these four files (no hidden entries); `docs/README.md`
and `docs/history/legacy-plans/` are **absent**; `docs/releases/phase0/` is present and clean;
`git status --porcelain -- docs/` and `git diff --cached --name-status -M -- docs/` are both empty.
The preflight exact-set guard (§6) therefore holds at this capture.

### 1.2 Root `README.md` L18–28 (verbatim; C2-owned — see §3.2)

- L18 `## Performance`; L20–21 table header/separator.
- Five performance claims at **L22–26**: Store `67ms¹`, Retrieve `15ms¹`, Word search (FTS5)
  `<1ms¹`, Semantic search `150ms¹`, MCP server cold start `127ms¹`.
- L28 disclaimer: "These are single-run measurements from development. Provenance (host, n, date)
  not found in the repo. For verified timing results with median+n statistics, see Phase 4 results
  (`phase4-results/mac2/results/`). For the four-cell cross-host composition (Mac Mini short/long +
  Agent37 short/long, with Agent37 non-decision grade), see `phase4-results/composed2/`."
- Both backticked paths exist on disk (`phase4-results/mac2/results/`, `phase4-results/composed2/`)
  but are **plain text, not Markdown links**; the checker does not validate them.

### 1.3 AGENTS/GEMINI

`AGENTS.md` and `GEMINI.md` are **absent** at repo root; `.gitignore:199–200` still lists them.
`docs/README.md` must not link either (Q1 is a separate C2/user item with zero pointers today).

---

## 2. Reference inventory — corrected scope and refreshed live baseline

### 2.1 Scope, exclusions, exact reproducible commands

Captured at 2026-12-17T08:07:25Z. Counts drift; rerun immediately before C1 execution.
**Exclusions (explicit):**

1. checker skip set: path parts `.git`, `.venv`, `.venv_d2test`, `node_modules`, `target`, `dist`,
   `.cao-tasks`, and any part starting `.venv`;
2. **both** untracked snapshot roots — `phase5-results/source-snapshot-s24/` **and**
   `phase5-results/source-snapshot-final-s24/` — plus any nested copies under them (both duplicate
   the live tree, including the four history sources, and are environment-sensitive);
   *(fix1 excluded only `source-snapshot-s24`; that is corrected here.)*
3. the C1 inventory governance files themselves (`plans/work-phase6-c1-readme-ref-inventory*`,
   `plans/review-phase6-c1-readme-ref-inventory*`, `plans/phase6-c1-readme-ref-inventory*`) so this
   report does not count itself.

```bash
cd "$(git rev-parse --show-toplevel)"
python3 - <<'PY'
import pathlib, collections, re
root = pathlib.Path('.')
names = ['IMPLEMENTATION_PLAN.md','MVP_PLAN.md','memdio-complete-plan.md','progress-checklist.md']
skip = {'.git','.venv','.venv_d2test','node_modules','target','dist','.cao-tasks'}
snap_roots = ('phase5-results/source-snapshot-s24',
              'phase5-results/source-snapshot-final-s24')
self_prefixes = ('plans/work-phase6-c1-readme-ref-inventory',
                 'plans/review-phase6-c1-readme-ref-inventory',
                 'plans/phase6-c1-readme-ref-inventory')
def skipped(p):
    return any(part in skip or part.startswith('.venv') for part in p.parts)
def is_snap(p):
    s = str(p)
    return any(s.startswith(r) for r in snap_roots)
mds = [p for p in root.rglob('*.md') if p.is_file() and not skipped(p)]
live   = [p for p in mds if not is_snap(p) and not str(p).startswith(self_prefixes)]
snapmd = [p for p in mds if is_snap(p)]
def mentions(sel):
    files=lines=inst=0; PL=collections.Counter(); PI=collections.Counter()
    PF=collections.defaultdict(set); rows=[]
    for p in sel:
        pl=collections.Counter(); pi=collections.Counter(); fl=0
        for line in p.read_text(encoding='utf-8',errors='ignore').splitlines():
            hit=False
            for n in names:
                c=line.count(n)
                if c: pl[n]+=1; pi[n]+=c; hit=True
            if hit: fl+=1
        if fl:
            files+=1; lines+=fl; inst+=sum(pi.values()); PL.update(pl); PI.update(pi)
            rows.append((str(p),fl,sum(pi.values()),dict(pi)))
            for n in pi: PF[n].add(str(p))
    return files,lines,inst,PL,PI,PF,rows
f,l,i,PL,PI,PF,rows = mentions(live)
print('LIVE files',f,'unique_lines',l,'instances',i)
for n in names: print(n,'lines',PL[n],'instances',PI[n],'files',len(PF[n]))
for r in sorted(rows): print('ROW',r)
sf,sl,si,_,_,_,_ = mentions(snapmd)
print('SNAPSHOT files',sf,'lines',sl,'instances',si)

# Actual Markdown targets (links/images/reference definitions) after stripping
# fenced blocks and inline code, exactly as the checker intent: examples/code,
# not live link targets.
LINK_RE=re.compile(r"(?<!!)\[[^\]]*\]\(\s*(<[^>]*>|[^)\n]*?)\s*\)")
IMAGE_RE=re.compile(r"!\[[^\]]*\]\(\s*(<[^>]*>|[^)\n]*?)\s*\)")
DEF_RE=re.compile(r"^\s{0,3}\[[^\]]+\]:\s*(\S+)")
FENCE_RE=re.compile(r"^\s*(?:`{3,}|~{3,})")
INLINE=re.compile(r"`[^`\n]*`")
def strip_code(text):
    out=[]; fence=False; marker=''
    for line in text.splitlines():
        m=FENCE_RE.match(line)
        if m:
            tok=m.group(0).strip()
            if not fence: fence,marker=True,tok[0]
            elif tok[0]==marker: fence=False
            continue
        if not fence: out.append(INLINE.sub('',line))
    return out
targets=[]
for p in live:
    for ln,line in enumerate(strip_code(p.read_text(encoding='utf-8',errors='ignore')),1):
        for kind,rx in (('image',IMAGE_RE),('link',LINK_RE)):
            for m in rx.finditer(line):
                t=m.group(1).strip('<>').split()[0] if m.group(1).strip() else ''
                if any(n in t for n in names): targets.append((str(p),ln,kind,t))
        dm=DEF_RE.match(line)
        if dm and any(n in dm.group(1) for n in names):
            targets.append((str(p),ln,'definition',dm.group(1)))
print('ACTUAL_TARGETS',targets)
for fn in ['docs/history/IMPLEMENTATION_PLAN.md','docs/history/MVP_PLAN.md',
           'docs/history/memdio-complete-plan.md','docs/history/progress-checklist.md']:
    c=collections.Counter()
    for line in strip_code(pathlib.Path(fn).read_text(encoding='utf-8')):
        for kind,rx in (('image',IMAGE_RE),('link',LINK_RE)):
            for m in rx.finditer(line): c[kind]+=1
        if DEF_RE.match(line): c['definition']+=1
    print('OUTBOUND',fn,dict(c))
ops=[]
for p in root.rglob('*'):
    if not p.is_file() or p.suffix=='.md' or skipped(p) or is_snap(p): continue
    txt=p.read_text(encoding='utf-8',errors='ignore')
    for n in names:
        if n in txt: ops.append((str(p),n))
print('OPERATIONAL_NON_MD',ops)
PY
```

### 2.2 Fresh per-name counts (live tree; capture-time 2026-12-17T08:07:25Z)

Total live scope: **34 files, 130 unique lines, 211 name-instances** (per-name lines overlap when
one line names two files). Snapshot copies excluded: **88 files, 463 lines, 794 instances**.

| name | lines | instances | files |
|---|---:|---:|---:|
| `IMPLEMENTATION_PLAN.md` | 31 | 37 | 18 |
| `MVP_PLAN.md` | 38 | 45 | 19 |
| `memdio-complete-plan.md` | 75 | 79 | 33 |
| `progress-checklist.md` | 44 | 50 | 26 |

These supersede both s23's **95 lines / 107 instances** and fix1's **26 / 98 / 162**; all three
are capture-time figures, not a universal total. Users must rerun §2.1 before execution.

### 2.3 Classified file/line inventory (capture-time; live, excludes snapshots and self-docs)

| class | disposition / owner |
|---|---|
| self-references inside the four history files | move with the files; read-only frozen texts, never rewritten |
| active policy / append-only live log | `plans/phase-plan.md:27,32` → update by **C4**, not C1; `status.md:137` → preserve verbatim, append a new dated entry only (append-only, no rewrite) |
| Phase 6 governance/prep records describing planned moves | keep pre-move coordinates; do **not** rewrite as history; C5 manifest records current→target |
| historical plan/claims/review/work records | never rewrite (D-006 supersession policy); historical record |
| `plans/archive/CONSOLIDATION-SUMMARY.md` (stub) | C5-owned; finalize, do not overwrite/recreate |

Live verification of the two active references held at capture: `plans/phase-plan.md:27` and `:32`
name `memdio-complete-plan.md` and `progress-checklist.md` as disambiguation-only historical plans;
`status.md:137` records the same disambiguation (append-only log). C1 edits neither.

### 2.4 Actual live targets vs examples/code vs snapshot copies

- **Parser-verified Markdown targets touching the four names resolving to them as live links = 0.**
  s23/review occurrences such as `plans/work-phase6-c1-readme-ref-inventory-s23.md:52` and
  `plans/review-phase6-c1-prep-s23.md:8` are inline-code examples (and the inventory self-docs are
  excluded by scope), not live links. This is *not* proof all textual references are safe — see the
  classified inventory in §2.3.
- **Inside the four source files:** `docs/history/memdio-complete-plan.md` has 10 `#` self-anchor
  links; the other three have 0. All four have **0 images, 0 reference definitions, and 0 outbound
  file links**.
- **Snapshot copies:** both snapshot roots duplicate all four history sources and add hundreds of
  mention lines/instances (§2.2); they are environment noise, not live findings, and the checker
  currently counts their links as failures too (§5).
- **Operational non-Markdown consumers in the live tree: 0** (`OPERATIONAL_NON_MD []`); the only
  non-Markdown occurrences are inside the ignored snapshot artifacts, not operational code/config.
- **Reference-owner split:** C1 does not edit `plans/phase-plan.md` (C4) or `status.md`
  (append-only). C1's only new reference-bearing file is `docs/README.md` (§4).

---

## 3. AGENTS/GEMINI footprint and root README L18–28 context (RC4)

### 3.1 AGENTS/GEMINI

`AGENTS.md` / `GEMINI.md` absent (§1.3); `docs/README.md` must not link them. Q1 remains a separate
C2/user item with zero pointers today.

### 3.2 Root README L18–28 — C2-owned, not a C1 edit

Recorded verbatim in §1.2: five performance claims (L22–26), the L28 single-run/provenance
disclaimer, and two backticked paths (`phase4-results/mac2/results/`, `phase4-results/composed2/`),
both present. **Owner: C2** (root README perf-table sourcing / Q5). C1 has no root README authority;
C1's `docs/README.md` is a new file in a different path. The two paths are plain text, **not**
checker-validated links; do not report them as links or as C1-gated findings.

---

## 4. Revised `docs/README.md` draft (C1-owned) and link verification

Root references are explicit relative links from `docs/` so they are unambiguous and verifiable;
the four destination links are verified together with them.

```markdown
# docs/ layout

- `history/` — retained planning history for the current docs set.
  - `legacy-plans/` — superseded product roadmaps (moved here by Phase 6 C1):
    [IMPLEMENTATION_PLAN.md](history/legacy-plans/IMPLEMENTATION_PLAN.md),
    [MVP_PLAN.md](history/legacy-plans/MVP_PLAN.md),
    [memdio-complete-plan.md](history/legacy-plans/memdio-complete-plan.md),
    [progress-checklist.md](history/legacy-plans/progress-checklist.md).
    These are frozen texts: read-only, never edited in place.
  - (future non-plan history lands directly under `history/`, never inside
    `legacy-plans/` — that subdirectory is exactly the four superseded plans.)
- `releases/phase0/` — **frozen** release evidence (postfix gate artifacts +
  `provenance.md`). Byte-for-byte immutable; never moved or rewritten; changes
  only via a superseding release, never in place.

Legacy plans predate the `docs/` reorg; see
[plans/phase-plan.md](../plans/phase-plan.md) for current scope and
[status.md](../status.md) for the dated log.
```

Must **not** link `AGENTS.md` or `GEMINI.md`. Post-move link verification (repo root; after moves +
README creation):

```bash
set -euo pipefail
for t in \
  history/legacy-plans/IMPLEMENTATION_PLAN.md \
  history/legacy-plans/MVP_PLAN.md \
  history/legacy-plans/memdio-complete-plan.md \
  history/legacy-plans/progress-checklist.md \
  ../plans/phase-plan.md ../status.md; do
  [ -e "docs/$t" ] || { printf 'BROKEN README LINK: docs/%s\n' "$t" >&2; exit 1; }
done
echo 'docs/README.md links OK (6 targets)'
```

As a second check, the checker's `--json` output must contain no new warn/fail identity under
`docs/` (§5).

---

## 5. Gate and checker discipline — corrected (RC3)

**Actual checker:** `scripts/check_relative_links.py` supports `--root`, `--json PATH`, `--strict`.
It scans Markdown links/images/reference definitions after stripping fenced blocks and inline code;
skips `.git`, `.venv*`, `node_modules`, `target`, `.cao-tasks`, `dist`; `--strict` promotes WARN to
failure. Exit: `0` clean, `2` broken findings (or strict warnings), `3` usage/root errors. Capture
nonzero status safely under `set -e`:

```bash
rc=0
python3 scripts/check_relative_links.py --root . --strict \
  --json /tmp/c1-fix2-links.json > /tmp/c1-fix2-links.out 2>&1 || rc=$?
printf 'checker exit=%s\n' "$rc"
[ -s /tmp/c1-fix2-links.json ] || { echo 'no JSON report'; exit 1; }
```

**Fresh measured baseline (capture 2026-12-17T08:07:25Z):**
`Scanned 1974 Markdown files, 872 relative link(s). OK=528 WARN=0 FAIL=344`, **exit 2**, all 344
`kind=link`. Two corrections vs fix1 are essential:

1. **JSON `path` values are absolute** (`/home/node/work/memdio/...`), not repo-relative. fix1's
   `startswith('phase5-results/...')` exclusion silently matches nothing on such paths and would
   misclassify every finding as "live". Normalize with `os.path.relpath(p, root)` **before** any
   classification.
2. **There are now multiple snapshot roots** (a nested copy also exists under
   `source-snapshot-final-s24`). Exclude **all** `phase5-results/source-snapshot*` roots, not just
   `source-snapshot-s24`.

Corrected split (computed at capture):

| bucket | broken findings |
|---|---:|
| live `plans/` (7 tracked files) | **86** |
| `phase5-results/source-snapshot-s24/tree/plans/` | 86 |
| `phase5-results/source-snapshot-final-s24/tree/…` (incl. nested `source-snapshot-s24` copy) | 172 |
| **total** | **344** |

Live 86 by file: `e6-verify-completion.md` 29, `release-cut-workflow.md` 25,
`phase3-wheel-matrix.md` 14, `e6-acceptance-checklist.md` 9, `phase3-linux-targets.md` 4,
`phase3-abi3-decision.md` 3, `phase3-remote-runbook-mac.md` 2. The documented live baseline in
`plans/phase6-link-baseline-s23.md` remains **86** (A=64 `.cao-tasks` missing, B=21
generated/unavailable outputs, C=1 typo in `plans/phase3-linux-targets.md`). Warnings 0; image and
definition failures 0. The scanned-file count drifted 857 (review) → 877 (fix1) → **1974** (this
capture) as snapshots/documents accumulated. **Do not claim the finding identity set is stable or
that all current failures are under root `plans/`**; refresh immediately before execution and
report the snapshot component separately.

**Absolute clean gate remains blocked** at 86 live failures (344 including all snapshot copies).
C1 must not fix those, must not add a broad skip, and must not claim `missing=0` or strict exit 0.

**C1 interim diagnostic gate (proposed, not sign-off):**
1. Capture pre-change JSON/output and exit status with the safe command above; never pipe to `head`
   and never discard the exit status.
2. Recompute after moves + README creation with the same command.
3. Compare **finding identities including kind and status**:
   `(status ∈ {warn,fail}, path, line, kind, target)` from JSON `warnings` and `broken` arrays.
   Normalize paths to repo-relative first; compare **live-root** entries (excluding all
   `phase5-results/source-snapshot*`) and **snapshot** entries separately; also require no new
   warn/fail identity whose normalized path starts with `docs/`. Expected C1 delta: **none** (the
   four moved files have no inbound Markdown links; `docs/README.md` links resolve). Report this
   alongside, not instead of, the outstanding 86 live (344 incl. snapshots) failures.
4. Verify all four destination files exist and match §1.1 SHA-256s, and the six `docs/README.md`
   links resolve (§4). Prefer this over `grep -c docs/history`, which only counts printed text.
5. Local-only C1 scope; no git push/tag/release.

```python
# identity extraction for §5 step 3 (normalize absolute paths before compare)
import json, os
root = os.path.realpath('.')
def rel(p): return os.path.relpath(p, root) if os.path.isabs(p) else p
def ids(d):
    return {(s, rel(f['path']), f['line'], f['kind'], f['target'])
            for s, arr in (('fail', d['broken']), ('warn', d['warnings']))
            for f in arr}
def is_snap(r): return r.startswith('phase5-results/source-snapshot')
before = ids(json.load(open('/tmp/c1-fix2-links.json')))   # recapture per run
# ... after = ids(new report) ...
# live_delta = {x for x in after-before if not is_snap(x[1])}
# snap_delta = {x for x in after-before if is_snap(x[1])}
# require live_delta == {} and no x[1].startswith('docs/') for x in after-before
```

---

## 6. Fail-closed preflight / rerun (RC1; replaces s23 §6 — do not execute s23 §6)

Fixes over s23: full 64-char hashes; `printf '%s  %s\n' "${H[$f]}" "$s" | sha256sum -c -`
(no abbreviated hashes, no `$H` unbound-variable expansion bug); validation of all four sources,
destinations, destination-directory entries (including hidden), ownership/tracking, frozen-path
cleanliness, and README absence **before any move**; `mkdir -p` and `git mv` happen after preflight
in separate steps; exact four-file set enforced with NUL-delimited `find` (not `ls | wc -l`);
README guard exits nonzero when it exists and succeeds when cleanly absent; rerun provenance checks
index (`:path`) blobs / HEAD blobs / staged `R100` rows rather than `git log ... || true`;
symlinks and unexpected entries fail; partial states are resumable (each file is either a validated
source or a validated moved destination, never both/neither).

```bash
#!/usr/bin/env bash
set -euo pipefail
names=(IMPLEMENTATION_PLAN.md MVP_PLAN.md memdio-complete-plan.md progress-checklist.md)
declare -A H=(
  [IMPLEMENTATION_PLAN.md]=325c190d69c3d7da2b3c378a246b35df24aedd21080e0c2e606a136b5bfac343
  [MVP_PLAN.md]=0f373caa7a106493fa759b26d51f15abfaaa7f1921962742f869cdf51556025b
  [memdio-complete-plan.md]=1990a375174b56be862914de52efdc633d76b3405687c238b29e829724dc951a
  [progress-checklist.md]=83f0301e31b57404ea68a11f890331238cb92abf19be2ce6dc2a6aa1fb59d17c
)
declare -A BLOB=(
  [IMPLEMENTATION_PLAN.md]=405fb63e1465e06b28398e396d1fccae441f36e7
  [MVP_PLAN.md]=10028c2bb0abb0328886395e802b813dc508148e
  [memdio-complete-plan.md]=a02113c601adb44ceb3d56af00919046cb32dd61
  [progress-checklist.md]=a5b792a1103b248f2f371886defecdfc86fc1628
)
SRC=docs/history; DST=docs/history/legacy-plans
declare -A STATE=()
fail() { printf 'FAIL: %s\n' "$*" >&2; exit 1; }
validate_entries() {
  local dir="$1"; shift; local -A allow=(); local n e
  for n in "$@"; do allow["$n"]=1; done
  [ -d "$dir" ] && [ ! -L "$dir" ] || fail "$dir is not a real directory"
  local -A seen=()
  while IFS= read -r -d '' e; do
    [ -n "${allow["$e"]+x}" ] || fail "unexpected entry in $dir: [$e]"
    if [ "$e" = "legacy-plans" ]; then
      [ -d "$dir/$e" ] && [ ! -L "$dir/$e" ] || fail "legacy-plans not a real directory in $dir"
    else
      [ -f "$dir/$e" ] && [ ! -L "$dir/$e" ] || fail "not a regular file in $dir: [$e]"
    fi
    seen["$e"]=1
  done < <(find "$dir" -mindepth 1 -maxdepth 1 -printf '%f\0')
  for n in "$@"; do [ -n "${seen["$n"]+x}" ] || fail "missing expected entry in $dir: [$n]"; done
}
preflight() {
  STATE=(); cd "$(git rev-parse --show-toplevel)"
  [ "$(git rev-parse --is-inside-work-tree)" = true ] || fail "not in a git work tree"
  if [ -e docs/README.md ] || [ -L docs/README.md ]; then
    fail "docs/README.md already exists (collision): stop and review; never overwrite"; fi
  if [ -n "$(git status --porcelain -- docs/ | grep '^??' || true)" ]; then
    fail "untracked files under docs/; stop and review"; fi
  [ -z "$(git diff --name-status -- docs/)" ] || fail "unstaged changes under docs/; stop"
  [ -d docs/releases/phase0 ] || fail "missing frozen docs/releases/phase0"
  [ -z "$(git status --porcelain -- docs/releases/phase0/)" ] || fail "frozen docs/releases/phase0/ has changes"
  local moved_names=() f s d
  for f in "${names[@]}"; do
    s="$SRC/$f"; d="$DST/$f"
    if [ -L "$s" ] || [ -L "$d" ]; then fail "symlink at source or destination for $f"; fi
    if [ -e "$s" ] && [ -e "$d" ]; then fail "COLLISION both source and destination present: $f"; fi
    if [ -e "$s" ]; then
      [ -f "$s" ] || fail "source not a regular file: $s"
      git ls-files --error-unmatch -- "$s" >/dev/null 2>&1 || fail "source not tracked: $s"
      [ -z "$(git status --porcelain -- "$s")" ] || fail "source has pending changes: $s"
      [ "$(git rev-parse --verify ":$s")" = "${BLOB[$f]}" ] || fail "source index blob mismatch: $s"
      printf '%s  %s\n' "${H[$f]}" "$s" | sha256sum -c - >/dev/null || fail "source sha256 mismatch: $s"
      [ ! -e "$d" ] || fail "destination exists while source present: $d"
      STATE["$f"]=source
    elif [ -e "$d" ]; then
      [ -f "$d" ] || fail "destination not a regular file: $d"
      ! git ls-files --error-unmatch -- "$s" >/dev/null 2>&1 || fail "source still tracked in index: $s"
      git ls-files --error-unmatch -- "$d" >/dev/null 2>&1 || fail "destination not tracked in index: $d"
      [ "$(git rev-parse --verify ":$d")" = "${BLOB[$f]}" ] || fail "destination index blob mismatch: $d"
      printf '%s  %s\n' "${H[$f]}" "$d" | sha256sum -c - >/dev/null || fail "destination sha256 mismatch: $d"
      [ -z "$(git diff --name-status -- "$d")" ] || fail "destination has unstaged changes: $d"
      if git cat-file -e "HEAD:$s" 2>/dev/null; then
        ! git cat-file -e "HEAD:$d" 2>/dev/null || fail "both source and destination exist in HEAD: $f"
        git diff --cached --name-status -M -- "$s" "$d" | grep -Fxq $'R100\t'"$s"$'\t'"$d" || fail "missing staged R100 rename provenance for $f"
      else
        git cat-file -e "HEAD:$d" 2>/dev/null || fail "destination neither staged-renamed nor committed: $f"
        [ "$(git rev-parse --verify "HEAD:$d")" = "${BLOB[$f]}" ] || fail "destination HEAD blob mismatch: $d"
      fi
      STATE["$f"]=moved; moved_names+=("$f")
    else
      fail "LOST: neither source nor destination present: $f"
    fi
  done
  local st src dst base
  while IFS=$'\t' read -r st src dst; do
    [ -n "${st:-}" ] || continue
    [ "$st" = "R100" ] || fail "unexpected staged change under docs/: $st"
    [ "${src#docs/history/}" != "$src" ] || fail "unexpected staged source: $src"
    base="${src#"$SRC"/}"
    [ "${dst:-}" = "$DST/$base" ] || fail "unexpected staged destination: $dst"
    [ "${STATE["$base"]:-}" = moved ] || fail "staged rename not matched to moved state: $src"
  done < <(git diff --cached --name-status -M -- docs/)
  local -a src_allow=()
  for f in "${names[@]}"; do [ "${STATE[$f]}" = source ] && src_allow+=("$f"); done
  if [ -e "$DST" ] || [ -L "$DST" ]; then
    src_allow+=("legacy-plans")
    if [ "${#moved_names[@]}" -gt 0 ]; then validate_entries "$DST" "${moved_names[@]}"; else validate_entries "$DST"; fi
  fi
  if [ "${#src_allow[@]}" -gt 0 ]; then validate_entries "$SRC" "${src_allow[@]}"; else validate_entries "$SRC"; fi
  for f in "${names[@]}"; do printf 'STATE %s %s\n' "$f" "${STATE[$f]}"; done
  printf 'PREFLIGHT OK\n'
}
preflight
# ONLY after preflight exits 0: create directory and execute moves separately.
mkdir -p -- "$DST"
for f in "${names[@]}"; do
  if [ "${STATE[$f]}" = source ]; then git mv -- "$SRC/$f" "$DST/$f"; fi
done
preflight
```

**Rerun / partial failure:** rerun the same script; the first `preflight` accepts a mixed state only
when each file is a fully validated source or a fully validated moved destination (with index/HEAD
`R100` provenance), and rejects collisions, lost files, extra/hidden entries, untracked docs changes,
or a pre-existing README. Already-moved files are skipped; remaining sources are moved. **README is
created only after the second `preflight` exits 0**, with the guard repeated immediately before
creation:

```bash
if [ -e docs/README.md ] || [ -L docs/README.md ]; then
  printf 'FAIL: docs/README.md already exists; stop and review\n' >&2; exit 1; fi
( set -o noclobber
  cat > docs/README.md <<'EOF'
# docs/ layout
# ... exact §4 draft here (expand before running) ...
EOF
)
```

Validation during this task (workspace untouched): live `docs/history/` held exactly the four
expected files, clean under `git status`/`git diff --cached`; §1.1 hashes/blobs matched the arrays;
`docs/README.md` and `legacy-plans/` absent; `docs/releases/phase0/` present and clean — i.e. the
preflight-only path would print `STATE … source` for all four and `PREFLIGHT OK`. Fix1 additionally
reported `bash -n` pass and throwaway-`/tmp/opencode` execution/rerun/collision tests; those results
are carried forward, not re-run here.

---

## 7. Four C5 manifest rows (verified; unchanged values)

```
docs/history/IMPLEMENTATION_PLAN.md → docs/history/legacy-plans/IMPLEMENTATION_PLAN.md | C1 | legacy-roadmap | 67  | 325c190d69c3d7da2b3c378a246b35df24aedd21080e0c2e606a136b5bfac343
docs/history/MVP_PLAN.md → docs/history/legacy-plans/MVP_PLAN.md | C1 | legacy-roadmap | 77   | 0f373caa7a106493fa759b26d51f15abfaaa7f1921962742f869cdf51556025b
docs/history/memdio-complete-plan.md → docs/history/legacy-plans/memdio-complete-plan.md | C1 | legacy-roadmap | 1162 | 1990a375174b56be862914de52efdc633d76b3405687c238b29e829724dc951a
docs/history/progress-checklist.md → docs/history/legacy-plans/progress-checklist.md | C1 | legacy-roadmap | 89   | 83f0301e31b57404ea68a11f890331238cb92abf19be2ce6dc2a6aa1fb59d17c
```

C5 owns the manifest; C1 does not create or edit `plans/reference-manifest.txt`.

---

## 8. Authorized publication path isolation (RC2; replaces s23 §8)

**Defect in s23:** committing only the four destination paths + `docs/README.md` (5 paths) omits the
four old `docs/history/*.md` paths; staged source deletions can be excluded, leaving old files
tracked while adding copies. Five destination paths alone do **not** preserve the renames.

**Fix — explicitly account for all nine old/new paths** (old 4, new 4, added 1 `docs/README.md`).
After §6 moves pass the second preflight and `docs/README.md` is created, and **only under separate
explicit user authorization**, stage and review:

```bash
set -euo pipefail
paths=(
  docs/history/IMPLEMENTATION_PLAN.md docs/history/MVP_PLAN.md
  docs/history/memdio-complete-plan.md docs/history/progress-checklist.md
  docs/history/legacy-plans/IMPLEMENTATION_PLAN.md docs/history/legacy-plans/MVP_PLAN.md
  docs/history/legacy-plans/memdio-complete-plan.md docs/history/legacy-plans/progress-checklist.md
  docs/README.md
)
git add -A -- "${paths[@]}"
git status --porcelain            # full index review (record)
git diff --cached --stat          # full index review (record)
git diff --cached --name-status -M          # full index review (record)
git diff --cached --name-status -M -- docs/ # must be exactly five rows below
```

Expected docs-scoped staged rows:

```text
A	docs/README.md
R100	docs/history/IMPLEMENTATION_PLAN.md	docs/history/legacy-plans/IMPLEMENTATION_PLAN.md
R100	docs/history/MVP_PLAN.md	docs/history/legacy-plans/MVP_PLAN.md
R100	docs/history/memdio-complete-plan.md	docs/history/legacy-plans/memdio-complete-plan.md
R100	docs/history/progress-checklist.md	docs/history/legacy-plans/progress-checklist.md
```

Stop and review if any other staged change exists under `docs/` or any of the nine paths shows an
unexpected status. Record unrelated staged changes elsewhere in the index review; do **not** commit
them. Use an explicit exact-path commit listing all nine paths (this includes the old paths so
deletions/renames enter the commit):

```bash
git commit -m "docs: consolidate legacy plans (Phase 6 C1)" -- "${paths[@]}"
git show --name-status --format= -M HEAD | LC_ALL=C sort   # exactly the five rows above
for f in IMPLEMENTATION_PLAN.md MVP_PLAN.md memdio-complete-plan.md progress-checklist.md; do
  ! git cat-file -e "HEAD:docs/history/$f" 2>/dev/null || { echo "old path still in HEAD: $f"; exit 1; }
  [ "$(git rev-parse --verify "HEAD:docs/history/legacy-plans/$f")" = "${BLOB[$f]}" ] || { echo "blob mismatch: $f"; exit 1; }
done
git status --porcelain -- docs/releases/phase0/   # must be EMPTY
git status --porcelain                            # unrelated staged work remains uncommitted
```

Fix1 simulated this in a throwaway `/tmp/opencode` repo: with an unrelated file staged,
`git commit -- <all nine paths>` recorded exactly the four `R100` renames plus `docs/README.md` and
left the unrelated staged file staged, not committed. No push/tag/release is authorized.

---

## 9. Proposed prep corrections (not applied here)

1. In `plans/phase6-c1-prep-s23.md`, replace §6's preflight/rerun with §6 above (never copy s23's
   `work-...-inventory-s23.md` §6).
2. Replace staging/commit instructions with §8 above (all nine paths + index review + post-commit
   rename/deletion verification).
3. Insert the refreshed reference inventory/README context from §§2–4 (including root README L18–28
   C2 ownership, corrected snapshot exclusions, and the `../` README links).
4. Keep the governing absolute clean gate open; use §5's safe status capture and normalized
   warning+failure identity comparison as a diagnostic only.
5. Record the four C5 manifest rows (§7) as verified provenance; C5 owns them.

---

## 10. Limitations

- All figures are capture-time (2026-12-17T08:07:25Z): counts, line numbers, scanned-file totals,
  and the presence/number of untracked snapshots drift as agents write documents. Rerun §2/§5
  commands immediately before execution. s23 (95/107), fix1 (26/98/162, 877 files/172 failures),
  the review (857 files/172 failures), and this capture (34/130/211, 1974 files/344 failures) are
  all point-in-time observations, not a universal inventory.
- No execution: nothing was moved, no `docs/` file created/edited, no git-mutating command ran in
  the workspace. `docs/releases/phase0/`, `decisions.md`, `status.md`, and all source files are
  untouched. Fix1's throwaway-repo tests are reported, not re-run here.
- Both snapshots `phase5-results/source-snapshot-s24/` and `.../source-snapshot-final-s24/` are
  untracked and environment-sensitive; their duplicate history copies/failures are reported
  separately and must not be mistaken for live findings. JSON paths are absolute — normalize
  before classifying (§5).
- The absolute clean gate remains open at 86 live failures; this report proposes an interim
  diagnostic only and does not sign off or relax the gate.
- This report is excluded from the reference baseline by the stated self-doc exclusion; the §2
  commands are authoritative over the tabulated figures.

---

*Prepared as the s24 FIX2 of the Phase 6 C1 README/reference inventory. Read-only: no source edit,
no file move, no Git mutation, no execution authorization.*
