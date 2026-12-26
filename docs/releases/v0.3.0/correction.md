# Correction to memdio v0.3.0 / v0.3.1 documentation (2026-12-23)

This note corrects the `MEMDIO_USE_RUST` statements in
`docs/releases/v0.3.0/release-notes.md` and in the v0.3.0 / v0.3.1 CHANGELOG
entries. The original release notes are left unchanged as the historical
record; this file states what is actually true of the shipped CLI.

## What was wrong

The release notes (and the v0.3.0 / v0.3.1 CHANGELOG entries) said that the
Rust native extension was opt-in via `MEMDIO_USE_RUST` and that
`memdio_rs/_loader.py` activates `memdio_rs_native` when the flag is set and a
self-check passes, with `backend()` / `using_rust()` / `fallback_reason()`
exposing "which path is live".

## What is actually true

- `memdio_rs/_loader.py` is **not wired** into memdio's codec path in 0.3.0,
  0.3.1 or any earlier release: no application code (`memdio` CLI, REST API,
  MCP server, `StorageManager`, `MultiChannelEncoder`) imports the loader or
  `memdio_rs_native`. Git history shows it was never wired, not that wiring
  regressed.
- `MEMDIO_USE_RUST=1` therefore has **no effect** on `memdio encode` /
  `memdio decode` / `StorageManager` / REST / MCP: those always use the
  bundled pure-Python codec, and the `memdio` CLI prints **no** Rust warning
  (the loader warning is only emitted when code imports `memdio_rs._loader`
  directly).
- `backend()`, `using_rust()` and `fallback_reason()` report **loader state
  only**. They are never consulted by the application runtime.
- The clean-venv check quoted in the release notes imported
  `memdio_rs._loader` directly, not the `memdio` CLI, so it verified the
  loader in isolation, not the shipped encode/decode path.
- The v0.3.1 `_loader.py` warning text was also updated in 0.3.2 to say
  plainly that the opt-in is NOT wired into memdio's codec path yet.

## Status

The opt-in remains documented as not wired yet. Wiring it into the MC3M codec
is a separate feature change requiring byte-parity evidence; see
`plans/work-rust-optin-wiring-s55.md` (Option A) for the required work.

(2026-12-25 addendum: the wiring has since landed on the post-0.3.2
`Unreleased` code line — with `MEMDIO_USE_RUST` opted in and the
`memdio_rs_native` wheel installed, `memdio/core/multichannel.py` now runs the
Rust MC3M codec for text<->signal encode/decode. This correction stays true of
the **shipped** 0.3.0/0.3.1/0.3.2 releases, where the wiring is not yet
included; see the "Rust opt-in wired into the MC3M codec path" section under
Unreleased in `CHANGELOG.md`.)
