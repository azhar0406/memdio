# Documentation

This directory holds the project's planning evidence and release/benchmark
artifacts. It is organized into two top-level areas, one of which contains an
archive subfolder:

```
docs/
├── history/            # Planning & progress documents (see below)
│   └── legacy-plans/   # Superseded plans, archived here (see "Archived plans")
└── releases/           # Benchmark gate results & provenance, per phase
    └── phase0/         # Phase-0 evidence (postfix-gate results, checksums)
```

## `docs/history/`

Planning, roadmap and progress documents that track how the project evolved.
Current planning lives at the root of this folder; plans that have been
superseded are moved into `docs/history/legacy-plans/` (see below) so the
active view stays small.

## `docs/history/legacy-plans/`

Archive for **superseded** planning documents. Files are moved here (not
deleted) with their filenames preserved so the history is intact and
retrievable, but they no longer clutter the active planning area.

Currently archived:

- [IMPLEMENTATION_PLAN.md](history/legacy-plans/IMPLEMENTATION_PLAN.md)
- [MVP_PLAN.md](history/legacy-plans/MVP_PLAN.md)
- [memdio-complete-plan.md](history/legacy-plans/memdio-complete-plan.md)
- [progress-checklist.md](history/legacy-plans/progress-checklist.md)

## `docs/releases/`

Benchmark gate results and provenance/checksum evidence, organized by phase
(`phase0`, `phase1`, …). Unlike `history/`, which tracks *planning*, this area
records measured *outcomes* (e.g. postfix-gate timing runs on the various
targets) and their integrity checksums. Release-notes pages live here too,
keyed by version (e.g. `v0.3.0/release-notes.md`).
