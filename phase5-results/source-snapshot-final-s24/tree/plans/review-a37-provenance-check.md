# Review: .cao-tasks/20261212-phase4/a37-provenance-check.md (developer 8986c58e)

Verdict: CHANGES_REQUESTED.

## What was independently verified (all correct in the report)
- SHA256SUMS: 38 entries, 38 files, `shasum -a 256 -c` → 38 OK / 0 FAILED; set
  comparison shows full coverage both directions (incl. `.bench-host-ok.json`,
  `COMMAND.txt`). Report §3 PASS confirmed.
- Pin `8c9b88581d…` exists in git and matches run.log L1/L8.
- Gate hashes `bf7375d3…` (short) / `c7826e2f…` (long) match run.log L6/L7 AND
  the on-disk gate JSONs.
- Instance `iwx10hn60x` / name `memdio-repeat-20261212`, track add (L4), delete
  200 (L43), 404 (L44), track close (L45), CLEAN (L51–52): all match.
- Bundle sha256 `a110b894…b94b4f8` identical remote (L25) / local (L27) / L32.
- Native wheel `1becd96c…18d2` matches L2; attestation sha256 `07a4b14f…` matches
  L15 and the on-disk `.bench-host-ok.json`; nonce/platform/python match L14.
- Pure wheel hash `48e58543…` is indeed absent from run.log (grep → 0) and IS
  present in both parity JSONs and all 10 timing JSONs (`environment.wheel_sha256.memdio`).
- 10 timing JSONs (5 short + 5 long rounds), each `exit_code=1`; log wrapper rc=0.

## Required changes

1. **Finding #1 (the headline "OVERSTATED / FALSE" nonce claim) attacks text that
   is not in COMMAND.txt.** The report quotes COMMAND.txt as claiming the nonce
   is "carried in the timing JSONs" / "instance_nonce recorded per run". That
   phrase appears nowhere in `phase4-results/a37/COMMAND.txt` (mtime 22:26:54,
   BEFORE the report's 22:32:00; SHA256SUMS entry matches the current file, so
   this is the reviewed artifact). Current COMMAND.txt lines 22–24 explicitly
   say: "NOTE: the timing JSONs record instance_nonce=null for this host; the
   attestation nonce above is the provenance anchor…". The record already
   discloses the limitation the report calls false. Either the developer
   reviewed a stale draft or fabricated the quote. Re-run the claim-by-claim
   table against the current COMMAND.txt and remove or rewrite finding #1 and
   the corresponding rows in §1/§2 and the summary verdict.

2. **Fix the field-location facts in §1/§2.** Verified structure:
   - Timing JSONs contain NO nonce-bearing key at all (no `instance_nonce`, no
     `gate_snapshot.nonce`; gate_snapshot keys are generated_utc/host/python/
     required_speedup/backend/tolerance/codec/semantic/gate). "null" is wrong;
     the fields are absent.
   - `instance_nonce: null` exists only in the two parity JSONs at
     `environment.instance_nonce`.
   The report's "timing JSONs have instance_nonce: null, environment.instance_nonce:
   null, gate_snapshot.nonce: null" misstates where these live. (Note: current
   COMMAND.txt's own "timing JSONs record instance_nonce=null" is likewise
   imprecise — it's the parity JSONs — but that is a minor wording nit, not the
   "FALSE overstatement" the report alleges.)

3. **Re-assess findings #2–#4 against the current COMMAND.txt and keep only what
   still holds** (they appear genuine but must be re-verified after fixing #1):
   - #2 pure wheel hash not printed in run.log (true; corroborated by parity +
     timing JSONs — recommend citing them in COMMAND.txt).
   - #3 `/tmp/p4r-inbox` vs log verification at `/tmp/p4r-work/wheels` (true
     path mismatch; inbox may be push staging, but the log evidences only
     p4r-work/wheels).
   - #4 "Expected harness exit: 1 per round" vs log `rc=0` (timing JSONs do carry
     exit_code=1; COMMAND.txt should distinguish wrapper rc from per-round
     exit_code).

4. **Update the closing verdict and any downstream summary** so it no longer
   says the nonce claim is overstated/false; state instead that COMMAND.txt
   already discloses instance_nonce=null, with the residual wording nits above.

## Notes
- Read-only review; nothing in phase4-results/a37 was modified by the reviewer.
- memdio encode succeeded (id 80024e8e-0bf0-4ff4-a80d-9595eb73d0f2).
