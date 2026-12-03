# Methods and interpretation

## Seven validation procedures

1. Source validity: distinguish electronic files, critical editions and transcriptions; record identifiers and versions.
2. Textual location: retain literal CATSS chapter and verse headings, position and source line. Alternative reference remapping is unfinished.
3. Apparatus syntax: parse witness sigla and span markers conservatively, preserving qualifiers, omissions, additions and transpositions. Do not expand `rell` without independently establishing witness coverage.
4. Reading reconstruction: distinguish explicit candidates, conditional inference, conflicts and unresolved readings. The reference edition is not the manuscript.
5. Alignment: distinguish positions, multiword correspondences and structural units; avoid counting one transposition twice as independent historical events.
6. Measurement: define the denominator and the agreement criterion before computing density; separate observation opportunities from recensional interpretations.
7. Text-historical judgment: assess rival explanations (Old Greek, kaige revision, Antiochene revision, Vorlage, scribal transmission) independently of statistical fit.

## Corpus and vote rules

The main denominator is every CATSS lemma record with at least one uppercase A–Z character within literal chapters 1–24. Punctuation-only records are excluded. Special headings 40 and 41 contribute seven further positions to the retained extraction but not to the main statistics. Normalization retains Beta Code A–Z only (thus removes accents, breathings and iota subscript markup); spelling and movable nu remain distinct. Abbreviated/complex lemmas are not treated as secure lexical readings.

Four comparison units: collective b requires identical candidates from 19 and 108; o=82, c2=127, e2=93. Strict 4/4 requires all four units to explicitly support the same non-lemma candidate (including linked omissions; MOVE excluded). Relaxed ≥3/4 requires at least three units. Five-manuscript criteria operate on individual witnesses. Screening excludes complex positions from the numerator, retaining the complete denominator. Explicit B is not B*; an assumed reference proxy is not observed B. Additions are counted separately.

Density = K/N, where K is the number of positions meeting the selected criterion. Coverage C=M/N, with M the positions with explicit single candidates for all five manuscripts, and conditional strict ratio Q=K/M. Because explicit recording can depend on variants, neither Q nor density estimates the complete B–Ant difference without additional assumptions. A zero denominator is undefined.

## Change-point analysis without logarithms

For a candidate verse beginning, let N1 and N2 be the numbers of eligible positions before and from that verse, and p1 and p2 their proportions meeting the metric. Both sides must have at least 5% of the denominator. The score is

    S = N1*N2/(N1+N2) * (p2-p1)^2

This is the reduction in summed squared error when a single mean for binary evidence flags is replaced by two segment means (equivalently, squared standardized CUSUM in the usual unscaled mean-change formulation). It weights the rate difference by segment size. The absolute rate difference in percentage points is also reported. It is not a significance test. No independence of textual positions is asserted.

For comparison, the earlier log-likelihood score is retained:

    l(K,N) = K*log(K/N) + (N-K)*log(1-K/N)
    score = 2*[l(K1,N1) + l(K2,N2) - l(K1+K2,N1+N2)]

Terms at zero probability are defined by continuity. Different methods need not produce identical maxima. All eligible verse beginnings are scanned in CATSS order for the full corpus, chapters 1–21, and chapters 9–11 (four metrics). Two additional full-corpus sensitivity runs use only full-five positions as denominator, or exclude eight chapter-9 Mephibosheth-name positions from both numerator and denominator. Scope and criterion are retained in every output row. Scores across different data scopes or metrics are not directly comparable.

Moving windows: 100, 200, and 400 lemma positions, each advanced by 50; full windows only. Overlapping windows are not independent. Windows preserve source order, not MT verse remapping. They visualize the distribution of recorded evidence, not historical boundaries.

## Lexical and tense features

The alignment audit compares normalized Greek token sequences by verse. Only exact sequences are automatically linked. Search candidates for עבד, צבא, כאשר and לפני are drawn from segmented Hebrew strings, then classified against deliberately restricted Greek form inventories. This is not complete morphological analysis. Five proper-name matches, eleven deferred verse alignments and nineteen unclassified/complex candidates are retained separately. Targets are δοῦλος, δύναμις, ὃν τρόπον and ἐνώπιον respectively. Target rates are rendering frequencies, not verified revision rates. A zero denominator yields no rate.

Historical-present data retain the seventeen manually selected Ant present opportunities in chapters 9–11 (15 aorist contrasts, two shared). The additional reverse contrast at 9:6 is listed separately; it is not part of that directional denominator. The comparison is to the CATSS lemma unless separately verified in the editions. This is not an exhaustive bidirectional survey.

## Validation

The 320 manuscript-position comparisons are based on 64 purposively selected loci, five manuscripts per locus. The 9/11 sample and the 8/12 sample are distinct passages, not blind expert assessments. The conditional rule for an entire verse produced no extra outputs in this sample. The later local bracket rule requires explicit non-omitted evidence on both sides within the same verse (at most 11 records on either side), and no intervening disqualifying complex entry. Its 78 candidates at 16 loci are a separate, output-conditioned audit; they are not explicit attestations or independently verified manuscript readings. Comparison records include edition pages and source line pointers rather than reproduced readings.
