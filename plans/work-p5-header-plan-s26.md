# P5-HEADER-PLAN-S26 — exact read-only remediation plan for missing evidence headers (session 26)

**Task:** from `plans/work-p5-evidence-header-check-s25.md`, produce an exact remediation plan
for evidence files lacking the required header fields.
**Mode:** READ-ONLY. No evidence, source, plan or decision file edited; no git mutation; no
benchmark, test or build; no network call. This report is the only write.
**Capture:** 2026-12-17 ~13:20Z · branch `phase5-parity` · HEAD `e1b9066` · Debian GNU/Linux 12,
x86_64. All counts recomputed from the live tree.

## 1. What the source audit says, and what it actually scanned

The source scan (`work-p5-evidence-header-check-s25.md`, 1,727 lines) declares
**Compliant: none** and flags **1,712 files** as missing fields from its header spec
`tool, command, host, UTC, exit` (its line 4). Recomputation of its own list by path class:

| Class | Files | Correct scope? |
|---|---:|---|
| Snapshot-tree copies (`source-snapshot*/…`, incl. `tree/` manifests, scripts, `.so`, provider sources) | **1,616** | **No** — snapshot payloads, not run evidence |
| `c12-raw-*` auxiliary transcripts in 6 raw dirs | **67** | Partly — raw logs by design; a 2026-12-17 review ruled each raw transcript need not be an independent evidence record |
| Root-level evidence files | **29** | Yes — of which **17** are INDEX rows of record (canonical), **12** are superseded/historical generations |

So the headline "0 compliant of 1,712" is dominated by **scan scope**, not by header absence on
evidence records: 94.4 % of flagged paths can never carry a run header (they are snapshots of
source files like `index.ts` or a `.so` binary). Field-level histogram: every flagged file
misses all five fields **except** `c12-raw-versions.txt` (misses four — it already carries a
UTC stamp line) and `c2-byte-parity-s24.txt` / `c7-optout-leg-s24.txt` (miss three/four — they
carry some host/command lines). The normative requirement is
`plans/phase5-ci-evidence-plan.md` :35, :65, :73–75: an evidence record must **begin** with the
exact command line, tool versions, host OS and UTC timestamp (plus recorded exit); the scan's
five-line `tool/command/host/UTC/exit` shape satisfies it and is adopted below as the operative
template.

## 2. The remediation — four treatments

**Template (five leading lines, then a blank line, then the transcript unchanged):**

```
tool:   <binary + exact version as printed by the tool>
command:<exact command line, cwd-relative, one line>
host:   <OS distro/version, arch, runner name if CI>
UTC:    <ISO-8601 start, e.g. 2026-12-17T07:46:03Z>
exit:   <integer exit code of the command>
```

