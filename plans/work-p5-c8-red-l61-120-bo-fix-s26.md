# P5-C8-RED-L61-120-BO-FIX-S26 — revised slice report (review 1 change: empty-line tally 7 → 8, L102 added); identity re-verified live

**Capture cutoff: 2026-12-18 06:35:03Z.** This file is the revision of `plans/work-p5-c8-red-l61-120-bo-s26.md`
(9,531 B) requested by `plans/review-work-p5-c8-red-l61-120-bo-s26.md` (**CHANGES_REQUESTED**, one required
change). Read-only: only this file written; no source/plan/evidence edit, no Git mutation, no benchmark, no re-run
of the recorded controlled pair. Repo `phase5-parity` @ `e1b9066412d4…`. Today confirmed in-env as **2026-12-18
(Friday)** (env banner + live `date -u`); artifact mtime remains 2026-12-17. Session state confirmed via
ctx_resume; no external worktree exists and none is created by this task, so the `session.move` suggestion is a
**no-op**. Vote v1797565949 re-cast, **recorded A** (06:33:56).

## 1. The required change — APPLIED

The superseded report's empty-line census said **seven** empty lines (`L62/L68/L75/L77/L95/L109/L117`). **Corrected
to eight.** A live empty-line detector over L61–L120 prints exactly:

> **L62, L68, L75, L77, L95, L102, L109, L117** — 8 zero-length lines

**L102** sits between the `warnings.warn` source line L101
(`self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")`) and the `-- Docs:` line L103, exactly as the
review describes; `length(L102) = 0` confirmed live. The **byte-exact verification** section is amended in the same
stroke: the quoted block remains **byte-exact** to L61–L120 *including* the trailing-space lines (L69/L70/L74 one
space; L80 four; L100 two), the **eight** empty lines now listed, the 17-/11-space `^^^^` marker indents
(L67/L73), the `>`/`E` markers, the U+2014 em dash at L111 and the `EEEE.EEEE..` progress string at L114.

## 2. Identity — re-verified live at 06:33:56Z (all review-upheld claims hold)

| Item | Live value | Verdict |
|---|---|---|
| `c8-red-leg-scratch-venv.txt` bytes / lines | **35,134 B**; `wc -l` = `awk END{NR}` = **634**, LF-only, 0 CR | **VERIFIED** |
| SHA-256 | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` (matches `…97a46`) | **VERIFIED** |
| MD5 | `ad1792b568e52cf576ad74636e9439a5` (`ad1792b5…39a5`) | **VERIFIED** |
| Blob | index entry and HEAD blob **both** `5e45c44f2c664b5afca1fd8f844e19792a9e8a16`; **`dfdef82` resolves to commit** `dfdef82edec067880cca8b6592adbfaa01eddc3f` (“wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans”) and `dfdef82:…c8-red-leg-scratch-venv.txt` = the **same** blob `5e45c44f…` — byte-stable since the s24 snapshot | **VERIFIED** |
| Mode / Git | **100644**; per-path `git status --porcelain` → **[]**; sentinel guards (`git ls-nope`, `git ls-files-nope`, `git status-bogus`) failed safely | tracked-clean proven |
| mtime | 2026-12-17 03:45:28Z — frozen | frozen |
| Slice content bytes (excl. LF) | line-length sum over L61–L120 = **3,152 B** (3,212 incl. the 60 LF terminators) | **VERIFIED** |
| Indents | L67 **17** leading spaces, L73 **11** | **VERIFIED** |
| Non-ASCII | **25 bytes** across the whole file (on L2, L19, L56, L111, L425, L440, L451); inside the slice the **only** non-ASCII is the 3-byte U+2014 em dash on **L111** (`RED LEG B — WHOLE FILE`) | **VERIFIED** |
| Display lines L61–L120 | every quoted display line matches live (review upheld; empty-line positions and context re-dumped this pass) | **VERIFIED** |

## 3. Context — census 2 arrivals (none strict C8), memdio, gate state

Census 06:29:51→cutoff: `c16-evidence-reverify-bh` **CR** (register scrutiny continues; human disposition D-001
unchanged) and `c9-l1-13-bo` **APPROVED** — the BN/BO-era endorsement of the C9 window, folding C9 to **24 AP /
15 CR** next dedicated pass. Strict C8 remains **26 AP / 27 CR / 0 BLOCKED** with the counted `red-l61-120-bo` CR
in the tail; **this fix file addresses its sole required change**, so the C8 slice lineage's outstanding CR count
is now answerable at review time. The C8 gate itself remains **unapproved pending a green re-run** — unchanged by
this revision, which touches only the report surface. **memdio:** the TD/TF/TG/fix folded round
(`sh_287d8b5f…`) is in flight (tries 1–2 lock-eaten at 06:34:18; stored `d8848bd2`/`46d0ead9` cover the SF→SU
era); this note queues into its successor. `INDEX` pointers (:11/:14/:25 stale) and criterion-13 gap unchanged.

## 4. Verdict

**The single required change is applied: the empty-line census now lists eight lines including L102 (zero-length,
between the warnings.warn source line and the `-- Docs:` line) in both the tally and the byte-exact verification
section.** Every upheld claim re-verified live — 35,134 B / 634 LF lines / SHA-256 `c2c29cfb…97a46` / MD5
`ad1792b5…39a5` / blob `5e45c44f…` identical in index, HEAD and s24 commit `dfdef82…` / mode 644 / tracked-clean /
3,152 B of slice content / 17- and 11-space indents / 25 non-ASCII bytes with the slice's lone U+2014 on L111. The
artifact is untouched; the quote is complete and now fully honest. Substantive open items unchanged: criterion
13, C16 human gate, C8 gate (green re-run pending).
