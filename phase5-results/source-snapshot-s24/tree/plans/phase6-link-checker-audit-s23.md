# PHASE6-LINK-CHECKER-AUDIT — `scripts/check_relative_links.py` (session 23)

**Task:** review the checker's implementation and options against `plans/phase6-execution-plan.md`
and the review findings; document accepted link forms, skip dirs, `--root`/`--strict` behaviour, the
current FAIL=86 classification, and any needed narrowly scoped skip policy.
**Date:** 2026-12-17 (~03:30Z) · **Branch:** `phase5-parity` @ `64fae9b`.
**Mode:** READ-ONLY. The script and every plan were read, never edited; no `mv`; no git mutating
command. Probes ran only under `/tmp/opencode/lp*`, outside the repo.
**This file is the only output.**

---

## 0. What the script is

`scripts/check_relative_links.py` — 280 lines, pure stdlib (`argparse`, `re`, `pathlib`, `json`,
`dataclasses`), introduced in `ad91c42` ("feat(phase4): … parity tooling and phase plans").
It walks `*.md`, extracts inline links, images and reference definitions, resolves each relative
target against the file's directory, and classifies the result. Docs in the header (L1-17) are
accurate for the CLI surface; two target-parsing quirks below are not documented.

Live re-run (both modes, today):

```
$ python3 scripts/check_relative_links.py --root .
Scanned 390 Markdown files, 218 relative link(s).
OK=132  WARN=0  FAIL=86
EXIT=2
$ python3 scripts/check_relative_links.py --root . --strict   # same counts, WARN=0 => strict is a no-op today
EXIT=2
```

The scanned-file count drifts (306 → 322 → 333 → 390 as agents add `plans/*.md`); `OK/WARN/FAIL` and the
218-link total have been stable across all of today's runs, so gates must key on the counters, never
on the file count.

---

## 1. CLI options and exit semantics (verified)

| option | behaviour | notes |
|---|---|---|
| `--root PATH` (default `.`) | `Path(args.root).resolve()` (main L249), then `rglob("*.md")`; must be a directory or `parser.error` | prints **absolute** finding paths; works from any cwd; non-dir root → usage error exit **3** (custom `_ArgumentParser.error`, L208-213) |
| `--json PATH` | writes `{root, scanned_files, total_targets, ok, warn, fail, broken[], warnings[]}`; each finding `{path, line, target, kind}` | additive only — no per-file totals, no resolved path in JSON, no exit-code change |
| `--strict` | promotes warnings to failure (exit 2) | **only** affects WARN; fails always exit 2; `is_clean` = `fail==0 and no warnings` (L80-82) |
| exit 0 | no fails, and no warnings under `--strict` | warn-only tree exits 0 non-strict — probe lp3 confirmed |
| exit 2 | any FAIL, or any WARN with `--strict` | today always 2 because FAIL=86 |
| exit 3 | bad CLI args (`--root` not a dir, unknown flag) | distinct from "broken links" |

Measured warn behaviour (probe `/tmp/opencode/lp3`, one link into `docs/history/legacy-plans/`):
`OK=0 WARN=1 FAIL=0` → **exit 0** non-strict, **exit 2** with `--strict`. So WARN is only safe when
the gate never uses `--strict`, and C6/C2 gate text must say which mode it means.

---

## 2. Accepted link forms (measured, not assumed)

Probe files `/tmp/opencode/linkprobe`, `/tmp/opencode/lp2`, `/tmp/opencode/lp3`; each row below is an
observed verdict of the real script.

