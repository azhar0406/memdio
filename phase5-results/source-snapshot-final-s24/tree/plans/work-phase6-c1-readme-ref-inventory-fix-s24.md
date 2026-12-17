# PHASE6-C1-README-REF-INVENTORY-FIX — session 24 (2026-12-17)

**Task:** fix `plans/work-phase6-c1-readme-ref-inventory-s23.md` against all four
required changes in `plans/review-phase6-c1-readme-ref-inventory-s24.md`
(CHANGES_REQUESTED): safe fail-closed preflight/rerun, authorized publication path
isolation, auditable refreshed reference baseline, and root README L18–28 context.
**Mode:** READ-ONLY — no source doc edited, no file moved, no git-mutating command
(`git add`/`commit`/`mv`/etc.) run in the workspace. Only this new report file was
written; throwaway tests ran under `/tmp/opencode` only.
**Captured:** 2026-12-17T06:51:07Z, branch `phase5-parity` @
`64fae9be3e4e729893fcbe87dc66d3e42e71062e`.
**Status:** the executable/publication sections of
`plans/work-phase6-c1-readme-ref-inventory-s23.md` §§6 and 8 are **superseded by
§§6 and 8 below and must not be copied or executed as written**. The s23 file is
retained as a historical capture; its counts (95 lines/107 instances, 86 failures)
and its "stable finding identity set" claim are explicitly capture-time/obsolete.

---

## 0. Review item → resolution map

| review item | resolution in this file |
|---|---|
| 1 — unsafe preflight (`s23:138–170`) | §6: complete 64-char hashes, `${H[$f]}`, `printf ... \| sha256sum -c -`; all sources/destinations/destination-dir contents/ownership validated before any move; `mkdir -p` + moves happen after preflight, separately; exact four-file set including hidden entries; README guard exits nonzero if present and succeeds only when absent; rerun verifies index/HEAD rename provenance (not `git log \|\| true`); partial states explicitly resumable |
| 2 — publication path isolation (`s23:184–193`) | §8: all **nine** old/new paths listed; explicit staged review; separately authorized exact-path commit includes the four old paths + four new paths + `docs/README.md`; post-commit verification that HEAD contains 4 × `R100` renames + 1 add and unrelated staged changes stay out |
| 3 — auditable reference counts/scope (`s23:49–70,112–136`) | §2: exclusions, timestamp, exact reproducible commands, per-name lines/instances/files, classified file/line inventory, actual Markdown targets vs code/examples, snapshot copies separated, image/definition and non-Markdown operational-consumer scans; §5: refreshed checker baseline with snapshot double-count explained, safe nonzero status capture, warning+failure identity comparison including kind/status |
| 4 — root README L18–28 context | §3: five performance claims L22–26, L28 disclaimer, both backticked result paths present, C2-owned/not C1; §4: `docs/README.md` draft uses explicit `../plans/phase-plan.md` and `../status.md` links verified with the four target links |

---

## 1. Verified live facts (capture: 2026-12-17T06:51:07Z, HEAD `64fae9b`)

| source (pre-move) | target (post-move) | tracked? | index blob | complete SHA-256 | worktree |
|---|---|---|---|---|---|
| `docs/history/IMPLEMENTATION_PLAN.md` | `docs/history/legacy-plans/IMPLEMENTATION_PLAN.md` | yes (`100644`) | `405fb63e1465e06b28398e396d1fccae441f36e7` | `325c190d69c3d7da2b3c378a246b35df24aedd21080e0c2e606a136b5bfac343` | clean |
| `docs/history/MVP_PLAN.md` | `docs/history/legacy-plans/MVP_PLAN.md` | yes (`100644`) | `10028c2bb0abb0328886395e802b813dc508148e` | `0f373caa7a106493fa759b26d51f15abfaaa7f1921962742f869cdf51556025b` | clean |
| `docs/history/memdio-complete-plan.md` | `docs/history/legacy-plans/memdio-complete-plan.md` | yes (`100644`) | `a02113c601adb44ceb3d56af00919046cb32dd61` | `1990a375174b56be862914de52efdc633d76b3405687c238b29e829724dc951a` | clean |
| `docs/history/progress-checklist.md` | `docs/history/legacy-plans/progress-checklist.md` | yes (`100644`) | `a5b792a1103b248f2f371886defecdfc86fc1628` | `83f0301e31b57404ea68a11f890331238cb92abf19be2ce6dc2a6aa1fb59d17c` | clean |
| — | `docs/README.md` (new) | absent on disk and index | — | — | — |

