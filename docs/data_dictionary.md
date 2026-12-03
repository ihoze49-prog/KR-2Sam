# Data dictionary

All CSVs use UTF-8 and a header row. Biblical references follow literal CATSS coordinates unless otherwise specified. `source_line` and other line pointers are 1-based lines in the exact source file. `position_in_verse` counts lemma positions within the CATSS verse. The final seven special positions are included in the source-order data where they occur; chapters 40 and 41 are excluded from main calculations. `name_exclusion_flag` marks eight normalized Mephibosheth-name positions in chapter 9 for a sensitivity test only.

## `data/position_flags.csv`

| Column | Meaning |
| --- | --- |
| chapter, verse, position_in_verse, source_line | CATSS locator |
| name_exclusion_flag | 1 for the eight positions excluded in the name sensitivity test |
| full5 | 1 if all five manuscripts have one explicit candidate each (including structural candidates); not manuscript verification |
| strict4, relax4 | 4/4 or ≥3/4 units agree on a non-lemma candidate; excludes MOVE |
| strict5, relax5 | 5/5 or ≥4/5 individual witnesses agree on a non-lemma candidate; excludes MOVE |
| screen4, screen3 | Strict or relaxed flag with complex positions removed from numerator |
| move4 | All four units have a linked MOVE candidate |
| B_ref | Explicit single B candidate other than MOVE |
| B4, B3 | Strict/relaxed non-B candidate based on explicitly recorded B |
| proxy4, proxy3 | Strict/relaxed contrast against an explicit B candidate or a lemma proxy if B is unrecorded; not actual B–Ant density |
| possible4, possible3 | Permissive logical upper-bound flags for possible non-lemma agreement given unresolved units; not attestations |
| conflict | More than one candidate in at least one tracked witness |
| complex | Conservative complexity flag |
| rell | `rell` present in attached entry lines; not expanded |
| add_any | Number of addition records with at least one target witness at the anchor; count, not boolean |
| add5 | Number of addition records with all five target witnesses at anchor |

## Other data

- `addition_candidates.csv`: source coordinates, addition direction and witness list; reading strings withheld.
- `structural_blocks.csv`: scope ID, chapter/verse, witness, operation, marker length, original/new record counts, word counts, source line pointers and linkage status. Linked does not mean philologically verified. `>` omission; `+` post-lemma addition; `+<` pre-lemma addition; `~` transposition.
- `reference_headings.csv`: CATSS source line, chapter/verse marker type and status (ordinary, complex, special).
- `lexical_candidates.csv`: Hebrew feature identifier, alignment line, classification status, target hit (1 only when aligned and target form found), optional CATSS line and provisional contrast category. Source strings withheld.
- `alignment_audit.csv`: per-verse token counts and exact/deferred status.

## Validation

`reference_comparisons.csv` retains locus ID, sample group, CATSS position ID, manuscript siglum, variant type, reference level, output status, comparison result, edition page and source line(s). An inferred edited-text reference is not an explicit manuscript record. `conditional_*` describes the whole-verse conditional pilot, not the subsequent local bracket rule. `bracket_candidates.csv` gives the latter audit's references and outcome (match/mismatch); `bracket_coverage.csv` gives chapter-level coverage. `chapter10_*` files retain pilot counts and development comparisons. `historical_present_cases.csv` gives manual case identifiers and direction, with no textual strings.

## Results

`N` denotes eligible positions; `full5_coverage` and `conditional_strict4` are proportions. `*_per_position` is count/N (addition metrics can count multiple records). `weighted_score` uses proportions, not percentages. `log_likelihood_score` is the earlier descriptive 2ΔLL score. `absolute_difference_pp` is in percentage points. `scope`, `metric`, `denominator` and `exclusion` distinguish analysis settings. For full-five-only analysis, N before/after counts only full-five positions; other analyses count all eligible positions after exclusions. `change_point_maxima.csv` records all tied maxima within the floating-point tolerance of the script. `moving_windows.csv` gives inclusive one-based positions in the 17,904-position sequence, and corresponding CATSS references. Undefined rates are empty.