| form | verdict | evidence / caveat |
|---|---|---|
| `[a](exists.md)` | **OK** | base case |
| `![alt](sub/target.md)` | OK | images checked identically (`IMAGE_RE`, L39) |
| `[t](exists.md "title")` | OK | title stripped by the whitespace scan in `target_only` |
| `[b](/exists.md)` | OK | leading `/` = root-relative (`resolve`, L168-170) |
| `[f](exists.md#top)` | OK | fragment stripped by `normalize` (L105); **anchors are never validated** — a fragment on an existing file always passes |
| `[fo](#top)` | ignored | fragment-only target (`is_external`, L110-111) |
| `[q](exists.md?x=1)` | OK | query stripped (L106) |
| `[pc](with%20space.md)` | OK | `%20` decoded to a space (L107) |
| `[ag](<with space.md>)` | **FAIL — bug** | regex supports `<…>`, but `target_only` strips the brackets and *then* truncates at the first whitespace → target becomes `with`. Angle-bracket destinations containing spaces are unusable |
| `[u](caf%C3%A9.md)` for `café.md` | **FAIL** | percent-decoding is byte-wise (`chr(int(...))`, L107): `%C3%A9` → `Ã©`, so non-ASCII percent-encoded targets never resolve. Raw UTF-8 (`café.md`) works |
| `[dir](sub)` | OK | `resolved.exists()` accepts directories (L190) |
| `[c](case.md)` when file is `CASE.md` | **FAIL** (Linux) | case-sensitive existence; the same tree on macOS (case-insensitive) would pass → host-dependent verdict for case-only errors |
| `[o](../../outside.md)` | resolved outside root, then checked | no root-containment guard; `..` escapes are followed and reported as absolute paths |
| `[h](https://…)`, `mailto:`, `tel:`, `javascript:`, `data:` | ignored | `EXTERNAL_RE` (L36), case-insensitive |
| `[fs](file:///tmp/x)` | **FAIL** | `file:` is **not** in `EXTERNAL_RE`; it resolves as the relative path `./file:/tmp/x` |
| inline code `` `[x](nope.md)` `` | not scanned | `strip_code` blanks inline spans (L114-130, `INLINE_CODE_RE`) |
| fenced ```` ``` ```` / `~~~` blocks | not scanned | fence state machine, blanked with line numbers preserved |
| raw HTML `<a href="x.md">`, autolink `<x.md>`, bare URLs | not scanned | no HTML parsing at all — accepted link forms stop at Markdown syntax |
| `[ref]: target "title"` | checked as `definition` | `DEF_RE` (L43) requires 0-3 leading spaces; indented code blocks (4+) are therefore not definitions |

**Practical summary of "accepted":** Markdown inline links/images and reference definitions, with
optional title, with `/`-rooted or file-relative paths, `%XX`-decoded *ASCII* and raw UTF-8 paths,
fragments/queries ignored. **Not** accepted/broken: angle-bracket paths with spaces, percent-encoded
non-ASCII, `file:`/`ftp:` schemes. **Not covered by design:** code, HTML, anchors, case-folding.

---

## 3. Skip dirs (source-side) and warn dir

- `SKIP_DIRS` (L29) = `{.git, .venv, .venv_d2test, node_modules, target, .cao-tasks, dist}` plus
  `SKIP_PREFIXES = (".venv",)` (L31, covers `.venv_d2test312` etc.).
- Applied in `iter_markdown` (L133-140) to `rel.parts[:-1]` — i.e. only directories **containing**
  the `.md` are skipped; a root-level file named `target.md` or `dist/../x.md` is still scanned.
- **Bare `venv` is not in the set and does not exist in the tree today** (`ls -d venv` → absent).
  `plans/phase6-chunk-precheck.md:16` and `plans/phase6-docs-merge-map.md:154` both ask C6 to "add
  bare `venv`"; on the current tree that item is **moot** (no such directory). Keep it as a
  hardening note only — if a bare `venv/` ever reappears its Markdown would be scanned.
- `WARN_DIR_SEGMENTS = ("docs", "history", "legacy-plans")` (L33), matched **exactly** on the first
  three root-relative parts (`is_warn_dir`, L173-178). `docs/history/legacy-plans/` does **not**
  exist yet (`docs/history/` holds 4 files, no subdirectory), so today every link into it is WARN;
  `docs/history/legacy-plans-v2/…` would **not** warn (exact 3-tuple compare).
- Crucial asymmetry: `.cao-tasks` is skipped as a **source** directory but is **not** skipped as a
  **target**. That is precisely why 85 of the 86 failures exist: no `.md` inside `.cao-tasks` is
  scanned, yet links from `plans/` *into* it are resolved and fail.

---

## 4. Live FAIL=86 classification (re-verified independently of the baseline)

| class | links | what it is | fixable? |
|---|---:|---|---|
| **Targets under `.cao-tasks/20261205-phase0-resume/`** | **85** | session records + generated outputs of the 2026-12-05→11 run | **Not repointable at source in this checkout**: directory absent here, untracked, `git ls-files .cao-tasks` = empty, `.gitignore`d (L174). This proves absence in *this* checkout and no tracked entries in *this* index; it does **not** prove absence from backups, other clones, external hosts or other refs (see §4.1). 2 of them are repointable to a frozen tracked copy (below). |
| **In-project typo** | **1** | `plans/phase3-linux-targets.md:320` → `phase3-wheel极matrix.md` (stray `极`); real file `plans/phase3-wheel-matrix.md` exists (11 426 B) | **Yes**, one-character target fix |

The 85 `.cao-tasks` links reduce to **22 distinct target strings**, all under the same vanished
directory (`…` = `.cao-tasks/20261205-phase0-resume/`):

```
17 × …/e6-execution-runbook.md          10 × …/postfix-SOURCE_HASHES.txt
 8 × …/HANDOFF-2026-12-11-supervisor-restart.md
 7 × …/e6-result-mac.md                  7 × …/e6-result-a37.md
 6 × …/e6-execution-result.md            4 × …/macos-ci-run-result.md
 4 × …/ci-status-20261211.md             3 × …/e5-preflight-runbook.md
 3 × …/e4-execution-result.md            2 × {rebuild-readiness-checklist, postfix-gate-a37-short.json,
     manifest-addendum-20261211, e6-readiness-recheck-20261211, distribution-followup-result}.md/.json
 1 × {postfix-linux-wheel-artifact/ (dir), final-release-state-audit, e6-step3-mac-gate-result,
     e6-step2-mac-transfer-result, e4-wheel-rebuild-runbook, e4-a37-leg-result}.md
