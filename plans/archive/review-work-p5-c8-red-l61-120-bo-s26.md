# REVIEW - work-p5-c8-red-l61-120-bo-s26.md

**Verdict: CHANGES_REQUESTED**

Read-only review at HEAD e1b9066 (branch phase5-parity). Only this review file was written.

## Claims re-verified (these hold)
- **Identity:** c8-red-leg-scratch-venv.txt = 35,134 B / 634 LF-terminated lines, sha256 c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46, md5 ad1792b568e52cf576ad74636e9439a5, blob 5e45c44f2c664b5afca1fd8f844e19792a9e8a16, dfdef82, mtime 03:45:28Z, mode 644, tracked-clean. Exact.
- **The 60 quoted lines:** every display line n|content matches live Ln for n=61-120 after stripping the prefix, including the trailing-space lines L69/L70/L74/L80/L100, the em dash on L111 and EEEE.EEEE.. on L114. Exact.
- **Content bytes:** the 60 lines sum to 3,152 B. Exact.
- **Marker indents:** L67 has 17 spaces and L73 has 11. Exact.
- **Non-ASCII:** the file has 25 non-ASCII bytes and the slice's only one is the U+2014 on L111. Exact.

## Required change
1. **The empty-line census is incomplete: it says seven empty lines and lists L62/L68/L75/L77/L95/L109/L117, but L102 is empty too.** Live, L102 (between the warnings.warn source line and the -- Docs: line) is a zero-length line, so the window has 8 empty lines. Add L102 to the list (and in the byte-exact verification section).

## Why changes
The quote and identity are exact, but the whitespace census omits one empty line.