- `git status --porcelain docs/` → empty (whole `docs/` clean).
- `docs/history/legacy-plans/` absent; `docs/README.md` absent (checked with
  `-e` and `-L`).
- `docs/releases/phase0/` present and clean (frozen; never touched by C1).
- Line counts: 67, 77, 1162, 89. Blobs/hashes above were re-verified live and
  match s23 §1.
- `plans/README.md` and `plans/reference-manifest.txt` are absent at capture;
  neither is a C1 file.

---

## 2. Reference inventory — refreshed, scoped, reproducible

### 2.1 Scope, exclusions, and exact commands

All numbers below were captured at **2026-12-17T06:51:07Z**. Shared-worktree
counts drift as agents write documents; the commands below are the authority and
must be rerun immediately before C1 execution. Exclusions (explicit):

1. checker skip set: directory parts `.git`, `.venv`, `.venv_d2test`,
   `node_modules`, `target`, `dist`, `.cao-tasks`, and parts starting `.venv`;
2. untracked snapshot copy `phase5-results/source-snapshot-s24/` (it duplicates
   the live tree, including the four history sources, and is environment-sensitive);
3. the C1 inventory governance files themselves (`plans/work-phase6-c1-readme-ref-inventory*`,
   `plans/review-phase6-c1-readme-ref-inventory*`, `plans/phase6-c1-readme-ref-inventory*`)
   so this report does not count itself.

Reproduce the per-name/classified counts and actual-target/operational scans (read-only):

```bash
cd "$(git rev-parse --show-toplevel)"
python3 - <<'PY'
import pathlib, collections, re
root = pathlib.Path('.')
names = ['IMPLEMENTATION_PLAN.md', 'MVP_PLAN.md',
         'memdio-complete-plan.md', 'progress-checklist.md']
skip = {'.git', '.venv', '.venv_d2test', 'node_modules', 'target', 'dist', '.cao-tasks'}
snap = pathlib.Path('phase5-results/source-snapshot-s24')
self_prefixes = ('plans/work-phase6-c1-readme-ref-inventory',
                 'plans/review-phase6-c1-readme-ref-inventory',
                 'plans/phase6-c1-readme-ref-inventory')
def skipped(p):
    return any(part in skip or part.startswith('.venv') for part in p.parts)
def is_snap(p):
    s = str(p)
    return snap in p.parts or s.startswith(str(snap) + '/')

mds = [p for p in root.rglob('*.md') if p.is_file() and not skipped(p)]
live = [p for p in mds if not is_snap(p) and not str(p).startswith(self_prefixes)]
snapmd = [p for p in mds if is_snap(p)]

def mentions(sel):
    files, lines, instances = 0, 0, 0
    per_lines, per_inst = collections.Counter(), collections.Counter()
    per_files = collections.defaultdict(set)
    rows = []
    for p in sel:
        pl, pi = collections.Counter(), collections.Counter()
        fl = 0
        for line in p.read_text(encoding='utf-8', errors='ignore').splitlines():
            hit = False
            for n in names:
                c = line.count(n)
                if c:
                    pl[n] += 1; pi[n] += c; hit = True
            if hit:
                fl += 1
        if fl:
            files += 1; lines += fl; instances += sum(pi.values())
            per_lines.update(pl); per_inst.update(pi)
            rows.append((str(p), fl, sum(pi.values()), dict(pi)))
            for n in pi: per_files[n].add(str(p))
    return files, lines, instances, per_lines, per_inst, per_files, rows

f, l, i, PL, PI, PF, rows = mentions(live)
print('LIVE files', f, 'unique_lines', l, 'instances', i)
for n in names:
    print(n, 'lines', PL[n], 'instances', PI[n], 'files', len(PF[n]))
for r in sorted(rows):
    print('ROW', r)
sf, sl, si, _, _, _, _ = mentions(snapmd)
print('SNAPSHOT files', sf, 'lines', sl, 'instances', si)

# Actual Markdown targets (links/images/reference definitions), after stripping
# fenced blocks and inline code exactly as the checker intent: these are not
# examples or plain mentions.
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(\s*(<[^>]*>|[^)\n]*?)\s*\)")
IMAGE_RE = re.compile(r"!\[[^\]]*\]\(\s*(<[^>]*>|[^)\n]*?)\s*\)")
DEF_RE = re.compile(r"^\s{0,3}\[[^\]]+\]:\s*(\S+)")
FENCE_RE = re.compile(r"^\s*(?:`{3,}|~{3,})")
INLINE_CODE_RE = re.compile(r"`[^`\n]*`")
def strip_code(text):
    out, fence, marker = [], False, ''
    for line in text.splitlines():
        m = FENCE_RE.match(line)
        if m:
            tok = m.group(0).strip()
            if not fence: fence, marker = True, tok[0]
            elif tok[0] == marker: fence = False
            continue
        if not fence: out.append(INLINE_CODE_RE.sub('', line))
    return out