```

Only `…/postfix-gate-a37-short.json` has a tracked survivor found so far:
`docs/releases/phase0/postfix-gate-a37-short.json` (2 497 B, frozen) — hence exactly **2 repointable
links** (`plans/e6-verify-completion.md:43` and `:52`), **provided the survivor is verified
identical in content** to what those links intended before repointing. No other survivor has been
searched for across refs or hosts.

### 4.1 Evidence limits (recovery and causality)

- **Absence claims are measured only for this checkout/index and any explicitly checked sources.**
  `find .cao-tasks`, `git ls-files .cao-tasks` (0) and `git check-ignore` (`.gitignore:174`) show the
  tree is not present and not tracked *here*. They do not rule out backups, other clones, the
  Mac/Agent37 hosts, other reachable or unreachable git refs, or other sources that were not
  checked. State the conclusion as "not present in this checkout/index" rather than "cannot be
  restored from this repository"; recovery/repointing remains conditional on locating a source and
  verifying content identity.
- **The 12-12 → today baseline delta is partly explained, partly hypothesis.** Measured: the
  earlier strict run (§8.2 of the execution plan) recorded 236 links / `OK=231 FAIL=5`, four of
  which were bare-`venv/` onnxruntime links (third-party), plus the `phase3-wheel极matrix.md` typo;
  today there are 218 links / `OK=132 FAIL=86`. The documented drop of the `venv/` directory and of
  the `.cao-tasks` session tree is consistent with this, but no source/target inventory of the
  12-12 scan exists to prove that no new content contributed. Treat "caused by the task directory
  disappearing, not by new content" as a **hypothesis**, not a measurement.

Per-source rollup (unchanged from `plans/phase6-link-baseline-s23.md`): `e6-verify-completion` 29,
`release-cut-workflow` 25, `phase3-wheel-matrix` 14, `e6-acceptance-checklist` 9,
`phase3-linux-targets` 4, `phase3-abi3-decision` 3, `phase3-remote-runbook-mac` 2.

Also worth stating in any gate text: **the checker is not wired into CI** — `grep -rn
check_relative_links .github` returns nothing, so FAIL=86 blocks only manual/plan gates.

---

## 5. Mismatches between the plan documents and the real tool

1. **Different script in the plan.** `plans/phase6-execution-plan.md` §3 (L109-129) embeds a
   simplified reference implementation that prints `checked=N missing=M` and skips only
   `('#','http://','https://','mailto:')`. The shipped script prints
   `Scanned … OK=… WARN=… FAIL=…`, adds images/definitions, code stripping, percent-decoding, a
   warn directory and `--json`. Any acceptance text derived from §3 is describing a tool that does
   not exist.
2. **Acceptance wording is unimplementable.** `plans/phase6-c2-rulings-brief.md:7` requires
   `missing=0`; the real tool never prints `missing`. The checkable equivalent is
   `FAIL=0 WARN=0`, exit 0 (`--strict` variant: same, since WARN must be 0).
3. **Stale baseline numbers.** §8.2 (2026-12-12) recorded 324 files / 236 links /
   `OK=231 WARN=0 FAIL=5` (four bare-`venv/` third-party links plus the typo). Today: 218 links /
   `OK=132 FAIL=86`. The measured difference is 18 fewer links and 99 fewer OK / 81 more FAIL.
   The `.cao-tasks` tree and the bare `venv/` both being gone is a plausible explanation, but it is a
   **hypothesis**: no 12-12 source/target inventory exists to prove that new content played no part
   (see §4.1).
4. **`venv` item moot** (§3 above), and `.cao-tasks` is already skipped *as a source*, which the
   precheck text does not distinguish from target-side skipping.

---

## 6. Skip policy: rejected directory-wide skip; unapproved identity-scoped exception requirements

> **Status: not a required fix, not approved, and nothing is implemented here.** The execution plan
> requires zero broken links and strict `FAIL=0 WARN=0`. The existing absolute gate remains
> **blocked at `FAIL=86`** until the failures are resolved or an explicit exception is authorized.

**Rejected / unsafe directory-wide concept (do not implement).** A prior draft proposed skipping
every missing target resolving inside `<root>/.cao-tasks` with a prefix check (`is_skip_target`) and
no per-finding list. That concept is **rejected/illustrative only and unsafe**: it would exempt any
new missing target under that directory (including typos and regressions), so it cannot satisfy the
identity-scoped conditions below. No such code is part of the checker, and this audit proposes no
implementation code.

### 6.1 Required shape of any future identity-scoped exception (unapproved; no code)

- **Owner:** explicit written authorization from the repository operator/maintainer (named in the
  authorization) is required before any exception or checker change; none is granted by this audit.
- **Scope:** exactly the 85 known findings' identities from a fresh inventory — `(source path, line,
  kind, target)` — not a directory prefix. Every other finding, including a new/unmatched typo under
  `.cao-tasks` or a path that merely starts with similar characters, keeps its current FAIL meaning.
- **Inventory:** an independently visible missing-finding inventory must be preserved (`skipped[]`
  with `path`, `line`, `kind`, `target`), so skips are auditable and countable and cannot hide a new
  identity inside an unused directory.
- **Tests before adoption:** existing known links, a newly introduced typo under `.cao-tasks`, an
  existing target, path boundaries (`plans/.cao-tasks`, `..` escapes), and strict-mode behaviour
  (warning-only and clean trees). Counts alone do not prove no new breakage.
- **Gate:** the existing absolute strict gate remains in force (**currently blocked at `FAIL=86`**);
  no exception is approved and no code is changed here.

---

## 7. Re-verification commands (read-only)

**Known limitation:** a clean checker result covers only the script's recognized link patterns
(Markdown inline links/images/reference definitions) in scanned Markdown, and only target
*existence*. It does not validate anchors, prose paths, raw HTML links, links inside skipped source
directories, or case-insensitive hosts. Sign-off based on it is limited to that scope.

**Original gate (still blocked today) — fail-closed strict run:**

Run this block as a standalone shell script. It captures and prints the checker output and finding
count without losing the checker exit status, exits non-zero for **any** non-zero checker exit
(including usage error 3), and also rejects an exit-0 result unless the summary is exactly
`OK=... WARN=0 FAIL=0` and there are no finding lines.

```bash
cd /home/node/work/memdio || exit 1
set -euo pipefail

