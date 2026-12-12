# Phase 3 — Consistency Check

**Date:** 2026-12-12. **Scope:** cross-document audit of the six listed Phase 3 docs.
**Files audited:**

- `phase3-linux-targets.md`
- `phase3-wheel-evidence-inventory.md`
- `phase3-install-matrix-test-plan.md`
- `phase3-abi3-decision.md`
- `phase3-remote-runbook-agent37.md`
- `phase3-remote-runbook-mac.md`

**Method:** for each dimension (target sets, wheel counts, cp314 status, manylinux tags)
list every conflicting `file:line`, then state the single correct value and which doc is
authoritative. **No source files were edited.**

**Authority order used:** the *decision/matrix* docs (`phase3-abi3-decision.md`, which
explicitly codifies `phase3-wheel-matrix.md`) define the release policy. The *evidence
audit* (`phase3-wheel-evidence-inventory.md`) records what is actually built/verified. The
*planning* docs (`phase3-linux-targets.md`, `phase3-install-matrix-test-plan.md`) and the
two read-only runbooks describe build/verify steps and must conform to the above.

---

## 1. cp314 status — is CPython 3.14 a release-wheel target?

**CONTRADICTION.**

- `phase3-install-matrix-test-plan.md` **lines 24–31** (Proposed Release Targets table):
  lists `cp314` on **both** platforms as confirmed targets —
  `cp314-cp314-manylinux_2_34_x86_64` and `cp314-cp314-macosx_11_0_arm64` ("CI builds
  successfully; verify candidate"). **Line 34** counts them among "8 native targets."
- `phase3-install-matrix-test-plan.md` **line 696** (Python Version Floor): "CPython 3.14
  wheels may exist but are **not** in the Phase 3 release target set; include them only if
  explicitly approved."
- `phase3-abi3-decision.md` **lines 3, 8, 85**: cp314 is **not** a release-wheel target;
  CPython 3.14 installs fall back to the pure-Python `py3-none-any` companion.
- `phase3-wheel-evidence-inventory.md` **lines 74, 88**: `cp314` macOS exists in `dist/`
  only as BUILT-UNVERIFIED; `cp314` Linux exists only in unarchived CI artifacts.
- `phase3-linux-targets.md` **lines 17–18, 303–304**: cp314 is a "CI cell only under the
  current matrix"; "Do not add … `cp314` to the release set from this plan."

**Single correct value:** **cp314 is NOT a release-wheel target.** The 3.14 runtime is
served by the pure-Python `memdio-0.2.0-py3-none-any` companion. Release targets are
**cp311 / cp312 / cp313** only. Authoritative doc: `phase3-abi3-decision.md`.
`phase3-install-matrix-test-plan.md` is internally self-contradictory (table lines 24–31
vs. line 696).

---

## 2. Native-wheel count / target-set size

**CONTRADICTION.**

- `phase3-install-matrix-test-plan.md` **lines 24–31** table: **8 native targets**
  (4 Linux: 3.11/3.12/3.13/3.14 + 4 macOS: 3.11/3.12/3.13/3.14).
- `phase3-install-matrix-test-plan.md` **line 34**: "16 fresh environments (2 scenarios ×
  **8 native targets**)."
- `phase3-install-matrix-test-plan.md` **lines 208–211** (`TARGET_WHEELS` parametrization):
  only **4 wheels** — cp311/cp312/cp313 (Linux) + cp312 (macOS).
- `phase3-install-matrix-test-plan.md` **line 702** (Exit Criteria): "All **four** native
  targets."
- `phase3-install-matrix-test-plan.md` **lines 604, 617–618** (receipt format): CPython
  version enumerated as `3.11 | 3.12 | 3.13` only (no 3.14).
- `phase3-abi3-decision.md` **lines 3, 66, 71**: **3 native wheels per platform × 2
  platforms = 6 native wheels** + 1 pure-Python = **7 artifacts**; interpreter tags
  `{cp311, cp312, cp313}`.
- `phase3-abi3-decision.md` **line 8**: **8 runtime cells** = (platform × minor) for
  3.11/3.12/3.13/3.14 × 2 platforms — 6 native wheels, 8 cells.
- `phase3-linux-targets.md` **lines 3–4, 142–143**: proposes building 2 Linux wheels
  (cp312/cp313); cp311 already exists.

**Single correct value:** **6 native wheels** (cp311/cp312/cp313 × Linux x86_64 and macOS
arm64) + **1 pure-Python** = **7 release artifacts**. There are **8 runtime cells**
(minor × platform), but only **6 native wheels**. Authoritative doc: `phase3-abi3-decision.md`.
The "8 native targets / 16 environments" figure in `phase3-install-matrix-test-plan.md`
conflates the 8 *runtime cells* with 8 *native wheels*. Its own `TARGET_WHEELS` (4 wheels)
and Exit Criteria ("four native targets") contradict its target table (8 targets).

---

## 3. macOS target set

