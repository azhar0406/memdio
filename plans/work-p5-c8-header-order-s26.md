# WORK — C8 red-leg header-field ordering (s26)

**Task:** verify the ordering of header fields in the leading block of
`phase5-results/c8-red-leg-scratch-venv.txt`.

**Mode:** READ-ONLY. Only this report file was written. No source, test, plan, decision or evidence
file was edited; no Git-mutating command; no benchmark or test run.

**Capture:** 2026-12-17T13:49:08Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**File measured live:** 634 lines, 35,134 B, sha256
`c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`, git-tracked and clean
(`git status --porcelain -- <path>` empty).

## 1. Leading block and the order of lines

The leading-header boundary is the last metadata line before the first run-output line. Here the
body marker `====` is at **L32** (followed by `ISOLATION / LOCATOR PROBE` at L33), so the leading
block is **L1–L30**. Its exact structure:

| Lines | Content | Header-field role |
|---|---|---|
| **L1** | `#UTC 2026-12-17T03:44:22Z (controlled run start 2026-12-17T03:39:13Z; setup+execution finished 03:44:23Z)` | **UTC timestamp** — first line of the file |
| L2–L3 | `# CRITERION 8 RED-LEG EVIDENCE …` / `# Evidence file: …` | title / evidence-file banner |
| **L4–L7** | four `# CMD (…)` lines: red leg single test, red leg whole file, negative control, paired green control | **exact command line(s)** |
| L8–L16 | `# --- scratch venv setup ---`, scratch repo/venv/HOME, `setup command`, `setup exit`, isolation environment, working directory | scratch setup metadata |
| L17 | `# --- host / source / tool versions ---` | sub-block heading |
| **L18** | `Host OS : Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC x86_64` | **host OS** |
| L19–L25 | Repository/HEAD, working tree at capture, `Source hashes (repo == scratch copy):` plus four hashes | provenance metadata |
| **L26–L30** | `Python : 3.11.2 …`, `Interpreter : …/p5-c8-rerun-venv/bin/python`, `pytest : 9.2.0`, `numpy : 2.4.6`, `reedsolo : 1.7.0` | **tool version(s)** |
| L31 | blank | end of leading block |
| L32+ | `====`, `ISOLATION / LOCATOR PROBE`, run output | body |

**Observed order of the four required fields: UTC (L1) → command (L4–L7) → host OS (L18) → tool
version (L26–L30).**

## 2. Is that order compliant?

The requirement at `plans/phase5-ci-evidence-plan.md:73–75` lists the fields as *command, tool
version, host OS, UTC timestamp*, in that prose order. The file's order is different (UTC first,
tool version last), but **the plan does not prescribe an order**: the leading-header audit rule
states that "Banner/title lines and metadata sub-blocks (repo/HEAD, provenance, versions, commands)
may precede the fields; the plan does not prescribe an order"
(`plans/work-p5-evidence-header-audit-final-fix2-s24.md:46–47`). The intervening scratch-setup block
(L8–L16) is metadata, not run output, so it does not end the leading block.

**Verdict: compliant.** The four fields are all in the leading block before the body, in the order
UTC → command → host OS → tool version. This matches
`plans/work-p5-evidence-header-audit-final-fix2-s24.md:74` ("Compliant … L4–7 | L26–30 | L18 | L1;
Setup L8–16 precedes host/tool fields; all four in header before body L32").

**Caveat — strict first-five-lines rule:** under the separate scan that requires all four fields
within L1–5 (`plans/work-p5-evidence-fields-leading-check-s24.md:28–38`), only UTC (L1) and command
(L4–7, partly) are in that window; host OS (L18) and tool version (L26–30) are later, giving
**FAIL 2/4** (`fields-leading-check-s24.md:100`). Both classifications stand under their own
operational definitions; this report records the difference rather than resolving it.

## 3. Scope and limits

- This verifies **ordering and placement only**. It did not re-run the red leg, validate the command
  strings, or assess criterion acceptance; the result and exit markers were checked in a separate
  C8 header report (`plans/work-p5-c8-evidence-header-s26.md`) and the C8 evidence file itself.
- No file was rewritten; no `.pyc` or scratch output was produced by this task.

## 4. Files

| Path | Status |
|---|---|
| `plans/work-p5-c8-header-order-s26.md` | created (this report) |

No other file was created or changed; the only tracked modification observed is the pre-existing
`M status.md`.
