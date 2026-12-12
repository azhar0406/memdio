#!/usr/bin/env python3
"""Claims-policing tool for Phase 4 release notes.

Reads a directory of Phase 4 artifacts (``postfix-parity-<host>.json``
+ ``postfix-parity-summary.md``), optionally cross-checked against
``postfix-MANIFEST.txt``, and emits a release-note-safe Markdown claims
fragment.

Every emitted claim line carries the required context: metric, value, ``n``
(rounds), host, workload, wheel SHA256, and the source JSON path + SHA256
(from the manifest when present, recomputed otherwise).

Refusal rules (exit 2) — any one triggers refusal of the affected claim:
  * ``n < 5`` valid rounds per metric  (protocol §4.2, VC-3);
  * ``stability.status == "UNSTABLE"`` — the speedup claim is refused;
  * metric block with no per-round samples (``round_files`` empty or ``n == 0``);
  * semantic block with ``proxy == true`` — proxy samples void the block;
  * the semantic >=1.3x claim is implied-but-not-stated: under D-007
    scope B it must be explicitly ``WITHDRAWN`` in both the scope and the
    claims list (protocol §9.3).

Input errors (missing / malformed files) exit 3.

Protocol references:
  * ``plans/phase4-repeat-protocol.md`` §4.2, §5, §7.2-7.4, §8 VC-3, §9.
  * Phase 4 exit criterion, ``plans/phase-plan-r4.md``:
    **zero single-run timing conclusions** anywhere in release notes.

Usage:
  # Emit claims fragment
  python results_to_claims.py --results-dir DIR --out FILE.md

  # Re-scan markdown; exit 2 listing lines that lack the context triple
  python results_to_claims.py --results-dir DIR --check FILE.md
"""
from __future__ import annotations
import argparse, hashlib, json, re, sys
from dataclasses import dataclass
from pathlib import Path

EXIT_OK, EXIT_REFUSAL, EXIT_INPUT = 0, 2, 3
MIN_ROUNDS = 5  # §4.2 / VC-3

class InputError(Exception):
    pass

def _sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for c in iter(lambda: f.read(65536), b""):
            h.update(c)
    return h.hexdigest()

# ---- manifest helpers ----

def _parse_manifest(path: Path) -> list[dict]:
    """Return [{sha256, bytes, file, host, workload, role, generated_utc}]."""
    rows = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        raw = raw.strip()
        if not raw:
            continue
        f = raw.split()
        if len(f) != 7:
            continue  # skip heading lines like the summary md section
        rows.append({
            "sha256": f[0], "bytes": int(f[1]), "file": f[2].split("/")[-1],
            "host": f[3], "workload": f[4], "role": f[5], "generated": f[6],
        })
    return rows

def _manifest_sha(rows: list[dict], filename: str) -> str:
    # Append-only manifest: the LAST entry for a filename is the current one.
    rec = ""
    for r in rows:
        if r["file"] == filename:
            rec = r["sha256"]
    return rec

# ---- input loading ----

def load_dir(d: Path) -> dict:
    if not d.is_dir():
        raise InputError(f"not a directory: {d}")
    # Find parity JSON(s)
    jsons = sorted(p for p in d.glob("postfix-parity-*.json"))
    if not jsons:
        raise InputError(f"no postfix-parity-*.json in {d}")
    parities = {}
    for p in jsons:
        host = p.stem[len("postfix-parity-"):]
        try:
            doc = json.loads(p.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError) as e:
            raise InputError(f"{p}: malformed JSON ({e})") from e
        if not isinstance(doc, dict) or doc.get("schema") != "postfix-parity-v1":
            raise InputError(
                f"{p}: schema must be 'postfix-parity-v1'"
            )
        parities[host] = {"path": p, "doc": doc, "sha256": _sha(p), "manifest_sha": ""}

    # Manifest
    mp = d / "postfix-MANIFEST.txt"
    mrows = []
    if mp.is_file():
        try:
            mrows = _parse_manifest(mp)
        except (OSError, ValueError) as e:
            raise InputError(f"{mp}: bad manifest ({e})") from e
        for rec in parities.values():
            rec["manifest_sha"] = _manifest_sha(mrows, rec["path"].name)
            if rec["manifest_sha"] and rec["manifest_sha"] != rec["sha256"]:
                raise InputError(
                    f"{rec['path'].name}: manifest sha256 {rec['manifest_sha']} "
                    f"!= recomputed {rec['sha256']}"
                )

    sp = d / "postfix-parity-summary.md"
    if not sp.is_file():
        raise InputError(f"missing: {sp}")

    return {"parities": parities, "summary_path": sp, "manifest": mrows}

# ---- claim extraction ----