run_strict_gate() {
  local root="${1:-.}"
  local out rc findings summary
  out="$(mktemp /tmp/opencode/links-strict.XXXXXX.txt)" || return 1
  if python3 scripts/check_relative_links.py --root "$root" --strict >"$out" 2>&1; then
    rc=0
  else
    rc=$?
  fi
  cat "$out"
  findings="$(grep -c '^  /' "$out" || true)"
  summary="$(sed -n '2p' "$out")"
  echo "strict exit=$rc"
  echo "finding count=$findings"
  if [ "$rc" -ne 0 ]; then
    rm -f "$out"
    return "$rc"
  fi
  if ! printf '%s\n' "$summary" | grep -Eq '^OK=[0-9]+  WARN=0  FAIL=0$'; then
    echo "GATE FAILED: unexpected strict summary: $summary" >&2
    rm -f "$out"
    return 1
  fi
  if [ "$findings" -ne 0 ]; then
    echo "GATE FAILED: finding lines present despite exit 0" >&2
    rm -f "$out"
    return 1
  fi
  rm -f "$out"
  return 0
}

set +e
run_strict_gate .
gate_rc=$?
set -e
if [ "$gate_rc" -ne 0 ]; then
  echo "GATE FAILED: strict checker exit=$gate_rc" >&2
  exit "$gate_rc"