targets = []
for p in live:
    for ln, line in enumerate(strip_code(p.read_text(encoding='utf-8', errors='ignore')), 1):
        for kind, rx in (('image', IMAGE_RE), ('link', LINK_RE)):
            for m in rx.finditer(line):
                t = m.group(1).strip('<>').split()[0] if m.group(1).strip() else ''
                if any(n in t for n in names):
                    targets.append((str(p), ln, kind, t))
        dm = DEF_RE.match(line)
        if dm and any(n in dm.group(1) for n in names):
            targets.append((str(p), ln, 'definition', dm.group(1)))
print('ACTUAL_TARGETS', targets)

# Outbound constructs inside the four history files.
for fn in ['docs/history/IMPLEMENTATION_PLAN.md', 'docs/history/MVP_PLAN.md',
           'docs/history/memdio-complete-plan.md', 'docs/history/progress-checklist.md']:
    c = collections.Counter(); tg = []
    for line in strip_code(pathlib.Path(fn).read_text(encoding='utf-8')):
        for kind, rx in (('image', IMAGE_RE), ('link', LINK_RE)):
            for m in rx.finditer(line):
                c[kind] += 1; tg.append((kind, m.group(1)[:60]))
        dm = DEF_RE.match(line)
        if dm: c['definition'] += 1; tg.append(('definition', dm.group(1)[:60]))
    print('OUTBOUND', fn, dict(c), tg)

# Non-Markdown operational consumers of the four names in the live tree.
ops = []
for p in root.rglob('*'):
    if not p.is_file() or p.suffix == '.md' or skipped(p) or is_snap(p):
        continue
    txt = p.read_text(encoding='utf-8', errors='ignore')
    for n in names:
        if n in txt:
            ops.append((str(p), n, [i for i, line in enumerate(txt.splitlines(), 1) if n in line][:4]))