@dataclass
class Claim:
    host: str
    workload: str
    metric: str
    value: str
    n: int
    iqr: str
    wheel_sha: str
    source_path: str
    source_sha256: str
    manifest_sha: str

@dataclass
class Refusal:
    host: str
    workload: str
    metric: str
    reason: str

def _wheel_shas(env: dict) -> str:
    wb = env.get("wheel_sha256")
    if not isinstance(wb, dict):
        return ""
    return ",".join(sorted(v for v in wb.values()
                           if isinstance(v, str) and re.fullmatch(r"[0-9a-f]{64}", v)))

def extract_claims(doc: dict, host: str, path: Path, sha256: str,
                   manifest_sha: str) -> tuple[list[Claim], list[Refusal]]:
    claims, refusals = [], []

    scope = doc.get("scope", {})
    sem_status = scope.get("semantic_claim_status", "")
    e3 = scope.get("e3_contract", "")

    # D-007 scope B: semantic >=1.3x must be explicitly WITHDRAWN in both
    # scope and claims list.  If implied but not stated, refuse all.
    claims_list = doc.get("claims", [])
    sem_13x_present = any(
        isinstance(c, dict) and c.get("id") == "semantic_1_3x"
        for c in claims_list
    )
    if e3 == "B":
        if sem_status != "WITHDRAWN_SCOPE_B":
            refusals.append(Refusal(
                host=host, workload="<all>", metric="semantic-1.3x",
                reason=(
                    "semantic >=1.3x claim is not WITHDRAWN_SCOPE_B in "
                    "scope.semantic_claim_status (got "
                    f"{sem_status!r}). Under D-007 scope B the claim "
                    "must be explicitly WITHDRAWN, not implied."
                ),
            ))
            return claims, refusals
        if not sem_13x_present:
            refusals.append(Refusal(
                host=host, workload="<all>", metric="semantic-1.3x",
                reason=(
                    "claims[] has no entry with id 'semantic_1_3x' for "
                    "the WITHDRAWN declaration. Under D-007 scope B both "
                    "scope.semantic_claim_status and a claims[] entry must "
                    "state WITHDRAWN."
                ),
            ))
            return claims, refusals

    env = doc.get("environment", {})
    wheel = _wheel_shas(env)
    if not wheel:
        refusals.append(Refusal(
            host=host, workload="<all>", metric="<all>",
            reason=(
                "environment.wheel_sha256 missing or empty: every claim "
                "must carry the wheel SHA256; refusing all claims for " + host
            ),
        ))
        return claims, refusals

    src_path = str(path)

    for wl, cell in sorted(doc.get("workloads", {}).items()):
        if not isinstance(cell, dict):
            continue
        round_files = cell.get("round_files", [])
        per_round_ok = isinstance(round_files, list) and len(round_files) > 0
        stable = cell.get("codec", {}).get("stability", {}).get("status") != "UNSTABLE"

        codec = cell.get("codec", {})
        if not isinstance(codec, dict):
            codec = {}
        spd_med = codec.get("speedup_median")

        for be in ("python", "rust"):
            blk = codec.get(be)
            if not isinstance(blk, dict) or blk.get("available") is False:
                continue
            n = blk.get("n")
            med = blk.get("median_ms")
            iqr = blk.get("iqr", [])
            metric = f"codec-{be}"

            # n < 5 refusal
            if not per_round_ok or not isinstance(n, int) or n < MIN_ROUNDS:
                refusals.append(Refusal(
                    host=host, workload=wl, metric=metric,
                    reason=f"n={n}, rounds_valid={cell.get('rounds_valid')},"
                           f" len(round_files)={len(round_files)} — "
                           f"< {MIN_ROUNDS} per-round samples; not a "
                           f"timing conclusion (§4.2, VC-3)."
                ))
                continue
            # IQR check
            if not isinstance(iqr, list) or len(iqr) != 2:
                refusals.append(Refusal(
                    host=host, workload=wl, metric=metric,
                    reason="no IQR pair in codec block; refused."
                ))
                continue

            claims.append(Claim(
                host=host, workload=wl,
                metric=f"codec-median ({be})",
                value=f"{med:.6f} ms",
                n=n, iqr=f"[{iqr[0]:.4f}, {iqr[1]:.4f}]",
                wheel_sha=wheel,
                source_path=src_path, source_sha256=sha256,
                manifest_sha=manifest_sha,
            ))

        # Speedup (only if stable)
        if isinstance(spd_med, (int, float)) and spd_med > 0:
            # Refuse if UNSTABLE
            if not stable:
                refusals.append(Refusal(
                    host=host, workload=wl, metric="codec-speedup",
                    reason=(
                        f"codec speedup {spd_med:.4f}x refused: "
                        "stability.status == UNSTABLE (protocol §9.6). "
                        "UNSTABLE results must be published as unstable, "
                        "never as a speedup claim."
                    ),
                ))
            # Refuse if no per-round samples
            elif not per_round_ok:
                refusals.append(Refusal(
                    host=host, workload=wl, metric="codec-speedup",
                    reason=(
                        "codec speedup refused: "
                        f"len(round_files)={len(round_files)}; per-round samples "
                        "required for speedup claims (§4.2, VC-3)."
                    ),
                ))
            else:
                # Get n from python or rust block (they should match)
                n = None
                for be in ("python", "rust"):
                    blk = codec.get(be)
                    if isinstance(blk, dict) and isinstance(blk.get("n"), int):
                        n = blk.get("n")
                        break
                speedup_per_round = codec.get("speedup_per_round", [])
                if not isinstance(speedup_per_round, list) or len(speedup_per_round) < MIN_ROUNDS:
                    # Refuse if speedup_per_round missing or insufficient
                    actual_n = len(speedup_per_round) if isinstance(speedup_per_round, list) else 0
                    refusals.append(Refusal(
                        host=host, workload=wl, metric="codec-speedup",
                        reason=(
                            f"codec speedup refused: speedup_per_round "
                            f"has {actual_n} entries; requires >= {MIN_ROUNDS} "
                            "per-round samples (§4.2, VC-3)."
                        ),
                    ))
                elif not isinstance(n, int) or n < MIN_ROUNDS:
                    # Refuse if n from codec block is missing or insufficient
                    refusals.append(Refusal(
                        host=host, workload=wl, metric="codec-speedup",
                        reason=(
                            f"codec speedup refused: codec block n={n} (from "
                            f"python/rust); requires >= {MIN_ROUNDS} per-round "
                            "samples (§4.2, VC-3)."
                        ),
                    ))
                else:
                    # All checks pass - emit the claim
                    iqr = codec.get("iqr", [])
                    claims.append(Claim(
                        host=host, workload=wl,
                        metric="codec-speedup",
                        value=f"{spd_med:.4f}x",
                        n=n,  # Use actual n from codec block, not fabricated count
                        iqr=f"[{iqr[0]:.4f}, {iqr[1]:.4f}]"
                              if isinstance(iqr, list) and len(iqr) == 2 else "N/A",
                        wheel_sha=wheel,
                        source_path=src_path, source_sha256=sha256,
                        manifest_sha=manifest_sha,
                    ))
        # Semantic
        sem = cell.get("semantic", {})
        if not isinstance(sem, dict):
            continue
        sem_py = sem.get("python", {}) if isinstance(sem.get("python"), dict) else {}
        sem_st = sem.get("status", "")
        proxy = sem_py.get("proxy", False)

        if proxy is True:
            refusals.append(Refusal(
                host=host, workload=wl, metric="semantic",
                reason=(
                    "semantic.python.proxy == true: proxy samples void "
                    "this block (protocol §9.7). A proxied semantic "
                    "latency is not a real semantic measurement."
                ),
            ))
            continue
        if sem_st == "NOT_MEASURED_SCOPE_B":
            # Under scope B semantic is NOT_MEASURED; already handled
            # by the top-level WITHDRAWN check.  Emit a note.
            claims.append(Claim(
                host=host, workload=wl,
                metric="semantic >=1.3x",
                value="WITHDRAWN (E3=B, D-007)",
                n=sem_py.get("n", 0),
                iqr="N/A", wheel_sha=wheel,
                source_path=src_path, source_sha256=sha256,
                manifest_sha=manifest_sha,
            ))

    return claims, refusals