fi
echo "GATE PASSED: strict exit=0 WARN=0 FAIL=0"
```

**Gate behaviour probes (offline, outside the repo; after loading `run_strict_gate` above):**

```bash
PROBE=/tmp/opencode/link-gate-probe
rm -rf "$PROBE"; mkdir -p "$PROBE"/clean "$PROBE"/broken "$PROBE"/warn "$PROBE"/notadir
printf '[ok](b.md)\n' > "$PROBE/clean/a.md"; printf '# b\n' > "$PROBE/clean/b.md"
printf '[bad](missing.md)\n' > "$PROBE/broken/a.md"
printf '[future](docs/history/legacy-plans/future.md)\n' > "$PROBE/warn/a.md"
printf 'x\n' > "$PROBE/notadir/file.txt"
for case_dir in clean broken warn notadir/file.txt missing; do
  set +e
  run_strict_gate "$PROBE/$case_dir"
  case_rc=$?
  set -e
  printf 'CASE %s -> gate rc=%s\n' "$case_dir" "$case_rc"
done
```

Verified results with the shipped checker: clean → rc 0 (`OK=1 WARN=0 FAIL=0`, finding count 0);
broken → rc 2 (`FAIL=1`, finding count 1); warning-only → rc 2 under `--strict` (`WARN=1`, finding
count 1; non-strict would return 0, so the gate must keep `--strict`); missing or non-directory root
invocation error → rc 3 (no JSON, usage message). Warning lines and broken lines both appear as
`^  /...` finding lines, so the count includes both.

**Separate, explicitly diagnostic comparison of finding identities** (not a gate; no skip fields,
which would require an unapproved implementation):

```bash
cd /home/node/work/memdio || exit 1
set -euo pipefail
DIAG_JSON="$(mktemp /tmp/opencode/links-now.XXXXXX.json)" || exit 1
DIAG_OUT="$(mktemp /tmp/opencode/links-now.XXXXXX.txt)" || exit 1
rm -f "$DIAG_JSON"   # ensure this run creates it; never reuse a stale report

