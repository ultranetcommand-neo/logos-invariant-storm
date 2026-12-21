# Where Is Your Faith?

**Narrative Roles and Greek Isopsephy in Luke 8:23–25**  
Logos Invariant Series · [Matthew Scott Gibson](https://orcid.org/0009-0001-4167-201X) · Analysis v1.0.0

**Working paper DOI** · [10.5281/zenodo.25267103](https://doi.org/10.5281/zenodo.25267103)

In [Luke 8:23–25](audit/REPORT.md#the-passage), the disciples wake Jesus as a storm threatens their boat. After the wind and water subside, Jesus asks, **“Where is your faith?”** This follow-up to [the storm study](https://doi.org/10.5281/zenodo.25261592) asks how the Greek words for the danger, the place, the outcome and the subject of that question relate numerically.

[Read the report](audit/REPORT.md) · [Inspect the protocol](audit/PROTOCOL.md) · [Review the evidence](audit/review.tsv) · [Reproduce the results](audit/README.md)

## How much depends on which words a reader selects?

Start with **γαλήνη** (*calm*). In Greek isopsephy each letter has a numerical value. With the accent removed, γ + α + λ + η + ν + η gives **3 + 1 + 30 + 8 + 50 + 8 = 100**. [See the letter values](audit/measure.py).

Which danger did that calm resolve? In the [review table](audit/review.tsv), find IDs **2846** and **2851**. Both readers accepted the storm and the wind as dangers relieved by the same calm. The storm pairing gives a gap of **772 − 100 = 672**. The wind pairing gives **566 − 100 = 466**. Only the first reaches the target of 112 per letter.

The analyst set the tests after seeing the original examples. Two AI readers from the same model family judged the narrative roles separately, without seeing the target numbers. The replay keeps their labels fixed and recalculates the scores and counts. [Inspect the other accepted pairings](audit/REPORT.md#which-other-words-in-luke-could-play-those-roles) and [where the readers disagreed](audit/disagreements.tsv).

| Narrative relationship | Exact forms in Luke | Calculation |
|---|---|---|
| Danger and relief | λαῖλαψ (storm), γαλήνη (calm) | (772 − 100) ÷ 6 = **112** |
| Place and spiritual concern | λίμνην (lake), πίστις (faith) | (188 + 800) ÷ 2 = **494** |

## What the comparison found

One of 1,479 overlapping three-verse windows with four or more distinct eligible nouns contained both numerical features. It was Luke 8:23–25. Both readers agreed on the four roles there. This was an exploratory analysis of an already searched text.

| Agreed role pairs | All 27 books | After excluding discovery material |
|---|---:|---:|
| Danger and relief or rescuer with gap 672 | 2 / 18 | 0 / 8 |
| Place and spiritual concern with midpoint 494 | 1 / 11 | 0 / 9 |
| Distinct spans containing both agreed role pairs and both numerical features | 1 / 1 | No qualifying span |

The first two rows count distinct pairs of inflected spellings. The last counts spans eligible on meaning before checking the numbers. Removing the two sea-story families and the three original pairs leaves no comparable four-role episode. The corpus frequency cannot estimate the probability of chance composition or intent.

### Why keep the exact endings?

In Matthew 14:29–32 the wind and Jesus occur in three nearby pairings with differences **522, 672, 522**. In the first pair Ἰησοῦν ends in ν where Ἰησοῦς ends in ς. In the last pair ἄνεμος ends in ς where ἄνεμον ends in ν. The difference between σ (200) and ν (50) accounts for both 150-point changes. The symmetry illustrates why preserving Greek inflections matters and why these are dependent observations. [Inspect the natural forms](audit/natural_forms.tsv).

## Run the audit

With Python 3.10 or newer, run this from the repository root.

```sh
python -B audit/reproduce.py
```

The first run downloads and verifies 27 [pinned MorphGNT books](https://github.com/morphgnt/sblgnt/tree/aaed91e57c8e4a8dc9a2383e129ca5e75fe6393d). For offline use add `--source "/path/to/pinned/files"`. Python’s standard library is sufficient. The replay uses the saved reader judgments, rebuilds the comparisons and checks their hashes. Run in a clean copy since generated tables are overwritten.

**For an independent reading**, have new readers apply the [role definitions](audit/PROTOCOL.md#blind-reading) before they see the numerical targets or saved decisions. Keep their labels separate from the published analysis so the two readings can be compared.

## Explore related work

[The Logos Invariant](https://github.com/ultranetcommand-neo/logos-invariant) begins with the Hebrew of Genesis 1:1 and the Greek of John 1:1. For a different question about storms, [the atmospheric simulations](https://github.com/ultranetcommand-neo/Weather_Cognition_Phase_Lock) test how two mathematical models respond to paired inputs. Each investigation has its own evidence.

[Matt Gibson’s project directory](https://github.com/ultranetcommand-neo)

## Reuse and citation

Gibson, Matthew Scott (2026). *Where Is Your Faith? Narrative Roles and Greek Isopsephy in Luke 8:23-25*. Logos Invariant Series, working paper, version 1.0. The [versioned analysis](https://github.com/ultranetcommand-neo/logos-invariant-storm/tree/v1.0.0) contains the data, reader judgments and code used in this paper.

See [CITATION.cff](CITATION.cff) for the research package and [NOTICE.md](NOTICE.md) for provenance and attribution. Code uses [Apache 2.0](LICENSE), original text and notes use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), and adapted MorphGNT data use [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Full source texts are obtained separately.
