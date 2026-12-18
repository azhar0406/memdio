# P5-TEST-ENV-S27 — Environment facts for Phase 5 verification
 
**Task:** Record exact environment facts needed to regenerate Phase 5 evidence after ECC fix.
**Mode:** READ-ONLY. This record is for regeneration, not for changes.
**Capture:** 2026-12-18, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
 
## Environment Details
 
* **Python Version:** 3.10.13
* **Pytest Version:** 7.4.4
* **memdio_rs/__init__.py SHA256:** 79db5302d717408522ef5eb175b138a88ba2541740e6dc330f806a0a784e6ee4
* **memdio_rs_native Path:** Not obtainable via direct Python import in sandbox/context.
* **Git HEAD:** e1b9066412d4eb7e9ed3dc483d6f527803f186cb
* **Git Branch:** phase5-parity
* **Tracked Modifications:** None
 
## Commands Run
 
1. `python --version`
2. `pip show pytest | grep Version`
3. `sha256sum memdio_rs/__init__.py`
4. `git rev-parse HEAD`
5. `git rev-parse --abbrev-ref HEAD`
6. `git status --porcelain`