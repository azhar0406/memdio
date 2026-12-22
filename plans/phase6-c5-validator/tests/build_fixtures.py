#!/usr/bin/env python3
"""Build isolated fixtures for C5 validator V1-V7 tests (revision 4).

All Git fixtures use hermetic `git init` in a temp dir so tests run without
parent Git metadata. Covers all R2 correction groups 3-10.

Fixture root is EXTERNAL to the repository scanned scope (closed vote
v1797787142 B): `C5_FIXTURE_ROOT` if set, else `$TMPDIR` (respecting the
environment), else `/home/node/tmp/opencode`; the generated tree lands in
`<root>/c5-validator-fixtures-s40`. A root inside the repository fails closed
at import so fixtures can never be re-scanned by the strict link gate.
"""
import hashlib, json, os, shutil, subprocess
from pathlib import Path

def _repo_root() -> Path | None:
    p = Path(__file__).resolve()
    for anc in [p.parent, *p.parents]:
        if (anc / ".git").exists():
            return anc
    return None

def _fixture_root() -> Path:
    base = os.environ.get("C5_FIXTURE_ROOT") or os.environ.get("TMPDIR") or "/home/node/tmp/opencode"
    root = Path(base) / "c5-validator-fixtures-s40"
    repo = _repo_root()
    if repo is not None and root.resolve() != repo and repo in root.resolve().parents:
        raise RuntimeError(f"fixture root {root} is inside repository scope {repo}")
    return root

FIXTURES = _fixture_root()
SCOPE_VOCAB = ["review","evidence","analysis","verification","gates","phase-plans","phase-specific","workflows","addenda","work","legacy-roadmap"]

def sha256_text(t): return hashlib.sha256(t.encode("utf-8")).hexdigest()

def _rm():
    if FIXTURES.exists(): shutil.rmtree(FIXTURES)
    FIXTURES.mkdir(parents=True)

def _wf(d, name, content):
    d.mkdir(parents=True, exist_ok=True)
    p = d / name; p.write_text(content, encoding="utf-8"); return p

def make_frozen_row(n, src, dst, scope, tracked, dirty, lines, sha):
    return f"| {n} | `{src}` → `{dst}` | `{scope}` | {tracked} | {dirty} | {lines} | `{sha}` |"

def make_rewrite_row(n, cls, file, line, kind, old, new, owner):
    return f"| {n} | {cls} | `{file}` | {line} | {kind} | `{old}` → `{new}` | {owner} |"

def make_manifest_line(src, dst, chunk, scope, date, sha, lines):
    return f"{src} -> {dst}  chunk={chunk}  scope={scope}  date={date}  sha256={sha}  lines={lines}"

def make_exec_log_line(src, dst, tracking, op, ts, state):
    return f"{src}\t{dst}\t{tracking}\t{op}\t{ts}\t{state}"

def make_checker_json(root, scanned, total, ok, warn, fail, broken=None, warnings=None):
    return json.dumps({"root": str(root), "scanned_files": scanned, "total_targets": total,
        "ok": ok, "warn": warn, "fail": fail,
        "broken": broken or [], "warnings": warnings or []}, indent=2)

def make_finding(path, line, kind, target):
    return {"path": path, "line": line, "kind": kind, "target": target}

def make_checker_human(scanned, total, ok, warn, fail, broken=None, warnings=None):
    lines = [f"Scanned {scanned} Markdown files, {total} relative link(s).",
             f"OK={ok}  WARN={warn}  FAIL={fail}"]
    if warnings:
        lines.append("WARN:")
        for f in warnings:
            lines.append(f"  {f['path']}:{f['line']}  {f['kind']}  {f['target']} -> /resolved")
    if broken:
        lines.append("BROKEN:")
        for f in broken:
            lines.append(f"  {f['path']}:{f['line']}  {f['kind']}  {f['target']} -> /resolved")
    return "\n".join(lines)

def _git_init(d):
    d.mkdir(parents=True, exist_ok=True)
    subprocess.run(["git","init","-q"], cwd=str(d), check=True, capture_output=True)
    subprocess.run(["git","config","user.email","test@test.com"], cwd=str(d), check=True, capture_output=True)
    subprocess.run(["git","config","user.name","test"], cwd=str(d), check=True, capture_output=True)

def _git_commit(d, msg="init"):
    subprocess.run(["git","add","-A"], cwd=str(d), check=True, capture_output=True)
    subprocess.run(["git","commit","-q","--allow-empty","-m",msg], cwd=str(d), check=True, capture_output=True)

