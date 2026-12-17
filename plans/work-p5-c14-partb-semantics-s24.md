# P5 C14 Part B Repro Semantics — Analysis (s24)

**Date:** 2026-12-17 UTC
**Mode:** READ-ONLY analysis. No source, evidence, or Git mutations were performed.
**Purpose:** Resolve ambiguities regarding the Part B reproduction snippet (placeholders) and verify the Part A exit semantics from `plans/work-p5-c14-repro-recheck-s24.md`.

---

## 1. Part B: Placeholder and Path Resolution

### 1.1 The "Ellipsis" Failure
The reproduction snippet in `plans/work-p5-c14-repro-recheck-s24.md` (§2, lines 81–150) is non-executable as printed. It uses abbreviated strings (e.g., `".../r02.json"`) within the `rpaths` arrays. 

- **The Defect:** Python's `os.path.join()` and `open()` treat the literal string `".../r02.json"` as a relative path. It does not interpret the ellipsis as a shorthand for the preceding directory.
- **Result:** An attempt to execute the snippet as written results in a `FileNotFoundError` when reaching the second element of any `rpaths` list.

### 1.2 Corrected Path Semantics
To make the snippet executable, all 16 placeholder entries must be replaced with absolute or repository-relative paths. The intended targets are the round-document JSONs for the four fixtures (mac2 short/long, a37 short/long), indices r01 through r05.

**Corrected Path Pattern:**
For each fixture, the `rpaths` list must follow this structure:
`"phase4-results/<fixture_dir>/results/<wl>/postfix-timing-<fixture_id>-<wl>-r0[1-5].json"`

**Corrected Snippet Implementation (Recommended):**
Instead of literal lists with placeholders, the following dynamic construction ensures reproducibility and avoids path errors:

```python
# Example for mac2 short
directory = "phase4-results/mac2/results/short"
prefix = "postfix-timing-mac-short"
rpaths = [os.path.join(directory, f"{prefix}-r{n:02d}.json") for n in range(1, 6)]
```

---

## 2. Part A: Exit Semantics and Verification

### 2.1 The "Negative Test" Logic
The Part A check verifies the **CLI surface contract**. The specific goals are to ensure that:
1. The `--help` command exists and is functional (**Exit 0**).
2. The `aggregate` subcommand **does not exist** as a CLI entry point (**Exit 2**).

### 2.2 Exit Verification
In `plans/work-p5-c14-repro-recheck-s24.md` (§1), these exits were measured live:
- `help_exit`: **0** (PASS)
- `aggregate_exit`: **2** (PASS - confirms rejection).

**Conclusion on Part A Exits:** The "FAIL" (Exit 2) of the `aggregate` command is the *expected* result. This confirms that the `aggregate` logic is implemented as a library function (callable by Part B) but is NOT exposed as a CLI subcommand, maintaining the expected CLI surface.

---

## 3. Summary of Corrected Semantics

| Component | Issue | corrected State / Semantics |
|---|---|---|
| **Part B Paths** | Literal `.../` placeholders cause `FileNotFoundError`. | Use full repository-relative paths or dynamic `f-string` construction for r01–r05. |
| **Part A Exits** | Exit 2 for `aggregate` may look like a failure. | Exit 2 is the **success criterion** for the negative test of the CLI surface. |
| **Part A vs B** | Potential confusion between CLI and Library. | **Part A** $\rightarrow$ CLI surface check (`subprocess.run`). **Part B** $\rightarrow$ Library function check (`run_repeats.aggregate()`). |

**Final Disposition:**
The repro-recheck's *findings* are correct, but its *snippet* was flawed. By applying the full path replacements and interpreting the Part A Exit 2 as a successful negative test, the reproduction is fully coherent with the live tree.