print('OPERATIONAL_NON_MD', ops)
PY
```

### 2.2 Per-name counts (live tree, capture-time)

Total live scope: **26 files, 98 unique lines, 162 name-instances**.
(Per-name lines overlap when one line names two files.)

| name | lines | instances | files |
|---|---:|---:|---:|
| `IMPLEMENTATION_PLAN.md` | 22 | 28 | 13 |
| `MVP_PLAN.md` | 24 | 30 | 15 |
| `memdio-complete-plan.md` | 59 | 63 | 25 |
| `progress-checklist.md` | 35 | 41 | 22 |

s23's **95 lines / 107 instances** was its own capture-time figure and is not a
current universal total; the refreshed, scoped baseline above supersedes it.

### 2.3 Classified file/line inventory (live, excludes snapshot and self-docs)

| class | files | unique lines | instances | disposition / owner |
|---|---:|---:|---:|---|
| self-references inside the four history files | 2 | 3 | 3 | move with files; read-only frozen texts; no rewrite |
| active policy / append-only live log | 2 | 3 | 6 | `plans/phase-plan.md:27,32` → update by **C4** (not C1); `status.md:137` → preserve verbatim, add a new dated entry only (append-only; no rewrite) |
| Phase 6 governance/prep records describing planned moves | 12 | 55 | 100 | keep pre-move coordinates; do **not** rewrite as history; C5 manifest records current→target |
| historical plan/claims/review/work records | 9 | 33 | 45 | never rewrite (D-006 supersession policy); historical record |
| `plans/archive/CONSOLIDATION-SUMMARY.md` (stub) | 1 | 4 | 8 | C5-owned; finalize, do not overwrite/recreate |
| **total** | **26** | **98** | **162** | |

Per-file rows (file — lines / instances / per-name instances):

- **Self-references (2 files, 3 lines):**
  - `docs/history/IMPLEMENTATION_PLAN.md` — 1 / 1 (`memdio-complete-plan.md` 1)
  - `docs/history/progress-checklist.md` — 2 / 2 (`MVP_PLAN.md` 1, `progress-checklist.md` 1)
- **Active (2 files, 3 lines):**
  - `plans/phase-plan.md` — 2 / 4 (`memdio-complete-plan.md` 2, `progress-checklist.md` 2; lines 27 and 32)
  - `status.md` — 1 / 2 (`memdio-complete-plan.md` 1, `progress-checklist.md` 1; line 137, append-only)
- **Phase 6 governance/prep (12 files, 55 lines):**
  - `plans/phase6-docs-merge-map.md` — 14 / 20 (`IMPLEMENTATION_PLAN.md` 5, `MVP_PLAN.md` 5, `memdio-complete-plan.md` 5, `progress-checklist.md` 5)
  - `plans/phase6-execution-plan.md` — 7 / 16 (`IMPLEMENTATION_PLAN.md` 5, `MVP_PLAN.md` 5, `memdio-complete-plan.md` 1, `progress-checklist.md` 5)
  - `plans/phase6-readiness-s23.md` — 8 / 12 (3 each)
  - `plans/phase6-docs-consolidation-plan.md` — 9 / 11 (`IMPLEMENTATION_PLAN.md` 3, `MVP_PLAN.md` 3, `memdio-complete-plan.md` 3, `progress-checklist.md` 2)
  - `plans/phase6-c1-prep-s23.md` — 3 / 9 (`IMPLEMENTATION_PLAN.md` 2, `MVP_PLAN.md` 2, `memdio-complete-plan.md` 3, `progress-checklist.md` 2)
  - `plans/phase6-c5-prep-s23.md` — 4 / 8 (2 each)
  - `plans/phase6-chunk-precheck.md` — 2 / 5 (`IMPLEMENTATION_PLAN.md` 1, `MVP_PLAN.md` 1, `memdio-complete-plan.md` 2, `progress-checklist.md` 1)
  - `plans/review-phase6-chunk-precheck-20261212.md` — 2 / 5 (`IMPLEMENTATION_PLAN.md` 1, `MVP_PLAN.md` 1, `memdio-complete-plan.md` 2, `progress-checklist.md` 1)
  - `plans/phase6-consolidation-dryrun.md` — 1 / 4 (1 each)
  - `plans/phase6-dryrun-path-audit.md` — 2 / 4 (1 each)
  - `plans/phase6-ops-docs.md` — 1 / 4 (1 each)
  - `plans/review-phase6-c1-prep-s23.md` — 2 / 2 (`MVP_PLAN.md` 1, `memdio-complete-plan.md` 1)
- **Historical records (9 files, 33 lines):**
  - `plans/phase4-claims-audit.md` — 15 / 15 (`memdio-complete-plan.md` 15)
  - `plans/phase4-claims-remediation.md` — 6 / 6 (`memdio-complete-plan.md` 6)
  - `plans/phase-plan-r2.md`, `r3`, `r4`, `r5` — 2 / 4 each (`memdio-complete-plan.md` 2, `progress-checklist.md` 2)
  - `plans/phase-plan-evidence-audit.md` — 1 / 2 (`memdio-complete-plan.md` 1, `progress-checklist.md` 1)
  - `plans/review-phase-plan-evidence.md` — 1 / 2 (`memdio-complete-plan.md` 1, `progress-checklist.md` 1)
  - `plans/work-phase6-c5-contingency-audit-s23.md` — 2 / 4 (1 each)
- **Archive summary stub (1 file, 4 lines):**
  - `plans/archive/CONSOLIDATION-SUMMARY.md` — 4 / 8 (2 each)

Per-name sub-counts above are exact capture-time row values; rename scope/self-doc
changes can alter them, so the §2.1 command is authoritative.

### 2.4 Actual live targets vs examples/code vs snapshot copies

- **Actual parser-verified Markdown targets touching the four names = 0** in the
  live tree (all link/image/reference-definition forms, after code stripping):
  `ACTUAL_TARGETS []`. The s23/review occurrences such as
  `plans/work-phase6-c1-readme-ref-inventory-s23.md:52` and
  `plans/review-phase6-c1-prep-s23.md:8` are inline-code examples (and the
  inventory self-docs are excluded by scope), not live links.
- **Inside the four source files:** `docs/history/memdio-complete-plan.md` has
  10 `#` self-anchor links; the other three have 0. All four files have **0
  images, 0 reference definitions, and 0 outbound file links**.