# ---- markdown check mode ----

_N_RE = re.compile(r"\bn\s*[=:\s]\s*\d+")
_IQR_RE = re.compile(r"\biqr\b.*\[[^\]]+\]", re.I)
_HOST_RE = re.compile(r"\bhost\s*[=:\s]\s*\S+")
_WHL_RE = re.compile(r"\b[0-9a-f]{64}\b")
_NUM_MS_RE = re.compile(
    r"\b\d+(?:\.\d+)?\s*(?:ms|ms\b|seconds?)\b|\b\d+(?:\.\d+)?\s*(?:x|×)",
    re.I,
)

def _has_context(triplets, text_block: str) -> bool:
    return all(r.search(text_block) for r in triplets)

def check_markdown(md_path: Path, results_bundle: dict) -> list[str]:
    """Scan a markdown file; return list of violating line numbers."""
    if not md_path.is_file():
        raise InputError(f"markdown file not found: {md_path}")
    text = md_path.read_text(encoding="utf-8")
    lines = text.splitlines()
    violations = []

    # Split into markdown sections (between heading lines).
    # A section is a block of text between headings.
    triplets = [_N_RE, _IQR_RE, _HOST_RE]

    for i, line in enumerate(lines, 1):
        # Skip headings, horizontal rules, blank lines
        if re.match(r"^(#{1,6}\s|---+|\*{3,}|$)", line):
            continue
        # Skip table rows that are part of a markdown table
        if "|" in line and not re.search(r"\S", line.strip()):
            continue

        # Does this line contain a numeric timing statement?
        if not _NUM_MS_RE.search(line):
            continue

        # Check if the line itself or nearby lines carry the context triple.
        # Look within the same paragraph (up to 5 lines before/after).
        block_start = max(0, i - 5)
        block_end = min(len(lines), i + 5)
        block = chr(10).join(lines[block_start:block_end])

        if not _has_context(triplets, block):
            violations.append(i)

    # Deduplicate violations (keep first occurrence per paragraph).
    seen = set()
    unique = []
    for v in violations:
        if v not in seen:
            seen.add(v)
            unique.append(v)

    return unique