**CONTRADICTION** (within `phase3-install-matrix-test-plan.md` and vs. the matrix).

- `phase3-install-matrix-test-plan.md` **lines 28–31**: macOS cp311/cp312/cp313/**cp314**
  (4 rows).
- `phase3-install-matrix-test-plan.md` **line 696**: macOS only **3.12** (1 target).
- `phase3-abi3-decision.md` **lines 66, 71**: macOS native targets = cp311/cp312/**cp313**
  (3).
- `phase3-wheel-evidence-inventory.md` **lines 83–89**: cp312 (macOS) is the only verified
  macOS native wheel; cp311/cp313 (macOS) are CI-only (BUILT-UNVERIFIED).

**Single correct value:** **macOS native targets = cp311 / cp312 / cp313** (3 wheels).
Authoritative doc: `phase3-abi3-decision.md` / `phase3-wheel-matrix.md`. `phase3-install-matrix-test-plan.md`
is internally inconsistent (table vs. line 696).

---

## 4. manylinux tag

**NO CONTRADICTION — all consistent.**

Every planning/runbook doc that names the Linux policy tag agrees on
**`manylinux_2_34_x86_64`**:

- `phase3-linux-targets.md` **lines 40–41, 89–92, 104–106, 119** (`--compatibility
  manylinux_2_34`, `quay.io/pypa/manylinux_2_34_x86_64`, auditwheel `--plat
  manylinux_2_34_x86_64`).
- `phase3-install-matrix-test-plan.md` **lines 24–27, 208–210** (expected tags
  `…-cp31X-cp311-manylinux_2_34_x86_64`).
- `phase3-remote-runbook-agent37.md` **lines 251, 258–259, 274, 377–378** (build
  `--compatibility manylinux_2_34`; line 377 only mentions `manylinux_2_36` as a
  *failure-mode* fallback to reject/rebuild, not a target).

**Correct value:** `manylinux_2_34_x86_64` (maturin policy tag via
`--compatibility manylinux_2_34`; glibc ≥ 2.34 floor). No doc asserts a different Linux
release tag.

---

## 5. (Secondary) cp311 Linux wheel release bytes — build-generation discrepancy

Not one of the four named dimensions, but a real cross-document mismatch in the cited
cp311 artifact, worth resolving before any release cut:

- `phase3-wheel-evidence-inventory.md` **lines 18–19** + `phase3-linux-targets.md`
  **line 30** (release bytes from `postfix-SOURCE_HASHES.txt`): wheel **329,668 B**, `.so`
  **755,536 B**, SHA-256 **`1becd96c…b18d2`**, 78 undefined `Py` symbols, GLIBC_2.34.
- `phase3-remote-runbook-agent37.md` **lines 275–278** cites SHA-256 **`11fbf171…df05`**,
  wheel **330,336 B**, `.so` **761,400 B** (the *codec-target* rebuild generation).

**Single correct value:** release bytes per the frozen manifest (`postfix-SOURCE_HASHES.txt`)
are **329,668 B / SO 755,536 B / SHA-256 `1becd96c…b18d2`**. The `11fbf171…` / 330,336 B /
761,400 B figure is a **superseded** codec-target build generation
(`phase3-wheel-evidence-inventory.md` **line 27** explicitly warns "different hashes —
superseded builds, do not cite as release bytes"). Note: the agent37 runbook's §6.3 also
states the freshly-built SHA is source-of-truth and the recorded value is only a sanity
check, so the mismatch does not block — but the "recorded SHA256" label on line 274–275
should point at the manifest value `1becd96c…` rather than the superseded `11fbf171…`.

---

## Summary table

| Dimension | Conflicting values (file:line) | Single correct value | Authoritative doc |
|---|---|---|---|
| cp314 status | install-matrix 24–31 (target); 696 (floor) | **cp314 NOT a release target** — pure-Python fallback; targets = cp311/cp312/cp313 | `phase3-abi3-decision.md` |
| Native-wheel count | install-matrix 34 (8 targets), 208–211 (4 wheels), 702 ("four"), 604/617–618 (3.11–3.13) | **6 native wheels + 1 pure = 7 artifacts**; 8 *runtime cells* | `phase3-abi3-decision.md` (L66,71) |
| macOS targets | install-matrix 28–31 (4: 3.11–3.14); 696 (1: 3.12) | **cp311/cp312/cp313 (3 native)** | `phase3-abi3-decision.md` (L66,71) |
| manylinux tag | none — all agree | **`manylinux_2_34_x86_64`** | all (no conflict) |
| cp311 release bytes (secondary) | inventory 18–19 / linux-targets 30 (`1becd96c…`, 329,668 B) vs agent37-runbook 275–278 (`11fbf171…`, 330,336 B) | **`1becd96c…b18d2`, 329,668 B, SO 755,536 B** (manifest); `11fbf171…` is a superseded generation | `phase3-wheel-evidence-inventory.md` L27 |
