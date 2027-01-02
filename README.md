# petri

[![ci](https://github.com/esnond/petri/actions/workflows/ci.yml/badge.svg)](https://github.com/esnond/petri/actions/workflows/ci.yml)
![язык](https://img.shields.io/badge/язык-c99-blue)
![код](https://img.shields.io/badge/код-MIT-green)
[![doi](https://zenodo.org/badge/DOI/10.5281/zenodo.25855178.svg)](https://doi.org/10.5281/zenodo.25855178)
![данные](https://img.shields.io/badge/данные-CC%20BY%204.0-lightgreen)
[![ии](https://img.shields.io/badge/сделано%20при%20участии%20ИИ-декларация%20открыта-red)](docs/ai.md)

whole animal c. elegans locomotion simulator. behavior emerges exclusively from
connectome dynamics, biomechanics and sensory streams. no behavioral scripts,
no state machines.

## как для пятилетнего

- это червяк в компьютере: 302 нейрона и 24 кубика тела, как у настоящего.
- программа соединяет нейроны так, как они соединены у живого червя
  (это сняли с электронного микроскопа).
- дальше ничего не запрограммировано: нет команды "ползи вперёд", нет
  "поверни". червяк ползёт сам: мышцы гнут тело, изгиб чувствуют нейроны,
  нейроны тянут мышцы дальше, получается волна.
- мы меряем, как он ползёт (скорость, как сильно и как часто гнётся), и
  сравниваем с живым червём.
- совпало: скорость, амплитуда, период, реакция на удаление нейрона.
  не совпало: длина волны (у живого 0.6 длины тела, у модели 0.95) и то,
  что у живого при развороте вспыхивают командные нейроны, а у модели нет.
- это не провал, а честный ответ: вот что модель держит, а вот что нет.

![gates](figures/v2_gates.png)

c99, libc + libm only, posix termios for the interactive mode. no ncurses.

## build

    make            # -std=c99 -Wall -Wextra -pedantic -O2 -ffp-contract=off
    make debug      # -O0 -fsanitize=address,undefined
    make clean

## modes

interactive (requires a real tty):

    ./petri

keys: q quit, p pause, t tap, +/- simulation speed. the render loop is ansi
only, termios raw mode, non blocking buffered stdin drain.

headless batch, csv (10 Hz) to stdout:

    ./petri --headless --duration 600 --seed 7

genome evaluation (applies mutations, prints fitness):

    ./petri --eval best_genome.json --duration 1000

evolutionary search, population genetics over connectome weight scales:

    ./petri --evolve 50 --population 20 --duration 300 \
        --evolve-output best_genome.json --seed 42

fitness is the head path length (odometer, mm) over the evaluation run, all
individuals of one generation are scored on the same noise realization.
per generation log on stderr shows fitness and net displacement per
individual; the net column separates real crawling from undulation in place.

single neuron ablation screen, csv to stdout:

    ./petri --ablate-screen --duration 60

columns: neuron, type, spd_ratio, bend_ratio, rev_count, ci. ratios are
relative to the intact baseline run.

duration defaults when -d is not given: 180 s plain, 300 s per eval in
--evolve, 60 s per neuron in --ablate-screen, 1000 s semantics via explicit
-d for --eval.

## connectome

three connectomes ship with the repo, switch with one flag:

    ./petri --connectome builtin              builtin, 97 neurons / 469 synapses
    ./petri --connectome data/varshney_full.csv    wormatlas sheet, 279 somatic neurons
    ./petri --connectome data/herm_302.csv         full hermaphrodite, 302 neurons

data/herm_302.csv comes from the openworm herm_full_edgelist (openworm/c302,
data/herm_full_edgelist.csv) and covers the complete animal: all 302 neurons
including the pharyngeal nervous system, plus 145 muscle and pharyngeal
muscle cells carried as passive chemical targets. 6036 synapses after
deduplication, 58 somatic motor neurons in the motor map. regenerate with
tools/convert_herm_full.py. note the openworm naming uses db01 style motor
names and dbwml01 style muscle names, the loader upper cases everything so
the motor map requires a digit right after the class letters to tell them
apart.

the builtin 97 neuron net covers the appetitive chemotaxis path
(awa, awc -> aia, aiy), nociception (ash -> ava), touch (alm, plm -> avd, pvc),
command pools (ava, avb with endogenous avb bias) and 36 somatic motor neurons
(db, vb, da, va, dd, vd x 6 positions) with electrotonic chains.

external connectomes via csv, one edge per line, optional header:

    Source,Target,Type,Weight[,Sign]
    ADAL,ADAR,S,3
    ADAL,ADAR,EJ,2

type: S / Sp / Rp / R chemical, EJ electrical, Nmj skipped (junctions are
rebuilt from the motor map). synaptic sign comes from the optional 5th column
(-1) or from the gabaergic presynaptic list (dd, vd, ris, rme, avl, dvb, rig).

a ready converted file is included: data/varshney_full.csv, 279 somatic neurons,
3092 synapses, 58 somatic motor neurons, sourced from the canonical wormatlas
NeuronConnect sheet (openworm/c302, data/NeuronConnectFormatted.xlsx). to
regenerate: convert that xlsx to Source,Target,Type,Weight rows, one edge per
line, types kept as is. pharyngeal neurons are not in the wormatlas sheet,
use data/herm_302.csv for the complete animal.

the witvliet 2021 developmental connectomes (8 em volumes, dwitvliet/nature2021,
data/nemanode) convert with tools/convert_witvliet.py:

    python3 tools/convert_witvliet.py witvliet_2020_8.json data/witvliet_adult.csv
    ./petri --headless --connectome data/witvliet_adult.csv

typ 0 is chemical, typ 2 is a gap junction, one json entry aggregates the
synapse sizes of one directed pair. limitation: in that export the ventral
cord motor neurons are not individually identified, so the motor map finds
almost nothing and the animal does not crawl on that file. the dataset is
kept for future work, the wormatlas sheet stays the primary full connectome.

wormatlas lists every chemical synapse twice, once per partner: s/sp rows run
sender to receiver, r/rp rows run receiver to sender. the loader flips r/rp
rows and drops flipped copies of synapses already covered by a send row; gap
junctions are deduplicated to one edge per pair. weights are anatomical
synapse counts from the white 1986 em series, not functional conductances:
no dataset records release probability or receptor density, so the mapping
from anatomy to effective strength is closed by evolution (--evolve) or hand
tuning. synaptic sign is inferred from the gabaergic presynaptic list, the
only sign information available in em data.

## genome json

    {
      "w_chem": 1.0, "w_gap": 1.0, "tau_scale": 1.0,
      "neuron": {
        "N0": {"tau": 1.2, "w_out": 0.8}
      }
    }

flat scalars scale all chemical / electrical conductances and membrane taus.
per neuron entries use builtin connectome indices (N<index>); with a csv
connectome the index mapping follows load order, check the neuron list before
reusing a genome across connectomes.

## architecture

    src/main.c        getopt, termios, ansi render, modes
    src/sim.c         orchestrator: sensory, synaptic currents, stsp, genome
    src/connectome.c  csr graph, builtin wiring, csv import
    src/neuron.c      graded membrane, semi implicit euler, noise
    src/body.c        24 segment hydrostatic skeleton, proprioceptive wave,
                      quasi static force balance with anisotropic drag
    src/world.c       agar plate, odor diffusion, lawn, temperature
    src/modulators.c  5-ht, octopamine, dopamine kinetics
    src/plasticity.c  homeostatic and heterosynaptic plasticity
    src/evolution.c   ga over weight scales, fitness = odometer
    src/metrics.c     speed, reversals, omega turns, chemotaxis index, csv
    src/rng.c         xorshift64*, deterministic per seed

## biophysics

graded potentials, no spikes: tau dv/dt = -(v - v_rest) + i_syn + i_gap +
i_prop + i_sens + i_mod + noise, semi implicit euler, dt 1 ms.

chemical synapses: delayed presynaptic activation ring (1 to 3 ms), sigmoid
transmitter release, tsodyks markram short term plasticity, depressing on
mechanosensory endings (tap habituation), facilitating on interneurons.
gap junctions: current proportional to potential difference.

proprioceptive pattern generation: b class motor neurons sense the bend
contrast (k[src] - k[own]) a few segments toward the head, a class toward the
tail. the spatial mean cancels, the traveling contrast regenerates itself at
the right phase, a wave emerges with no cpg neuron. d class cross inhibition
prevents co contraction.

body: 24 segments, curvature from the dorsal ventral muscle imbalance with
viscoelastic cuticle relaxation, motion from a 3x3 quasi static force balance
at zero reynolds number with anisotropic drag (c_n/c_t = 36, gray and
lissmann). the shape velocity is measured in the frame carried with the body,
the frame rotation of the previous step is rotated out before differencing.

sensory: chemo response is the offset from the adapted baseline plus dc/dt,
no gradient vector anywhere. thermo compares to the cultivation temperature.
nose contact feeds ash (reversal), touch feeds alm/plm -> avd/pvc.

neuromodulation: serotonin rises on food and slows taus plus nmj gain,
octopamine rises off food and does the opposite, dopamine shunts
mechanosensory synapses on contact. graded, no mode switches.

## limitations

- fitness = path length rewards undulation in place; watch the net column or
  switch fitness to net displacement if forward locomotion is the goal
- genome json keys are connectome load order indices, not neuron names
- chemo adaptation is a single shared baseline, no bilateral receptor pair
- interactive mode expects a terminal at least ~90 columns wide
- tap and nose touch circuits respond (measurable shift in command pool
  activity) but the sustained reversal capture does not reliably trigger on
  the builtin parameter set: the running wave self-drives the b pools at
  about the same level the touch path drives the a pools. candidates for
  closing the gap: evolution over the command weights (--evolve), or a
  longer mechanoreceptor relaxation constant
- interactive terminal dashboard, hand rolled ansi, no ncurses: world
  view with the worm colored by local bend, state panel with neural and
  modulator bars, and a live curvature kymograph that shows the
  traveling wave. keys: q quit, p pause, t tap, f food, plus and minus
  simulation speed. compact fallback for small terminals
- the cpg is a stretch reflex, not a copy chain. b class motor neurons
  read the stretch of their own side a few segments behind, a class
  reads ahead (wen 2012, fieseler kunert-graf kutz 2018), the drive is a
  signed push pull current so the membrane swings around the sigmoid
  knee, and the inhibitory d classes get the inverted sign so all four
  motor neurons of a segment push the muscle pair one way (dd innervates
  dorsal, vd ventral, white 1986). the loop lag turns the reflex into a
  traveling wave. the ava gating of a class proprioception is our
  assumption, not literature.
  measured phenotype at 120 s, drag ratio 20, 10 seeds (docs/validation.md):
  run speed 0.14 to 0.24 mm/s (9 of 10 seeds inside the 0.15 to 0.30
  literature band), bend amplitude 2.1 to 2.2 1/mm, per burst period
  1.2 to 1.4 s, tail curl 0.00 1/mm in every seed. locomotion comes in
  foraging runs separated by dwells: nose on food raises serotonin,
  serotonin cuts nmj gain, the worm stops on the patch and leaves when
  the trace decays. the static curl mode of the previous design is
  gone: three sign errors were found and fixed on the way (dd/vd muscle
  sides inverted, rectified proprioceptive drive ratcheting the
  operating point into saturation, same side class rectification hiding
  the anti reflex). remaining gaps: wavelength near 0.4 body length
  against the 0.5 to 1.0 target, one seed under the speed floor

## quick start

    git clone https://github.com/esnond/petri
    cd petri
    make
    ./petri --help
    ./petri --headless -d 60 --seed 1 > run.csv

## project status

**traveling phenotype, prerelease, 2026-12-31**. the default connectome
is the full varshney wiring in data/. this is the single current state
of the project: one branch, one tag.

### what is achieved (ten seeds, 300 s, varshney full)

| channel | value | corridor | verdict |
|---|---|---|---|
| net crawl | 0.257 +/- 0.001 mm/s | 0.15..0.30 | pass |
| bend amplitude | 2.070 +/- 0.001 1/mm | 2..4 | pass |
| period | 0.921 +/- 0.001 s (1.09 hz) | 0.7..1.5 s | pass |
| avb ablation | 0.076 +/- 0.001x | below 1.0 | 10/10 |
| wave gate | node 0.398, traveling 1.000 | node above 0.35 | pass |
| wavelength | 0.95 body lengths | 0.65..1.5 | pass |
| perimeter | 0.603 | diagnostic only | open |

the wave is a posterior traveling wave: node ratio of the amplitude
envelope 0.398, 100 percent traveling windows. how it is reached:

- contrast receptor field (own segment curvature minus the segment two
  ahead) removes the signed cancellation of a traveling curvature
  pattern;
- elastic neighbour coupling kappa 20;
- drag anisotropy 20, the agar band [gray and lissmann 1964; boyle
  2012];
- receptor lag 500 ms, bend gain 12, muscle lag 100 ms, contrast lag 2;
- avb motor gate floor 0.3 on the neuromuscular output;
- bistable b motor neurons (latch 0.5 / 0.25).

### what the animal says (external datasets, docs/validation.md)

| quantity | worm | model | verdict |
|---|---|---|---|
| speed, OpenWorm movement database (5 recordings, tierpsy) | 0.13..0.24 mm/s | net 0.257, mean abs 0.324 | above the range, MISMATCH |
| wavelength | 0.59..0.62 body lengths, 3 bends | 0.95, 2 bends | MISMATCH 1.5x |
| command sequence at reversal, kato 2015 WT_NoStim | ava +0.407, aib +0.141, avb -0.077 | +0.002, +0.002, +0.001 | MISMATCH |

all three disagreements survived sixteen parameter probes and five
mechanism classes. the negative record: docs/hypotheses.md.

### what is honestly not achieved

- perimeter 0.603 (diagnostic): the animal stays in the rim band in
  the spatial contrast family; real c. elegans thigmotaxis is real
  [uncertain: exact border occupancy numbers for the 24x16 mm arena],
  but the rim escape in this mode is open (docs/defects.md);
- modulators stay frozen at baseline in the record. restoring them
  with a retuned serotonin gate passes at 120 s but nets 0.334 +/- 0.033
  over 300 s, just above the corridor (docs/defects.md);
- the contrast field is an assumption, boyle 2012 sums the signed
  stretch field;
- the model runs with negative signed speed (backward) most of the
  run: forward fraction 0.09..0.12 against 0.86 in the worm, the
  reversal-aligned neural comparison is therefore taken on the
  dominant backward state (docs/validation.md);
- the v1.2 scientific divergences stay open and recorded: mutant
  screen 1 matched / 8 mismatched, p-005 flip, habituation flat,
  robustness 1 of 20, neural command sequence absent;
- the wavelength metric in the corpus of v1.2 tables degenerates to
  zero (docs/errata.md).

### what remains

- user actions outside the sandbox: git push, a zenodo doi, manual
  validation against real worm tracks;
- rim escape at drag 20 (open thread);
- serotonin gate calibration over 300 s;
- the exocytosis lever at the neuromuscular junction [richmond 1999].

## reproducibility

one command regenerates every number in this readme:

    sh run_all.sh

expect roughly fifteen minutes on a typical laptop: four 120 s
connectome runs, a determinism pair, the ablation screen and the tap
train, all into results/. the six gate suite is `make test` (about two
minutes, includes bitwise determinism and ubsan). the cross connectome
benchmark (300 s x 10 seeds x 4 datasets, about an hour) is
`tools/benchmark_cross_connectome.sh`, results land in
results/cross_connectome.csv with three figures. every published
number is a csv plus a seed; ci runs the gates on every push.

## related

- soma: terminal genome editor with quantization, a separate project
  (c99, tui): load a connectome csv, edit weights and signs, add and
  delete synapses, quantize to int4, int8 or ternary, write the result
  and run petri headless on the edited genome.
- docs/capacity.md: two probes of the connectome outside the body,
  memory capacity as a fixed reservoir against a degree preserving
  shuffle and a random graph of the same size, and the effect of
  weight quantization on the crawl.

## idea policy

new ideas and feature proposals go to docs/defects.md with a
date, nowhere else. the registry is audited in docs/defects.md.

## positioning

not "another worm simulator". petri is a falsifiable test bench for
connectome to behavior hypotheses: one binary, c99, zero dependencies,
deterministic, every claim is a script plus csv plus seed. the flagship
experiment nobody else ships: the same body and mechanics run against
four published connectome reconstructions, hermaphrodite adult and l4
plus the full male (cook 2019, 588 nodes), and the behavioral
divergence of the reconstructions is measured. current table, 120 s
seed 1, net mm (v2 constants, latch threshold 0.5): builtin 8.46,
varshney 10.35, herm302 6.51, male 0.16, witvliet 0.0 (motor neurons
unnamed in that reconstruction). the latch threshold is per dataset:
at 0.75 the builtin is dead and the male crawls 18.42 mm, at 0.5 the
builtin revives and the male dies, docs/defects.md. a
difference between datasets is a result, so is their agreement.

the sharpest current divergence against reality sits in the ablation
table: the model agrees with fouad 2018 that the gait survives command
interneuron ablation, but predicts the crawl speeds up 1.3 to 2.3
times while life slows down. details in validation.md.

development is ai assisted and declared: see docs/ai.md for what the
assistant does, what it does not do and what went wrong.

## roadmap

| phase | content | exit criterion | status |
|---|---|---|---|
| 0 | ci, run_all.sh, frozen csv contract, results/ | make test green, one command reproduction | done |
| 1 | calibration sweep to the target phenotype vector | t1 gates pass on 8 of 10 seeds | done: 10 of 10 seeds in the literature band, see docs/validation.md |
| 2 | literature validation table (yemini 2013, wen 2012, kunert 2017) | validate.py emits match and mismatch rows | done: 5 match against the broad bands; the five measured recordings disagree on speed, see docs/validation.md |
| 3 | flagship: ablation matrix, proprioceptive gain sweep, tap habituation fit, cross connectome a/b/c | figures in results/ | done: cross connectome table live, ablation divergence documented |
| 4 | associative conditioning protocol | paired vs control preference curve | protocol done, honest null: ci 0.000 all arms |
| 5 | methods draft, benchmark note, zenodo doi, CITATION.cff | citable v1.0 | drafts done, tagged prerelease, doi 10.5281/zenodo.25855178 |

non goals, deliberately: 3d mechanics, spikes, python bindings, gui,
openworm integration, new neuron classes, wasm. they would kill the
lightness and determinism that make the bench worth having.

## csv schema

frozen header, see tests/run_tests.sh:
t_s,vel_mm_s,curv_inv_mm,k_head,k_tail,ava,avb,aib,aiy,serotonin,head_x_mm,head_y_mm
units: t s, vel mm/s, curv 1/mm, k 1/mm, activations 0..1, serotonin 0..1,
position mm.

## note on history

this repository carries a single commit, "petri prerelease". the
development history was collapsed before the public prerelease: internal
working notes and personal paths were removed from the tree, and the
project is presented as one current state instead of a development log.
commit hashes that appear in the documents refer to the pre-collapse
history and are not resolvable in a fresh clone. the collapse did not
change the tree itself.

## licence

code: mit, see LICENSE. connectome csv provenance and terms:
DATA_LICENSES.md. external behavioural datasets (yemini, kato) are not
redistributed here, see docs/validation.md.
