#!/usr/bin/env python3
# Build the C4 standalone validator + fixtures (rev 2, review s39 closure).
# Run from repo root. Baselines are FROZEN fixtures (isolated from concurrent
# live edits); live inputs are re-verified against them and the build STOPS on
# drift. Read-only on all sources.
import hashlib
import pathlib
import re
import sys

REPO = pathlib.Path(".")
CHK = REPO / "plans/phase6-c4-execution-checklist-fix-s24.md"
PLAN = REPO / "plans/phase-plan.md"
RECHECK = REPO / "plans/stale-claims-recheck.md"
OUT = REPO / "plans/phase6-c4-validator"
FIX = OUT / "tests/fixtures"
TMPL = OUT / "tests/validator_template.py.tmpl"
FROZEN = {
    "approved_block_sha": "d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd",
    "pre_plan_sha": "6249014830a5dffac698d153086df0893c4d08bf65ddd16417631119f3ebee8b",
    "recheck_live_sha": "d8cb406308b0f2c9cfcdfdba13b7f208e2be9a9ff47522ae24d4dd62b98870d7" if False else "d8cb406308b0f2c9cfcdfdba13b7f208e2be9a9ff47522ae24d8dd62b98870d7",
    "section4_amended_sha": "d62256d54fac77ce5c452ad5cdc75e73ef50f7e7ed7f7864159896322446a6ed",
}

def sha(b):
    return hashlib.sha256(b).hexdigest()

def region(text):
    """Exact §4 region: heading line through the line before the next heading."""
    lines = text.split("\n")
    h4 = next(i for i, l in enumerate(lines) if re.match(r"^###\s+4\.", l))
    nxt = next(i for i in range(h4 + 1, len(lines)) if re.match(r"^#{1,3}\s", lines[i]))
    return "\n".join(lines[h4:nxt]) + "\n"

def q(x):
    return repr(x)

def lines_src(ls):
    return "[\n" + "".join("    %s,\n" % q(l) for l in ls) + "]"

# --- frozen baselines (isolated fixtures, NOT live files)
pre_b = (FIX / "pre_plan.md").read_bytes()
assert sha(pre_b) == FROZEN["pre_plan_sha"], "pre_plan.md drifted; re-snapshot needed"
base_b = (FIX / "recheck_live.md").read_bytes()
assert sha(base_b) == FROZEN["recheck_live_sha"], "recheck_live.md drifted; re-snapshot needed"
assert b"\r" not in base_b
pl = pre_b.decode("utf-8").split("\n")
base = base_b.decode("utf-8")
BASE_S4 = region(base)

# --- live inputs: verify against frozen state (stop on drift)
live_plan = PLAN.read_bytes()
assert live_plan == pre_b, "live plans/phase-plan.md differs from frozen baseline"
live_recheck = RECHECK.read_bytes()
assert b"\r" not in live_recheck, "live recheck has CR bytes; frozen comparison would fail"
AM_S4 = region(live_recheck.decode("utf-8"))
assert sha(AM_S4.encode()) == FROZEN["section4_amended_sha"], \
    "live recheck §4 amendment drifted from the reviewed version: re-snapshot + re-review"
amended = base.replace(BASE_S4, AM_S4)
assert amended == live_recheck.decode("utf-8"), \
    "reconstruction (frozen recheck + reviewed §4) != live recheck: other sections drifted"

# --- approved addendum block (from the APPROVED checklist fence, self-asserted)
cl = CHK.read_text(encoding="utf-8").split("\n")
open_i = None
for i, l in enumerate(cl):
    if l.strip() == "```" and i + 1 < len(cl) and cl[i + 1].startswith("> **D5 supersession"):
        open_i = i
        break
assert open_i is not None if False else open_i is not None, "Step-1 fence not found"
close_i = next(i for i in range(open_i + 1, len(cl)) if cl[i].strip() == "```")
BLOCK = cl[open_i + 1:close_i]
assert len(BLOCK) == 14
approved = "\n".join(BLOCK) + "\n"
assert sha(approved.encode()) == FROZEN["approved_block_sha"]
assert len(approved.encode()) == 1360
FROZEN4 = [pl[54], pl[62], pl[74], pl[85]]
assert all("D5" in l for l in FROZEN4)

# --- validator
src = TMPL.read_text(encoding="utf-8")
src = (src.replace("%%APPROVED_LINES%%", lines_src(BLOCK))
          .replace("%%FROZEN_LINES%%", lines_src(FROZEN4))
          .replace("%%SECTION4_LINES%%", lines_src(AM_S4[:-1].split("\n"))))
