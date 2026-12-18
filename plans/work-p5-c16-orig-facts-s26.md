# P5-C16 Original Review Facts (s26)

**Task:** Verify the C16 original review size and hash against live files, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T14:1xZ UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. Live facts

`phase5-results/c16-divergence-review.md`:

| Fact | Value |
|---|---|
| Size | **15,496 B** |
| SHA-256 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |
| Line structure | 243 newline characters; `wc -l` = 243; `splitlines()` = 244; no trailing newline |
| Last bytes | `` `memdia-rs/src/lib.rs:641-735` (`#[ `` — ends mid code-fence, unterminated L244 |
| Git | tracked, unmodified (`git status --porcelain` empty) |

## 2. Against the recorded values

- `plans/phase5-c16-truncation-companion-draft-fix-s24.md:50,61,117–119`: 15,496 B, 243+1 lines, sha256 `f8c77bdc…c1da` → **MATCH** on every field, including the unterminated L244 and last bytes.
- The pre-write pin condition at `:74` (hash `f8c77bdc…c1da` / 15,496 B / 243+1 lines) is still satisfied live.
- `phase5-results/INDEX.md:26` records the file as PRESENT but PENDING for criterion 16 (manual review), consistent with it being the truncated original.

## 3. Verdict

Confirmed: the original C16 review is 15,496 B, SHA-256 `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`, 243 newline-terminated lines plus one unterminated line, tracked and unmodified; all recorded values match live.
