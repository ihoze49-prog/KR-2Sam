# KR-2Sam — Validation of the kaige boundary in 2 Samuel

Research companion to Jong-Hoon Kim, *Validating Computational Textual Criticism: The Kaige Boundary in 2 Samuel* (manuscript in preparation).

**Status: preliminary research deposit, not a final journal release.** This package presents AI-assisted, rule-based computational textual criticism. It preserves numerical evidence, provenance, analytical rules and validation outcomes while excluding redistributed source texts. The new weighted density-difference analysis is a proposed revision to the manuscript's earlier log-likelihood analysis. Both are included for transparency.

## Quick start (no source texts required)

Python 3.9+; standard library only. Unzip the archive and open a terminal in this directory:

```sh
python scripts/analyze_boundaries.py
python scripts/draw_figures.py
```

On Windows, `py` can be used instead of `python`. The first command recreates the English CSV results from deposited numerical flags, including all eligible verse boundaries, alternative scores and moving windows. The second regenerates SVG figures. Precomputed results are supplied for researchers who prefer spreadsheets or a browser. Empty rate cells mean undefined, not zero. Rate columns are proportions (0–1) except `absolute_difference_pp`, which uses percentage points.

## Rebuild the extraction (optional, original CATSS files required)

Obtain the two CATSS source files from the source provider. Save them as `local_sources/10-2Sam-beta.txt` and `local_sources/12.2Sam.par`. Check SHA-256 against [the source manifest](docs/source_manifest.csv). The source files themselves are not bundled. Run:

```sh
python scripts/rebuild_positions.py
python scripts/rebuild_lexical_features.py
```

The adapted extraction code uses the retained rules; the first command checks exact equality of the 17,911 deposited numerical rows (including seven special positions). The second verifies the alignment and lexical-candidate metadata. These checks were performed on the original local research files before packaging. All raw source material stays local. `local_sources/` is ignored by Git except for its instruction file.

## Contents

| Directory | Contents |
| --- | --- |
| `data/` | Position-level numerical flags, addition metadata, reference-heading and structural-block metadata, lexical candidates and alignment audit |
| `validation/` | Development counts, 320 reference-comparison outcomes, 78 conditional reconstruction candidates, coverage, manually selected historical-present cases |
| `scripts/` | Standard-library analysis, figure generation, and optional CATSS-based reconstruction |
| `results/` | Recomputed summaries, candidate comparison, all scores, maxima, moving windows, figures |
| `docs/` | Methods, data dictionary, source identifiers, internal artifact hashes, limitations and reproduction record |

See [methods and interpretation](docs/methods.md), [data dictionary](docs/data_dictionary.md), and [reproduction and limitations](docs/reproduction.md).

## Important limitations

- The principal corpus is 17,904 CATSS lemma positions in chapters 1–24, not an exhaustive comparison of the original scribe of B and all Antiochene manuscripts.
- Explicit variant evidence is not the same as actual variant frequency. Missing or conflicting evidence is not agreement. Apparatus coverage, repeated forms and dependencies affect the scores.
- Reference-comparison results reflect purposive, non-blinded samples and edition-based references; they are not independent manuscript accuracy estimates. The reference readings themselves are not redistributed. The original pilot/conditional reconstruction scripts containing edition transcriptions are withheld. The deposited comparison outcomes can be reaggregated but not independently re-collated without consulting the editions.
- A statistical change point is a candidate for philological investigation, not a historical boundary of revision. No significance test or AI-versus-human speed/accuracy benchmark is claimed.
- Generative AI assisted research dialogue, rule formulation, code, and writing. Exact model identifiers were not consistently recorded in the original sessions. Human philological review remains essential.

## Citation and rights

Cite a specific Git commit or eventual versioned release. See `CITATION.cff`. No DOI or license has yet been assigned. Rights in third-party sources remain with their respective rights holders; this package does not grant permission to redistribute them. Author approval and appropriate licensing should precede a final public research release. The unpublished manuscript is not included.