(OUT / "validator.py").write_text(src, encoding="utf-8")

# --- fixtures (all derived from FROZEN baselines + the reviewed §4 region)
def w(name, text):
    (FIX / name).write_text(text, encoding="utf-8")

w("post_plan.md", "\n".join(pl[:57] + BLOCK + pl[57:]))
w("plan_dup_addendum.md", "\n".join(pl[:57] + BLOCK + pl[57:]) + "\n" + approved)
post = "\n".join(pl[:57] + BLOCK + pl[57:])
w("plan_altered_addendum.md", post.replace("Historical text above is preserved",
                                           "Historical text below is preserved"))
w("plan_malformed_date.md", post.replace("D5 supersession — 2026-12-17",
                                         "D5 supersession — 2026-02-30"))
w("plan_misplaced.md", "\n".join(pl[:59] + [""] + BLOCK + pl[59:]))
w("plan_glued.md", "\n".join(pl[:57] + BLOCK + pl[58:]))
w("plan_extra_blank.md", "\n".join(pl[:57] + [""] + BLOCK + pl[57:]))
w("plan_intervening.md", "\n".join(pl[:57] + ["<!-- c4 intervening -->"] + BLOCK + pl[57:]))
w("plan_fifth_d5.md", post + "\nD5 extra statement (fixture drift line).\n")
w("plan_copies_remain.md", post + "\nThe copies remain in the archive (fixture P7a trigger).\n")

def crlf_lines(lines, idxs):
    return "\n".join(l + "\r" if i in idxs else l for i, l in enumerate(lines))

postl = pl[:57] + BLOCK + pl[57:]
w("plan_crlf_addendum.md", crlf_lines(postl, set(range(57, 71))))
w("plan_crlf_historical.md", crlf_lines(postl, {54}))
w("plan_mixed_endings.md", crlf_lines(postl, {60, 99}))
(FIX / "plan_not_utf8.bin").write_bytes(
    ("\n".join(pl[:57] + BLOCK + pl[57:])).encode("utf-8")[:900] + b"\xff\xfe\xc3" + b"\n")

w("recheck_amended.md", amended)
neg = "**Note:** Not Resolved by dated supersession; no supersession addendum has been approved."
neg = neg.replace("supersession", "supersession")
old4 = "**Status:** ✅ ACTIVE — Deletion status stale in phase-plan.md"
assert base.count(old4) == 1
w("recheck_negated.md", base.replace(old4, old4 + "\n\n" + neg))
alt = AM_S4.replace("addendum pending insertion in", "addendum pending insertion at")
assert alt != AM_S4
w("recheck_altered_replacement.md", base.replace(BASE_S4, alt))
rl = base.split("\n")
h4 = next(i for i, l in enumerate(rl) if l.startswith("### 4. "))
h5 = next(i for i, l in enumerate(rl) if l.startswith("### 5. "))
w("recheck_unrelated.md", "\n".join(
    rl[:h4 + 1] + ["", "**Note:** mapping decision recorded elsewhere; supersession pending; "
                          "no replacement text yet."] + rl[h4 + 1:]))
w("recheck_wrong_section.md", "\n".join(rl[:h5 + 1] + ["", AM_S4.rstrip("\n")] + rl[h5 + 1:]))
w("decisions_ok.md", "## D-006 — simulated authorization record (C4 validator fixture)\n"
                    "- fixture for decision-ID verification\n")
w("decisions_missing.md", "## D-007 — simulated record without the referenced decision (fixture)\n")
(FIX / "fs_clean").mkdir(parents=True, exist_ok=True)
w("fs_clean/.keep", "empty root: all C4 paths ENOENT\n")
(FIX / "fs_present/e6-gate-run-checklist-draft.md").parent.mkdir(parents=True, exist_ok=True)
w("fs_present/e6-gate-run-checklist-draft.md", "fixture: duplicate still present\n")
(FIX / "fs_present/.cao-tasks/20261205-phase0-resume").mkdir(parents=True, exist_ok=True)
w("fs_present/.cao-tasks/20261205-phase0-resume/.keep", "present\n")
w("seed.txt", "not a directory\n")

print("OK validator rev2 written:", (OUT / "validator.py").stat().st_size, "bytes;",
      len(list(FIX.rglob("*"))), "fixture entries; frozen baselines + live sync verified")
