# P5 C16 — unblock options, FIX (s26): O1/O2, D3/D4/D5, who may decide, and version-bound approvals

**Task:** revise `plans/work-p5-c16-unblock-options-s26.md` per
`plans/review-work-p5-c16-unblock-options-s26.md` (four required changes), keeping the decision map,
the route options and the D3/D4/D5 boundaries, and inventing no decision.
**Mode:** READ-ONLY. Only this report file was written. No source, test, evidence, decision, plan,
INDEX, config or fixture file was edited, created or moved; no Git mutation; no test, build, probe,
benchmark or network call.
**Capture:** 2026-12-18T03:34–03:56Z (UTC, s26). **Repo:** `/home/node/work/memdio`, branch
`phase5-parity`, `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

**Citations.** `review :N` = `plans/review-work-p5-c16-unblock-options-s26.md`; `options :N` =
`plans/work-p5-c16-decision-options-s24.md`; `opt-review :N` =
`plans/review-p5-c16-decision-options-s24.md`; `note :N` =
`plans/work-p5-c16-decision-options-note-s24.md`; `scope :N` =
`plans/work-p5-c16-d3ecc-decision-scope-fix-s24.md`; `scope-review :N` =
`plans/review-work-p5-c16-d3ecc-decision-scope-fix-s24.md`; `disposition :N` =
`plans/work-p5-c16-deviation-disposition-fix-s24.md`; `brief :N` = `plans/work-p5-c16-brief-s26.md`;
`brief-review :N` = `plans/review-work-p5-c16-brief-s26.md`; `plan :N` =
`plans/work-p5-c16-completion-plan-s24.md`; `ledger :N` = `plans/phase5-exception-ledger.md`;
`INDEX :N` = `phase5-results/INDEX.md`; `criteria :N` = `plans/phase5-exit-criteria.md`;
`PARITY :N` = `PARITY.md`.

## 0. What this fix changes (review RC → section)

| RC | Review requirement | Where it is fixed |
|---|---|---|
| RC1 | Correct approval provenance; do not treat all live options content as approved without version binding (`review :7`) | §1 (version-binding table + explicit limits), and every later citation that relies on `options` is marked as live-read, not review-bound |
| RC2 | Bound the decision and rebuild claims; state search scope and capture time (`review :8`) | §2.1 (`decisions.md` search) and §2.2 (rebuild provenance), plus the rewritten rebuild wording in §5/§6 |
| RC3 | Fix the D3 decision boundary: the input is CRC-valid and both callers verify CRC before ECC, so an option premised on both CRC guards rejecting it is inconsistent; classify post-CRC outcomes including different successful values and asymmetric rejection (`review :9`) | §8 (D3 rewritten: post-CRC outcome classes A–D; no CRC-guard-asymmetry condition) |
| RC4 | Reconcile decision ownership: D5 scope is attributed to user or supervisor but placed in a user-only sheet; no-divergence and deferral do not imply a user ruling (`review :10`) | §3 (owner legend), §4 (map), §10 (D5), §12 (decision sheet split into user-only, other-authorized-actor, and non-decisions) |

The review's verified points are preserved: C16 remains **PENDING** (`review :14`), the primary
evidence file is truncated (`review :14`), the 33–254-byte partial-block and malformed-tail
descriptions match the live code (`review :14`; re-read here at `lib.rs:160–198`,
`memdio_rs/__init__.py:163–178`), and a no-divergence route is separately documented and
item-specific (`review :14`; `scope :208–227`).

## 1. Source status and approval provenance (RC1)

All sizes and digests below were measured live at 2026-12-18T03:34–03:56Z.

| Document | Live state | Approval record | What the approval binds |
|---|---|---|---|
| `options` (`plans/work-p5-c16-decision-options-s24.md`) | 9,079 B; 206 line-pieces = 205 newline-terminated lines + unterminated L206 (`wc -l` = 205); sha256 `e992df46f6a4eec1ef32c3f7eb9c6560b26a6fa78b8097a495df53c8a41ed2b1`; tracked, clean | `opt-review :3` **APPROVED**, but `opt-review :4` records the reviewed artifact as "`plans/work-p5-c16-decision-options-s24.md` (134 L)" | the **134-line** version only. The live file has 206 line-pieces; its only committed version (`fba1087`, 2026-12-17T09:15:46Z) is also 205 newline-terminated lines / 9,079 B, and no 134-line version exists in the repository history. The approval therefore cannot bind any current byte without a new version binding or re-review |
| `scope` (`plans/work-p5-c16-d3ecc-decision-scope-fix-s24.md`) | 25,560 B; 351 lines; sha256 `67eb4d786aeb05e6d79ddf32f3e785f808a8f84e4ad6f72cc124af5cef694abe`; tracked, clean | `scope-review :3` **APPROVED**; `scope-review :4` records the reviewed artifact as "25,560 B" | the 25,560-byte version. The live file is exactly 25,560 B / 351 lines, so the approval is size-consistent with the live bytes; the review records a byte count rather than a digest, so this is size binding, not hash binding |
| `brief` (`plans/work-p5-c16-brief-s26.md`) | 26,766 B; 365 lines; sha256 `a08a2e0555c53e5be26986653a635b1c0440f1237ea9e7e26a821c2d0702b3c8`; untracked | `brief-review :3` **CHANGES_REQUESTED** | nothing as approved fact. Used here only for the decision list (`brief :307–329`) and for anchors independently re-read in the live files |
| primary evidence (`phase5-results/c16-divergence-review.md`) | 15,496 B; 243 newline-terminated lines + unterminated 35-byte L244; sha256 `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`; tracked, clean | pinned record, not an approval | preserved byte-exact; not written by this task and not to be written by any deferral (`scope :331–337`) |

Explicit limits, stated so no later reader can mistake them:

1. **No live `options` content is represented as approved.** The reviewed 134-line draft is not on
   disk and not in history; the live 206-line file was read live for inspection only. The verified
   points in `opt-review :6–14` (neutrality, problem statement, criterion-16 fit, D3/D5 boundaries,
   evidence limits) apply to the reviewed 134-line version; where this report repeats a fact from the
   live `options` file, the fact is re-derived from the live code or manifest rather than borrowed
   from that approval.
2. **`scope` is the only source here whose approval is size-consistent with the live file**, and it is
   the document that carries the corrected D3 control flow used in §8 (`scope :236–270`) and the
   version-scoping rule itself (`scope :318–330`).
3. **The brief is not approved**; its decision list is used as a question list, and every technical
   anchor attributed to it was re-read in the live source.

## 2. Bounded evidence claims (RC2)

### 2.1 `decisions.md` — what the search does and does not show

Measured live at 2026-12-18T03:38Z: `decisions.md` is 30,585 B, 206 newline-terminated lines, sha256
`e0b8fdf79d1261bdeb9d9c657deb47fca20d70d06b3de097296f2e7b2c86da42`, tracked and clean at `HEAD`.

Search performed over the **whole file**, keyword only, at that capture time:

| Pattern | Kind | Hits |
|---|---|---:|
| `C16` | word-boundary | 0 |
| `E7` | word-boundary | 0 |
| `E8` | word-boundary | 0 |
| `ecc_decode` | word-boundary | 0 |
| `ECC` | word-boundary | 0 |
| `c16` | case-insensitive substring | 0 |
| `ecc` | case-insensitive substring | 1 (`:127`, the general parity-predicate text "header\|\|zlib\|\|ecc\|\|framed\|\|signal", not a C16 ruling) |

Bounded claim: **no user decision on C16 (or on E7/E8/ECC) is recorded in `decisions.md` under these
terms as of 2026-12-18T03:38Z.** This is not the claim "no user ruling exists":

- the search is by keyword; a ruling worded differently (for example about "partial block", "fallback
  decoder", "native helper", or "exception for the `.so` difference") would not be found by it;
- the file was not read as a semantic whole against every C16 sub-item, and sections outside the
  matched terms were not adjudicated;
- the file's last entry remains the unrelated Phase 5 C12 MSRV exception (`decisions.md:205–206`),
  which is a recorded user ruling and is not disturbed or reinterpreted here.

Corroborating but equally bounded: the exception ledger (`plans/phase5-exception-ledger.md`, 19 lines /
3,955 B, sha256 `337e32dc48c8…`) holds exactly E1–E5 and no C16/ECC row
(`ledger :9–13`), its core rule is that no exception may be recorded without user approval
(`ledger :5`), and it states that no exception entries have been recorded for any open deviation and
none may be added without explicit user approval (`ledger :19`).

### 2.2 Native-extension rebuild provenance — what is measured vs what is only recorded

Measured live at 2026-12-18T03:38Z:

| Fact | Value |
|---|---|
| Path | `.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` |
| SHA-256 | `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` |
| Size | 9,188,200 B |
| mtime | `2026-12-17 07:47:33.473182702Z` |
| Git coverage | `.venv` has **0** tracked files; a rebuild would show only as a changed mtime and digest |

Recorded state (not a live measurement): the options draft states that no source-matched `.so`
rebuild has been run, that the binary predates the frozen record commit by about 41 minutes, and that
it is a C12 rebuild not tie-recorded to source (`options :34–40`). The options review repeats that
limit (`opt-review :14`). The C3/C2 evidence headers record the same binary by digest, size and mtime
(`build_task: P5-C12-TOOLCHAIN-FIX (s24)`, build window `07:47:29Z..07:47:33Z`).

Bounded keyword scan, first at 2026-12-18T03:38Z and recounted at 03:52Z: plan files under
`plans/*.md` mentioning "source-matched" went 50 → **52**; files anywhere outside `.git`, `.venv`,
`target`, `node_modules` citing digest prefix `d70bd1e9` went 350 → **380**; plan files mentioning
`maturin develop` went 282 → **292**. The counts move because the worktree is written continuously by
other sessions; no file in either scan records a rebuild that produced a different digest for this
path, and that absence of a record — not the exact counts — is the only thing asserted here. This is a
keyword scan, not a complete audit.

Bounded claim: **the installed binary has not been rewritten since 2026-12-17T07:47:33Z up to the
capture time** (its mtime is unchanged and the digest is stable), and **no source-matched rebuild is
recorded in the documents or in the scanned plan files**. This does not establish that no rebuild ever
occurred before that timestamp or outside this worktree, and it does not establish that the recorded
binary was built from the frozen commit: a rebuild could have happened earlier in another checkout,
environment or container without leaving a record here. No git-history or shell-history audit for
`maturin` invocations was performed.

### 2.3 Register state

C16 is **PENDING** (`INDEX :26`), and the same INDEX summary lists c16 among "Entirely missing (5):
c5, c6, c7, c13, c16" (`INDEX :50`) and among the items to rerun after source fixes (`INDEX :55`).
That row-versus-summary inconsistency is a bookkeeping observation, not resolved here; the governing
contract is criterion 16 (`criteria :20`), and the primary evidence file remains truncated as measured
in §1.
## 3. Decision ownership — corrected legend (RC4)

The reviewed report used a five-marker legend but then treated every item as user-facing. The sources
separate three different things, and this report keeps them separate:

| Marker | What it is | Who holds it | Record it creates | C16 items |
|---|---|---|---|---|
| **USER-ONLY** | An exception, an acceptance of a known divergence, or a choice the sources reserve to the user | the user, by explicit vote or written ruling (`options :100–101`; `note :35–37`; `ledger :5,19`) | a new `decisions.md` entry with vote id/timestamp, or an explicit written user ruling | O2 exception and its scope; the O1 strip-only vs correction choice (`options :51–52`); acceptance of a confirmed D3 divergence; any extension of an exception to another item |
| **AUTHORIZED DECLARANT** | A scope *declaration* (what a name is: harness-only or shipped API), not an exception | **the user or the supervisor** — the sources assign it to either (`scope :279–282`; `options :178–180`) | a declaration with its evidence basis; if it resolves an asymmetry *by acceptance*, see the user-only column above | D5 harness-vs-shipped declaration |
| **SUPERVISOR** | Task/scope authorization; cannot substitute for a user-only decision | the supervisor, by an explicit task naming the file or action (`scope :196,204,331–337`; `plan :147–150`) | the authorizing task itself | the D3 evidence task; the D4 record correction; the companion write (U7); the future re-open/deferral task |
| **REVIEWER** | An independent finding: evidence, not a ruling | an independent reviewer | a `plans/review-*.md` with a verdict | R4/D3-b no-divergence findings; D4-c bounded citation |
| **DEV** | Evidence production | a developer | a `plans/work-*.md` report plus artifacts | D3-a evidence; O1 implementation and its evidence; D4-a grounding search |

Consequences that the reviewed report got wrong and this one makes explicit:

1. a **reviewed no-divergence finding** (R4 / D3-b) closes an item on evidence and implies **no user
   ruling** at all — it is neither a user approval nor an exception;
2. a **deferral** (R3, Option C) preserves the open state and implies **no user ruling**; it is a
   supervisor-authorized task that keeps C16 PENDING, not a decision on the merits;
3. a **D5 harness-only declaration** may be made by the user or by the supervisor, so D5 cannot sit
   unconditionally in a user-only decision sheet (the reviewed report placed it there at `:204–216`
   while attributing it to "USER or SUPERVISOR" at `:54` and `:186`);
4. an **acceptance** of a known divergence — O2 exception, acceptance after a confirmed D3 divergence,
   or a D5 "shipped but accepted" outcome — remains user-only, because the ledger rule requires user
   approval for any recorded exception (`ledger :5,19`).

## 4. Decision map (what blocks what)

| ID | Question | Owner | Options (labels) | Unblocks | Does **not** unblock |
|---|---|---|---|---|---|
| **U1** | Which route resolves D3-ECC? | USER-ONLY for O2 and for any acceptance; SUPERVISOR may authorize the O1 evidence task or a deferral task; REVIEWER may close by a supported no-divergence finding | R1 O1 code fix · R2 O2 exception · R3 defer · R4 reviewed no-divergence | D3-ECC (alone) | D3, D4, D5, D1, companion, C16 PASS |
| **U2** | If O1: does fallback `ecc_decode` correct errors or stay strip-only? | USER-ONLY (`options :51–52`; `note :21–23`) | O1-s strip-only · O1-c add correction | the exact contract and test set for O1 | D3/D5; a residual correction difference remains under O1-s |
| **U3** | If O2: exact exception text and scope | USER-ONLY, explicit vote (`options :100–101`; `note :35–37`) | accept the difference · extend the ruling to D3 and/or D5 or not | D3-ECC via exception | anything the ruling does not expressly cover (`options :89–90`) |
| **U4** | D3 evidence and classification (post-CRC outcomes) | DEV produces; SUPERVISOR authorizes the task; USER-ONLY only if a confirmed divergence is to be accepted (§8) | D3-a evidence + classify · D3-b reviewed no-divergence · D3-c user ruling | D3 | D3-ECC, D5 |
| **U5** | D4 historical claim: ground or withdraw | DEV (record owner) + REVIEWER; no user vote | D4-a ground · D4-b withdraw/annotate via the companion · D4-c cite only the shipped-path finding | D4 | D3-ECC, D3, D5 |
| **U6** | D5 export scope: harness-only or shipped public API? | **AUTHORIZED DECLARANT — user or supervisor** (`scope :279–282`; `options :178–180`) | D5-h harness-only · D5-s shipped + evidence · D5-e accepted scope decision (acceptance is user-only) | D5 | D3-ECC, D3, D4 |
| **U7** | Authorize the C16 companion completion (§A–§H) | SUPERVISOR (explicit task naming the path) | authorize · defer | the C16 register can be scored | no technical item by itself |
| — | D1 reconciliation | DEV + REVIEWER (separate item) | — | D1 only | — |
| — | D2 | closed (N1, corrected numbers) | — | — | — |

D1/D2 are listed for completeness; the task scope is O1/O2 and D3/D4/D5. Items are independently
resolvable (`options :128`), but C16 PASS needs every applicable item plus the completed register
(`options :184–197`; `scope :286–316`).

## 5. U1 — routes out of C16/D3-ECC

The four live routes; O1/O2 are **not exhaustive**, and none is ranked
(`scope :19–22,213,302`; `brief :73–145`). Every evidence column below is about producing evidence, not
about the current state of the tree (see §2.2 for what is recorded today).

| Option | Scope | Evidence required | Owner/actor | What it closes | Preconditions / failure modes |
|---|---|---|---|---|---|
| **R1 O1 — code fix** (`brief :79–101`; `options :46–72`; `scope :126–151`) | Align fallback `ecc_decode` with native semantics; decide strip-only vs correction (U2) | before/after sha256 of the changed file; 14-row matrix (0,1,31,32,33,222,223,224,254,255,256,446,447,500) green; corruption cases aligned; a source-matched `.so` rebuild (new digest + source commit) and probe; `cargo test --locked` exit 0; malformed-tail cases (§6) | DEV implements; USER-ONLY for U2; REVIEWER verifies | D3-ECC only, on path-specific evidence | At capture no source-matched rebuild is recorded and the installed binary is the C12 rebuild (§2.2); if O1-s is chosen, the residual correction difference still needs a fix or a user ruling (`options :56–58`) |
| **R2 O2 — exception** (`brief :103–123`; `options :76–101`; `scope :152–176`) | USER approves a `decisions.md` exception recording the accepted difference under the same public name | exact entry text + vote id/timestamp; matrix recorded as the accepted specification; shipped paths checked; D3/D5 dispositions stated or referenced | **USER-ONLY** (explicit vote); DEV/REVIEWER supply the evidence the vote cites | D3-ECC within the ruling's scope | No E7/E8 text exists and none may be prefilled (`ledger :19`); a vote without evidence is not a closure (`options :94–98`) |
| **R3 defer — Option C** (`brief :125–134`; `options :105–122`; `scope :177–205`) | Keep C16 PENDING behind a re-check gate; no route chosen now | re-check gate conditions (fresh probe on a source-matched rebuild, matrix, corruption/full-frame cases) | SUPERVISOR (or user) authorizes the future task (`scope :196,204`) | nothing now; preserves the decision | Is neither O1 nor O2 closure (`note :55`); must not direct writing the truncated primary evidence file (`scope :331–337`) |
| **R4 reviewed no-divergence** (`brief :136–145`; `scope :208–227`; `plan :194–204`) | Independent reviewer shows the contested item is not a shipped divergence, with cited paths and reachability analysis | review with evidence; for D3-ECC it must address the demonstrated installed-pair helper divergence, not only the hidden clean full-frame path | REVIEWER (evidence, no ruling) | D3-ECC or another single item, if the finding holds | Per-item only; it implies no user ruling and no exception |

Choosing R1 or R2 for D3-ECC leaves D3, D4, D5 and D1 untouched; C16 PASS still requires them
(`scope :286–316`; `options :184–197`).

## 6. U2 — O1 sub-decision and the evidence set

**Question (USER-ONLY):** after the short-block slice is fixed, does the fallback also perform
Reed–Solomon error correction, or stay strip-only? (`options :51–52`; `note :21–23`)

| Sub-option | Behaviour | Consequence | Additional evidence |
|---|---|---|---|
| **O1-s strip-only** | Correct the *length* only; the fallback still performs no correction | A residual correction-capability difference remains; it needs a further fix or a user-approved exception (`options :56–58`) | matrix green plus a recorded statement that native corrects while the fallback strips; N2 (`PARITY :43`) covers malformed reject semantics, not valid-input length differences |
| **O1-c add correction** | The fallback corrects like native | Same-input boundary and rejection behaviour must be re-verified (`options :59–61`); more code and test surface | matrix + corruption cases (`disposition :89–98`) + a rejection-path comparison with native |

**O1 precision required by review (part of any O1 task):** the short-block slice
`block[:len(block)-RS_NSYM]` applies only to a valid final codeword of 33–254 bytes; full 255-byte
blocks must not be re-sliced; Python and Rust currently treat malformed tails differently (Python
appends a <32-byte tail verbatim and enters the loop at exactly 32 bytes; Rust loops only while
`rest.len() > nsym` and does not append such tails) (`memdio_rs/__init__.py:163–178`;
`memdio-rs/src/lib.rs:160–198`; `brief-review :7`). The 14 valid message lengths are not a
malformed-input proof; a same-input malformed-tail/rejection set must be specified separately before
any parity claim.

**Evidence obligations (R1 path)** — `options :67–72`; `scope :137–148`; `note :17–19`:

1. fallback code change with before/after sha256;
2. full 14-row matrix green;
3. corruption cases aligned or explicitly ruled;
4. a source-matched native rebuild (new `.so` digest + source commit) produced and recorded under the
   task, and a probe on it — this is a *deliverable*, not a statement about today's binary; at capture
   the installed binary is the C12 rebuild recorded in §2.2 and no source-matched rebuild is recorded;
5. `cargo test --locked` exit 0 (native unchanged);
6. malformed-tail cases (new requirement from the review above).

## 7. U3 — O2 exception scope (USER-ONLY vote)

**Question (USER-ONLY):** approve an explicit exception, and state its exact scope.

Required content of the `decisions.md` entry (`options :85–88`; `note :28–30`): (a) the specific
behavioural difference (partial-codeword length and/or correction semantics); (b) that it ships under
the same public name via `_loader.py`; (c) that it is a user-approved exception, not a bug; (d) the
N1/N2 scope context.

| Sub-option | Scope of the ruling | Effect |
|---|---|---|
| **O2-core** | Only the fallback `ecc_decode` difference | Closes D3-ECC only; D3/D5 stay open (`options :89–90`) |
| **O2-extended** | Expressly also covers D3 and/or D5, with the corresponding evidence referenced | Closes only the items expressly named and evidenced; each item's basis must be stated |
| **O2-declined** | No exception | D3-ECC must be resolved by O1 or a supported no-divergence finding, or C16 stays blocked |

**Governance:** explicit user vote only; implementers and supervisors cannot approve
(`options :100–101`; `note :35–37`; `brief :316–318`; `scope :167,173`). A vote alone is not evidence:
the exception entry plus the accepted-specification matrix and the shipped-path check are required
(`options :94–98`). No E7/E8 text exists now and none may be prefilled (`ledger :19`).

## 8. U4 — D3 boundary, corrected (RC3)

### 8.1 Live control flow (re-read at capture)

Rust, `memdio-rs/src/lib.rs:541–557` (`decode_bytes_with_header`): parse header (`:542–545`) → length
check (`:546–547`) → `payload` (`:548`) → **payload CRC** `if crc32(payload) != expected_crc { return
None; }` (`:550–551`) → `let ecc = ReedSolomonECC::new().decode(payload);` (`:553`) → `let compressed =
ecc.unwrap_or_else(|_| payload.to_vec());` (`:554`) → `zlib_decompress(&compressed).ok()?` (`:555`) →
`String::from_utf8(decompressed).ok()` (`:556`). The caller never returns `None` because of ECC.

Rust, `memdio-rs/src/lib.rs:160–198` (`ReedSolomonECC::decode`): loop `while rest.len() > self.nsym`
(`:166`). Full blocks (≥255 bytes) go through `gf.decode_block` and an error propagates as
`InvalidData`. A trailing partial block (`> nsym`, `< 255`, i.e. 33–254 bytes) also goes through
`decode_block`; on `Ok` the code keeps `corrected[..block.len()-nsym]`, and on `Err` it keeps
`block[..block.len()-nsym]` verbatim and breaks — the partial-block `Err` arm still returns overall
`Ok`.

Python, `memdio_rs/__init__.py:353–372` (`decode`): `_decode_bytes` exceptions → `None` → header →
length → **payload CRC** `if crc32(payload) != expected_crc: return None` (`:366–367`) →
`payload = ecc_decode(payload)` (`:368`, no error path) → `zlib.decompress(payload).decode("utf-8")`
inside `try` returning `None` on exception (`:369–372`).

Python, `memdio_rs/__init__.py:163–178` (`ecc_decode`): `while i + RS_NSYM <= len(data)`; `block =
data[i : i + RS_DATA_SIZE + RS_NSYM]`; `out.extend(block[:RS_DATA_SIZE])`; `i += RS_DATA_SIZE +
RS_NSYM`; then `if i < len(data): out.extend(data[i:])`. With `RS_DATA_SIZE = 223`, `RS_NSYM = 32`,
this strips parity only for full 255-byte blocks and otherwise keeps bytes that Rust would strip.

### 8.2 Why CRC-guard asymmetry cannot be the divergence condition

Both callers verify the payload CRC **before** ECC (`lib.rs:550–551`; `__init__.py:366–367`), and both
return `None` on a CRC mismatch. A frame that is **CRC-valid** therefore passes that guard in both
stacks; it cannot be "rejected by the CRC guard" in either. Any D3 option predicated on both guards
rejecting the same input is internally inconsistent and is removed here (this is the exact error the
review identified at `review :9`; the corrected framing is already in `scope :253–270`).

The CRC also covers the ECC parity bytes: the payload is `ecc_encode(compressed)` and `_build_header`
computes `crc32(payload)` over all of it (`__init__.py:258,344–350`). So:

- an **encoder-produced** frame has intact parity; its final block is structurally valid, and the two
  stacks differ (if they do) because of *how many bytes each ECC stage hands to zlib*, not because
  either stack rejects it;
- a **crafted** CRC-valid frame (header CRC recomputed over a modified payload) can carry a parity that
  `decode_block` rejects; Rust then keeps the verbatim data prefix and continues, Python still keeps
  its own byte count — again a post-CRC difference, not a CRC rejection.

### 8.3 Byte-level consequence for a short final block

For a payload whose final RS block is `L` bytes with `33 ≤ L ≤ 254` (`L` = data + 32 parity):

| Stage | Rust | Python (fallback) |
|---|---|---|
| bytes handed to zlib from that block | `L - 32` (corrected data prefix; verbatim prefix if `decode_block` errors) | `min(L, 223)` — `L` bytes when `L ≤ 223` (data **and** parity kept), 223 bytes when `224 ≤ L ≤ 254` (last `L-223` bytes dropped) |

`L - 32 != min(L, 223)` for every `L` in 33–254, so the two stacks always hand zlib **different byte
streams** for a short final block; whether that becomes a different decoded string, a one-sided
rejection, or the same string is decided by the zlib/UTF-8 stage (`lib.rs:555–556`;
`__init__.py:369–372`). The recorded note that "zlib tolerates trailing parity bytes" (`options :37`)
is why an encoder-produced frame can still land in the same-output class; that is a claim to be
verified per input, not a licence to infer equality.

### 8.4 The classification the decision needs (post-CRC outcomes)

For one and the same CRC-valid input, compare the two public `decode` results:

| Class | Rust vs Python | N2 reading (`PARITY :43`: same accept/reject at the same stage; when both accept, identical output bytes) | Needs a user ruling? |
|---|---|---|---|
| **A** | both `Ok`, identical text | conforming for that input | no |
| **B** | both `Ok`, different text | **divergence** (both accept, outputs differ) | yes, if the difference is to be accepted |
| **C** | one `Ok`, the other `None` | **divergence** (same-stage accept/reject differs) | yes, if the rejecting side's behaviour is to be accepted |
| **D** | both `None` | conforming for that input (same accept/reject) | no |

Neither stack raises at this stage: Python converts zlib/UTF-8 failure to `None`, Rust uses `.ok()?`,
so "rejection" always means `None`, never an exception. Note also that a class-A full-frame result does
not erase the underlying byte-level difference: the clean 37-byte partial codeword shows the helper
divergence directly — `py.ecc_decode` returns 37 bytes, the installed native `ecc_decode` returns
`b'hello'` (5 bytes), with no corruption involved (`scope :41,89–91`). That is a public-helper
divergence; whether the full `decode` path inherits it is exactly what classes A–D decide per input.

### 8.5 Options, rewritten

| Option | What is done | Evidence | Owner | Outcome |
|---|---|---|---|---|
| **D3-a evidence + classify** | Build a same-input, CRC-valid frame whose final RS block is short (33–254 bytes), covering (i) an encoder-produced frame and (ii) a crafted frame whose header CRC was recomputed; run both public `decode` paths; record the per-block byte counts (`L-32` vs `min(L,223)`) and the resulting class **A/B/C/D** | recorded inputs/outputs, both stacks, class per input, classification against `PARITY :43` (N2) and `:42` (N1) | DEV produces; SUPERVISOR authorizes; REVIEWER verifies; USER-ONLY only for an acceptance under D3-c | D3 closes when every reachable input is classified A or D, or a B/C is accepted by ruling |
| **D3-b reviewed no-divergence** | Reviewer shows that every input the shipped path can present falls in class A or D — argued from **frame construction and reachability** (which frames reach the two callers, whether an encoder-produced payload can ever hit the divergent branch), **not** from a claim that the CRC guard rejects the block | cited code paths + the reachability argument + the classification evidence from D3-a | REVIEWER (evidence; implies no user ruling) | Closes D3 without an exception, if the finding holds (`scope :296–298`) |
| **D3-c user ruling** | If a class B or C input is confirmed and is to be accepted rather than fixed, the user approves a scope decision/exception naming that behaviour | exact ruling text + the D3-a evidence it cites | **USER-ONLY** | Closes D3 only as stated |

**Do not infer D3 from a hypothetical** (`options :150–152`; `brief :203–207`). The stale sentence in
`options :131–133` ("returns `Err` … rejects via `None`") is superseded: live Rust keeps the data prefix
and returns `Ok` for the partial-block `Err` arm (`lib.rs:182–192`), and the caller falls back to the
raw payload on a full-block ECC error (`:554`); the corrected flow is `scope :236–270` and
`brief :186–223`. **Do not describe a CRC-valid frame as CRC-rejected, and do not use CRC-guard
asymmetry as a divergence condition.**

## 9. U5 — D4 historical silent-substitution claim

**Question:** ground the pre-H8 claim in a source/commit, or withdraw it from C16 citation
(`disposition :153–158`; `brief :224–250`).

| Option | What is done | Evidence | Owner |
|---|---|---|---|
| **D4-a ground** | Locate the historical commit/blob showing the silent `ImportError` substitution; record path + commit; state whether it was ever a shipped path | commit sha/blob + review | DEV (record owner) + REVIEWER |
| **D4-b withdraw/annotate** | Do not edit the pinned primary review; in the authorized companion's §B register, record the historical claim as withdrawn/unverified (the review itself says "D4 rescinded", `:238–240`; the disposition requires ground-or-drop, `:153–158`) | companion §B (§E evidence row) + review | DEV + REVIEWER; SUPERVISOR authorizes the companion (U7) |
| **D4-c bounded citation** | Cite only the closable shipped-path finding ("no live silent substitution; fail-loud `except ImportError` at `memdio/core/multichannel.py:150–152`") and mark the historical sentence unverified | evidence of the three shipped paths (`disposition :160–165`) | REVIEWER |

D4 closure does not close D3-ECC (`disposition :160–165`). D4 requires **no user vote**: it is an
evidentiary ground-or-withdraw question (DEV + REVIEWER), and only a *new* exception or acceptance
would move it into the user-only column.

## 10. U6 — D5 export/surface asymmetry

**Question (declaration):** are the native-only exports harness utilities or shipped public API?
(`scope :272–282`; `brief :251–288`; `options :156–180,178–180`).

Live surface, re-read at capture:

- PyO3-registered: `encode_to_signal_py` / `decode_from_signal_py`
  (`memdio-rs/src/lib.rs:670,678`, registered at `:717–718`); `mc3m_encode_py` / `mc3m_decode_py`
  (`:782,787`, registered at `:712–713`).
- Rust `pub` helpers **not** PyO3-registered: `mc3m_bytes_to_slots` / `mc3m_slots_to_bytes`
  (`memdio-rs/src/multichannel.rs:582,600`).
- Python counterparts: `_bytes_to_slots` / `_slots_to_bytes` / `encode` / `decode`
  (`memdio/core/multichannel.py:161,180,188,218`).
- Cross-language tests are **definitions only**; no executed run is cited (`options :166–170`;
  `disposition :193`).

| Option | Declaration | Evidence required | Effect | Who may decide |
|---|---|---|---|---|
| **D5-h harness-only** | The names are internal/harness, outside the shipped contract (the companion's §A requires an evidence-based caller/usage check; if unresolved it must say **UNFINISHED**, not "undocumented deviation" — `plan :152–157`) | evidence of entry points/consumers; boundary preserved; explicit basis (note: `PARITY :44` defines N3 as *loader opt-in*, not the same thing) | D5 is out of C16 scope under N3 | **AUTHORIZED DECLARANT — user or supervisor** (`scope :279–282`; `options :178–180`) |
| **D5-s shipped + evidence** | The names are shipped public API | surface-specific equivalence/contract matrix — not the byte-oriented 14-row ECC matrix applied blindly; text→signal and signal→text have different inputs/framing (`memdio-rs/src/lib.rs:665–679`); representative boundaries; recorded source-matched run | D5 closes only with the matched evidence | declaration by user or supervisor; the evidence is DEV work and REVIEWER-verified |
| **D5-e accepted scope decision** | Shipped, but the asymmetry is accepted by an authorized scope decision | decision record + rationale + evidence limits | D5 closes as decided, not as equivalence | **USER-ONLY** for the acceptance: an accepted asymmetry is exception-like and the ledger rule requires user approval (`ledger :5,19`). A supervisor declaration cannot substitute for it |

Owner correction (RC4): the *declaration* of export scope is available to the user **or** the
supervisor, so D5 cannot be listed as an unconditional user-only decision; only the *acceptance* limb
(D5-e) is user-only. Evidence is produced by DEV and verified by REVIEWER; test *definitions* do not
count as executed evidence (`disposition :193`).

## 11. U7 — evidence-register gate (SUPERVISOR)

The truncated primary review remains byte-exact (§1). The companion completion (§A–§H, recommended
path `phase5-results/c16-divergence-review-completion-s24.md`) is the only way its register can be
scored, and writing it requires a separate explicit supervisor authorization
(`plan :147–150`; `scope :308,331–337`; `brief :289–306`). No C16 PASS can be recorded before the
companion, the technical items above, and any needed user rulings are in place (`scope :313–316`;
`criteria :20`). The exception ledger is updated only *after* a decision and evidence exist
(`ledger :19`); `INDEX :26` changes only on real evidence.

## 12. Decision sheet — split by who may actually decide (RC4)

The reviewed report put every item in one "user-only decision sheet" (`:204–216`) while its own map
attributed D5 to "USER or SUPERVISOR". The sheet is therefore split. Nothing below is decided here.

### 12.1 USER-ONLY decisions (explicit vote or written ruling)

| # | User question | Options | Prerequisite | Record |
|---|---|---|---|---|
| **UD-1** | Resolution route for D3-ECC/C16 where the route is an exception (U1-R2) or an acceptance | R2 O2 exception · accept a confirmed D3 divergence · decline an exception and require a fix | none (the choice is the gate) | new `decisions.md` entry with vote id/timestamp |
| **UD-2** | If R1: fallback semantics (U2) | O1-s strip-only · O1-c add correction | a supervisor-authorized O1 task exists | decision text; then DEV evidence |
| **UD-3** | If R2: exception text and scope (U3) | O2-core · O2-extended · decline | UD-1 = R2 | new `decisions.md` entry with vote id/timestamp |
| **UD-4** | If a class B/C D3 input is confirmed: accept or fix (D3-c, §8.5) | accept with a scope decision · require a parity fix | D3-a evidence produced and reviewed | decision/ruling + evidence reference |
| **UD-5** | Accept a shipped D5 asymmetry as a documented scope decision (D5-e) | accept · require equivalence evidence | D5-s assessment exists | decision text + rationale |
| **UD-6** | Whether to extend any exception to D3 and/or D5 | extend · keep separate | UD-1/UD-3/UD-4/UD-5 as applicable | explicit scope wording in the same ruling |

### 12.2 Decisions/authorizations open to other authorized actors

| # | Question | Actor | Record | Is a user ruling implied? |
|---|---|---|---|---|
| **AD-1** | Which C16 route to pursue as a *task* (R1 O1 evidence, R3 deferral, D3-a evidence, companion write) | SUPERVISOR, by an explicit task naming the file/action (`scope :196,204,331–337`; `plan :147–150`) | the authorizing task | **No.** An O1 task, a deferral or a companion write does not decide O2 or accept any divergence |
| **AD-2** | D5 export-scope declaration (harness-only vs shipped) | **USER or SUPERVISOR** (`scope :279–282`; `options :178–180`) | declaration + evidence basis | Only if the resolution is an acceptance (D5-e, user-only). A harness-only declaration under N3 is not an exception |
| **AD-3** | D4 ground-or-withdraw handling and the companion's §B annotation | DEV + REVIEWER produce; SUPERVISOR authorizes the companion | companion §B + review | No |

### 12.3 Non-decisions (evidence, not rulings)

- **R4 / D3-b no-divergence findings** are REVIEWER evidence. They close an item when they hold and
  imply **no user ruling** and **no exception**; a reviewer cannot accept a divergence either.
- **A deferral (R3)** preserves the open state; it is not a decision on the merits and does not imply
  a user ruling.
- **DEV evidence** (D3-a, O1 implementation, build/probe artifacts) is input to decisions, never a
  decision.

## 13. Interaction matrix (what a route choice leaves open)

| Chosen route | D3-ECC | D3 | D4 | D5 | D1 | Companion | C16 |
|---|---|---|---|---|---|---|---|
| R1 O1 (+U2) | closes on path-specific evidence | open (needs D3-a/b/c) | open until ground/withdraw | open until declaration | open | still required | PENDING until all |
| R2 O2 (+U3) | closes within the ruling's scope | open unless expressly extended | open unless extended | open unless extended | open | still required | PENDING until all |
| R3 defer | open | open | open | open | open | still required | PENDING (no closure) |
| R4 no-divergence (per item) | closes if the finding holds for the installed pair | closes only if its own finding holds | n/a | closes only if its own finding holds | open | still required | PENDING until all |

Independent technical items can proceed in any order; this is a dependency statement, **not** a route
recommendation.

## 14. Citation index — brief sections and their review status

| Brief section | Content used here | Brief lines | Review note |
|---|---|---|---|
| §1 | Contract, C16 PENDING, truncated evidence, dependency correction | `:45–71` | review item 5 required the full Phase 6-entry relation; used only for C16 facts here |
| §2 | O1, O2, Option C, reviewed no-divergence; O1/O2 not exhaustive | `:73–145` | review items 1–2 require route-citation precision; this file attributes the no-divergence route to `scope :208–227` and `plan :194–204` |
| §3 | D3-ECC probe, provenance limit, OPEN/blocks | `:147–185` | verified; probe values independently reproduced in `facts` §4 |
| §4 | D3 corrected control flow and required checks | `:186–223` | re-read against live code here (§8.1); the corrected framing is adopted, and the CRC-guard-asymmetry reading is dropped |
| §5 | D4 corrected facts; historical claim unverified | `:224–250` | verified |
| §6 | D5 surface facts; scope declaration owner | `:251–288` | review item 4 requires surface-specific evidence; adopted in §10 |
| §7 | Other conditions (D1, D2, evidence completion) | `:289–306` | context only |
| §8 | The six open questions | `:307–329` | mapped to §12, with ownership corrected: brief items 4 (D3 evidence) and 5 (D4) are not user votes; item 6 (D5) is a user-or-supervisor declaration unless the outcome is an acceptance |

Brief review state: **CHANGES_REQUESTED** (`brief-review :3`), with required changes at `:7–11`; its
"Verified" paragraph confirms O1/O2/defer/no-divergence are presented without selection and C16 is
recorded PENDING. The brief is therefore cited as a question list, not as approved fact; every
technical anchor above is from the live files re-read at capture.

## 15. Read-only statement and change log

Only `plans/work-p5-c16-unblock-options-fix-s26.md` was written. No other repo file was created,
modified or moved; no Git mutation; no test, build, probe, benchmark or network access. All line
references, sizes and digests above were read live at 2026-12-18T03:34–03:56Z on a worktree that other
sessions are writing to continuously; a later reader should re-measure rather than trust these values
as current.

Changes relative to the reviewed version (`plans/work-p5-c16-unblock-options-s26.md`):

1. **RC1** — added §1 version-binding table: `options` approval binds a 134-line draft that is neither
   on disk nor in history, the live file is 206 line-pieces / 9,079 B, and no live content is called
   approved; `scope` approval is size-consistent at 25,560 B; the brief is CHANGES_REQUESTED.
2. **RC2** — added §2.1 (`decisions.md` search: patterns, 0/1 hit counts, capture time, explicit
   non-inference) and §2.2 (live `.so` digest/size/mtime, 0 tracked files under `.venv`, bounded
   timestamped keyword scan with both counts, and the limit that no record of a rebuild is not proof
   that none occurred); removed the flat "no source-matched rebuild yet" claim from the R1 row and
   replaced it with the measured/recorded split in §5 and §6.
3. **RC3** — replaced the D3 table's CRC-scope wording with §8: live control flow, the explicit
   statement that a CRC-valid frame passes both CRC guards, the byte-level `L-32` vs `min(L,223)`
   consequence, and the A/B/C/D post-CRC outcome classification, with D3-b reformulated as a
   reachability/construction argument rather than a CRC-rejection argument.
4. **RC4** — added the corrected ownership legend (§3), updated the map (§4) so U6 is an authorized
   declarant and R3/R4 imply no user ruling, corrected D5 (§10), and split the decision sheet into
   user-only (§12.1), other-authorized-actor (§12.2) and non-decisions (§12.3), with §14 reconciling
   the brief's "what the user is asked" list against those ownership rules.

No recorded user ruling is overturned: the C12 MSRV exception (`decisions.md:205–206`), ruling A/B
history and the 2026-12-13 supervisor scoping decision are left as recorded; this file records no
new decision, vote, name, date or exception text.
