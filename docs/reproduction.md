# Reproduction record and limitations

The package was prepared from retained research files, not reconstructed from the manuscript's rounded aggregate values. The original internal workbooks and position trace are identified by SHA-256 in `internal_artifact_hashes.csv`; they are not bundled because they contain textual transcriptions and/or non-English development material. The original source hashes are in `source_manifest.csv`. The source provider URLs identify the original CATSS materials; availability or reuse rights are not guaranteed.

## Checks performed

- Rebuilt the structural audit and position extraction from the local original CATSS file. All 17,911 numerical rows, including seven special positions, matched the retained CSV projection byte-for-byte. The ordinary corpus contains 17,904 positions across 695 distinct CATSS verse coordinates.
- Rebuilt the lexical search and exact sequence alignment from the original Hebrew–Greek alignment file and CATSS extraction. Results: 175 candidates, 140 classified, 630/695 exact verse alignments.
- Reaggregated 320 reference comparisons from their retained evaluation workbook: 101 matches, 18 mismatches, 201 unresolved. The later 78-candidate audit yielded 73 matches and five mismatches. These are reference-edition agreements, not independently verified manuscript accuracy.
- Recomputed strict/relaxed density and the four original log-likelihood metrics. Compared weighted scores, absolute differences, multiple scopes, full-five denominator and name-exclusion sensitivity. The full-corpus strict maxima are both 9:7. The weighted maxima under relaxed, screened strict, screened relaxed, full-five-only and name exclusion are respectively 9:12, 9:11, 9:7, 10:10 and 9:13. The older log-likelihood maxima are respectively 9:7, 9:7, 9:7, 10:10 and 9:12.
- Generated three moving-window widths from the retained position flags. These are newly computed exploratory results, not results already incorporated into the current manuscript.

## What is not established

The reproduction of the extraction flags confirms that the retained rules are executable and stable on the same files. It does not establish their correctness against manuscripts. The historical-present cases are manual selections, not a comprehensive independent bidirectional survey. The older reference-building and conditional-inference scripts contain edition-derived reading inventories and are not included in this public-oriented package; the evaluation outcomes and locators are included, not the full reference readings or those scripts. The 320 comparisons cannot be independently re-run end-to-end from the public numerical records alone. No independent expert validation, exhaustive original-manuscript collation, or statistical significance testing has been completed. The package does not benchmark AI against human speed or accuracy. The manuscript must be updated to use the proposed weighted score before this deposit is represented as its final supporting data.

## Rights and versioning

No full critical edition, original CATSS file, Ant transcription, raw reading trace or unpublished manuscript is included. Original material and third-party textual sources require separate rights review. Verify license and authorship before release; do not describe this preliminary package as an open-source or DOI-archived release. The eventual journal version should reference a specific commit or immutable release.