def _prep_files(d, src="plans/test-a.md", dst="plans/archive/test-a.md",
                content="# Test A\n\n[sibling](test-b.md)\n\n[deep](../phase-plan.md)\n"):
    sha = sha256_text(content); lc = len(content.splitlines())
    (d / "plans" / "archive").mkdir(parents=True, exist_ok=True)
    _wf(d / "plans", "test-a.md", content)
    _wf(d / "plans", "test-b.md", "# Test B\n")
    _wf(d, "phase-plan.md", "# Phase Plan\n")
    return src, dst, content, sha, lc

def _make_prep(src, dst, scope, tracked, dirty, sha, lc,
               protected=None, c1=None, c2=None, rewrites=None):
    """Build a prep file with sec 2/3/4/5/7 tables."""
    lines = ["# Phase 6 C5 Prep", "",
        "## 1. Governing rules", "",
        "## 2. Frozen C3 move manifest (160 files, one row per file)", "",
        "| # | source → destination | scope | tracked | dirty | lines | sha256 |",
        "|---:|---|---|---|---|---:|---|",
        make_frozen_row(1, src, dst, scope, tracked, dirty, lc, sha), ""]
    if protected:
        lines += ["## 3. Protected LIVE set (94 files, never moved)", "",
            "| # | protected at `plans/` (never moved) | protection class | in C3 snapshot? |",
            "|---:|---|---|---|"]
        for i, p in enumerate(protected, 1):
            lines.append(f"| {i} | `{p}` | test-class | no |")
        lines.append("")
    else:
        lines += ["## 3. Protected LIVE set (94 files, never moved)", "",
            "| # | protected at `plans/` (never moved) | protection class | in C3 snapshot? |",
            "|---:|---|---|---|", ""]
    if c1:
        lines += ["## 4. C1 coverage (actual state, not assumed)", "",
            "| source → destination (owner C1) | chunk | scope | lines | sha256 |",
            "|---|---|---|---:|---|"]
        for r in c1:
            lines.append(f"| `{r['src']}` → `{r['dst']}` | `C1` | `{r['scope']}` | {r['lines']} | `{r['sha256']}` |")
        lines.append("")
    else:
        lines += ["## 4. C1 coverage (actual state, not assumed)", "",
            "| source → destination (owner C1) | chunk | scope | lines | sha256 |",
            "|---|---|---|---:|---|", ""]
    if c2:
        lines += ["## 5. C2 coverage — contingent, decision-gated", "",
            "| # | subject | options | state today | if chosen |",
            "|---|---|---|---|---|",
            "| C2-b | test | A/B | present | move row |", "",
            "| source → destination (owner C2, contingent) | chunk | scope | lines | sha256 |",
            "|---|---|---|---:|---|"]
        for r in c2:
            lines.append(f"| `{r['src']}` → `{r['dst']}` | `C2` | `{r['scope']}` | {r['lines']} | `{r['sha256']}` |")
        lines.append("")
    else:
        lines += ["## 5. C2 coverage — contingent, decision-gated", "",
            "| # | subject | options | state today | if chosen |",
            "|---|---|---|---|---|", ""]
    if rewrites is not None:
        lines += ["## 7. Complete reference-rewrite inventory (69 edits)", "",
            "| class | rows | rule |", "|---|---:|---|",
            f"| R1 | {len(rewrites)} | test |", "", "| **total** |", "",
            "| # | class | file | line | kind | old target → new target | owner |",
            "|---:|---|---|---:|---|---|---|"]
        for rw in rewrites:
            lines.append(make_rewrite_row(rw["num"], rw["class"], rw["file"], rw["line"],
                rw["kind"], rw["old"], rw["new"], rw["owner"]))
        lines.append("")
    else:
        lines += ["## 7. Complete reference-rewrite inventory (69 edits)", "",
            "| # | class | file | line | kind | old target → new target | owner |",
            "|---:|---|---|---:|---|---|---|", ""]
    lines += ["## 8. Manifest format v2 (exact grammar, fail-closed)", ""]
    return "\n".join(lines) + "\n"

