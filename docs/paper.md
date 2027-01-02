---
title: "petri: a falsifiable connectome-to-behaviour test bench for Caenorhabditis elegans"
tags:
  - c
  - neuroscience
  - connectome
  - simulation
  - caenorhabditis-elegans
authors:
  - name: esnond
    orcid: pending
affiliations:
  - index: 1
    name: Independent researcher
date: 2026-12-31
---

# v2 results: traveling wave inside the literature corridors

ten seeds, 300 s, varshney full connectome, drag anisotropy 20 (agar
band), modulo the open items below.

| channel | value | corridor | verdict |
|---|---|---|---|
| net crawl | 0.257 +/- 0.001 mm/s | 0.15..0.30 | pass |
| bend amplitude | 2.070 +/- 0.001 1/mm | 2..4 | pass |
| period | 0.921 +/- 0.001 s (1.09 hz) | 0.7..1.5 | pass |
| avb ablation | 0.076 +/- 0.001x | below 1.0 | 10/10 |
| wave gate | node 0.398, traveling 1.000 | node above 0.35 | pass |
| wavelength | 0.95 body lengths | 0.65..1.5 | pass |
| perimeter | 0.603 | diagnostic only | open |

the traveling wave emerges from a contrast receptor field (own segment
curvature minus the forward neighbour), elastic neighbour coupling
kappa 20, drag anisotropy 20 [gray and lissmann 1964; boyle 2012],
receptor lag 500 ms, bend gain 12, contrast lag 2, avb motor gate floor
0.3 and bistable b motor neurons with a latch at 0.5. modulators are
frozen at baseline. the perimeter ratio is reported as a diagnostic,
not a gate: the rim stay is open and registered in docs/defects.md.

open and registered: rim stay (perimeter 0.603), modulators frozen
(restored with a retuned serotonin gate passes at 120 s, nets 0.334
over 300 s), the contrast field is an assumption (boyle sums the signed
stretch), the latch threshold is per dataset (builtin 0.5, male 0.75).
the metric history is in docs/errata.md (ten entries: a speed meter
that counted oscillation, a period meter that read a harmonic, an
arbiter band below the true gait, a snapshot aliasing trap).

# external validation

two datasets, three disagreements, all registered:

| quantity | worm | model | verdict |
|---|---|---|---|
| speed, OpenWorm movement database (5 recordings, tierpsy) | 0.13..0.24 mm/s | net 0.257, mean abs 0.324 | above the range, MISMATCH |
| wavelength | 0.59..0.62 body lengths (3 bends) | 0.95 (2 bends) | MISMATCH 1.5x |
| command sequence at spontaneous reversal, kato 2015 WT_NoStim | ava +0.407, aib +0.141, avb -0.077 | +0.002, +0.002, +0.001 | MISMATCH |

the model reproduces the internal kinematic corridors and the
paper-level literature table (five of five), and disagrees with the
animal on speed (faster than all five recordings), on the wavelength
(1.5x long) and on the neural signature (absent). all three disagreements
survived parameter sweeps and mechanism probes (sixteen constant probes
and five mechanism classes: gain, velocity term, stiffness profile,
rate threshold latch, delayed suppression wave, plus a command
adaptation current). the negative record is public in docs/hypotheses.md
and docs/defects.md.

# summary

petri integrates a published wiring diagram of the Caenorhabditis
elegans nervous system [white1986; varshney2011] with graded
neuromuscular transmission and quasi-static biomechanics into one
deterministic C99 program. the worm crawls, reverses, dwells on food
and avoids walls without any behavioural rule in the code: everything
emerges from the connectome-driven circuit, proprioceptive stretch
reflex and anisotropic drag [wen2012].

the scientific claim is falsifiable. the bench carries five validation
channels: behavioural calibration against the Yemini 2013 database, a
gcamp6f forward model compared against Kato 2015 whole-brain imaging,
an optogenetics channel replicating three published protocols, a mutant
library screened against the Brenner 1974 phenotype catalogue, and a
prediction registry scored on held-out seeds. every published number is
a csv plus a seed; every divergence from the literature is documented
with hypotheses, not hidden.

# statement of need

existing C. elegans simulators are either python-based with heavy
dependencies (openworm/sibernetic), focused on single-neuron
biophysics without whole-animal behaviour (c302), or lack
reproducibility infrastructure. petri fills the gap: a whole-animal
simulator in C99 with zero dependencies beyond libc and libm, bitwise
reproducible output, and a falsifiable validation framework that treats
divergences from the literature as results rather than bugs.

the key architectural choice, a proprioceptive stretch reflex instead of
a central pattern generator, follows Wen et al. 2012 and makes the model
falsifiable at the circuit level: if the published wiring does not
produce the observed behaviour, the numbers say so publicly.

# validation

five independent channels:

1 behavioural: crawl speed 0.15-0.40 mm/s (literature 0.10-0.40
[yemini 2013]), bend frequency 1.0 hz (0.5-1.5), reversal duration
0.6 s (0.5-2.5 [rankin and broster 1992]), bend amplitude 2.07 1/mm
(1-5). five of five rows match at the corrected meters.

2 neural: gcamp6f forward model compared against kato 2015 whole-brain
imaging. the command sequence (ava up, avb down, aib transient) is
absent at spontaneous reversal onsets: a documented divergence that
localises the model's architectural gap, now measured on the dataset
(ava +0.002 against +0.407).

3 optogenetics: three published protocols replicated. ava
depolarisation, aib depolarisation, avb silencing: all three follow the
tone-layer signature, diverging coherently from life.

4 mutants: nineteen unc mutants screened against the brenner lineage.
paralysis (unc-54-severe), half-drive (unc-54), acetylcholine trio
(unc-29/38/63) match the literature direction. exocytosis arms
(unc-13/18/64/10) diverge: the stsp release lever does not gate the
crawl the way exocytosis does in life.

5 predictions: ten registered before scoring, tested on held-out seeds
101-110. five confirmed, three refuted with hypotheses, one unscorable
after a metric fix, one pending control arms.

# datasets

the causal atlas ablates every named neuron across two connectomes and
three seeds: 67 of the 279 shared neurons are reconstruction-sensitive
(the earlier count of 122 was inflated by the ablation resolver bug),
the disagreement between published wiring diagrams concentrates in the
command layer.
the cross-connectome benchmark runs four reconstructions (varshney
2011, witvliet 2021, cook 2019 hermaphrodite and male) on one body:
four phenotypes from wiring alone. the null model (degree-preserving
shuffle) shows that locomotion speed is statistics-specific while
chemotaxis is connectome-specific.

# open defects

rim stay at drag 20 (the worm spends most of the run at the rim), the
absence of the neural command signature at reversal onsets, the
wavelength divergence (0.95 against 0.60 body lengths), the frozen
modulators at 300 s, the per-dataset latch threshold and fragile
calibration constants are all documented with numbers, hypotheses and
resume commands. none are hidden.

# availability

source code: https://github.com/esnond/petri
doi: 10.5281/zenodo.25855178
license: mit
documentation: docs/ in the repository
reproducibility: sh run_all.sh regenerates every published number in
about fifteen minutes. manifest with sha256 checksums included.

# references
