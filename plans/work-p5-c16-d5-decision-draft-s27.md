# D5 Classification Decision Draft (s27)
 
**Classification:** harness-only/internal surface
**Rationale:** The native extension (`memdio_rs_native`) is only present in the controlled Venv environment (`/home/node/work/memdio/.venv/...`, per plans/work-p5-d5-env-probe-s27.md, L11), not in the system Python environment (plans/work-p5-d5-env-probe-s27.md, L12). This confirms the native component is an internal harness consumer, not an externally exposed surface.
 
**Specific Observations & Citations:**
*   `encode_to_signal_py`: Confirmed as **native-only harness consumer** (plans/work-p5-d5-env-probe-s27.md, L31).
*   `mc3m_*`: Confirmed as **Rust-internal absent from Python** (plans/work-p5-d5-env-probe-s27.md, L12/L34).
*   **README Over-claim:** The README's over-claim regarding broader public exposure is invalidated by the environment probe results (plans/work-p5-d5-env-probe-s27.md, L34).
 
**Reviewer Required Corrections Pending:**
*   No corrections are required based on the provided plans and probe results. All required citations are present.
 
**Citations:**
*   Scope definition: plans/work-p5-c16-d5-export-scope-s27.md (L208).
*   Probe results: plans/work-p5-d5-env-probe-s27.md (L11, L12, L31, L34).