# Review — P5 C16 native surface list fix (s27)

**Verdict: CHANGES_REQUESTED**

The required arithmetic now reproduces live: with dunders defined as `__*__`, `memdio_rs_native` has 36 non-dunder names and fallback `memdio_rs` has 53; their decomposition is exactly 13 shared + 23 native-only + 40 fallback-only. The report's 17 public and 23 single-underscore fallback-only names also match `dir()` exactly, and `memdio_rs` is not an attribute of itself. No source change is needed.

## Required changes

1. **Use one correct definition of “non-dunder” throughout.** `plans/work-p5-c16-native-surface-list-fix-s27.md:7-20` labels the counts “non-dunder” but probes with `not a.startswith('_')`, which excludes all underscore-prefixed names, including the 23 internal **non-dunders** that `:31-36` subsequently counts. Thus §1's fallback total of 30 and fallback-only count of 17 are public/no-leading-underscore counts, not non-dunder counts, and currently contradict the later non-dunder totals of 53 and 40. Relabel §1 and its decomposition as public/no-leading-underscore counts, and separately state the actual non-dunder predicate (`not (name.startswith('__') and name.endswith('__'))`) with totals native 36, fallback 53, shared 13, native-only 23 and fallback-only 40. Keep §2's public-versus-internal split explicit.

2. **Preserve the native-surface enumeration while fixing its count.** The original artifact enumerates all 23 native-only names and ties them to the native module's `m.add*` declarations (`plans/work-p5-c16-native-surface-list-s27.md:27-41`), but the purported fix deletes that entire native-only list and the declaration/probe provenance. The replacement therefore gives only a count of 23 and no longer enumerates the complete 36-name native surface, despite its title and task. Restore the verified native-only enumeration and relevant declaration/probe provenance (or provide an equivalent complete list), while retaining the corrected 40/53 fallback arithmetic; do not regress a targeted count fix into a partial count summary.