def build_all():
    _rm()
    F = {}
    src_a = "plans/test-a.md"; dst_a = "plans/archive/test-a.md"
    content_a = "# Test A\n\n[sibling](test-b.md)\n\n[deep](../phase-plan.md)\n"
    sha_a = sha256_text(content_a); lc_a = len(content_a.splitlines())
    src_b = "plans/test-b.md"; dst_b = "plans/archive/test-b.md"
    content_b = "# Test B\n"; sha_b = sha256_text(content_b); lc_b = len(content_b.splitlines())

    # ── clean (positive postmove) ──
    d = FIXTURES / "clean"; d.mkdir()
    repo = d / "repo"; _git_init(repo)
    s, dst, c, sha, lc = _prep_files(repo)
    _git_commit(repo)
    (repo / "plans" / "archive").mkdir(parents=True, exist_ok=True)
    subprocess.run(["git","mv","plans/test-a.md","plans/archive/test-a.md"], cwd=repo, check=True, capture_output=True)
    subprocess.run(["git","mv","plans/test-b.md","plans/archive/test-b.md"], cwd=repo, check=True, capture_output=True)
    _git_commit(repo, "moved")
    # Apply rewrite to test-a.md
    moved_a = (repo / "plans" / "archive" / "test-a.md").read_text()
    moved_a = moved_a.replace("../phase-plan.md", "../../phase-plan.md")
    (repo / "plans" / "archive" / "test-a.md").write_text(moved_a)
    _git_commit(repo, "rewritten")
    prep = _make_prep(src_a, dst_a, "review", "yes", "—", sha_a, lc_a,
                      protected=["plans/phase-plan.md"],
                      rewrites=[{"num":1,"class":"R1","file":"plans/archive/test-a.md","line":3,
                                 "kind":"link","old":"../phase-plan.md","new":"../../phase-plan.md","owner":"C3"}])
    _wf(d, "prep.md", prep)
    man = make_manifest_line(src_a, dst_a, "C3", "review", "2026-12-20", sha_a, lc_a) + "\n"
    man += make_manifest_line(src_b, dst_b, "C3", "evidence", "2026-12-20", sha_b, lc_b) + "\n"
    _wf(d, "manifest.txt", man)
    _wf(d, "exec_log.tsv",
        make_exec_log_line(src_a, dst_a, "tracked", "git mv", "2026-12-20T10:00:00Z", "moved") + "\n" +
        make_exec_log_line(src_b, dst_b, "tracked", "git mv", "2026-12-20T10:00:00Z", "moved") + "\n")
    _wf(d, "c2_decisions.json", json.dumps({"C2-a":"A","C2-b":"A","C2-c":"A"}))
    _wf(d, "rewrite_table.md", prep)
    rws = [{"num":1,"class":"R1","file":"plans/archive/test-a.md","line":3,
            "kind":"link","old":"../phase-plan.md","new":"../../phase-plan.md","owner":"C3"}]
    sm = "# CONSOLIDATION-SUMMARY\n\nDate: 2026-12-20\nC2: v1797758846\nC4: phase-plan.md\n\n## Creations\n- docs/README.md\n- plans/README.md\n\n## Operations\n"
    sm += f"- moved {src_a} -> {dst_a} (C3, review, 2026-12-20)\n- moved {src_b} -> {dst_b} (C3, evidence, 2026-12-20)\n"
    _wf(d, "summary.md", sm)
    _wf(d, "pre.json", make_checker_json(str(repo), 3, 2, 1, 0, 1, [make_finding(str(repo/"plans/archive/test-a.md"),3,"link","../../phase-plan.md")]))
    _wf(d, "post.json", make_checker_json(str(repo), 3, 2, 2, 0, 0))
    _wf(d, "pre_human.txt", make_checker_human(3, 2, 1, 0, 1, [make_finding("plans/archive/test-a.md",3,"link","../../phase-plan.md")]))
    _wf(d, "post_human.txt", make_checker_human(3, 2, 2, 0, 0))
    F["clean"] = d

    # ── V1 preflight positive ──
    d = FIXTURES / "v1_preflight_ok"; d.mkdir()
    repo = d / "repo"; _git_init(repo)
    _prep_files(repo); _git_commit(repo)
    prep = _make_prep(src_a, dst_a, "review", "yes", "—", sha_a, lc_a,
                      protected=["plans/test-b.md"],
                      rewrites=[{"num":1,"class":"R1","file":"plans/archive/test-a.md","line":3,"kind":"link","old":"../phase-plan.md","new":"../../phase-plan.md","owner":"C3"}])
    _wf(d, "prep.md", prep)
    _wf(d, "c2_decisions.json", json.dumps({"C2-a":"A","C2-b":"A","C2-c":"A"}))
    F["v1_preflight_ok"] = d

    # ── V1 preflight negative: hash mismatch ──
    d = FIXTURES / "v1_hash_mismatch"; d.mkdir()
    repo = d / "repo"; _git_init(repo)
    _wf(repo / "plans", "test-a.md", "# ALTERED\n")  # different hash
    _wf(repo, "phase-plan.md", "# Phase Plan\n")
    _git_commit(repo)
    prep = _make_prep(src_a, dst_a, "review", "yes", "—", sha_a, lc_a, protected=["plans/phase-plan.md"],
                      c1=[{"src":"docs/history/x.md","dst":"docs/history/legacy-plans/x.md","scope":"legacy-roadmap","lines":1,"sha256":sha256_text("# x\n")}],
                      rewrites=[{"num":1,"class":"R1","file":"plans/archive/test-a.md","line":3,"kind":"link","old":"../phase-plan.md","new":"../../phase-plan.md","owner":"C3"}])
    _wf(d, "prep.md", prep)
    _wf(d, "c2_decisions.json", json.dumps({"C2-a":"A","C2-b":"A","C2-c":"A"}))
    F["v1_hash_mismatch"] = d

    # ── V1 preflight negative: destination collision ──
    d = FIXTURES / "v1_dst_collision"; d.mkdir()
    repo = d / "repo"; _git_init(repo)
    _prep_files(repo)
    (repo / "plans" / "archive").mkdir(parents=True, exist_ok=True)
    _wf(repo / "plans" / "archive", "test-a.md", "# already here\n")
    _git_commit(repo)
    prep = _make_prep(src_a, dst_a, "review", "yes", "—", sha_a, lc_a, protected=["plans/phase-plan.md"],
                      c1=[{"src":"docs/history/x.md","dst":"docs/history/legacy-plans/x.md","scope":"legacy-roadmap","lines":1,"sha256":sha256_text("# x\n")}],
                      rewrites=[{"num":1,"class":"R1","file":"plans/archive/test-a.md","line":3,"kind":"link","old":"../phase-plan.md","new":"../../phase-plan.md","owner":"C3"}])
    _wf(d, "prep.md", prep)
    _wf(d, "c2_decisions.json", json.dumps({"C2-a":"A","C2-b":"A","C2-c":"A"}))
    F["v1_dst_collision"] = d

    # ── V1 preflight negative: missing C2 decisions ──
    d = FIXTURES / "v1_missing_c2"; d.mkdir()
    repo = d / "repo"; _git_init(repo); _prep_files(repo); _git_commit(repo)
    prep = _make_prep(src_a, dst_a, "review", "yes", "—", sha_a, lc_a, protected=["plans/phase-plan.md"],
                      c1=[{"src":"docs/history/x.md","dst":"docs/history/legacy-plans/x.md","scope":"legacy-roadmap","lines":1,"sha256":sha256_text("# x\n")}],
                      rewrites=[{"num":1,"class":"R1","file":"plans/archive/test-a.md","line":3,"kind":"link","old":"../phase-plan.md","new":"../../phase-plan.md","owner":"C3"}])
    _wf(d, "prep.md", prep)
    F["v1_missing_c2"] = d

    # ── V1 postmove negative: wrong date ──
    d = FIXTURES / "v1_postmove_wrong_date"; d.mkdir()
    prep = _make_prep(src_a, dst_a, "review", "yes", "—", sha_a, lc_a, protected=["plans/phase-plan.md"],
                      c1=[{"src":"docs/history/x.md","dst":"docs/history/legacy-plans/x.md","scope":"legacy-roadmap","lines":1,"sha256":sha256_text("# x\n")}],
                      rewrites=[{"num":1,"class":"R1","file":"plans/archive/test-a.md","line":3,"kind":"link","old":"../phase-plan.md","new":"../../phase-plan.md","owner":"C3"}])
    _wf(d, "prep.md", prep)
    man = make_manifest_line(src_a, dst_a, "C3", "review", "1999-01-01", sha_a, lc_a) + "\n"
    _wf(d, "manifest.txt", man)
    _wf(d, "c2_decisions.json", json.dumps({"C2-a":"A","C2-b":"A","C2-c":"A"}))
    F["v1_postmove_wrong_date"] = d

    # ── V2 negative: missing exec log ──
    d = FIXTURES / "v2_missing_log"; d.mkdir()
    _wf(d, "manifest.txt", make_manifest_line(src_a, dst_a, "C3", "review", "2026-12-20", sha_a, lc_a) + "\n")
    F["v2_missing_log"] = d

    # ── V2 negative: two-column log (not 6 fields) ──
    d = FIXTURES / "v2_short_log"; d.mkdir()
    _wf(d, "manifest.txt", make_manifest_line(src_a, dst_a, "C3", "review", "2026-12-20", sha_a, lc_a) + "\n")
    _wf(d, "exec_log.tsv", f"{src_a}\t{dst_a}\n")
    F["v2_short_log"] = d

    # ── V2 negative: duplicate exec op ──
    d = FIXTURES / "v2_dup_exec"; d.mkdir()
    _wf(d, "manifest.txt", make_manifest_line(src_a, dst_a, "C3", "review", "2026-12-20", sha_a, lc_a) + "\n")
    log = make_exec_log_line(src_a, dst_a, "tracked", "git mv", "2026-12-20T10:00:00Z", "moved")
    _wf(d, "exec_log.tsv", log + "\n" + log + "\n")
    F["v2_dup_exec"] = d

    # ── V2 negative: untracked must use mv not git mv ──
    d = FIXTURES / "v2_wrong_op"; d.mkdir()
    _wf(d, "manifest.txt", make_manifest_line(src_a, dst_a, "C3", "review", "2026-12-20", sha_a, lc_a) + "\n")
    _wf(d, "exec_log.tsv", make_exec_log_line(src_a, dst_a, "untracked", "git mv", "2026-12-20T10:00:00Z", "moved") + "\n")
    F["v2_wrong_op"] = d

    # ── V3 negative: hash mismatch no rewrites ──
    d = FIXTURES / "v3_mismatch"; d.mkdir()
    repo = d / "repo"; _git_init(repo)
    (repo / "plans" / "archive").mkdir(parents=True, exist_ok=True)
    _wf(repo / "plans" / "archive", "test-a.md", "# ALTERED\n")
    _git_commit(repo)
    _wf(d, "manifest.txt", make_manifest_line(src_a, dst_a, "C3", "review", "2026-12-20", sha_a, lc_a) + "\n")
    rws = [{"num":1,"class":"R1","file":"plans/archive/test-a.md","line":3,"kind":"link","old":"../phase-plan.md","new":"../../phase-plan.md","owner":"C3"}]
    prep = _make_prep(src_a, dst_a, "review", "yes", "—", sha_a, lc_a, protected=["plans/phase-plan.md"],
                      c1=[{"src":"docs/history/x.md","dst":"docs/history/legacy-plans/x.md","scope":"legacy-roadmap","lines":1,"sha256":sha256_text("# x\n")}],
                      rewrites=rws)
    _wf(d, "rewrite_table.md", prep)
    F["v3_mismatch"] = d

    # ── V3 negative: destination absent ──
    d = FIXTURES / "v3_dst_absent"; d.mkdir()
    repo = d / "repo"; _git_init(repo)
    _wf(d, "manifest.txt", make_manifest_line(src_a, dst_a, "C3", "review", "2026-12-20", sha_a, lc_a) + "\n")
    _wf(d, "rewrite_table.md", prep)
    F["v3_dst_absent"] = d

    # ── V3 positive: exact-content (hash matches) ──
    d = FIXTURES / "v3_exact_ok"; d.mkdir()
    repo = d / "repo"; _git_init(repo)
    (repo / "plans" / "archive").mkdir(parents=True, exist_ok=True)
    _wf(repo / "plans" / "archive", "test-a.md", content_a)
    _git_commit(repo)
    _wf(d, "manifest.txt", make_manifest_line(src_a, dst_a, "C3", "review", "2026-12-20", sha_a, lc_a) + "\n")
    _wf(d, "rewrite_table.md", prep)
    F["v3_exact_ok"] = d

    # ── V4 negative: old target present ──
    d = FIXTURES / "v4_old_present"; d.mkdir()
    repo = d / "repo"; _git_init(repo)
    (repo / "plans" / "archive").mkdir(parents=True, exist_ok=True)
    _wf(repo, "phase-plan.md", "# Phase Plan\n")
    _wf(repo / "plans" / "archive", "test-a.md", "# Test A\n\n[deep](../phase-plan.md)\n")
    _git_commit(repo)
    rws = [{"num":1,"class":"R1","file":"plans/archive/test-a.md","line":3,"kind":"link","old":"../phase-plan.md","new":"../../phase-plan.md","owner":"C3"}]
    prep = _make_prep(src_a, dst_a, "review", "yes", "—", sha_a, lc_a, protected=["plans/phase-plan.md"],
                      c1=[{"src":"docs/history/x.md","dst":"docs/history/legacy-plans/x.md","scope":"legacy-roadmap","lines":1,"sha256":sha256_text("# x\n")}],
                      rewrites=rws)
    _wf(d, "rewrite_table.md", prep)
    F["v4_old_present"] = d

    # ── V4 negative: wrong kind ──
    d = FIXTURES / "v4_wrong_kind"; d.mkdir()
    repo = d / "repo"; _git_init(repo)
    (repo / "plans" / "archive").mkdir(parents=True, exist_ok=True)
    _wf(repo, "phase-plan.md", "# Phase Plan\n")
    _wf(repo / "plans" / "archive", "test-a.md", "# Test A\n\n![deep](../../phase-plan.md)\n")
    _git_commit(repo)
    _wf(d, "rewrite_table.md", prep)
    F["v4_wrong_kind"] = d

    # ── V4 negative: unresolved ──
    d = FIXTURES / "v4_unresolved"; d.mkdir()
    repo = d / "repo"; _git_init(repo)
    (repo / "plans" / "archive").mkdir(parents=True, exist_ok=True)
    _wf(repo / "plans" / "archive", "test-a.md", "# Test A\n\n[deep](../../nonexistent.md)\n")
    _git_commit(repo)
    _wf(d, "rewrite_table.md", prep)
    F["v4_unresolved"] = d

    # ── V4 negative: empty rewrite set ──
    d = FIXTURES / "v4_empty"; d.mkdir()
    repo = d / "repo"; _git_init(repo); _git_commit(repo)
    prep_empty = _make_prep(src_a, dst_a, "review", "yes", "—", sha_a, lc_a, protected=["plans/phase-plan.md"],
                      c1=[{"src":"docs/history/x.md","dst":"docs/history/legacy-plans/x.md","scope":"legacy-roadmap","lines":1,"sha256":sha256_text("# x\n")}])
    _wf(d, "rewrite_table.md", prep_empty)
    F["v4_empty"] = d

    # ── V4 negative: old target in unlisted file ──
    d = FIXTURES / "v4_unlisted"; d.mkdir()
    repo = d / "repo"; _git_init(repo)
    (repo / "plans" / "archive").mkdir(parents=True, exist_ok=True)
    _wf(repo, "phase-plan.md", "# Phase Plan\n")
    _wf(repo / "plans" / "archive", "test-a.md", "# Test A\n\n[deep](../../phase-plan.md)\n")
    _wf(repo / "plans" / "archive", "unlisted.md", "# Unlisted\n\n[old](../phase-plan.md)\n")
    _git_commit(repo)
    _wf(d, "rewrite_table.md", prep)
    F["v4_unlisted"] = d

    # ── V4 positive: R1 link ──
    d = FIXTURES / "v4_r1_ok"; d.mkdir()
    repo = d / "repo"; _git_init(repo)
    (repo / "plans" / "archive").mkdir(parents=True, exist_ok=True)
    _wf(repo, "phase-plan.md", "# Phase Plan\n")
    _wf(repo / "plans" / "archive", "test-a.md", "# Test A\n\n[deep](../../phase-plan.md)\n")
    _git_commit(repo)
    _wf(d, "rewrite_table.md", prep)
    F["v4_r1_ok"] = d

    # ── V4 positive: image ──
    d = FIXTURES / "v4_image_ok"; d.mkdir()
    repo = d / "repo"; _git_init(repo)
    (repo / "plans" / "archive").mkdir(parents=True, exist_ok=True)
    _wf(repo, "phase-plan.md", "# Phase Plan\n")
    _wf(repo / "plans" / "archive", "test-a.md", "# Test A\n\n![deep](../../phase-plan.md)\n")
    _git_commit(repo)
    rws_img = [{"num":1,"class":"R1","file":"plans/archive/test-a.md","line":3,"kind":"image","old":"../phase-plan.md","new":"../../phase-plan.md","owner":"C3"}]
    prep_img = _make_prep(src_a, dst_a, "review", "yes", "—", sha_a, lc_a, protected=["plans/phase-plan.md"],
                      c1=[{"src":"docs/history/x.md","dst":"docs/history/legacy-plans/x.md","scope":"legacy-roadmap","lines":1,"sha256":sha256_text("# x\n")}],
                      rewrites=rws_img)
    _wf(d, "rewrite_table.md", prep_img)
    F["v4_image_ok"] = d

    # ── V4 positive: definition ──
    d = FIXTURES / "v4_def_ok"; d.mkdir()
    repo = d / "repo"; _git_init(repo)
    (repo / "plans" / "archive").mkdir(parents=True, exist_ok=True)
    _wf(repo, "phase-plan.md", "# Phase Plan\n")
    _wf(repo / "plans" / "archive", "test-a.md", "# Test A\n\n[deep]: ../../phase-plan.md\n")
    _git_commit(repo)
    rws_def = [{"num":1,"class":"R1","file":"plans/archive/test-a.md","line":3,"kind":"definition","old":"../phase-plan.md","new":"../../phase-plan.md","owner":"C3"}]
    prep_def = _make_prep(src_a, dst_a, "review", "yes", "—", sha_a, lc_a, protected=["plans/phase-plan.md"],
                      c1=[{"src":"docs/history/x.md","dst":"docs/history/legacy-plans/x.md","scope":"legacy-roadmap","lines":1,"sha256":sha256_text("# x\n")}],
                      rewrites=rws_def)
    _wf(d, "rewrite_table.md", prep_def)
    F["v4_def_ok"] = d

    # ── V5 positive: no new identities, FAIL=0 WARN=0 ──
    d = FIXTURES / "v5_clean"; d.mkdir()
    _wf(d, "pre.json", make_checker_json("/r", 2, 1, 1, 0, 0))
    _wf(d, "post.json", make_checker_json("/r", 2, 1, 1, 0, 0))
    _wf(d, "pre_human.txt", make_checker_human(2, 1, 1, 0, 0))
    _wf(d, "post_human.txt", make_checker_human(2, 1, 1, 0, 0))
    F["v5_clean"] = d

    # ── V5 negative: new broken identity ──
    d = FIXTURES / "v5_new_fail"; d.mkdir()
    f1 = make_finding("/r/a.md", 1, "link", "x.md")
    f2 = make_finding("/r/b.md", 2, "link", "y.md")
    _wf(d, "pre.json", make_checker_json("/r", 2, 1, 0, 0, 1, [f1]))
    _wf(d, "post.json", make_checker_json("/r", 2, 2, 0, 0, 2, [f1, f2]))
    F["v5_new_fail"] = d

    # ── V5 negative: malformed JSON ──
    d = FIXTURES / "v5_malformed"; d.mkdir()
    _wf(d, "pre.json", make_checker_json("/r", 1, 1, 1, 0, 0))
    _wf(d, "post.json", '{"broken": [}')  # malformed
    F["v5_malformed"] = d

    # ── V5 negative: missing report ──
    d = FIXTURES / "v5_missing"; d.mkdir()
    _wf(d, "pre.json", make_checker_json("/r", 1, 1, 1, 0, 0))
    F["v5_missing"] = d

    # ── V5 negative: counter mismatch ──
    d = FIXTURES / "v5_counter"; d.mkdir()
    bad = {"root":"/r","scanned_files":1,"total_targets":1,"ok":0,"warn":0,"fail":1,"broken":[],"warnings":[]}
    _wf(d, "pre.json", make_checker_json("/r", 1, 1, 1, 0, 0))
    _wf(d, "post.json", json.dumps(bad))
    F["v5_counter"] = d

    # ── V5 negative: unchanged warning (absolute gate) ──
    d = FIXTURES / "v5_warn"; d.mkdir()
    w = make_finding("/r/a.md", 1, "link", "x.md")
    _wf(d, "pre.json", make_checker_json("/r", 2, 1, 0, 1, 0, [], [w]))
    _wf(d, "post.json", make_checker_json("/r", 2, 1, 0, 1, 0, [], [w]))
    F["v5_warn"] = d

    # ── V5 negative: wrong schema (findings instead of broken/warnings) ──
    d = FIXTURES / "v5_wrong_schema"; d.mkdir()
    _wf(d, "pre.json", json.dumps({"scanned_files":1,"total_targets":1,"ok":1,"warn":0,"fail":0,"findings":[]}))
    _wf(d, "post.json", json.dumps({"scanned_files":1,"total_targets":1,"ok":1,"warn":0,"fail":0,"findings":[]}))
    F["v5_wrong_schema"] = d

    # ── V6 positive: valid summary ──
    d = FIXTURES / "v6_valid"; d.mkdir()
    repo = d / "repo"; _git_init(repo)
    _wf(repo / "plans", "test-a.md", content_a); _git_commit(repo)
    sm = "# CONSOLIDATION-SUMMARY\n\nDate: 2026-12-20\nC2: v1797758846\nC4: phase-plan.md\n\n## Creations\n- docs/README.md\n- plans/README.md\n\n## Operations\n"
    sm += f"- moved {src_a} -> {dst_a} (C3, review, 2026-12-20)\n"
    _wf(d, "summary.md", sm)
    man = make_manifest_line(src_a, dst_a, "C3", "review", "2026-12-20", sha_a, lc_a)
    _wf(d, "manifest.txt", man + "\n")
    F["v6_valid"] = d

    # ── V6 negative: token-only ──
    d = FIXTURES / "v6_token"; d.mkdir()
    repo = d / "repo"; _git_init(repo); _git_commit(repo)
    _wf(d, "summary.md", "CONSOLIDATION-SUMMARY docs/README.md plans/README.md 1999-01-01\n")
    _wf(d, "manifest.txt", man + "\n")
    F["v6_token"] = d

    # ── V6 negative: missing C2 ──
    d = FIXTURES / "v6_missing_c2"; d.mkdir()
    repo = d / "repo"; _git_init(repo); _git_commit(repo)
    sm = "# CONSOLIDATION-SUMMARY\n\nDate: 2026-12-20\nC4: phase-plan.md\n\n## Creations\n- docs/README.md\n- plans/README.md\n\n## Operations\n"
    sm += f"- moved {src_a} -> {dst_a}\n"
    _wf(d, "summary.md", sm)
    _wf(d, "manifest.txt", man + "\n")
    F["v6_missing_c2"] = d

    # ── V6 negative: missing operation row ──
    d = FIXTURES / "v6_missing_op"; d.mkdir()
    repo = d / "repo"; _git_init(repo); _git_commit(repo)
    sm = "# CONSOLIDATION-SUMMARY\n\nDate: 2026-12-20\nC2: v1797758846\nC4: phase-plan.md\n\n## Creations\n- docs/README.md\n- plans/README.md\n"
    _wf(d, "summary.md", sm)
    _wf(d, "manifest.txt", man + "\n")
    F["v6_missing_op"] = d

    # ── V6 negative: broken link ──
    d = FIXTURES / "v6_broken_link"; d.mkdir()
    repo = d / "repo"; _git_init(repo); _git_commit(repo)
    sm = "# CONSOLIDATION-SUMMARY\n\nDate: 2026-12-20\nC2: v1797758846\nC4: phase-plan.md\n\n## Creations\n- docs/README.md\n- plans/README.md\n\n## Operations\n"
    sm += f"- moved {src_a} -> {dst_a}\n\n[broken](nonexistent.md)\n"
    _wf(d, "summary.md", sm)
    _wf(d, "manifest.txt", man + "\n")
    F["v6_broken_link"] = d

    # ── V7 positive: clean tree ──
    d = FIXTURES / "v7_clean"; d.mkdir()
    repo = d / "repo"; _git_init(repo)
    _wf(repo, "README.md", "# Readme\n"); _wf(repo, "notes.md", "# Notes\n"); _git_commit(repo)
    _wf(repo, "README.md", "# Readme v2 (approved C4 edit)\n")
    F["v7_clean"] = d

    # ── V7 negative: unapproved untracked extra ──
    d = FIXTURES / "v7_extra"; d.mkdir()
    repo = d / "repo"; _git_init(repo)
    _wf(repo, "README.md", "# Readme\n"); _git_commit(repo)
    _wf(repo, "extra.md", "# Extra\n")  # untracked, not approved
    F["v7_extra"] = d

    # ── V7 negative: protected file modified ──
    d = FIXTURES / "v7_protected_mod"; d.mkdir()
    repo = d / "repo"; _git_init(repo)
    _wf(repo, "README.md", "# Readme\n"); _git_commit(repo)
    _wf(repo, "README.md", "# Modified\n")  # modified, not allowed
    F["v7_protected_mod"] = d

    # ── V7 negative: missing root ──
    d = FIXTURES / "v7_no_root"; d.mkdir()
    F["v7_no_root"] = d

    # ── V7 negative: missing protected ──
    d = FIXTURES / "v7_no_protected"; d.mkdir()
    F["v7_no_protected"] = d

    # ── V7 negative: missing approved changes ──
    d = FIXTURES / "v7_no_approved"; d.mkdir()
    repo = d / "repo"; _git_init(repo)
    _wf(repo, "README.md", "# Readme\n"); _git_commit(repo)
    F["v7_no_approved"] = d

    return F

def build_all_and_extended():
    return build_all()