# ---- emit ----

def emit_claims(claims: list[Claim], refusals: list[Refusal]) -> str:
    """Return a release-note-safe Markdown claims fragment."""
    out = [
        "# Claims (release-note-safe fragment)\n",
        "Generated by ``results_to_claims.py`` — every claim carries its "
        "full context.  Refused claims are listed below.\n",
    ]

    if claims:
        out.append("## Approved claims\n")
        for c in claims:
            out.append(
                f"- **{c.metric}** on host `{c.host}` / workload `{c.workload}`: "
                f"value = {c.value}, n={c.n}, IQR={c.iqr}, "
                f"wheel SHA256 = `{c.wheel_sha[:16]}…`"
                + (f" (manifest sha256 `{c.manifest_sha[:16]}…`)"
                   if c.manifest_sha else "")
                + f" — source: `{c.source_path}`"
                + (f" sha256 `{c.source_sha256[:16]}…`"
                   if c.source_sha256 else "")
                + "\n"
            )
    else:
        out.append("## No approved claims\n")

    if refusals:
        out.append("## Refused claims\n")
        for r in refusals:
            out.append(
                f"- **{r.metric}** on host `{r.host}` / workload "
                f"`{r.workload}`: REFUSED — {r.reason}\n"
            )
    out.append("")
    return "".join(out)

# ---- CLI ----

def main(argv=None):
    p = argparse.ArgumentParser(
        description="Claims-policing tool for Phase 4 release notes.",
    )
    p.add_argument("--results-dir", required=True,
                   help="Dir with postfix-parity artifacts")
    p.add_argument("--out", help="Output file for the emitted claims fragment")
    p.add_argument("--check",
                   help="Re-scan this markdown; fail (exit 2) if any line has a "
                        "numeric timing statement lacking the context triple")
    args = p.parse_args(argv)

    rd = Path(args.results_dir)
    try:
        bundle = load_dir(rd)
    except InputError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(EXIT_INPUT)

    all_claims: list[Claim] = []
    all_refusals: list[Refusal] = []
    for host, rec in bundle["parities"].items():
        cs, rs = extract_claims(rec["doc"], host, rec["path"],
                                rec["sha256"], rec["manifest_sha"])
        all_claims.extend(cs)
        all_refusals.extend(rs)

    if args.check:
        cp = Path(args.check)
        try:
            vs = check_markdown(cp, bundle)
        except InputError as e:
            print(f"ERROR: {e}", file=sys.stderr)
            sys.exit(EXIT_INPUT)
        if vs:
            print("FAIL: " + str(len(vs)) + " line(s) carry a numeric timing "
                  "statement but lack the required context triple "
                  "(n=, IQR, host):", file=sys.stderr)
            ct = cp.read_text(encoding="utf-8")
            for ln in vs:
                print("  line " + str(ln) + ": "
                      + ct.splitlines()[ln - 1].rstrip()[:120],
                      file=sys.stderr)
        else:
            print(f"OK: {cp} - every numeric timing statement carries the "
                  "context triple (n=, IQR, host).", file=sys.stderr)
        if args.out:
            frag = emit_claims(all_claims, all_refusals)
            Path(args.out).write_text(frag, encoding="utf-8")
            print("Wrote " + str(len(all_claims)) + " claim(s), "
                  + str(len(all_refusals)) + " refusal(s) -> " + str(args.out))
        sys.exit(EXIT_REFUSAL if (vs or all_refusals) else EXIT_OK)

    if args.out:
        Path(args.out).write_text(emit_claims(all_claims, all_refusals),
                                  encoding="utf-8")
        print("Wrote " + str(len(all_claims)) + " claim(s), "
              + str(len(all_refusals)) + " refusal(s) -> " + str(args.out))
    else:
        print(emit_claims(all_claims, all_refusals), end="")
    sys.exit(EXIT_REFUSAL if all_refusals else EXIT_OK)

if __name__ == "__main__":
    main()
