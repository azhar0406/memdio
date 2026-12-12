# Review r2 — mac_repeat_runner.sh security review (blockers 1 & 3, 2026-12-12)

Scope: `memdio-rs/bench/mac_repeat_runner.sh` at HEAD `489f517` plus the working-tree F2 fix
(`git diff`: two hunks — header exit-code note `@@ -48`, and `NO_PROXY no_proxy` added to the
unset line, now at L354). Judges only blockers 1 and 3 of
`plans/review-phase4-mac-run-20261212.md` (as scoped), plus the two companion judgments the
task lists (wheel pinning; cleanup-failure exit). Static reading, `bash -n`, and refusal
probes only. **No host contact, no real-mode execution, no source edits.**

## Blocker 1 — REPO_URL unvalidated into remote heredoc — RESOLVED

`validate_repo_url()` (L95–121) is now unconditional: called once after arg parsing at
**L206**, before the authorization gate (L213) and before any staging/remote I/O
(first `rrun` L246). It cannot be bypassed via `PHASE4_REPO_URL` (L66 assigns it, but the
validator runs on the final value regardless of origin) nor `--repo-url`.

Validation is defense-in-depth:
- prefix allowlist `https://github.com/*` (L96–98);
- metacharacter blacklist: `'` `"` `` ` `` `$` `\` `;` whitespace, and `@` (embedded
  credentials forbidden) — L99–108;
- glob shape `https://github.com/<owner>/<repo>.git` (L110–113) **and** a strict regex
  `^https://github\.com/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+\.git$` (L115–117).

The header claim "does not accept a token in the URL" (L28) is now enforced, closing the
old A3 caveat. Remaining heredoc interpolations (Blocker 3, below) are all trusted:
`PIN` (hex from `git rev-parse`, L194–195), `REPO_URL` (now regex-constrained — a single
quote can no longer break out of `REPO_URL='…'` at L225), `HARNESS_MD5` (hex constant L90),
`R_*` (fixed constants L77–81), `wl` (`short|long` loop), `ROUNDS` (digits-only + ≥5,
L210–211). Remote-side expansions are escaped (`\$…`); local helpers use `"$@"`/`%q`.

## Blocker 3 — wheel pinning — RESOLVED

Exactly one native macOS arm64 wheel plus one pure wheel, pinned by sha256, enforced at
**both** boundaries:
- **Local (L252–270):** per-wheel `case` on basename — `*-macosx_11_0_arm64.whl` must hash
  to `WHEEL_SHA256` (L258–259) and is unique (`more than one … die`, L257); `*-py3-none-any.whl`
  must hash to `PURE_WHEEL_SHA256` (L267–268), unique (L266); **any other wheel dies**
  (L269). After the loop, both must be present (L271–272). The bad-sha256 path is proven by
  the hermetic refusal test (`wrong_wheel_sha256`, 7/7 pass).
- **On host (L314–327):** the pushed wheels are re-hashed in the heredoc and both digests
  are re-checked against the same pins (L322–324, `exit 2` on mismatch); native `.so`
  presence checked after extraction (L326). The host never imports the pushed pure wheel
  (`PYTHONPATH=$R_WORK:$R_WORK/ext`, L356), so a wheel swap cannot change executed code —
  and in any case the digest check would fail first.

Minor (non-blocking) note: the glob `*-macosx_11_0_arm64.whl` does not itself pin the
`cp312` ABI tag (L256/L317) — the error string at L319 says "no cp312 macOS wheel" — but
the exact sha256 pins make any wrong-ABI wheel fail the digest check, so the guarantee
"exactly one cp312 native + one pure wheel" holds in effect.

## Companion judgments

- **Cleanup failure exits 1:** the EXIT/INT/TERM trap (L169–186) parses the remote cleanup
  output and, on any `CLEANUP_FAIL` marker (failed removal or a still-running repeat
  process), promotes a zero rc to 1 (`[ "$rc" -ne 0 ] || rc=1`, L182–183) without masking a
  non-zero original rc. Matches the header contract (L49–51). Verified by static reading
  only (a dynamic probe requires host contact, out of scope).
- **F2 fix confirmed:** L354 unsets `http_proxy https_proxy HTTP_PROXY HTTPS_PROXY
  ALL_PROXY all_proxy NO_PROXY no_proxy` — a superset of the harness's `PROXY_VARS` tuple
  (`run_repeats.py:128–131`), consistent with the prior fix review
  (`plans/review-phase4-runner-fix-20261212.md`, APPROVED). Nothing else changed in the
  working tree for this file (`git diff` = 2 hunks, 3+/2−).

## Probes run (all local, hermetic, no real mode)

1. `bash -n memdio-rs/bench/mac_repeat_runner.sh` → syntax OK.
2. `PHASE4_REPO_URL="https://github.com/a'; rm -rf ~; b.git" bash … --rev HEAD` (real mode,
   no PHASE4_AUTHORIZED) → `ERROR: invalid REPO_URL: contains single quote`, rc=1. Refused
   at the URL gate before auth/staging; no interpolation reached any heredoc.
3. `PHASE4_REPO_URL="https://<token>@github.com/a/b.git"` → `must match https://github.com/…`,
   rc=1 (token rejected).
4. `bash … --repo-url "https://github.com/\$(touch /tmp/pwn).git" --dry-run` →
   `invalid REPO_URL: contains dollar sign`; `/tmp/pwn` NOT created (checked).
5. `PHASE4_REPO_URL="file:///etc"` → `must match https://github.com/…` (allowlist not
   bypassable by env override).
6. Heredoc interpolation audit (sed over both `<<EOS` bodies): every `$`-interpolation is
   one of PIN / REPO_URL (validated) / HARNESS_MD5 / R_* / wl / ROUNDS (validated) — no
   unchecked operator input.
7. Prior hermetic refusal suite re-run: 7/7 pass, exit 0 (`scripts/test_mac_runner_refusals.sh`).

## Residual (non-blocking, unchanged from prior reviews)

- In real mode the first remote `rrun mkdir` + `STAGED=1` (L246–247) precedes the local
  wheel verification (L252+), so a wrong-wheel run touches the host with one `mkdir` before
  refusing. Dry-run is unaffected. Already documented in
  `.cao-tasks/20261212-phase4/runner-refusal-tests.md` (F1); recommend moving the wheel
  block above the first `rrun` in a follow-up, not a blocker for blockers 1/3.

## Verdict

**APPROVED** — Blocker 1 (REPO_URL injection): fixed, unconditional allowlist + regex, env
and CLI routes both rejected by probe. Blocker 3 (wheel pinning): exactly one native + one
pure wheel, sha256-pinned locally and on host, unexpected wheels rejected. Cleanup failure
correctly promotes exit to 1. No host contact; no source modified by this review.
