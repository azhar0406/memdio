# Review — P5 C8 evidence facts AQ (s26)

**Verdict: CHANGES_REQUESTED**

## Required change

1. **Correct the final return-code block’s line numbers and include the omitted line.** The report labels the block “lines 617–633” and attributes `repo .venv find_extension -> ...` to L617. In the live file this is L616; L617 is `locator_probe_rc=0`, which the report omits. Renumber the block to L616–L633 and include the L617 locator-probe result so its line-numbered inventory is complete.

## Verified

- `c8-native-green-run.txt`: 1,212 bytes / 11 LF-terminated lines, SHA-256 `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f`, Git blob `441bd6c8e1c0a8465263fd37996988de96f41b47`, tracked and clean. L10–L11 match.
- `c8-red-leg-scratch-venv.txt`: 35,134 bytes / 634 LF-terminated lines, SHA-256 `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`, Git blob `5e45c44f2c664b5afca1fd8f844e19792a9e8a16`, tracked and clean. All other cited exit lines, pass summaries, return codes, grep checks, and forbidden-absence checks match the live file.
- `memdio search` failed because the memory database was locked; review continued. No tests or benchmarks were run.

Only this review file was written.
