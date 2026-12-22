# Review — P5 C16 D4 citation-audit fix (s30)

**Verdict: APPROVED**

The requested live citation repairs reproduce: `memdio_rs/_loader.py` has raises at `:75`/`:80` and the handler at `:83`; the companion is under `plans/`, with the historical-pre-H8 wording at `:184`/`:380`; and the D4-history-record quotation is at `plans/work-p5-c16-completion-readiness-s27.md:69-70` (with `:105` also cited correctly). The proposed-annotation target now has the required `plans/` prefix, and the derivative history-ground fix uses the correct loader anchors.

## Original required change — resolved in re-review

1. **Make the correction-count summary agree with the audit table.** `plans/work-p5-c16-d4-citation-audit-s27.md:23` (row 8) explicitly says `GROUNDED, line-numbers corrected` for the `_extract_data` range `:107-114`, but the summary at `:37-39` says there are only three corrected rows and lists `12, 18, 20`, omitting row 8. Include row 8 and update the count/list (with the current list retained, four rows: `8, 12, 18, 20`), or rewrite the categories so row 8's correction is expressly accounted for. Update the quoted summary in `plans/work-p5-c16-d4-citation-audit-fix-s30.md:41-44` to match. This is part of original review item 1's requirement to make the count/correction summary consistent.

## Re-review — correction-count follow-up (2026-12-18)

**Final verdict: APPROVED.** Live `rg` confirms that `plans/work-p5-c16-d4-citation-audit-s27.md:37-38` now says **4** corrected rows and lists **8, 12, 18, 20**, including the formerly omitted row 8; row 15 remains accurately marked as needing no correction. An independent `awk` pass over the table returned **20 rows: 18 GROUNDED, 1 IMPRECISE, 1 STATE-LABEL, 0 other**. The s30 report marks its old three-row quotation superseded and records the corrected four-row summary in follow-up item 7. Follow-up work was docs-only; no source edit was made in this re-review.
