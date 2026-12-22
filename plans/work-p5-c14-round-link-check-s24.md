# P5 C14 — round-doc link/path check (s24)

**CAPTURE:** 2026-12-17 10:14Z · HEAD `46c4375` · **Mode:** read-only, no benchmark.
Only this file written. No fixture, round doc, source, evidence, plan, or Git file touched.

**Task:** read the C14 round docs referenced by `phase5-results/c14-phase4-schema-fixture.json`
and check that the relative links/paths they carry exist; **list broken refs with the exact
commands** used.

**Verdict: 0 broken references.** All **104** real path references in the **24** referenced
fixture docs (4 `postfix-parity-*` aggregates + 20 `postfix-timing-*` round docs, all `.json`)
resolve to existing files. A naive scan also surfaced **22 prose strings** (not paths) that are
*not* references — documented in § 4 so they are not mistaken for broken links.

---

## 1. Scope

`c14-phase4-schema-fixture.json`'s `fixtures[*].aggregate_path` + `fixtures[*].round_docs[*]`
refer **24** docs (verified live: all end in `.json`; **none** in `.md` — the task's
"round-*.md/JSON" wording resolves to JSON only):

- 4 aggregates: `phase4-results/{mac2,a37}/results/{short,long}/postfix-parity-{mac,a37}.json`
- 20 round docs: `phase4-results/{mac2,a37}/results/{short,long}/postfix-timing-{mac-short,
  mac-long,a37-short,a37-long}-r01..r05.json`

These are **JSON** documents (not Markdown), so they carry no `[text](path)` Markdown links;
the "relative links/paths" are the **path-like string fields** inside them.

---

## 2. Method (exact commands)

For each of the 24 docs, every string value was walked; a value is treated as a **path reference**
if it contains a `/` or ends in a known file extension (`.json .md .py .rs .so .whl`). Each path
reference is then resolved against its **natural base** (the directory the doc's producer
intended), checking existence. The candidate bases are: `<repo-root>`, `<phase4-results/{host}>`,
`<phase4-results/{host}/results/{wl}>`, and the doc's own directory. A reference is **OK** if it
exists at its natural base; **BROKEN** if it exists at none.

```python
# run: .venv/bin/python  (from /home/node/work/memdio)
import json, os, re
d=json.load(open('phase5-results/c14-phase4-schema-fixture.json'))
paths=sorted(set([fx['aggregate_path'] for fx in d['fixtures']] +
                 [rd for fx in d['fixtures'] for rd in fx['round_docs']]))
PROSE={'decision_grade_basis','gate_snapshot.codec.rust.codec'}   # known non-path fields (§4)
def walk(o, path, host, wl):
    if isinstance(o,dict):
        for k,v in o.items(): walk(v, f"{path}.{k}" if path else k, host, wl)
    elif isinstance(o,list):
        for i,v in enumerate(o): walk(v, f"{path}[{i}]", host, wl)
    elif isinstance(o,str) and o and ('/' in o or re.search(r'\.(json|md|py|rs|so|whl)$',o)):
        f=re.sub(r'\.\d+\.', '.N.', path)
        if f in PROSE: return
        for base in [f'.', f'phase4-results/{host}',
                     f'phase4-results/{host}/results/{wl}', os.path.dirname(p)]:
            if os.path.exists(os.path.normpath(os.path.join(base,o))):
                print('OK  ', f, o, '@', base); break
        else:
            print('BROKEN', f, o)
for p in paths:
    host=p.split('/')[1]; wl=p.split('/')[3] if len(p.split('/'))>4 else ''
    walk(json.load(open(p)),'',host,wl)
```

---

## 3. Results — every reference family, all OK

**126** path-like strings were walked; **22** are prose (excluded, § 4); **104** are real path
references; **104 resolved, 0 broken**.

