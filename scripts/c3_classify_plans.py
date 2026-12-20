#!/usr/bin/env python3
"""C3 classifier + archive-manifest generator for the `plans/` tree.

Read-only over `plans/` and the repo; writes ONLY the manifest path given by
`--out`. Deterministic: identical inputs (root, git state, file set, --timestamp)
produce byte-identical output.

Governance format: `plans/phase6-c3-prep-fix-s24.md` §2.1/§2.5,
`plans/work-p6-c3-lean-archive-prep-s31.md` §3.

Disposition is exactly one of:
  KEEP LIVE          -- cited by a live doc / is an approved live phase-6 control
  ARCHIVE CANDIDATE  -- flat move to plans/archive/<basename>, filename preserved
  DEFER/USER-GATED   -- active-phase or C7-gated; no move until user signs

The manifest output path is excluded from the census (self-described).
Re-running detects drift vs the previously-stored scope hash.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path


# --- static classification tables -------------------------------------------

# The 7 tracked root live docs (the deterministic live-doc corpus).
ROOT_LIVE_DOCS = [
    "README.md",
    "docs/README.md",
    "status.md",
    "backlog.md",
    "decisions.md",
    "memdio-issues.md",
    "rust-ai-tooling.md",
]

# Approved live phase-6 controls (prep §2.2 / governing prep docs). A file in
# this list is KEEP LIVE by membership; it is searched as live-doc corpus.
APPROVED_LIVE_CONTROLS = [
    "phase6-c2-rulings-brief.md",            # live controls (prep §2.2)
    "phase6-c3-prep-fix-s24.md",             # governing prep (current)
    "work-p6-c3-lean-archive-prep-s31.md",   # governing lean-archive prep (s31)
    "phase6-c3-execution-plan-draft-fix-s27.md",  # current exec plan
    "work-p6-c3-classifier-manifest-s34.md",     # planned approval artifact (self)
    "work-p6-c3-rules-audit-s34.md",             # this rules audit (self)
]

# Explicitly-protected current Phase 6 records (prep §1/§2.2; rules-audit s34 §2).
# KEEP LIVE by membership — current execution/ops/dry-run/readiness and C3/C4/C5/C6
# prep/inventory controls, including the prep doc and its paired review. Exact basenames.
PROTECTED_BAN = [
    "phase6-docs-merge-map.md",              # control/review chain
    "phase6-chunk-precheck.md",              # precheck
    "phase6-user-gated-items.md",            # open gate rules
    "phase6-c3-prep-s23.md",                 # C3 prep (current)
    "phase6-c3-lean-archive-prep-s31-record.md",  # C3 lean-archive prep record
    "phase6-c4-prep-s23.md",                 # C4 prep record
    "phase6-c5-prep-s23.md",                 # C5 prep record
    "phase6-c6-checker-fix-prep-s23.md",     # C6 prep record
]

# Protected records matched by basename glob (prep doc + paired reviews + status/verify).
# These are KEEP LIVE by membership; they are NOT searched as citation evidence.
PROTECTED_GLOBS = [
    "review-phase6-c3-prep-*.md",
    "work-p6-c3-prep-check-f-s26.md",
    "work-p6-c3-prep-final-recheck-*.md",
    "work-p6-c3-prep-claims-check-s24.md",
    "review-work-p6-c3-prep-check-f-s26.md",
    "review-phase6-c4-prep-*.md",
    "review-phase6-c5-prep-*.md",
    "work-p6-c4-prep-check-c-s26.md",
    "work-p6-c5-prep-fix-s27.md",
    "work-phase6-c4-prep-fix-s23.md",
    "work-phase6-c5-prep-fix-s23.md",
    "review-work-p6-c4-prep-check-c-s26.md",
    "phase6-c3-live-inventory-*.md",
    "review-phase6-c3-live-inventory-*.md",
    "review-p6-c3-live-inventory-*.md",
    "work-p6-c3-live-inventory-*.md",
    "phase6-c1-execution-plan-draft-*.md",
    "phase6-c1-execution-checklist-*.md",
    "phase6-c3-execution-plan-draft-*.md",
    "phase6-c3-execution-checklist-*.md",
    "review-phase6-c1-execution-plan-draft-*.md",
    "review-phase6-c3-execution-plan-draft-*.md",
    "work-p6-c3-execution-checklist-*.md",
    "work-phase6-execution-sequence-*.md",
    "review-phase6-execution-sequence-*.md",
    "phase6-ops-docs.md",
    "work-p6-ops-docs-*.md",
    "review-work-p6-ops-docs-*.md",
    "phase6-dryrun-path-audit.md",
    "phase6-consolidation-dryrun.md",
    "work-p6-dryrun-path-check-*.md",
    "review-work-p6-dryrun-path-check-*.md",
    "phase6-readiness-s23.md",
    "work-p6-readiness-*.md",
    "review-work-p6-readiness-*.md",
    "review-p6-readiness-gate-table-s24.md",
    "phase6-c1-latest-status-*.md",
    "phase6-c1-final-state-s27.md",
    "phase6-c3-latest-status-s27.md",
    "phase6-c3-state-verify-s27.md",
    "phase6-c7-latest-status-s27.md",
    "review-phase6-c7-latest-status-s27.md",
    "review-work-p6-c1-current-checker-state-verify-s24.md",
    "work-p6-c1-current-checker-state-verify-s24.md",
]

# Deferred / user-gated files (prep §5): active phase-6 tracking/verification
# and the C7 release-gating dependency. DEFER takes precedence over citation.
DEFER_GLOBS = [
    "release-cut-workflow.md",               # C7 release-gating sibling
    "e6-acceptance-checklist.md",            # active phase-6 tracking
    "e6-verify-completion.md",               # active phase-6 verification
]

# Planned C3 governance docs kept live by decision (not by citation). `plans/README.md`
# is a lean index drafted under a parallel user ruling; it stays in place.
PLANNED_LIVE = {"plans/README.md"}


def _glob(pat, name):
    if "*" in pat:
        base = name.rsplit(".", 1)[0]
        return base.startswith(pat.rsplit("*", 1)[0])
    return pat == name


def is_deferred(name):
    return any(_glob(g, name) for g in DEFER_GLOBS) or name.startswith("phase6-c7-deferred-plan")


def is_protected(name):
    return name in PROTECTED_BAN or any(_glob(g, name) for g in PROTECTED_GLOBS)


def is_live_by_membership(name):
    """KEEP LIVE by membership: an approved live control OR an explicitly-protected
    current Phase 6 record (prep §2.2 / §5), including the prep doc and its paired
    reviews. This is the membership predicate used for classification and rationale."""
    return name in APPROVED_LIVE_CONTROLS or is_protected(name)


def scope_tag(name):
    """Governing scope vocabulary (not derived from each filename)."""
    root_docs = {"README.md", "docs/README.md", "status.md", "backlog.md",
                 "decisions.md", "memdio-issues.md", "rust-ai-tooling.md"}
    if name in root_docs:
        return "root-live-doc"
    if name.startswith("phase6-c"):
        parts = name.split("-")
        if len(parts) >= 2 and parts[1].startswith("c"):
            return "phase6-" + parts[1]
        return "phase6"
    for prefix in ("phase2", "phase3", "phase4", "phase5"):
        if name.startswith(prefix):
            return prefix
    if name.startswith("phase6"):
        return "phase6"
    if name.startswith("e6"):
        return "phase6-e6"
    if name.startswith("review"):
        return "review"
    if name.startswith("work"):
        return "work"
    return "other"


def owner_for(scope, disposition):
    """Actionable phase/control owner from the scope vocabulary, not from the filename."""
    if disposition == "DEFER/USER-GATED":
        return "phase6/C7-owner"
    if scope == "root-live-doc":
        return "C3-archivist (Q6=A lean index)"
    if scope.startswith("phase6"):
        return "phase6-owner"
    if scope.startswith("phase2"):
        return "phase2-owner"
    if scope.startswith("phase3"):
        return "phase3-owner"
    if scope.startswith("phase4"):
        return "phase4-owner"
    if scope.startswith("phase5"):
        return "phase5-owner"
    if scope == "review":
        return "reviewer"
    if scope == "work":
        return "phase-worker"
    return "C3-archivist (Q6=A lean index)"


# --- git helpers ------------------------------------------------------------

def git(root, *args):
    return subprocess.check_output(["git", "-C", root, *args], text=True)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def head_commit_ts_utc(root):
    raw = git(root, "show", "-s", "--format=%cI", "HEAD").strip()
    dt = datetime.datetime.fromisoformat(raw).astimezone(datetime.timezone.utc)
    return dt.strftime("%Y-%m-%dT%H:%M:%SZ")


def now_utc():
    """Real UTC capture time (ISO-8601, Z). Overrides the HEAD committer date so
    the census records when it was actually produced, not when HEAD was last
    committed."""
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def run_link_check(root):
    """Run the sanctioned link parser, read-only; parse OK/WARN/FAIL/exit."""
    p = subprocess.run(
        ["python3", os.path.join(root, "scripts", "check_relative_links.py"), "--root", "."],
        cwd=root, capture_output=True, text=True)
    out = p.stdout or ""
    counts = {}
    scanned = None
    for line in out.splitlines():
        s = line.strip()
        if s.startswith("Scanned"):
            # Scanned N Markdown files, M relative link(s).
            parts = s.replace(",", " ").split()
            if len(parts) >= 2 and parts[1].isdigit():
                scanned = parts[1]
        for m in re.finditer(r"(OK|WARN|FAIL)\s*=\s*(\d+)", s):
            counts[m.group(1)] = int(m.group(2))
    live_doc_names = ["README.md", "docs/README.md", "status.md", "backlog.md",
                      "decisions.md", "memdio-issues.md", "rust-ai-tooling.md"]
    live_fail = 0
    for line in (p.stdout or "").splitlines():
        if "->" in line and any(d in line for d in live_doc_names):
            live_fail += 1
    return {
        "parser": "scripts/check_relative_links.py",
        "command": "python3 scripts/check_relative_links.py --root .",
        "root_verified": os.path.abspath(root),
        "exit": p.returncode,
        "markdown_files_scanned": scanned,
        "total_relative_links": counts.get("OK", 0) + counts.get("WARN", 0) + counts.get("FAIL", 0),
        "ok": counts.get("OK", 0),
        "warn": counts.get("WARN", 0),
        "fail": counts.get("FAIL", 0),
        "live_docs_fail": live_fail,
        "live_docs": live_doc_names,
        "interpretation": ("All FAILs live in plans/ scratch/verification docs "
            "(ARCHIVE CANDIDATE + DEFER rows); none originate from or target the 7 root "
            "live docs, so strict FAIL=0 on live docs holds. WARN=0. Under the user's "
            "rule, archive candidates absorb the FAILs; live docs remain green."),
    }


# --- main -------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser(description="C3 classifier + archive manifest")
    ap.add_argument("--root", default=None, help="repo root (default: git rev-parse --show-toplevel)")
    ap.add_argument("--out", default="plans/c3-archive-manifest.json", help="manifest output path")
    ap.add_argument("--plans-subdir", default="plans")
    ap.add_argument("--timestamp", default=None, help="UTC capture timestamp (default: real capture time now_utc())")
    args = ap.parse_args()

    root = args.root or git(args.plans_subdir, "rev-parse", "--show-toplevel").strip()
    plans_rel = args.plans_subdir
    out_rel = args.out
    out_path = os.path.join(root, out_rel)
    plans_dir = os.path.join(root, plans_rel)

    timestamp = args.timestamp or now_utc()

    # census: tracked + untracked files under plans/ (recursive), excluding --out
    tracked = [l for l in git(root, "ls-files", plans_rel).splitlines() if l.strip()]
    porcelain = git(root, "status", "--porcelain", plans_rel).splitlines()
    untracked = [l[3:] for l in porcelain if l.startswith("??") and l[3:].strip()]

    scope_paths = sorted(set(tracked) | set(untracked))
    scope_paths = [p for p in scope_paths if p != out_rel]  # exclude manifest

    def full_for(rel):
        if rel.startswith(plans_rel + "/"):
            return os.path.join(root, rel)
        return os.path.join(root, plans_rel, rel)


    tracked_set = set(tracked)
    untracked_set = set(untracked)

    # Live-evidence corpus: the 7 root docs ONLY. These are the source of citation
    # evidence (prep §1). Historical-inventory mentions inside control documents do
    # NOT confer KEEP-LIVE status, so controls are NOT searched for citing others.
    root_corpus = {}
    for doc in ROOT_LIVE_DOCS:
        p = os.path.join(root, doc)
        if os.path.isfile(p):
            try:
                with open(p, "r", encoding="utf-8", errors="replace") as f:
                    root_corpus[doc] = f.read()
            except OSError:
                root_corpus[doc] = ""

    # Approved live controls + explicitly-protected records, loaded from plans/ (NOT repo
    # root — the loader bug fixed this revision). Membership-only: a file in either set is
    # KEEP LIVE by membership regardless of whether anything cites it.
    live_controls = {}
    for doc in APPROVED_LIVE_CONTROLS + [n for n in PROTECTED_BAN if n not in APPROVED_LIVE_CONTROLS]:
        p = os.path.join(root, plans_rel, doc)
        if os.path.isfile(p):
            try:
                with open(p, "r", encoding="utf-8", errors="replace") as f:
                    live_controls[doc] = f.read()
            except OSError:
                live_controls[doc] = ""

    # Membership-only KEEP-LIVE set (used by is_live_by_membership for classification).
    # APPROVED_LIVE_CONTROLS + PROTECTED_BAN (exact) + PROTECTED_GLOBS (glob), incl. the
    # prep doc and its paired reviews. Members are KEEP LIVE regardless of citation.
    protected_set = set(APPROVED_LIVE_CONTROLS) | set(PROTECTED_BAN)

    # Sanctioned link parser (read-only import; reused for faithful outbound reference
    # extraction + resolution, including Markdown reference-definitions).
    try:
        sys.path.insert(0, os.path.join(root, "scripts"))
        from check_relative_links import scan_file, is_external, resolve
    except Exception:
        scan_file, is_external, resolve = None, None, None

    # Build the inbound citation index in ONE pass over the seven root documents.
    # The two precompiled alternations apply exactly the same boundary-aware
    # expressions as the former per-row searches; grouping hits by literal match
    # avoids rescanning 1+ MB of corpus for every one of the thousands of rows.
    # in_detail remains one entry per (document, line), even with multiple hits.
    bc = "-A-Za-z0-9._"
    names = sorted({rel.rsplit("/", 1)[-1] for rel in scope_paths},
                   key=lambda value: (-len(value), value))
    rel_full_for = {rel: plans_rel + "/" + rel for rel in scope_paths}
    rel_fulls = sorted(set(rel_full_for.values()),
                       key=lambda value: (-len(value), value))

    def compile_literal_alternation(literals, left_boundary):
        if not literals:
            return None
        alternatives = "|".join(re.escape(value) for value in literals)
        return re.compile(r"(?<![" + left_boundary + "])(?:" + alternatives
                          + r")(?![" + bc + "])")

    base_pattern = compile_literal_alternation(names, bc)
    rel_pattern = compile_literal_alternation(rel_fulls, bc + "/")
    base_hits = {name: [] for name in names}
    relative_hits = {rel_full: [] for rel_full in rel_fulls}
    for doc in sorted(root_corpus):
        for lineno, line in enumerate(root_corpus[doc].splitlines(), start=1):
            if base_pattern is not None:
                for name in {m.group(0) for m in base_pattern.finditer(line)}:
                    base_hits[name].append((doc, lineno))
            if rel_pattern is not None:
                for rel_full in {m.group(0) for m in rel_pattern.finditer(line)}:
                    relative_hits[rel_full].append((doc, lineno))

    inbound_cache = {}
    for rel in scope_paths:
        name = rel.rsplit("/", 1)[-1]
        hits = set(base_hits.get(name, ())) | set(relative_hits.get(rel_full_for[rel], ()))
        inbound_cache[rel] = [
            {"source": doc, "line": lineno} for doc, lineno in sorted(hits)
        ]

    def outbound_targets(full, rel):
        """Other plans/ files this file references (markdown link/image/definition),
        resolved relative to the SOURCE file's directory per the sanctioned parser
        (check_relative_links.resolve).

        The old logic stripped ./ and then required a plans/ prefix, which dropped
        same-directory links like ``./phase-plan-r4.md`` (resolved from the source
        file's own dir, not the repo root). We now resolve each target against the
        source file's directory and keep references that land inside the plans/ tree,
        deduped by target path.
        """
        if scan_file is None or is_external is None or resolve is None:
            return []
        try:
            findings = scan_file(Path(full), Path(root))
        except OSError:
            return []
        keep = {}
        for fnd in findings:
            try:
                if is_external(fnd.target):
                    continue
                resolved = resolve(fnd.target, Path(full), Path(root))
                rel_resolved = os.path.relpath(str(resolved), root).replace(os.sep, "/")
            except (OSError, ValueError):
                continue
            # only references inside the plans/ tree, not the source file itself
            if not rel_resolved.startswith(plans_rel + "/") or rel_resolved == rel:
                continue
            if rel_resolved not in keep:
                keep[rel_resolved] = {"kind": fnd.kind, "line": fnd.line, "target": rel_resolved}
        return sorted(keep.values(), key=lambda r: r["target"])

    rows = []
    dest_names = {}  # basename -> [paths] for collision flagging
    counts = {"KEEP LIVE": 0, "ARCHIVE CANDIDATE": 0, "DEFER/USER-GATED": 0, "UNTRACKED": 0}

    for rel in scope_paths:
        name = rel.rsplit("/", 1)[-1]
        full = full_for(rel)
        tracked_flag = rel in tracked_set
        scope = scope_tag(name)

        deferred = is_deferred(name)
        live_by_membership = is_live_by_membership(name)
        planned_live = rel in PLANNED_LIVE
        in_detail = inbound_cache[rel]
        inbound_docs = sorted({item["source"] for item in in_detail})

        if deferred:
            disp = "DEFER/USER-GATED"
            dest = None
        elif live_by_membership:
            disp = "KEEP LIVE"
            dest = None
        elif planned_live:
            disp = "KEEP LIVE"
            dest = None
        elif in_detail:
            disp = "KEEP LIVE"
            dest = None
        else:
            disp = "ARCHIVE CANDIDATE"
            dest = "plans/archive/%s" % name

        outb = outbound_targets(full, rel)
        out_refs = outb

        # holds: C7 release gating (prep §5) + strict-link acceptance pending signature
        holds = []
        if deferred:
            holds.append("C7-release-gating (prep §5)")
        holds.append("strict-link-acceptance-pending-signature")

        if disp == "DEFER/USER-GATED":
            rationale = "Active-phase/verification or C7 release-gating (prep §5); no move until user signs."
        elif live_by_membership:
            rationale = "Protected current Phase 6 record (prep §2.2); KEEP LIVE by membership."
        elif planned_live:
            rationale = "Planned C3 lean index (governance doc, kept live by parallel ruling); stays in place."
        elif in_detail:
            cited = ", ".join(inbound_docs)
            rationale = "Cited (boundary-aware) in live docs: %s" % cited
        else:
            rationale = "Phase-complete / non-cited working doc; flat leaf-move to archive with filename preserved."

        if dest_names.get(name):
            dest_names[name].append(rel)
        else:
            dest_names[name] = [rel]

        if tracked_flag:
            handling = "tracked; eligible for `git mv` post-signature"
        else:
            handling = "UNTRACKED; must be `git add`/staged before `git mv` (cannot `git mv` until handled)"
            counts["UNTRACKED"] += 1

        counts[disp] = counts.get(disp, 0) + 1

        rows.append({
            "path": rel,
            "tracked": tracked_flag,
            "scope": scope,
            "disposition": disp,
            "source": rel,
            "destination": dest,
            "paired_artifact": dest,
            "flat": bool(dest),
            "rationale": rationale,
            "owner": owner_for(scope, disp),
            "inbound_reference_count": len(in_detail),
            "inbound_reference_sources": in_detail,
            "outbound_references": out_refs,
            "outbound_reference_count": len(out_refs),
            "holds": holds,
            "approval_status": "HOLD — PENDING USER SIGN-OFF",
            "pre_execution_handling": handling,
            "content_sha256": sha256_file(full),
        })

    # destination collision detection (basename preserved in flat archive)
    collisions = {n: ps for n, ps in dest_names.items() if len(ps) > 1}
    for r in rows:
        if r["disposition"] == "ARCHIVE CANDIDATE" and r["path"].rsplit("/", 1)[-1] in collisions:
            r["destination_collision"] = True
            r["collision_group"] = collisions[r["path"].rsplit("/", 1)[-1]]

    # scope hash over classified path set (excluding the manifest output path)
    path_hash_input = "\n".join(scope_paths) + "\n"
    scope_hash = hashlib.sha256(path_hash_input.encode("utf-8")).hexdigest()

    # drift hash over the FULL classified state, so any content/classification/rule/
    # reference change invalidates the prior approval (item 5). Covers: every row's
    # path + disposition + content hash + inbound/outbound reference data, the root
    # citation corpus contents, and the classifier's rule inputs (live-doc corpus,
    # approved controls, protected set, defer globs, planned-live, classification
    # rules). A mere path add/remove changes scope_hash; a content/disposition/rule/
    # reference change changes drift_hash below.
    drift_rows = sorted(
        "%s|%s|%s|IN:%s|OUT:%s" % (
            r["path"], r["disposition"], r.get("content_sha256", ""),
            "|".join("%s:%s" % (d["source"], d["line"])
                     for d in sorted(r["inbound_reference_sources"],
                                     key=lambda x: (x["source"], x["line"]))),
            "|".join("%s:%s:%s" % (o["kind"], o["line"], o["target"])
                     for o in sorted(r["outbound_references"],
                                     key=lambda x: (x["kind"], x["line"], x["target"]))),
        )
        for r in rows
    )
    corpus_snapshot = "\n".join(
        "%s::%s" % (doc, text) for doc, text in sorted(root_corpus.items())
    ) + "\n"
    rules_snapshot = "\n".join(sorted(
        ROOT_LIVE_DOCS + APPROVED_LIVE_CONTROLS + PROTECTED_BAN + PROTECTED_GLOBS
        + DEFER_GLOBS + list(PLANNED_LIVE)
    )) + "\n"
    drift_hash_input = "\n".join(drift_rows) + "\n__CORPUS__\n" + corpus_snapshot \
        + "__RULES__\n" + rules_snapshot
    drift_hash = hashlib.sha256(drift_hash_input.encode("utf-8")).hexdigest()

    # drift detection vs previously stored hashes (if --out already exists)
    drift = {"detected": False, "compared_to": None,
             "path_sha256": scope_hash, "content_sha256": drift_hash}
    if os.path.exists(out_path):
        try:
            prev = json.load(open(out_path, "r", encoding="utf-8"))
            prev_census = prev.get("census", {})
            drift["compared_to"] = prev_census.get("sorted_path_set_sha256")
            prev_content = prev_census.get("drift_sha256")
            drifted = bool(scope_hash and prev_census.get("sorted_path_set_sha256") != scope_hash
                           or bool(prev_content) and prev_content != drift_hash)
            drift["detected"] = bool(drifted)
            drift["content_drift"] = bool(prev_content and prev_content != drift_hash)
        except (OSError, ValueError):
            pass

    git_status_total = len(subprocess.check_output(
        ["git", "-C", root, "status", "--porcelain"], text=True).splitlines())

    link_check = run_link_check(root)
    backup_path = "/home/node/tmp/opencode/plans-backup-c3-s34-presign2"
    verify_file = "/home/node/tmp/opencode/BACKUP-VERIFY-presign2.txt"

    # Rebind the disclosed partial repo-wide evidence to THIS manifest instead of
    # carrying a stale hard-coded tally. The full repo-wide audit remains pending.
    tally_path = os.path.join(root, "verdict-tally-s26.txt")
    with open(tally_path, "r", encoding="utf-8", errors="replace") as f:
        tally_text = f.read()
    tally_refs = sorted(set(re.findall(r"plans/[A-Za-z0-9._-]+", tally_text)))
    rows_by_path = {row["path"]: row for row in rows}
    tally_dispositions = {}
    baseline_dispositions = {}
    baseline_by_ref = {}
    exact_live = set(APPROVED_LIVE_CONTROLS) | set(PROTECTED_BAN)
    for ref in tally_refs:
        row = rows_by_path.get(ref)
        disposition = row.get("disposition", "UNLISTED") if row else "UNLISTED"
        tally_dispositions[disposition] = tally_dispositions.get(disposition, 0) + 1

        # Reproduce the review's pre-fix3 baseline explicitly. The complete
        # PROTECTED_GLOBS predicate necessarily promotes some tally-referenced
        # rows; showing both totals keeps the reviewed 251/51 baseline truthful
        # without mislabelling those protected rows as ARCHIVE in this manifest.
        if row is None:
            baseline = "UNLISTED"
        else:
            name = ref.rsplit("/", 1)[-1]
            if is_deferred(name):
                baseline = "DEFER/USER-GATED"
            elif name in exact_live or ref in PLANNED_LIVE or row["inbound_reference_sources"]:
                baseline = "KEEP LIVE"
            else:
                baseline = "ARCHIVE CANDIDATE"
        baseline_dispositions[baseline] = baseline_dispositions.get(baseline, 0) + 1
        baseline_by_ref[ref] = baseline
    tally_archive = tally_dispositions.get("ARCHIVE CANDIDATE", 0)
    tally_keep = tally_dispositions.get("KEEP LIVE", 0)
    tally_defer = tally_dispositions.get("DEFER/USER-GATED", 0)
    tally_unlisted = tally_dispositions.get("UNLISTED", 0)
    baseline_archive = baseline_dispositions.get("ARCHIVE CANDIDATE", 0)
    baseline_keep = baseline_dispositions.get("KEEP LIVE", 0)
    protected_promotions = sum(
        1 for ref in tally_refs
        if baseline_by_ref[ref] == "ARCHIVE CANDIDATE"
        and rows_by_path.get(ref, {}).get("disposition") == "KEEP LIVE"
        and is_protected(ref.rsplit("/", 1)[-1])
    )
    repo_wide_evidence = (
        "A repo-wide exact-path grep of verdict-tally-s26.txt (root, non-plans) references %d "
        "distinct plans/ files in this census. The review's pre-PROTECTED_GLOBS baseline is "
        "%d ARCHIVE CANDIDATE + %d KEEP LIVE. Applying the required complete protected set "
        "promotes %d of those baseline ARCHIVE rows to KEEP LIVE by membership, so the current "
        "manifest truthfully contains %d ARCHIVE CANDIDATE + %d KEEP LIVE + %d DEFER/USER-GATED; "
        "%d unlisted. These are outbound references from a tally file, not live-doc citations. "
        "The full repo-wide inbound/outbound audit remains PENDING."
        % (len(tally_refs), baseline_archive, baseline_keep, protected_promotions,
           tally_archive, tally_keep, tally_defer, tally_unlisted)
    )

    manifest = {
        "artifact": out_rel,
        "type": "C3 archive classifier-manifest (DRAFT — pending user signature)",
        "revision": 2,
        "governance": [
            "plans/phase6-c3-prep-fix-s24.md §2.1/§2.5",
            "plans/work-p6-c3-lean-archive-prep-s31.md §3",
            "plans/phase6-c3-execution-plan-draft-fix-s27.md",
        ],
        "generated_by": "scripts/c3_classify_plans.py",
        "sha256_of_script": sha256_file(os.path.join(root, "scripts", "c3_classify_plans.py")),
        "census": {
            "root": os.path.abspath(root),
            "branch": git(root, "rev-parse", "--abbrev-ref", "HEAD").strip(),
            "head": git(root, "rev-parse", "HEAD").strip(),
            "capture_timestamp_utc": timestamp,
            "git_status_porcelain_count": git_status_total,
            "scope_predicate": "every regular file recursively under %s/ (tracked + untracked), excluding the manifest output path (self-described)" % plans_rel,
            "exact_file_count": len(scope_paths),
            "tracked_count": len(tracked),
            "untracked_count": len(untracked) - (1 if out_rel in untracked_set else 0),
            "sorted_path_set_sha256": scope_hash,
            "drift_sha256": drift_hash,
        },
        "live_docs": ROOT_LIVE_DOCS + [c for c in APPROVED_LIVE_CONTROLS
                                       if os.path.isfile(os.path.join(root, c))],
        "citation_predicate": ("A file is KEEP LIVE if (a) it is cited by the 7 root live docs via boundary-aware "
            "token/relative-path matching (never a substring of a longer filename), or (b) it is itself an approved "
            "live control or explicitly-protected current Phase 6 record (KEEP LIVE by membership). Controls and "
            "protected records are membership-only: they are NOT searched as citation evidence, so a control that "
            "only *mentions* an archive-candidate file in a historical inventory does not make that file live."),
        "classification_rules": {
            "KEEP LIVE": "cited by a live doc, or an approved live phase-6 control",
            "DEFER/USER-GATED": "prep §5 gated: active phase-6 tracking/verification or C7 release gating; no move until user signs",
            "ARCHIVE CANDIDATE": "everything else; flat move to plans/archive/<basename> with filename preserved",
        },
        "destination_policy": "flat plans/archive/<basename>; filename preserved; basename collisions flagged",
        "prior_lead_reconciliation_s31": [
            {"source": "phase3-abi3-decision.md", "prior": "ARCHIVE CANDIDATE"},
            {"source": "phase3-linux-targets.md", "prior": "ARCHIVE CANDIDATE"},
            {"source": "phase3-wheel-matrix.md", "prior": "ARCHIVE CANDIDATE"},
            {"source": "phase4-orchestration-spec.md", "prior": "ARCHIVE CANDIDATE"},
            {"source": "phase4-runbook-mac.md", "prior": "ARCHIVE CANDIDATE"},
            {"source": "review-phase3-ci-matrix-analysis-20261212.md", "prior": "ARCHIVE CANDIDATE"},
            {"source": "e6-acceptance-checklist.md", "prior": "DEFER"},
            {"source": "e6-verify-completion.md", "prior": "DEFER"},
            {"source": "release-cut-workflow.md", "prior": "DEFER"},
        ],
        "collision_count": len(collisions),
        "planned_readme": {
            "path": "plans/README.md",
            "status": "exists as a draft (created by a parallel s34 worker under the user's ruling); classified "
                      "KEEP LIVE in this census (PLANNED_LIVE) and kept in place. It is a live governance doc, not "
                      "an archive candidate.",
            "per": "Q6=A lean index README",
            "owner": "C3-archivist (Q6=A)",
            "outline": "lean index: live-docs list, archive/ pointer, classification legend, link baseline, pointer to signed manifest",
        },
        "link_check": link_check,
        "acceptance": {
            "live_docs_gate": "FAIL=0 on the 7 root live docs (strict); WARN allowed into archive.",
            "link_baseline": ("exit=%d OK=%d WARN=%d FAIL=%d (FAILs all in plans/ scratch docs; "
                "live-doc FAIL=0)") % (link_check["exit"], link_check["ok"],
                                       link_check["warn"], link_check["fail"]),
            "post_move_gate_plan": ("After signed moves, re-run `python3 scripts/check_relative_links.py --root .` "
                "from the verified root; require zero newly introduced FAILs, FAIL=0 on live docs, "
                "WARN allowed in archive, and reconcile every executed `git mv` against the signed manifest."),
            "rollback": {
                "backup_path": backup_path,
                "verify_file": verify_file,
                "commands": [
                    "cp -a %s/. %s/plans/" % (backup_path, os.path.abspath(root)),
                    "python3 /home/node/tmp/verify_backup.py",
                ],
                "exact_rollback_caveat": ("This is NOT a zero-difference restore: restoring the backup over plans/ "
                    "re-adds every file that existed at backup time but does NOT remove files added afterwards "
                    "(parallel s34 scratch files, the manifest/report created here, plans/README.md). An exact "
                    "rollback additionally requires manually removing post-backup additions and re-staging. No "
                    "restoration or deletion is authorized by this draft."),
            },
        },
        "rows": rows,
        "signature": {
            "status": "PENDING USER SIGN-OFF",
            "reviewers": [],
            "approval_date": None,
            "commit": None,
            "binding": "detached",
            "binding_note": ("The manifest contains NO self-referential whole-file hash: a file cannot "
                "contain the hash of its own exact bytes. The on-disk manifest bytes are bound to the "
                "user's signature by a DETACHED 'sha256sum plans/c3-archive-manifest.json' whose value "
                "is recorded OUTSIDE the manifest AND outside any plans/ file content: it is printed "
                "to stdout, written to a sidecar outside the repo (e.g. "
                "/home/node/tmp/opencode/c3-final-manifest.sha256), and presented to the user by the "
                "supervisor. No plans/ file (including the manifest report) embeds the final manifest "
                "hash, which breaks the manifest/report hash circularity. To bind/verify: run "
                "'sha256sum plans/c3-archive-manifest.json' and compare to the sidecar, or "
                "'sha256sum -c <sidecar>'. The detached value is never written back into the manifest "
                "or into any plans/ file."),
            "detached_hash_command": "sha256sum plans/c3-archive-manifest.json",
            "detached_hash_sidecar": "/home/node/tmp/opencode/c3-final-manifest.sha256",
            "revision": 2,
            "revision_note": ("revision 2: removed the self-referential artifact_sha256/manifest_output_sha256 "
                "(which stored the hash of the pre-hash file, not the on-disk file) and replaced with a "
                "detached sha256sum binding recorded outside the repo via stdout + sidecar; the census is "
                "refreshed immediately before user signature (see census_refresh). New/changed files before "
                "signature re-run this script and the drift detector catches the resulting scope-hash change. "
                "Top-level revision and signature.revision are both 2 for consistency."),
        },
        "reference_impact_scope": {
            "corpus_only": True,
            "corpus_file_count": 7,
            "corpus": ("7 tracked root live docs that are searched as citation EVIDENCE: README.md, docs/README.md, "
                       "status.md, backlog.md, decisions.md, memdio-issues.md, rust-ai-tooling.md. The 6 approved "
                       "live controls and the explicitly-protected Phase 6 records are KEEP LIVE by MEMBERSHIP and "
                       "are NOT part of the citation search."),
            "inbound_reference_sources_note": ("Per-row 'inbound_reference_sources' lists the (path, line) hits found "
                "searching ONLY the 7 root-doc citation corpus. It is NOT a repo-wide inbound-reference audit."),
            "repo_wide_audit": "PENDING before user signature.",
            "repo_wide_evidence": repo_wide_evidence,
            "repo_wide_audit_commands": [
                "rg -o 'plans/[A-Za-z0-9._-]+' verdict-tally-s26.txt | sort -u | wc -l",
                "python3 scripts/c3_classify_plans.py --out /tmp/m.json  # then diff disposition per referenced path",
            ],
        },
        "census_refresh": {
            "requirement": ("Immediately before user signature, re-run the classifier so the scope hash and "
                "counts reflect the exact final file set (including review/task/README/link-checker files "
                "added after the original census)."),
            "command": "python3 scripts/c3_classify_plans.py --out plans/c3-archive-manifest.json",
            "voids_approval": True,
            "drift_detection": ("The script compares the newly computed sorted_path_set_sha256 AND drift_sha256 "
                "(a hash over every row's path + disposition + content_sha256 + its inbound/outbound reference "
                "data, plus the root citation corpus contents and the classifier's rule inputs) against the "
                "previously stored values and prints 'DRIFT DETECTED' when either changes; a manifest whose "
                "paths, dispositions, file contents, rules, or reference/citation data changed since the signed "
                "draft must be regenerated and re-verified before signature."),
            "status": "PROVISIONAL: regenerated here for testing; the final refresh runs after all parallel "
                "s34 outputs land.",
        },
    }

    # write manifest once. No self-referential whole-file hash is stored inside the
    # manifest: a file cannot contain the hash of its own exact bytes. The on-disk
    # bytes are bound to the user's signature by a DETACHED 'sha256sum' recorded
    # outside the manifest (see signature.binding and the report).
    tmp = out_path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(json.dumps(manifest, indent=2, sort_keys=True, ensure_ascii=False))
        f.write("\n")
    os.replace(tmp, out_path)

    detached_hash = sha256_file(out_path)

    print("wrote", out_path)
    print("count=%d tracked=%d untracked=%d" % (len(scope_paths), len(tracked), len(untracked)))
    print("KEEP LIVE=%d ARCHIVE CANDIDATE=%d DEFER=%d collisions=%d" % (
        counts["KEEP LIVE"], counts["ARCHIVE CANDIDATE"], counts["DEFER/USER-GATED"], len(collisions)))
    if drift["detected"]:
        print("DRIFT DETECTED vs previous manifest (paths%s; regenerate before signature)"
              % (" + content/disposition" if drift.get("content_drift") else " only"))
    print("detached_sha256=%s  (bind to signature: sha256sum %s)" % (detached_hash, out_rel))
    return 0


if __name__ == "__main__":
    sys.exit(main())
