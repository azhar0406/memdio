# P5-C14 Part B placeholder-path audit (s24)

**Source reviewed:** `plans/work-p5-c14-repro-recheck-s24.md`, Part B (§2, lines 81–150).  
**Mode:** read-only analysis. I reproduced the path-resolution/open failure only; I did not run the
benchmark, execute the Part B aggregation, or modify any source, fixture, or evidence file.

## Finding

The Part B snippet is not executable as printed. Its `rpaths` arrays include abbreviated strings
such as `".../r02.json"` as if they were paths. Python does not interpret an ellipsis as “the rest
of this fixture's directory and filename”; `os.path.join(root, p)` treats it as an ordinary path
component. The later `open()` therefore attempts to read a literal file under a directory named
`...` at the repository root, which does not exist.

I reproduced the first attempted open using the same `root` and placeholder value, without
executing any benchmark or aggregation:

```text
placeholder: '.../r02.json'
resolved:    /home/node/work/memdio/.../r02.json
exception:   FileNotFoundError: [Errno 2] No such file or directory:
             '/home/node/work/memdio/.../r02.json'
```

The specific failing expression is the list-comprehension open at
`plans/work-p5-c14-repro-recheck-s24.md:123`:

```python
rounds = [json.load(open(os.path.join(root, p))) for p in rpaths]
```

For the first fixture, `rpaths[0]` is a complete r01 path, but the next element is the literal
`.../r02.json`. Evaluation reaches that element and `open()` raises before `aggregate(rounds)` at
line 124 can run. The list entries themselves are printed at lines 97–108. The separate helper
`read_rel()` at line 92 is not used for these round-document paths.

## Exact placeholders and their intended paths

There are **16 placeholder entries** in the four arrays: `".../r02.json"`,
`".../r03.json"`, `".../r04.json"`, and `".../r05.json"`, repeated once for each fixture.
Their required full replacements, retaining each fixture's directory and filename prefix, are:

| Fixture / snippet lines | Literal placeholder entries | Full paths to use instead |
|---|---|---|
| mac2 short, lines 97–99 | `.../r02.json`; `.../r03.json`; `.../r04.json`; `.../r05.json` | `phase4-results/mac2/results/short/postfix-timing-mac-short-r02.json`; `phase4-results/mac2/results/short/postfix-timing-mac-short-r03.json`; `phase4-results/mac2/results/short/postfix-timing-mac-short-r04.json`; `phase4-results/mac2/results/short/postfix-timing-mac-short-r05.json` |
| mac2 long, lines 100–102 | `.../r02.json`; `.../r03.json`; `.../r04.json`; `.../r05.json` | `phase4-results/mac2/results/long/postfix-timing-mac-long-r02.json`; `phase4-results/mac2/results/long/postfix-timing-mac-long-r03.json`; `phase4-results/mac2/results/long/postfix-timing-mac-long-r04.json`; `phase4-results/mac2/results/long/postfix-timing-mac-long-r05.json` |
| a37 short, lines 103–105 | `.../r02.json`; `.../r03.json`; `.../r04.json`; `.../r05.json` | `phase4-results/a37/results/short/postfix-timing-a37-short-r02.json`; `phase4-results/a37/results/short/postfix-timing-a37-short-r03.json`; `phase4-results/a37/results/short/postfix-timing-a37-short-r04.json`; `phase4-results/a37/results/short/postfix-timing-a37-short-r05.json` |
| a37 long, lines 106–108 | `.../r02.json`; `.../r03.json`; `.../r04.json`; `.../r05.json` | `phase4-results/a37/results/long/postfix-timing-a37-long-r02.json`; `phase4-results/a37/results/long/postfix-timing-a37-long-r03.json`; `phase4-results/a37/results/long/postfix-timing-a37-long-r04.json`; `phase4-results/a37/results/long/postfix-timing-a37-long-r05.json` |

All 20 intended round paths (r01–r05 for each fixture) were checked read-only; they exist. The four
aggregate JSON paths at lines 97, 100,
103, and 106 are explicit paths and are not the placeholder problem.

## Corrected command/snippet semantics

For a literal, copy-paste reproduction, every `rpaths` element must be a real repository-relative
filename. For example, the first array must contain all of:

```python
[
    "phase4-results/mac2/results/short/postfix-timing-mac-short-r01.json",
    "phase4-results/mac2/results/short/postfix-timing-mac-short-r02.json",
    "phase4-results/mac2/results/short/postfix-timing-mac-short-r03.json",
    "phase4-results/mac2/results/short/postfix-timing-mac-short-r04.json",
    "phase4-results/mac2/results/short/postfix-timing-mac-short-r05.json",
]
```

Apply the corresponding complete path pattern for mac2 long, a37 short, and a37 long. Alternatively,
construct those full names explicitly from a per-fixture directory and prefix, for example:

```python
rpaths = [
    os.path.join(directory, f"{prefix}-r{n:02d}.json")
    for n in range(1, 6)
]
```

Here `directory` and `prefix` must be fixture-specific values, e.g. `directory="phase4-results/mac2/results/short"`
and `prefix="postfix-timing-mac-short"`; they cannot be omitted or replaced by `...`. Keep the
existing root join/read semantics (`os.path.join(root, relpath)` then JSON load) and pure
`run_repeats.aggregate(rounds)` call. This is a fixture-reading/re-aggregation check, not a command
to launch a host benchmark. The previous report's measured PASS may describe a run using expanded
paths, but the abbreviated snippet on lines 87–136 does not itself reproduce that result as
written.

---

*Read-only audit. The only executed operation was attempting to open the first literal placeholder
path and checking that the intended round-doc paths exist; no benchmark or aggregation ran.*
