# errata

note: commit hashes named in this file refer to the development
history before the release history was collapsed into a single commit;
they are not resolvable in a fresh clone of this repository.


## v1.2, 2026-10-29, locomotion recalibration

v1.2 changes the default connectome and recalibrates the locomotion
constants. published numbers move for two reasons: the default dataset
is now varshney_full (279 neurons) instead of the builtin toy net, and
the constants changed (prop tau 600 to 350 ms, nmj 0.9 to 0.8, drag t
0.021 to 0.032, avb now gates the nmj output).

| metric | v1.0.1 (builtin) | v1.2 (varshney, ten seeds) |
|---|---|---|
| speed | 0.200 mm/s | 0.246 +/- 0.005 mm/s |
| bend amplitude | 2.13 1/mm | 2.71 +/- 0.02 1/mm |
| period | 1.18 s | 1.31 +/- 0.20 s |
| perimeter ratio | not reported | 0.12 +/- 0.05 |
| avb ablation speed ratio | 1.3 to 2.3x (faster) | 0.79 +/- 0.03x (slower) |

the ablation sign change is the headline: avb ablation now slows the
worm instead of speeding it up. the mechanism is a permissive gate on
motor output, recorded as h2.E post_hoc in docs/hypotheses.md. the
builtin toy net is still available when data/ is absent and is not
calibrated in v1.2.

## channel deltas at v1.2, run date 2026-10-30

| channel | v1.0.1 | v1.2 |
|---|---|---|
| null model speed ratio (shuffled over wt) | 1.27x | 2.27x |
| cross connectome varshney | 0.442 mm/s, perim 0.74 | 0.245 mm/s, perim 0.08 |
| mutant screen score | 5 matched, 5 mismatched | 1 matched, 1 partial, 8 mismatched |
| prediction score | 3 confirmed, 3 refuted, 1 unscorable | 2 confirmed, 4 refuted, 1 unscorable |

the p-005 flip and the achr arm divergence are new findings, not
corrections of arithmetic: the calibration changed the operating point
and two literature agreements from v1.0.1 do not survive. the old
outputs are archived in results/archive_v101/ for comparison.

## metric errata, 2026-10-30, closure campaign

three metrics changed definition and every published number built on
them needs a rerun before citing.

1. reversal episodes now require 0.1 mm of net backward displacement
   (both metric sites). the v1.2 tables above quote wall slide
   inflated counts (varshney 121.1 per 300 s); the corrected counts
   land with the p-002 rerun in results/p002_v12_floor.csv.
2. p-006 is scored as bend frequency from the deadband crossings
   against a control arm; the old extractor wrote a period labeled
   value with no control.
3. the perimeter target now holds on ten of ten seeds with the
   smooth touch drive (h-m7): mean 0.104 +/- 0.058, was 0.12 with
   nine of ten.
4. the reversal displacement floor reached the engine counter
   (src/metrics.c) on 2026-12-30; the two tool sites got it in
   d42a090. measured no-op on seeds 1 to 5 at 120 s, the counts 28,
   33, 25, 34, 21 are unchanged: the engine counter already required
   a 0.5 s episode, the wall slide rebuilds hit the tool sites only.
5. period metric resolved on 2026-12-30. the deadband crossing count
   on k_head read the second harmonic of the v2 wave: 0.435 s against
   the 1.09 s fundamental the arbiter reads from the full curvature
   field (0.92 hz, band 0.3..1.5 hz). k_head alone carries 2.09 hz as
   its largest peak, the body field carries it at one third the power
   of the 0.92 hz peak. tools/battery.py now takes the band
   limited periodogram peak, the same definition as
   tools/wave_arbiter.py: seed 1 120 s reads 0.98 s, full field 1.09 s,
   both inside the 0.7..1.5 s corridor. every published period number
   from the deadband metric is superseded.

# errata, v1.0.1

published 2026-10-28. this document lists every published number that
changed between v1.0.0 and v1.0.1 and the reason. numbers not listed
are unchanged.

## cause: noise_scale enabled

the membrane noise multiplier was zero in v1.0.0 (memset default,
never explicitly set). in v1.0.1 it is set to one, adding
NOISE_SD_MV (0.4 mv) per sqrt(dt) to each membrane potential. this
shifts the dynamics: the worm now responds to its random seed through
membrane noise in addition to the world rng.

| metric | v1.0.0 | v1.0.1 | shift | verdict unchanged |
|---|---|---|---|---|
| run speed (builtin, seed 1) | 0.200 mm/s | 0.200 mm/s | none | yes |
| bend amplitude | 2.13 1/mm | 2.13 1/mm | none | yes |
| period | 1.18 s | 1.18 s | none | yes |
| tail curl | 0.00 1/mm | 0.00 1/mm | none | yes |
| validation table | 5 match | 5 match | none | yes |

## cause: frequency metric minimum window