- **Snapshot copy:** `phase5-results/source-snapshot-s24/` contains duplicate
  copies of all four history sources and **27 mention files / 120 lines / 205
  instances** (matching a live all-inclusive capture that included the s23 work
  doc). These are environment noise, not live findings; the checker currently
  counts their links as failures too.
- **Operational non-Markdown consumers in the live tree: 0** (`OPERATIONAL_NON_MD
  []`). The only non-Markdown occurrences found anywhere are inside the ignored
  snapshot manifest, not operational code/config.
- **Reference-owner split:** C1 does not edit `plans/phase-plan.md` (C4) or
  `status.md` (append-only). C1's only new reference-bearing file is
  `docs/README.md` (§4).

---

## 3. AGENTS/GEMINI footprint and root README L18–28 context

### 3.1 AGENTS/GEMINI

No `AGENTS.md` and no `GEMINI.md` exist at the repo root at capture; both are
absent/untracked (`.gitignore:199–200` still lists `AGENTS.md` and `GEMINI.md`).
`docs/README.md` must not link either one; Q1 remains a separate C2/user item
with zero pointers today.

### 3.2 Root README L18–28 — C2-owned, not a C1 edit

`README.md` at capture (verbatim locations):

- L18 `## Performance`
- L20–26 table, five performance claims at **L22–26**:
  - L22 `Store memory | 67ms¹`
  - L23 `Retrieve memory | 15ms¹`
  - L24 `Word search (FTS5) | <1ms¹`
  - L25 `Semantic search | 150ms¹`
  - L26 `MCP server cold start | 127ms¹`
- L28 disclaimer: "These are single-run measurements from development.
  Provenance (host, n, date) not found in the repo. For verified timing results
  with median+n statistics, see Phase 4 results (`phase4-results/mac2/results/`).
  For the four-cell cross-host composition (Mac Mini short/long + Agent37
  short/long, with Agent37 non-decision grade), see
  `phase4-results/composed2/`."
- Both paths are plain **backticked text**, not Markdown links; the checker does
  not validate them as links (though both directories exist on disk at capture:
  `phase4-results/mac2/results/` and `phase4-results/composed2/`).
- **Owner: C2** (root README perf-table sourcing / Q5). C1 has no README edit
  authority; C1's `docs/README.md` is a new file in a different path.

---

## 4. Revised `docs/README.md` draft (C1-owned) and link verification

Changes from s23: the root references are now explicit relative links from
`docs/`, and the four destination links are verified together with them.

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

Must **not** link `AGENTS.md` or `GEMINI.md`. Post-move link verification
(repo root; run after moves + README creation):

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

(As a second check, the checker's `--json` output must contain no new
warn/fail identity under `docs/`; see §5.)

---

## 5. Gate and checker discipline — corrected

**Actual checker:** `scripts/check_relative_links.py` supports `--root`,
`--json PATH`, `--strict`. It scans Markdown with inline links, images, and
reference definitions after stripping fenced blocks and inline code; skips
`.git`, `.venv*`, `node_modules`, `target`, `.cao-tasks`, `dist`; `--strict`
only promotes WARN to failure. Exit status: `0` clean (or no warnings without
`--strict`), `2` when there are broken findings or `--strict` warnings, `3` for
usage/root errors. Capture nonzero status safely under `set -e`:

```bash
rc=0
python3 scripts/check_relative_links.py --root . --strict \
  --json /tmp/c1fix-links.json > /tmp/c1fix-links.out 2>&1 || rc=$?
printf 'checker exit=%s\n' "$rc"
[ -s /tmp/c1fix-links.json ] || { echo 'no JSON report'; exit 1; }
```

**Current measured baseline (capture 2026-12-17T06:51:07Z):** `Scanned 877
Markdown files, 436 relative link(s). OK=264 WARN=0 FAIL=172`, **exit 2**.
- **86 live failures** in 7 tracked `plans/*.md` files (all `kind=link`):
  `plans/e6-verify-completion.md` 29, `plans/release-cut-workflow.md` 25,
  `plans/phase3-wheel-matrix.md` 14, `plans/e6-acceptance-checklist.md` 9,
  `plans/phase3-linux-targets.md` 4, `plans/phase3-abi3-decision.md` 3,
  `plans/phase3-remote-runbook-mac.md` 2.
