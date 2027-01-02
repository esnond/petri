# validation, phase 2

run: results/v2record_s1.csv

measured with the frozen csv contract, 10 hz samples

| metric | model | literature | source | verdict |
|---|---|---|---|---|
| speed_off_food_mm_s (net, 10 s chord) | 0.304 | 0.10..0.40 | yemini 2013 behavioral database, roaming state | match against the broad band; above the five measured recordings, see below |
| bend_frequency_hz | 1.095 | 0.50..1.50 | wen 2012 proprioceptive coupling study, crawling on agar | match |
| body_length_mm | 1.000 | 0.90..1.20 | model constant, not csv measurable | match |
| reversal_duration_s | 0.600 | 0.50..2.50 | rankin and broster 1992, tap response | match |
| curvature_amplitude_inv_mm | 2.164 | 1.00..5.00 | order of magnitude from bend radius 0.2 to 0.5 mm, approx | match |

diagnostics not in the literature table: net 17.57 mm, tail static bias -0.10 1/mm

5 match against the broad literature bands, 0 mismatch at this level.
against the five measured yemini recordings (midbody speed 0.131..0.240
mm/s) the model is above the range, the honest verdict is MISMATCH.
## external datasets, 2026-12-31

### yemini 2013 protocol, open worm movement database

recording 399 CB4856 on food R_2011_03_07, 900 s, adult hermaphrodite on
OP50 lawn, tierpsy features. script tools/yemini_compare.py (needs the
h5py venv).

| quantity | worm | model | verdict |
|---|---|---|---|
| midbody speed | 0.221 mm/s (forward 0.232) | net 0.304, mean abs 0.338 | MISMATCH, model 1.4x above (this record, results/v2record_s1.csv) |
| wavelength | 0.62 body lengths | 0.95 | MISMATCH, model 1.5x long |
| max amplitude | 170.6 tierpsy units | curvature 2.16 1/mm | not comparable directly |
| bend count | 3.0 | 2.0 (curvature zero crossings along the body, median, seed 1 300 s) | MISMATCH, model 1 bend fewer |
| forward fraction | 0.86 | 0.09 (seed 1 300 s), 0.12 (this record) | MISMATCH, the model spends most of the run with negative signed speed (backward) |

five recordings from the same database (one CB4856 and four N2, tierpsy
features, 900 s each):

| recording | length mm | midbody speed mm/s | wavelength body |
|---|---|---|---|
| CB4856 on food 2011-03-07 | 1.13 | 0.221 | 0.62 |
| N2 on food 2016-01-26 | 1.15 | 0.131 | 0.60 |
| N2 on food 2009-07-10 | 2.03 | 0.228 | 0.59 |
| N2 on food 2009-07-20 | 1.17 | 0.240 | 0.60 |
| N2 on food 2010-03-04 | 1.08 | 0.003 | 0.59 |

wavelength is remarkably stable across animals and strains: 0.59..0.62
body lengths. the 2010-03-04 recording is nearly paused (forward
fraction 0.06), the 2009-07-10 one has length 2.03 mm (two worms merged
or a stretched animal), both kept in the table.

the model wavelength was tuned from 1.21 to 0.95 (PROP_LAG_SEG 2,
BEND_GAIN 12, corridors hold on ten seeds 300 s), still 1.6x the worm.
the levers tried after that (prop tau 300..400, bend tau 180, muscle
tau 80) move it only 0.91..1.03. registered as a divergence: model
wavelength 0.95 against the worm 0.60.

### kato 2015, neural signature

WT_NoStim.mat, 4 sessions (109..135 neurons, 2.9 fps, 1080 s), states
rev1/rev2/revsus, reversal onset alignment, 10 s before and after.
script tools/kato_compare.py.

| class | worm before | worm after | delta | model before | model after | delta |
|---|---|---|---|---|---|---|
| ava | +0.458 | +0.866 | +0.407 | 0.986 | 0.988 | +0.002 |
| avb | +0.265 | +0.188 | -0.077 | 0.717 | 0.718 | +0.001 |
| aib | +0.488 | +0.629 | +0.141 | 0.444 | 0.446 | +0.002 |

verdict: MISMATCH. the worm carries a command sequence at spontaneous
reversal (ava up 0.41, aib up 0.14, avb down 0.08), the model command
neurons are saturated (ava 0.99) and flat (+0.002). this is the known
neural signature absence, now measured on the dataset rather than read
from the paper.

note on the alignment: the model signed speed is negative (backward) for
0.77..0.91 of the run (forward fraction 0.09..0.12 against 0.86 in the
worm), so the engine reversal detector (signed speed below -0.02 for at
least 0.5 s) marks the dominant backward state rather than a brief
reversal. the kato onsets are taken from that detector, as the engine
counts them. a forward-dominant regime is not reached by the released
calibration; recorded here as open.

reversal episodes in the model are counted like the engine counts them
(velocity below -0.02 for at least 0.5 s), 88 episodes in 300 s.

adaptation probe: the command pool adaptation current was restored and
applied to the membrane (the h-v13 side defect), ADAPT_TAU_MS 800 with
ADAPT_GAIN_MV 9, 30, 60 and 120. the mean ava activation drops with
the gain (0.975, 0.837, 0.522, 0.269) but the change across the reversal
stays zero (-0.003..+0.002) in every arm: adaptation on the command
pool is not the mechanism behind the worm's transient. at gain 9 the
crawl drops (net 0.130 against 0.257) and the amplitude 1.97, so the
change is reverted; the dead i_adapt stays removed.

definition check: tierpsy primary_wavelength against the bend count
along the body. the worm shows 3 bends per body (bend_count 3), the
model 2 curvature zero crossings per body: wavelength 0.67 against 1.00
body lengths, the same 1.5x gap as the phase slope meter (0.62 against
0.95). the divergence is real, not a definition artifact.

levers tried after the PROP_LAG_SEG 2 tuning: prop tau 300..400 (0.98..
1.03), bend tau 180 (0.93), muscle tau 80 (0.91), receptor tau gradient
300/800, 500/900, 200/700 (1.47..2.27 and the traveling state lost).
the model wavelength floor is about 0.9 body lengths against the worm
0.60..0.67. registered open.

datasets are not in the repository (licence and size). download them from
the Open Worm Movement Database on zenodo (strain N2 and CB4856, adult,
on food, files *_features.hdf5) into data/external/yemini/, and
WT_NoStim.mat from the Kato 2015 osf project into data/external/kato2015/.
scripts: tools/yemini_compare.py, tools/kato_compare.py (need the h5py
venv, python3 -m venv ~/.venv_kato && pip install h5py).


note on the wavelength gate: the load range 0.65..1.5 body lengths comes
from wen 2012 and its upper half describes swimming, not crawling. the
measured worm reads 0.59..0.62, which is below our own 0.65 floor, so the
model passing the gate at 0.95 means little: the gate itself is off, the
comparison to the measured animals (0.95 against 0.59..0.62) is the
honest number.
