# Review — P5 C16 evidence reverify BH (s26)

**Verdict: CHANGES_REQUESTED**

Re-reviewed the unchanged `plans/work-p5-c16-evidence-reverify-bh-s26.md` (3,217 B; SHA-256
`287eb9b9568dba1553d254e06013531b2dcaad4394aa542c994b72aa65571724`) against the raw evidence, INDEX,
capture-relevant and current decisions, snapshot copies, and cited line-split documents.

## Required change

**Correct the register/verdict claims at report `:21–23` and `:41–42`.** “Zero register/verdict markers” and
“no register, no verdict” are false for the existing truncated file. It contains **`## Deviation register`
at evidence L28**, its status legend at L30–L34, and per-item verdict text at **L100, L155, and L238–L240**.
The accurate conclusion is that truncation prevents a **completed consolidated D1–D5 register and final
overall verdict**; it is not accurate to say that no register marker or verdicts exist. Preserve those
existing markers in the corrected wording while keeping C16 open.

Scope the associated sole-artifact wording to the **top-level `phase5-results` C16-named entry** demonstrated
by the cited `ls`: three identical snapshot copies also exist recursively, but they are not continuations.
Do not use the top-level count alone as an unrestricted “anywhere” proof.

## Independently verified

`phase5-results/c16-divergence-review.md` is **15,496 B**, with **243 LF bytes and 244 physical lines**, no
final newline, final byte **`[`**, and SHA-256
`f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`. It is tracked, clean, not ignored,
and has mtime **2026-12-17T04:28:24Z**. L242 is the D5 heading, L243 is blank, and unterminated L244 stops at
`` `memdio-rs/src/lib.rs:641-735` (`#[ ``, confirming truncation. All three recursive snapshot copies are
byte-identical.

The six `### D…` headings (including D1′) are present. `INDEX.md:26` records C16 as PENDING while `:50`
includes it among five “Entirely missing” entries, so the INDEX contradiction is real. Neither the
capture-relevant 206-line HEAD `decisions.md` nor the later 221-line worktree version contains C16/E7/E8
entries; HEAD `:190` and `:205` are the cited C12 MSRV rulings. Later post-capture decision additions do not
falsify the historical statement.

`work-p5-c16-brief-s26.md:57–58` and
`phase5-c16-truncation-companion-draft-fix-s24.md:50,:118,:457` support the 243-terminated-plus-one-
unterminated-line wording. The core size/newline/SHA verdict is therefore correct; only the broader
register/verdict characterization requires correction.

No test body, proof command, build, benchmark, network call, source edit, evidence edit, or Git mutation was
performed. Only this review file was written. `memdio search` failed because its database was locked; verification proceeded from live evidence.