if python3 scripts/check_relative_links.py --root . --strict --json "$DIAG_JSON" >"$DIAG_OUT" 2>&1; then
  diag_rc=0
else
  diag_rc=$?
fi
cat "$DIAG_OUT"
echo "diagnostic checker exit=$diag_rc"
echo "diagnostic JSON=$DIAG_JSON"

EXPECTED_DIAG_RC=2   # current blocked tree: FAIL=86; change only after a verified clean run
if [ "$diag_rc" -ne "$EXPECTED_DIAG_RC" ]; then
  echo "DIAGNOSTIC FAILED: expected checker exit $EXPECTED_DIAG_RC, got $diag_rc" >&2
  exit 1
fi
if [ ! -s "$DIAG_JSON" ]; then
  echo "DIAGNOSTIC FAILED: JSON report missing or empty: $DIAG_JSON" >&2
  exit 1
fi
python3 - "$DIAG_JSON" <<'PY'
import collections
import json
import sys

d = json.load(open(sys.argv[1]))
broken = d.get("broken")
warnings = d.get("warnings")
if not isinstance(broken, list) or not isinstance(warnings, list):
    print("DIAGNOSTIC FAILED: JSON broken/warnings arrays missing")
    sys.exit(1)
if len(broken) != d.get("fail") or len(warnings) != d.get("warn"):
    print("DIAGNOSTIC FAILED: JSON counters disagree: broken=%d fail=%s warnings=%d warn=%s"
          % (len(broken), d.get("fail"), len(warnings), d.get("warn")))
    sys.exit(1)
print("ok=%d warn=%d fail=%d" % (d["ok"], d["warn"], d["fail"]))
for label, findings in (("broken", broken), ("warnings", warnings)):
    ids = collections.Counter(
        (b["path"], b["line"], b["kind"], b["target"]) for b in findings
    )
    print("%s: distinct=%d total=%d" % (label, len(ids), sum(ids.values())))
    for (path, line, kind, target), n in sorted(ids.items()):
        print("%s: %s:%s  %s  %s (x%d)" % (label, path, line, kind, target, n))
PY
rm -f "$DIAG_JSON" "$DIAG_OUT"
```

Compare broken and warning identities `(path, line, kind, target)` before and after any fix; report
newly introduced and repaired findings separately. A mere count comparison is not enough: an
unchanged `FAIL` total can hide a new break if another one disappears. Do not assert `SKIP` or a
zero-broken result from this diagnostic, and do not use it in place of the strict gate.

**Additional spot checks:**

```bash
grep -n 'phase3-wheel极matrix' plans/phase3-linux-targets.md   # FIX-1: expect no output after fix
git ls-files .cao-tasks | wc -l                                # expect 0 (this index only)
grep -rn 'check_relative_links' .github                        # expect nothing (not in CI)
```

## 8. Grounding

`scripts/check_relative_links.py` L1-17 (contract), L28-47 (regexes/sets), L103-140
(normalize/strip_code/iter), L167-205 (resolve/warn/check_root), L208-276 (CLI/exit) — read in full.
`plans/phase6-link-baseline-s23.md` (classification), `plans/phase6-link-fix-plan-s23.md` (fix
catalogue), `plans/phase6-execution-plan.md` §3/§8 (mismatched script + stale baseline),
`plans/phase6-c2-rulings-brief.md:7` (`missing=0`), `plans/phase6-chunk-precheck.md:16` and
`plans/phase6-docs-merge-map.md:154` (`venv` item). Behaviour claims marked "probe" come from
running the script against `/tmp/opencode/linkprobe`, `/tmp/opencode/lp2`, `/tmp/opencode/lp3`.