| reference field (where) | doc-occurrences | natural base | target (example) | status |
|---|---:|---|---|:---:|
| round `gate_artifact` (scalar, in 20 round docs) | 20 | `<repo-root>` | `docs/releases/phase0/postfix-gate-{host}-{wl}.json` | **OK ×20** |
| agg `artifacts[N].file` (5 per agg, in 4 aggs) | 20 | `<phase4-results/{host}>` | `results/{wl}/postfix-timing-{host}-{wl}-r01..r05.json` (self + 4 siblings) | **OK ×20** |
| agg `gate_frozen.artifacts[N].file` (4 per agg, in 4 aggs) | 16 | `<repo-root>` | `docs/releases/phase0/postfix-gate-{host}-{wl}.json` | **OK ×16** |
| `harness.script` (1 per doc, in 24 docs) | 24 | `<repo-root>` | `memdio-rs/bench/run_repeats.py` | **OK ×24** |
| agg `workloads.long.gate_artifact` (in the 2 long aggs) | 2 | `<repo-root>` | `docs/releases/phase0/postfix-gate-{host}-long.json` | **OK ×2** |
| agg `workloads.long.round_files[N]` (5, in the 2 long aggs) | 10 | `<phase4-results/{host}/results/long>` | `postfix-timing-{host}-long-r01..r05.json` (bare filename) | **OK ×10** |
| agg `workloads.short.gate_artifact` (in the 2 short aggs) | 2 | `<repo-root>` | `docs/releases/phase0/postfix-gate-{host}-short.json` | **OK ×2** |
| agg `workloads.short.round_files[N]` (5, in the 2 short aggs) | 10 | `<phase4-results/{host}/results/short>` | `postfix-timing-{host}-short-r01..r05.json` (bare filename) | **OK ×10** |
| **total** | **104** | | | **0 broken** |

The 104 is the **document-occurrence** count. Collapsed to **distinct (field,value) targets it is
53**: 4 `gate_artifact` gate paths + 20 `artifacts[N].file` round paths + 4 `gate_frozen` gate
paths + 1 `harness.script` + 4 `workloads.{long,short}.gate_artifact` + 10
`workloads.long.round_files[N]` + 10 `workloads.short.round_files[N]` = **53**. Every distinct
target file exists.

**The 5 distinct target files / 20 round files all confirmed present:**
```bash
for f in docs/releases/phase0/postfix-gate-mac-short.json docs/releases/phase0/postfix-gate-mac-long.json \
         docs/releases/phase0/postfix-gate-a37-short.json docs/releases/phase0/postfix-gate-a37-long.json; do
  [ -f "$f" ] && echo "OK  $f" || echo "MISSING  $f"
done
[ -f memdio-rs/bench/run_repeats.py ] && echo "OK memdio-rs/bench/run_repeats.py" || echo "MISSING"
```
→ all `OK` (re-verified at this HEAD).

---

## 4. The 22 "path-like" strings that are NOT references (prose false-positives)

A naive substring scan flags these because they contain a `/` or a `.py`-like token, but they are
**descriptive text, not file paths** — so they are **not** links and **not** broken:

| field | count | value | why it's prose |
|---|---:|---|---|
| round `gate_snapshot.codec.rust.codec` (in all 20 round docs) | 20 | `MC3M (encode_to_signal/decode_from_signal)` | codec name; the `/` is between two function names, not a directory separator |
| agg `decision_grade_basis` (in the 2 `a37` aggregates) | 2 | `a37: functional/parity by default; decision-grade only under a user-authorized matched-condition session §4.1` | a policy sentence; the `/` is in the word "functional/parity" |

Excluding these, the reference count is exactly the 104 in § 3. **None of them is a broken link.**

---

## 5. Broken references

**None.**

- 0 of the 104 real path references fail to resolve at their natural base.
- The only "unresolved" items are the 22 prose strings in § 4, which are not references at all.

No re-run, repair, or mutation resulted. The C14 round/aggregate fixture set is internally
consistent on disk at this HEAD.

---

## 6. Caveats (what this check does **not** prove)

- **Base-directory assumption.** The round docs were produced on remote hosts (`mac2`, `a37`);
  their `gate_artifact`/`harness.script` paths are repo-root-relative and their
  `artifacts[N].file` / `workloads.*.round_files[N]` paths are relative to the host's results
  tree. This check resolves each against that natural base on the local repo and confirms the
  file exists. It does **not** re-run `run_repeats.aggregate` to prove the paths *would be* the
  ones the harness reads at run time (read-only; no execution).
- **No Markdown link syntax to check.** All 24 referenced docs are JSON; there are no
  `[text](relative)` Markdown links to validate. The check covers the JSON path fields only.
- **Byte identity is a separate concern.** This is a *link existence* check (does the target
  file exist), not a *hash* check. The hashes/sizes were covered by the separate
  `work-p5-c14-hash-sweep2-s24.md` (0 mismatches). A file existing but with wrong content is out
  of scope here.
- **HEAD is moving.** Captured at `46c4375` (10:14Z); re-run at the consuming HEAD if the fixture
  tree could have changed since.

---

*Read-only; only this file written. No benchmark, no execution, no source/evidence/plan/config/
Git mutation.*