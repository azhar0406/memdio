# P5 C16 D4 citation-audit fix report (s30)

Fixes the 2 CHANGES_REQUESTED items in `plans/review-work-p5-c16-d4-citation-audit-s27.md`.
Docs-only change: no source file touched (`git status --porcelain` on both edited docs shows
`??` untracked additions; `git diff --stat` shows only the pre-existing 7 modified tracked
files from the C16 work, unchanged by this session).

## Edits to plans/work-p5-c16-d4-citation-audit-s27.md

1. **Row 15 (line 30)** — restored the correct `_loader.py` anchors. The audit had wrongly
   "corrected" the original `L75/L80/L83` to `:75`/`:79`/`:81`. Now reads
   `` `:75 raise ImportError("opt-in disabled…")`, `:80 raise ImportError(f"compiled extension failed self-check…")`, `:83 except Exception as _exc` `` …
   `GROUNDED — original HG anchors L75/L80/L83 accurate, no correction needed`.
   Live verification (`rg -n "raise ImportError|except Exception as _exc|_FALLBACK_REASON = _why" memdio_rs/_loader.py`):
   ```
   75:        raise ImportError("opt-in disabled (MEMDIO_USE_RUST not set)")
   79:        _FALLBACK_REASON = _why
   80:        raise ImportError(f"compiled extension failed self-check: {_why}")
   83:except Exception as _exc:  # compiled extension missing, failed to load, or not opted in
   ```
   and line 81 is blank (`sed -n '81p' … | od -c` → `\n`; `line81:[]`).

2. **Row 18 (line 33)** — repaired companion path and quoted evidence. Path corrected from the
   nonexistent root-level `phase5-c16-truncation-companion-draft-fix-s24.md` to
   `plans/phase5-c16-truncation-companion-draft-fix-s24.md`; the quoted `:184`/`:380` evidence
   replaced with the actual live lines and the misallocated "D4 history record" sentence
   reallocated to `plans/work-p5-c16-completion-readiness-s27.md:69-70`.
   Live verification:
   ```
   $ ls phase5-c16-truncation-companion-draft-fix-s24.md
   ls: cannot access 'phase5-c16-truncation-companion-draft-fix-s24.md': No such file or directory
   $ ls plans/phase5-c16-truncation-companion-draft-fix-s24.md   → exists (PASS)
   $ sed -n '184p' plans/…s24.md | grep 'historical pre-H8 claim is **unverified** — no separate source records it'   → PASS
   $ sed -n '380p' plans/…s24.md | grep 'historical pre-H8 claim **unverified**'                                     → PASS
   $ sed -n '69p;70p;105p' plans/work-p5-c16-completion-readiness-s27.md
   4. **D4 history record** — no s27 artifact documents the D4 `except ImportError` history;
      needed to firm the §B D4 row (currently carried only by the c11 grep + plan §3 retraction).
   depend on the reviewed **D5 export-scope** classification; **D4 history** is still absent.
   ```

3. **Count summary (lines 37-41)** — made consistent with the row-15 finding: then
   "18 GROUNDED (3 with corrected line numbers/labels/paths: rows 12, 18, 20; row 15's
   original `L75/L80/L83` anchors re-verified accurate), 1 IMPRECISE wording (row 7, fixed),
   1 STATE-LABEL error (row 16, fixed)." Superseded by item 7 below (row 8 omission).

4. **Row 19 (line 34)** — added the missing `plans/` prefix to
   `plans/work-p5-c16-completion-readiness-s27.md` and pinned its evidence to `:69-70`/`:105`
   (live output above).

5. **§3 proposed-annotation target (lines 52-53)** — added the `plans/` prefix:
   `` `plans/phase5-c16-truncation-companion-draft-fix-s24.md:184` / `:380` region ``.
   (The "historical claim unverified" wording is indeed on those live lines — confirmed in edit 2.)

## Edits to plans/work-p5-c16-d4-history-ground-fix-s27.md

6. **Lines 81-83** — the derivative report repeated the wrong anchors. Now reads
   "`_loader.py`'s lines are `:75`/`:80` `raise ImportError(...)` and `:83` `except Exception`
   (original cited `L75/L80/L83` — those anchors are accurate; line 79 is
   `_FALLBACK_REASON = _why`, line 81 is blank)". Same live rg/sed output as item 1.

## Final acceptance sweep (all PASS)

- `rg -n "80→79|83→81|:79. raise ImportError|and .:81.\`" <both docs>` → no hits (no residual wrong claims).
- `rg -n "[^s/]phase5-c16-truncation-companion-draft-fix-s24\.md" <both docs> | rg -v "plans/…"` → no bare root-level path left.
- Existence checks PASS for every remaining cited path in both docs:
  `plans/phase5-c16-truncation-companion-draft-fix-s24.md`,
  `plans/work-p5-c16-completion-readiness-s27.md`,
  `plans/work-p5-c16-d4-history-ground-s27.md`,
  `decisions.md`, `phase5-results/c11-no-conditional-ecc-grep.txt` (399 B),
  `phase5-results/source-snapshot-final-s24/`.

## Follow-up: correction-count summary consistency (review-work-p5-c16-d4-citation-audit-fix-s30.md item 1)

7. **Audit count summary (:37-39)** — row 8's verdict explicitly says
   `GROUNDED, line-numbers corrected (`_extract_data` range is `:107-114`, not `121-128`;
   FC's `:107-114` was right)`, but the summary omitted it. The summary now reads
   **“18 GROUNDED (4 with corrected line numbers/labels/paths: rows 8, 12, 18, 20; row 15's
   original `L75/L80/L83` anchors re-verified accurate)”** (in-place edit of the two summary
   lines at :37-38; line count unchanged; item 3 above is superseded). Rows 12/20 remain
   on the list as line-number/label corrections stated
   in their verdicts (“lines `:180-183`/`:219-224`”, “paraphrase noted”).

   Live consistency check (exit 0), table-vs-summary:
   ```
   $ awk '/^\| [0-9]+ \|/{v=$0; sub(/[ |]+\|[ ]*$/,"",v); sub(/^.* \| /,"",v);
          if(v ~ /^GROUNDED/)g++; if(v ~ /corrected/)c++; r++}
        END{print "rows:"r" grounded:"g" corrected-subset:"c}' plans/work-p5-c16-d4-citation-audit-s27.md
   rows:20 grounded:18 corrected-subset:2        # literal "corrected" verdicts: rows 8, 18
   $ awk '…print rows whose verdict tail contains "corrected"…'
   8 18                                          # ⊆ summary list {8,12,18,20}
   $ grep -n "rows 8, 12, 18, 20" plans/work-p5-c16-d4-citation-audit-s27.md; echo $?
   38:rows 8, 12, 18, 20; row 15's original `L75/L80/L83` anchors re-verified accurate),
   0
   ```
   Row verdicts (awk, one-line per row): rows 1-6, 9-11, 13-14, 17, 19 GROUNDED;
   7 IMPRECISE; 8 GROUNDED line-numbers corrected; 12 GROUNDED (lines :180-183/:219-224);
   15 GROUNDED no correction; 16 STATE-LABEL; 18 GROUNDED path+quotation corrected;
   20 GROUNDED (paraphrase noted) → 18 GROUNDED, corrections exactly {8, 12, 18, 20}.

8. This report's quoted summary in item 3 was updated to mark it superseded (edit above),
   per the review's instruction to keep the quoted summary matching the audit.

Docs only: no source file touched; both edited files remain untracked `??` additions and the
pre-existing 7 modified tracked files are unchanged by these edits.
