# Reproducing the comparison

Start with [the report](REPORT.md) and [the protocol](PROTOCOL.md). This is an exploratory, post-discovery audit. The two frozen AI judgments are inputs. A new human reading could disagree. No generative service or API key is needed for the replay.

## Run

Extract the ZIP to an ordinary writable folder. Run `python -B reproduce.py` with Python 3.10 or newer and internet access for the first run. To use local files, run `python -B reproduce.py --source "path/to/source"` with a directory containing the 27 pinned raw MorphGNT files. Existing local files in `source` are checked first. The script verifies the Git blob and length of each book, rebuilds the tables, reruns the numerical checks and compares the packaged files against `checksums.txt`. Use a fresh extraction to avoid overwriting your edited output tables.

The full Greek texts are omitted from the ZIP. In the original working directory they are cached in `source`. The script also regenerates the unscored lexicon, candidate files, full verse index and raw noun-pair index. Preserve UTF-8 and unmodified line endings for exact comparisons.

## Data

- `reader_A_screen.json` and `reader_B_screen.json` are the blind lemma nominations. The two `labels.json` files are the readers’ own decisions and reasons, keyed to occurrence IDs. T means threat and relief. P means physical setting and spiritual concern. S is the spiritual side of the screening lexicon. Q is the subset of P with Jesus directly questioning that noun.
- [Review table](review.tsv) includes all accepted and borderline pairs plus every numerical hit, even those excluded by the semantic screen. [Disagreements](disagreements.tsv) retains differences between yes, uncertain and no. An outside entry means the pair failed the broad lexical screen for that role. A negative is a screened candidate left unmarked.
- [Complete table](occurrences.tsv) includes all 13,505 occurrences and Greek morphology. [Accepted spelling pairs](accepted_types.tsv) gives the first agreed instance and IDs of every agreed occurrence in each scope. [Numerical hits](numerical_hits.tsv) includes repeated occurrences.
- [Rates](pair_rates.tsv), [matched comparisons](matching.tsv) and [summary](results.json) give the denominators. Both means two affirmative readings of one occurrence. Either permits one affirmative. Broad adds uncertain. Controls exclude every broad positive for that role. Frequency counts for matching refer to exact normalized noun spellings. An excluded scope removes the six sea accounts and discovery pairs listed in the protocol.
- [Three-verse starts](windows.tsv) uses every positive verse number at which a window can begin in the chapter and contain four distinct qualifying forms. A joint span in [joint.tsv](joint.tsv) is the smallest interval covering the four forms. Multiple combinations can share a span. Adjacent starts can capture the same event. [Cross-story reflections](reflections.tsv) tests two different danger pairs.
- [Natural wording](natural_forms.tsv) includes five selected lemma combinations in all inflections. [Faith questions](faith_questions.tsv) is a supplementary comparison of the geographic terms in and near three questions. It was added after the main design and does not affect the primary counts.
- `source_index.py` and `screen.py` generate the unscored reader inputs. `measure.py` and `analyze.py` perform the scoring and joins. `parallels.py` inspects broader wording. `verify.py` uses a second normalization and letter-value implementation and audits the denominators. SHA-256 values document file integrity. They do not establish preregistration.

## Text and attribution

James K. Tauber, ed. (2017), [MorphGNT SBLGNT Edition, v6.12](https://doi.org/10.5281/zenodo.376200), [pinned revision](https://github.com/morphgnt/sblgnt/tree/aaed91e57c8e4a8dc9a2383e129ca5e75fe6393d). The [source repository](https://github.com/morphgnt/sblgnt) specifies the terms for the SBL Greek New Testament, edited by Michael W. Holmes. The derived morphological and lemma data are shared under the source’s [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) terms. Changes include noun filtering, normalization, pairing, tabulation and added annotations. The calculations concern this edition, punctuation and verse divisions.