- **86 failures in the untracked snapshot copy**
  `phase5-results/source-snapshot-s24/tree/plans/...` (same seven files),
  making 172. The snapshot also duplicates the four history sources.
- Warnings 0; images/definitions failures 0 (kind `link` 172).
- The scanned count drifts as concurrent agents write files (review saw 857;
  this capture saw 877). The documented live baseline in
  `plans/phase6-link-baseline-s23.md` remains 86 (A=64 `.cao-tasks` missing,
  B=21 generated/unavailable outputs, C=1 typo in `plans/phase3-linux-targets.md`).
  **Do not claim the finding identity set is stable or that all current failures
  are under root `plans/`**; refresh immediately before execution and report the
  snapshot component separately.

**Absolute clean gate remains blocked** at 86 live failures (172 including the
untracked snapshot). C1 must not fix those failures, must not add a broad skip,
and must not claim `missing=0` or strict exit 0. The governing execution-plan
gate remains open until the link owner/exception policy resolves it.

**C1 interim diagnostic gate (proposed, not sign-off):**
1. Capture pre-change JSON/output and exit status with the safe command above;
   never pipe to `head` and never discard the exit status.
2. Recompute after moves + README creation with the same command.
3. Compare **finding identities including kind and status**:
   `(status ∈ {warn,fail}, path, line, kind, target)` from JSON `warnings` and
   `broken` arrays. Compare live-root entries (excluding
   `phase5-results/source-snapshot-s24/`) and snapshot entries separately; also
   require no new `warn`/`fail` identity whose path starts with `docs/`.
   Expected C1 delta: **none** (the four moved files have no inbound Markdown
   links; `docs/README.md` links resolve). Report this alongside, not instead
   of, the outstanding 86 live (+ snapshot) failures.
4. Verify all four destination files exist, match §1 SHA-256s, and the six
   `docs/README.md` links resolve (§4). Prefer this over `grep -c docs/history`,
   which only counts printed text.
5. Local-only C1 scope; no git push/tag/release.

---

## 6. Fail-closed preflight / rerun (replaces s23 §6; do not execute s23 §6)

Fixes in this procedure: full 64-char hashes; `printf '%s  %s\n' "${H[$f]}" "$s"
| sha256sum -c -` (no abbreviated hashes, no `$H` expansion bug); validation of
all four sources, destinations, destination directory entries (including hidden
entries), ownership/tracking, frozen path cleanliness, and README absence
**before any move**; `mkdir -p` and `git mv` happen after preflight and in
separate steps; exact four-file set enforced with `find -mindepth 1 -maxdepth 1
-printf '%f\0'` (not `ls | wc -l`); README check exits nonzero when it exists and
succeeds when cleanly absent; rerun provenance checks index (`:path`) / HEAD
blobs and staged `R100` rows rather than `git log ... || true`; symlinks and
unexpected entries fail; partial states are resumable (each file must be either
a validated source or a validated moved destination, never both/neither).

Complete procedure (run in a bash shell; preflight-only first, then execute):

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
SRC=docs/history
DST=docs/history/legacy-plans
declare -A STATE=()

fail() { printf 'FAIL: %s\n' "$*" >&2; exit 1; }

validate_entries() {
  local dir="$1"; shift
  local -A allow=()
  local n e
  for n in "$@"; do allow["$n"]=1; done
  [ -d "$dir" ] && [ ! -L "$dir" ] || fail "$dir is not a real directory"
  local -A seen=()
  while IFS= read -r -d '' e; do
    [ -n "${allow["$e"]+x}" ] || fail "unexpected entry in $dir: [$e]"
    if [ "$e" = "legacy-plans" ]; then
      [ -d "$dir/$e" ] && [ ! -L "$dir/$e" ] || fail "legacy-plans is not a real directory in $dir"
    else
      [ -f "$dir/$e" ] && [ ! -L "$dir/$e" ] || fail "not a regular file in $dir: [$e]"
    fi
    seen["$e"]=1
  done < <(find "$dir" -mindepth 1 -maxdepth 1 -printf '%f\0')
  for n in "$@"; do
    [ -n "${seen["$n"]+x}" ] || fail "missing expected entry in $dir: [$n]"
  done
}

