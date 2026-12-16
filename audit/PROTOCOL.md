# Original Greek and narrative roles

Exploratory analysis plan, 15 December 2026, US Eastern. Written after the unscored lemma nominations and before joining any passage judgments to the numerical results. This is a local record, not a registered study. The analyst knows the discoveries and earlier counts. All 27 books have previously been searched for the interval. The two AI readers receive the semantic questions without the numerical hypotheses or the analyst’s discussion. They share a model family, an eligibility filter, a rubric and a pooled shortlist. Neither is an independent human scholar.

## Text and unit

Use all 27 books of [MorphGNT SBLGNT](https://github.com/morphgnt/sblgnt/tree/aaed91e57c8e4a8dc9a2383e129ca5e75fe6393d), pinned by commit and file hashes. Count column-five inflected nouns tagged N-, including proper names, retaining six letters after decomposing Unicode, dropping accents and breathings, expanding iota subscript and merging final sigma into sigma. Use ordinary Greek numeral values. Keep every occurrence, word order, inflection, spelling and verse fixed. Pairs require different normalized spellings in one chapter within zero to two verse numbers of each other. A negative spelling pair never observed together cannot enter. Retain Gospel and whole-NT results separately because letters and visions contain different opportunities from narratives.

## Blind reading

Two isolated AI readers nominate lemmas from the 565 that occur among the eligible six-letter nouns. Pool either reader’s candidates. For threat, present every pair involving a possible threat. For place, present every pair with one potential physical setting and another potential spiritual or moral quality. Readers may rule out obvious negatives on lexical grounds and consult the Greek passage for plausible cases. They code the occurrence, in either order, using these definitions.

- **T**. In one narrated scene a literal physical danger, injury, illness or harmful event is named. The other noun names the actual relief or removal, or the directly responding person or means explicitly relieving that particular threat. Exclude figurative or purely spiritual harms, witnesses, generic instructions and unrelated co-occurrences. Relief and an acting rescuer are distinct subtypes. Tabulate the literal storm and calm separately.
- **P**. A literal physical setting of action and a spiritual or moral disposition, trust, belief, virtue, vice or principle connected to that episode or its dialogue. Exclude passing geography, metaphorical settings, speech in general and mere objects.
- **Q**. A subset of P where Jesus explicitly questions the spiritual term in a direct question containing that noun. Record separately whether Luke uses a locative question. No additional points for an interpretive connection between place and the question.
- **Uncertain**. Retain borderline judgments. Absence from a screened list of positive and uncertain decisions counts as negative. Outside the screen is unreviewed.

Primary positive requires both readers on the same occurrence. Sensitivities use either positive, then either positive or borderline. Show reader overlap, all disagreements and sample failures. Preserve every eligible occurrence and deduplicate primary pair counts by unordered normalized spelling pair, counted once when any occurrence meets that rule. Distinct spellings are not independent events.

## Fixed outcomes

1. T succeeds at absolute difference 672, equivalent to 112 per letter. The sign is unrestricted. Also distinguish literal named storm and calm in all NT occurrences of the calm lemma, including failed or ineligible parallels.
2. P succeeds at a sum of 988, hence a direct midpoint of 494. Report Q within P and among its successes.
3. Joint test requires accepted T and P with four distinct spellings within one same-chapter window spanning at most three verse numbers. Require both numerical outcomes on those particular pairs. Tabulate Q separately. Count unique minimal occupied spans and show each occurrence combination. Compare with the number of three-verse starts containing any four eligible forms and those containing the arithmetic anywhere. Adjacent starts can overlap. Inspect positive spans for continuity of scene.
4. Separate cross-story check among distinct accepted T spelling pairs having the 672 gap. Test whether their two ordered-by-score intervals reflect about 494 (opposite endpoints sum to 988). This differs from a single pair having midpoint 494. No multiplication of rates.

## Comparisons

Report all material, then omit the whole calming cycle (Mt 8:23–27, Mk 4:35–41, Lk 8:22–25) and walking-on-water cycle (Mt 14:22–33, Mk 6:45–52, Jn 6:16–21), including any pair with an endpoint there. In the latter pass also exclude the three discovery spelling pairs storm/calm, wind/Jesus and lake/faith wherever repeated. This is a sensitivity analysis within a searched corpus. Count related parallel accounts together in interpretation. Include the actual wording of the three calming accounts and distinguish narrative alternatives from six-letter eligibility.

For T and P separately, controls are spelling pairs with no positive or uncertain occurrence for that role in the relevant sample. Separate screened negatives from unscreened background. For a descriptive matched comparison take each primary positive’s earliest agreed occurrence and each control’s earliest occurrence. Require Gospel versus other NT, verse distance, and the unordered two endpoint profiles of grammatical case, number and frequency bin. Use total six-letter noun form frequency across the NT in bins 1, 2–5, 6–20 and 21+. If no controls exist remove frequency, then number. No match if case, region and distance fail. Report supports and mean within-set control hit fraction with equal weight per supported positive. Controls may recur across sets. No permutation, independence assumption, causal attribution or probability of authorship follows. If the exclusions leave zero candidates the result is unavailable, not a zero rate.
