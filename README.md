# Rebooting Korean Treebanks

**English** | [한국어](README.ko.md)

[Project website](https://jungyeul.github.io/korean-treebanks/)

Rebooting Korean Treebanks brings Korean constituency and dependency treebanks into a shared annotation framework. The project harmonizes constituency structures and revisits dependency structures and dependency relation labels (`deprels`).

## Treebanks in scope

| Representation | Treebanks | Direction |
| --- | --- | --- |
| Constituency | Penn Korean Treebank, KAIST Treebank, Sejong Treebank, and constituency trees converted from KLUE | Harmonize phrase structure, syntactic categories, and grammatical functions. |
| Dependency | Korean treebanks in Universal Dependencies and KLUE-DP | Re-examine heads, attachment, argument structure, and dependency relations. |

The repository hosts project documentation and annotation decisions. Treebank and dictionary data are maintained separately.

## Harmonized constituency structure

Penn Korean provides the reference framework for constituency harmonization. Source analyses are examined alongside the original sentence, predicate argument structure, grammatical functions, hierarchy, and word order.

The annotation distinguishes clauses selected as arguments from clauses modifying an overt nominal head. Pure nominalized clauses receive an external function on `S`, including `S-SBJ`, `S-OBJ`, and `S-COMP`. An overt nominal head retains its `NP` structure.

Conversion decisions record their source analysis and evidence. Structural decisions and the certainty of a particular dictionary sense or frame are tracked independently. Source analyses adopted after review are retained with their grammatical functions and hierarchy.

Constituency annotation guidelines:

**[Korean constituency guidelines](https://jungyeul.github.io/k-constituency-harmonisation/)** (Written in Korean)

## Revised dependency structure and relations

Dependency review examines both the attachment of a dependent and the relation it bears to its head. Current work includes the following areas.

- Correct word-spacing and token-boundary errors, with alignment to the preceding annotation.
- Record morphological segmentation in the third CoNLL-U column. For example, the analysis of `눈물을` is `눈물+을`.
- Review subject and topic constructions, objects and recipients, predicate complements, coordination, ellipsis, quotation, and nominal and clausal modifiers.
- In the current KLUE review scheme, use the final coordinated clause's predicate as the sentence root. Standard UD uses the first conjunct as the coordination head. This project decision and its validation consequences are recorded explicitly.
- Retain unresolved interpretations with `ReviewNote` and candidate relations so that linguists can review the analysis.

The project's dependency relation reference is available here.

**[Korean UD dependency relations](https://jungyeul.github.io/k-ud-deprel/)** (Written in Korean)

## Dictionary-grounded argument structure

Predicate and argument decisions begin with the supplied dictionaries. Verbs and adjectives are checked by lemma, entry, sense, frame, subsense, and argument. Lemma recovery and the distinction between lexical and auxiliary uses are examined before an item is treated as absent from a dictionary.

Each argument retains its variable, semantic role, and selectional restriction. For example, one subsense of `가결하다` specifies `X = AGT (Agent), 단체` and `Y = THM (Theme), 추상적대상(법률|의안|안건|-안)`. These restrictions belong to that predicate and subsense.

Annotation decisions link the treebank analysis to dictionary evidence. Reviewed treebank examples are also linked back to dictionary entries with their source, split, sentence identifier, predicate position, and argument spans. Original dictionary entries and examples are preserved, and added examples record sense certainty and any prediction made after dictionary lookup.

## Review and documentation

The annotation framework is being refined through linguistic review. Guidelines, conversion decisions, ambiguity types, and validation results are documented as the project develops. Review examples show the full sentence and the dependency relations relevant to the question under discussion.

## Related resources

- [Korean UD dependency relation reference](https://jungyeul.github.io/k-ud-deprel/) (Written in Korean)
- [Universal Dependencies](https://universaldependencies.org/)

<!-- website-maintenance -->

## Website

Edit the English and Korean READMEs, then run `python3 scripts/build_site.py` to regenerate the two web pages. GitHub Pages serves `main` / `(root)`; no package installation or build workflow is required.
