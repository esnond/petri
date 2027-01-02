# data licences and provenance

the code in this repository is MIT (see LICENSE). the connectome csv
files in data/ are conversions of published public releases; the
numbers in results/ are our own measurements from this code. if you
reuse the data, cite the original source listed here and check its
terms at the source.

## data/varshney_full.csv

- source: varshney et al. 2011, "structural properties of the
  caenorhabditis elegans neuronal network", plos computational biology
  7(2):e1001066, doi 10.1371/journal.pcbi.1001066
- provenance: the published somatic wiring (279 neurons), converted to
  the csv edge list format by tools/ (see README, data section)
- terms: the article is open access (cc by); the supplementary edge
  list is redistributed here as a csv conversion

## data/herm_302.csv

- source: openworm/c302, herm_full_edgelist
  (https://github.com/openworm/c302), based on white et al. 1986
- terms: c302 is mit licensed (https://github.com/openworm/c302/blob/master/LICENSE),
  the underlying wiring is the white 1986 reconstruction

## data/witvliet_adult.csv

- source: witvliet et al. 2021, nature 596:257-261, "connectomes
  across development reveal principles of brain maturation";
  converted with tools/convert_witvliet.py from the public release
- terms: check the terms of the original dataset release (Dryad /
  nemanode) before redistribution

## data/cook2019_male.csv

- source: cook et al. 2019, nature 571:63-71, "whole-animal connectomes
  of both c. elegans sexes"; converted from the public male wiring
- terms: check the terms of the original dataset release before
  redistribution

## data/external (not in the repository, .gitignore)

the behavioural datasets used for external validation are not
redistributed here (size and terms), see docs/validation.md:

- yemini/ Open Worm Movement Database (yemini et al. 2013, nature
  methods 10:877-879), tierpsy features, zenodo
- kato2015/ WT_NoStim.mat, kato et al. 2015, cell 163:656, osf

## tools and results

tools/ and results/ are part of this repository, mit licensed with
the code. the external data stay under their original terms.