preflight() {
  STATE=()
  cd "$(git rev-parse --show-toplevel)"
  [ "$(git rev-parse --is-inside-work-tree)" = true ] || fail "not in a git work tree"

  if [ -e docs/README.md ] || [ -L docs/README.md ]; then
    fail "docs/README.md already exists (collision): stop and review; never overwrite"
  fi
  if [ -n "$(git status --porcelain -- docs/ | grep '^??' || true)" ]; then
    fail "untracked files under docs/; stop and review"
  fi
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
      STATE["$f"]=moved
      moved_names+=("$f")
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
# ONLY after the preflight above exits 0: create directory and execute moves separately.
mkdir -p -- "$DST"
for f in "${names[@]}"; do
  if [ "${STATE[$f]}" = source ]; then
    git mv -- "$SRC/$f" "$DST/$f"
  fi
done
preflight
```

**Rerun / partial failure:** if a move fails midway, rerun the same script; the
first `preflight` accepts a mixed state only when each file is a fully validated
source or a fully validated moved destination (with index/HEAD `R100`
provenance), and rejects collisions, lost files, extra/hidden entries, untracked
docs changes, or a pre-existing README. Already-moved files are skipped; remaining
sources are moved. **README is created only after the second `preflight` exits
0**, and the README guard is repeated immediately before creation:

```bash
if [ -e docs/README.md ] || [ -L docs/README.md ]; then
  printf 'FAIL: docs/README.md already exists; stop and review\n' >&2
  exit 1
fi
( set -o noclobber
  cat > docs/README.md <<'EOF'
# docs/ layout
# ... exact §4 draft here (expand before running) ...
EOF
)
```

Validation performed during this task (workspace untouched): `bash -n` passed;
a read-only preflight-only run on the live workspace printed `STATE ... source`
for all four files and `PREFLIGHT OK`; in a throwaway `/tmp/opencode` git repo
with the same four files/directories, the full script executed the four renames,
rerun passed both staged and post-commit, and an existing `docs/README.md`
produced exit 1 (`FAIL: docs/README.md already exists (collision)`).

---

## 7. Four C5 manifest rows (verified; unchanged values)

```
docs/history/IMPLEMENTATION_PLAN.md → docs/history/legacy-plans/IMPLEMENTATION_PLAN.md | C1 | legacy-roadmap | 67 | 325c190d69c3d7da2b3c378a246b35df24aedd21080e0c2e606a136b5bfac343
docs/history/MVP_PLAN.md → docs/history/legacy-plans/MVP_PLAN.md | C1 | legacy-roadmap | 77 | 0f373caa7a106493fa759b26d51f15abfaaa7f1921962742f869cdf51556025b
docs/history/memdio-complete-plan.md → docs/history/legacy-plans/memdio-complete-plan.md | C1 | legacy-roadmap | 1162 | 1990a375174b56be862914de52efdc633d76b3405687c238b29e829724dc951a
docs/history/progress-checklist.md → docs/history/legacy-plans/progress-checklist.md | C1 | legacy-roadmap | 89 | 83f0301e31b57404ea68a11f890331238cb92abf19be2ce6dc2a6aa1fb59d17c
```

C5 owns the manifest; C1 does not create or edit `plans/reference-manifest.txt`.

---

## 8. Authorized publication path isolation (replaces s23 §8)

**Defect in s23:** committing only the four destination paths + `docs/README.md`
(5 paths) omits the four old `docs/history/*.md` paths. Staged source deletions
can then be excluded from that commit, leaving the old files tracked while adding
copies; five destination paths alone do **not** preserve the renames.

**Fix — explicitly account for all nine old/new paths:**

```text
old (4): docs/history/IMPLEMENTATION_PLAN.md, docs/history/MVP_PLAN.md,
         docs/history/memdio-complete-plan.md, docs/history/progress-checklist.md
new (4): docs/history/legacy-plans/IMPLEMENTATION_PLAN.md,
         docs/history/legacy-plans/MVP_PLAN.md,
         docs/history/legacy-plans/memdio-complete-plan.md,
         docs/history/legacy-plans/progress-checklist.md
added (1): docs/README.md
```

After §6 moves pass the second preflight and `docs/README.md` is created, and
**only under separate explicit user authorization**, stage and review:

```bash
set -euo pipefail
paths=(
  docs/history/IMPLEMENTATION_PLAN.md
  docs/history/MVP_PLAN.md
  docs/history/memdio-complete-plan.md
  docs/history/progress-checklist.md
  docs/history/legacy-plans/IMPLEMENTATION_PLAN.md
  docs/history/legacy-plans/MVP_PLAN.md
  docs/history/legacy-plans/memdio-complete-plan.md
  docs/history/legacy-plans/progress-checklist.md
  docs/README.md
)
git add -A -- "${paths[@]}"

# Full index review (record all three outputs):
git status --porcelain
git diff --cached --stat
git diff --cached --name-status -M
# Docs-scoped staged set must be exactly the five name-status rows (nine paths):
git diff --cached --name-status -M -- docs/
```

Expected docs-scoped staged rows:

```text
A	docs/README.md
R100	docs/history/IMPLEMENTATION_PLAN.md	docs/history/legacy-plans/IMPLEMENTATION_PLAN.md
R100	docs/history/MVP_PLAN.md	docs/history/legacy-plans/MVP_PLAN.md
R100	docs/history/memdio-complete-plan.md	docs/history/legacy-plans/memdio-complete-plan.md
R100	docs/history/progress-checklist.md	docs/history/legacy-plans/progress-checklist.md
```

If any other staged change exists under `docs/` (or any of these nine paths
shows an unexpected status), stop and review. Unrelated staged changes elsewhere
must be recorded in the index review and must **not** be committed. Use an
explicit exact-path commit listing all nine paths (this includes the old paths so
the deletions/renames enter the commit):

```bash
git commit -m "docs: consolidate legacy plans (Phase 6 C1)" -- "${paths[@]}"
```

Verify the resulting commit and rename/deletion set without unrelated staged
changes:

```bash
git show --name-status --format= -M HEAD | LC_ALL=C sort
# Expected exactly five rows:
# A	docs/README.md
# R100	docs/history/IMPLEMENTATION_PLAN.md	docs/history/legacy-plans/IMPLEMENTATION_PLAN.md
# R100	docs/history/MVP_PLAN.md	docs/history/legacy-plans/MVP_PLAN.md
# R100	docs/history/memdio-complete-plan.md	docs/history/legacy-plans/memdio-complete-plan.md
# R100	docs/history/progress-checklist.md	docs/history/legacy-plans/progress-checklist.md
for f in IMPLEMENTATION_PLAN.md MVP_PLAN.md memdio-complete-plan.md progress-checklist.md; do
  ! git cat-file -e "HEAD:docs/history/$f" 2>/dev/null || { echo "old path still in HEAD: $f"; exit 1; }
  [ "$(git rev-parse --verify "HEAD:docs/history/legacy-plans/$f")" = "${BLOB[$f]}" ] || { echo "blob mismatch: $f"; exit 1; }
done
git status --porcelain -- docs/releases/phase0/   # must be EMPTY
git status --porcelain                            # unrelated staged work remains unstaged/uncommitted
```

The exact-path commit was also simulated in a throwaway `/tmp/opencode` repo:
with an unrelated file staged, `git commit -- <all nine paths>` recorded exactly
the four `R100` renames plus `docs/README.md` and left the unrelated staged file
staged, not committed. No push/tag/release is authorized by this procedure.

---

## 9. Proposed prep corrections (not applied here)

1. In `plans/phase6-c1-prep-s23.md`, replace §6's preflight/rerun with §6 above
   (and do not copy s23's `work-...-inventory-s23.md` §6).
2. Replace staging/commit instructions with §8 above (all nine paths + index
   review + post-commit rename/deletion verification).
3. Insert the refreshed reference inventory/README context from §§2–4 of this
   file (including root README L18–28 C2 ownership and the `../` README links).
4. Keep the governing absolute clean gate open; use §5's safe status capture and
   warning+failure identity comparison as a diagnostic only.
5. Record the four C5 manifest rows (§7) as verified provenance; C5 owns them.

---

## 10. Limitations

- Capture-time figures (2026-12-17T06:51:07Z): counts, line numbers, scanned-file
  totals, and the untracked snapshot presence drift as concurrent agents write
  documents; rerun §2/§5 commands immediately before execution.
- No execution: nothing was moved, no `docs/` file was created/edited, and no
  git-mutating command ran in the workspace. `docs/releases/phase0/`,
  `decisions.md`, `status.md`, and all source files are untouched.
- The snapshot `phase5-results/source-snapshot-s24/` is untracked and
  environment-sensitive; its duplicate history copies/failures are reported
  separately and must not be mistaken for live findings.
- This report itself is excluded from the reference baseline by the stated
  self-doc exclusion; per-name category sub-counts in §2.3 are derived from the
  captured rows and the §2.1 command is authoritative.