the bend frequency metric now requires a crawl window of at least
1.0 s. windows shorter than this report zero frequency. this fixes
the p-006 unscorable verdict: the metric was counting noise
crossings in windows too short for a complete undulation cycle.

| metric | v1.0.0 | v1.0.1 | change |
|---|---|---|---|
| bend_frequency_hz (minimum window) | not enforced | >= 1.0 s | metric fix |
| petri-p-006 | unscorable | rescoring pending | metric fix |

## cause: data path consolidation

the connectome datasets moved from the repository root to data/.
all commands in readme and ci.yml updated.

| path | v1.0.0 | v1.0.1 |
|---|---|---|
| varshney_full.csv | ./varshney_full.csv | data/varshney_full.csv |
| herm_302.csv | ./herm_302.csv | data/herm_302.csv |
| cook2019_male.csv | ./cook2019_male.csv | data/cook2019_male.csv |
| witvliet_adult.csv | ./witvliet_adult.csv | data/witvliet_adult.csv |

## unchanged numbers

the following published numbers did not shift between v1.0.0 and
v1.0.1:
- cross connectome benchmark (4 reconstructions, net mm per 300 s)
- causal atlas (122 reconstruction-sensitive neurons)
- null model verdict (shuffled crawls 1.31x faster, chemotaxis dies)
- robustness ensemble (4 of 8 constants fragile)
- prediction registry (5 confirmed, 3 refuted, 1 unscorable, 1 pending)
- surgery demo (0.181 / 0.270 / 0.156 / 0.188)
- optogenetics 3 protocols (coherent tone layer divergence)
6. speed metric, corrected twice on 2026-12-30. mean |vel| counts a
   standing oscillation as crawl; the meter added is the median 10 s
   window chord (net_speed_mm_s) and the corridor is read on it. a
   first figure of 0.040 mm/s for v1.2 was a whole run chord that
   averages opposite runs across reversals; the window chord gives
   0.226 against mean |vel| 0.251, the v1.2 pass stands (release
   erratum 5). v2 window chord: 0.245 at 120 s seed 1, 0.105 +/- 0.004
   over 300 s.
7. the period band was capped at 0.30..1.5 hz in both the arbiter and
   the battery metric, and the calibration sweeps of 2026-12-30 (gain
   12..32, kappa 20..50) were read at the subharmonic: the body field
   peaks at 2.28 hz at those constants and the tools reported 0.75 hz.
   the arbiter band is now 0.20..3.5 hz and the battery takes the
   period, node and traveling fraction from the arbiter on the loop
   debug build. re-measured, the h-v13.28 baseline reads f 1.91 hz,
   T 0.52 s, node 0.47, traveling 57 percent; the true v2 gait is
   about 2 hz, above the 0.7..1.5 s corridor. the calibration points
   from that sweep set are withdrawn.
8. gait estimator sensitivity, 2026-12-30. the arbiter frequency is the
   median of 10 s window periodograms and the battery reads the period
   from it. on the v1.2 signal the window median reads 1.76 hz while the
   global field periodogram peaks at 1.28 hz (90 percent of the power):
   the window median is biased on window to window nonstationary data.
   the record configuration reads window median 2.00 hz, global peak
   3.04 hz with a subdominant 1.0 hz, a nonstationary mix. node ratio
   0.55 and traveling 90 percent at 120 s seed 1 hold; the frequency
   number is estimator dependent. node and traveling were validated on
   synthetic stationary waves only, real signal validation is open.
9. snapshot aliasing, 2026-12-30. the arbiter snapshots are 0.25 s
   apart, nyquist 2 hz. the 1.07 hz gait line and its 2.93 hz alias
   carry equal power, and the window argmax flipped between 1.07 and
   2.93 hz across seeds (period 0.93 s against 0.34 s). the arbiter
   band is capped at 1.9 hz and the battery period now comes from the
   10 hz csv periodogram of the head curvature: 1.07 hz, 0.934 s,
   clean on seeds 1 and 3 and on both k_head and curv_inv_mm.

10. ablation name resolution, 2026-12-31. --ablate resolved a name by
    exact match then by prefix, first hit only: AVB ablated just AVBL
    (the right partner stayed alive) and a name from the other naming
    scheme was a silent no-op (varshney writes DA1, herm_302 writes
    DA01; --ablate DA1 on herm printed not found and did nothing,
    --ablate VA1 hit VA10..VA12 by prefix). the atlas table of 122
    reconstruction sensitive neurons: 97 of 122 rows show ratio 1.00 on
    the side where the name did not resolve, so those rows are no-ops,
    and the motor neuron agreement headline has to be re-read. fix: exact
    or zero insensitive match (DA1 == DA01), a letters only class prefix
    ablates every matching neuron and an unknown name exits nonzero. a
    gate in tests/run_tests.sh covers all three. the avb ablation arm of
    the battery is re-measured: 0.076 +/- 0.001x against 0.162 with the
    single partner, all five corridors hold.