**T-A — Re-run into a headered capture (11 records below; criterion still open and cheaply
re-runnable).** Apply to: `c9-no-tolerance-grep.txt`, `c10-no-pymc-grep.txt`,
`c11-no-conditional-ecc-grep.txt`, `c15-parity-doc-set-equality.txt`, both
`c4-codec-matrix-local-debian-py3.11-USE_RUST{0,1}.txt`, `c3-native-python-byte-parity.txt`,
`c2-byte_parity-ubuntu.txt` (deferred to CI: this host cannot run macOS cells),
`c8-red-leg-scratch-venv.txt`, `c5-codec-determinism-s24.txt` and
`c6-loader-pipeline-parity-s24.txt`. Exact procedure per record: run the recorded command under
the wrapper `run-capture.sh` from `plans/work-p5-rerun-checklist-s23.md` (it emits the five-line
header from live values, then the transcript, then `exit:`); the new file *replaces* the old
root file, which moves to `phase5-results/historical/<same name>` **only if** the INDEX row of
record for that criterion is updated in the same change. c12's six root `c12-raw-*.txt` transcripts are **not** re-run and get **no per-file header**:
they are superseded by the dir listing `c12-raw-final-s24-fix2/results.tsv` that the canonical
record links to — either move them under T-C or have the re-scoped validator treat them as
auxiliary under T-D (reviewer's choice, recorded below). `c7-optout-leg-s24.txt` joins T-B.

**T-B — Retro-fit provenance header (historical captures kept as history).** Apply to these
12 root records: `c1-goldens-check.txt`, `c12-rust-verification-loop.txt`,
`c16-divergence-review.md`, `c2-byte-parity-s24.txt`, `c2-byte-parity-final-s24.txt`,
`c3-native-python-byte-parity-s24.txt` / `-final-s24.txt`, `c1-goldens-check-s24.txt` /
`-final-s24.txt`, `c12-rust-verification-loop-pre-toolchain-fix-s24.txt`,
`c7-optout-leg-s24.txt`, `c8-native-green-run.txt`.
These record real captured events whose provenance is already documented elsewhere (e.g. the
c12 canonical ledger `c12-raw-final-s24-fix2/results.tsv` + `versions.txt`; the INDEX rows that
label older root files stale). Action: prepend the five lines filled **only from retained
in-repo provenance** (never reconstructed memory), plus a sixth pointer line
`provenance-from: <path:lines>`; where provenance cannot fill a field, write `unknown` in that
field rather than guess. If a record's provenance is insufficient, T-C applies instead.

**T-C — Demote to `historical/` with an INDEX note** (no header invented). Default for any
T-B candidate lacking fillable provenance, and for any superseded root file the reviewer prefers
not to retro-fit: `git mv` into `phase5-results/historical/` (writer task, not this
plan), one INDEX line per move.

**T-D — Out of scope, no file touched (1,616 snapshot paths + 67 raw transcripts).** Raw dirs
get one **directory-level** `CAPTURE-MANIFEST.md` per raw dir (host, UTC window, the exact
command sequence, per-command exits — data already in each dir's `results.tsv`/`versions.txt`),
and the INDEX row links to the manifest instead of implying per-file headers. Snapshot trees get
nothing.

## 3. Validator scope fix (before any file is "remediated", fix the ruler)

The next header scan must iterate **only** over: (a) the evidence paths named in
`phase5-results/INDEX.md` rows of record (21 names; recomputed intersection: **17 present and
flagged**, `c13-parity-ci-run.json` flagged by *absence* — see `plans/work-p5-c13-blockers-s26.md`,
`c4-evidence-s24.md`/`c13-access-s23.md` are plan docs not evidence), plus (b) the
`c<NN>-raw-*.txt` root transcripts if the team elects per-file headers there. Exclusions to
bake into the scan: `source-snapshot*/**`, `*.so`, `*.ts`, `*.sh` inputs, and the fixture
`c14-phase4-schema-fixture.json` (an input fixture, present on disk, not a command record).
One-line acceptance check after remediation:

```
python3 <scoped header check> | awk '/^## 1/{{c=1}} c&&/^- /{{n++}} END{{print n}}'   # expect 0
```

with the scan source list = section 2(a) set; i.e. **zero** INDEX-listed records missing a
five-line header (retro-fit headers counted).

## 4. Sequencing and ownership

1. Writer task: add `run-capture.sh` if absent, add the 6 `CAPTURE-MANIFEST.md` files (T-D).
2. Re-run captures (T-A) — criterion owners; C2 cells wait for CI (macOS backlog, see
   `work-p5-c13-blockers-s26.md` §2), so `c2-byte_parity-ubuntu.txt` is CI-gated.
3. Retro-fit headers (T-B) — one batch diff, reviewer must verify every field traces to a
   cited in-repo provenance line.
4. Re-scope the validator (section 3) and re-run the scan; then update INDEX rows in one commit.
5. Nothing from this plan may be done by editing evidence *bodies*: headers prepend only.

**Open choice for the reviewer/user** (does not block the rest): T-B vs T-C for the superseded
root generations (for the six root `c12-raw-*.txt` copies, T-D as auxiliary is also permitted
per the T-A note) — retro-fit-and-keep or demote-to-historical. Flagged rather than decided here.

## 5. What this task did not do

No file edited (this report only); no git mutation; no benchmark/test; no GitHub call; no
verdicts changed; no evidence body content modified; nothing re-run.
