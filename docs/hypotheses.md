# registered hypotheses, v1.2 experiment, 2026-10-29

note: commit hashes named in this file refer to the development
history before the release history was collapsed into a single commit;
they are not resolvable in a fresh clone of this repository.


registered BEFORE any code change. each carries success criterion and
falsification. post-hoc explanations are labeled post_hoc.

## phase 1, cheap fixes

h1.1 rim_hugging: wall force perturbation plus stochastic escape drives
perim below 0.30 on all ten dev seeds. falsification: any seed above
0.30 after the sweep.

h1.2 speed: raising DRAG_RATIO from 20 to 28-32 brings run speed to
0.15-0.30 mm/s without breaking curvature or reversal frequency.
falsification: speed drops but curvature or reversals regress.

h1.3 constants: a plateau set exists with behavior_change under 0.05
at plus minus ten percent on all eight constants. falsification: no
plateau in the searched grid.

h1.4 habituation: stsp depression tuning yields declining response to
repeated nose touch. falsification: direction stays rising.

## phase 2, ablation experiment (the architectural bet)

literature: fouad 2018 elife (command neurons pace the rhythm), gray
2005 pnas (ava avb antagonism), korta 2007 (proprioceptive stretch
reflex carries the wave once initiated).

h2.A phasic_initiator: avb emits periodic bursts triggering wave onset
in motor pools. ablate avb, no trigger, gait slows, ratio below 1.0.
falsification: avb ablation still speeds up. status: untested.

h2.B pacemaker_in_loop: avb sets wave frequency via coupling into the
reflex loop. ablate, frequency collapses, slows. falsification:
frequency unchanged after ablation. status: untested.

h2.C gain_modulator_in_loop: avb modulates stretch reflex gain through
recurrent coupling. ablate, gain drops, slows. prior partial result:
perim 0.94 to 0.56, ratio still above 1.0. falsification: ratio stays
at or above 1.0. status: partially implemented, completion pending.

h2.D antagonistic_pushpull: ava avb form a push pull pair inside the
loop. removing one unbalances toward the other, forward slows.
falsification: removal does not bias direction. status: untested.

## phase 3, neural signature

h3.A metric_wrong: alternative metrics (temporal, spatial, functional
connectivity) may reveal a signature the gcamp comparison missed.
falsification: all alternatives null.

h3.B data_short: 600 s x 50 seeds may expose what 300 s x 10 hides.
falsification: longer data still null.

h3.C genuine_absence: the model produces behavior via a different
route than life, no single neuron signature exists by construction.
falsification: a signature appears under h3.A or h3.B.

## results, 2026-10-29, filled after the battery

h1.1 rim_hugging: REFUTED as stated. mean perimeter ratio 0.12, nine
of ten seeds below 0.30, s5 at 0.31. mechanism found (sustained
anterior and posterior touch drive), but the all-ten criterion failed
by one seed. see the notebook entry for the sharp mec_g transition.

h1.2 speed: REFUTED as stated. drag ratio 20 to 28 was not the lever;
raising drag ratio broke the wave. speed landed instead via drag t,
nmj gain and the avb motor gate. the target was met, the stated
mechanism was wrong. post_hoc.

h2.A phasic_initiator: not supported. avb ablation now slows the worm
but without any periodic burst trigger; the effect is a permissive
gate on motor output, not wave onset.

h2.B pacemaker_in_loop: falsified. after ablation the undulation does
not collapse, earlier probes showed it can even speed up. avb does not
set the wave frequency.

h2.C gain_modulator_in_loop: falsified as a robust mechanism. the
reflex gain version was implemented and gave a sign that flipped with
the operating point (ratio 0.46x at one setting, 2.3x at another).
not monotonic, therefore not usable as a phenotype.

h2.E post_hoc gating: CONFIRMED. avb gates the nmj output, smoothed
over 2 s. ablation removes drive and can only slow the worm. ten of
ten seeds, ratio 0.79 +/- 0.03x. registered after the mechanism was
found, so it is post_hoc and does not retroactively support h2.A-D.

h1.3 constants: NOT ACHIEVED as stated. the scan (three seeds, 120 s,
plus minus ten percent on ten constants) gives behavior_change under
0.05 for one of twenty perturbations, prop back weight at 0.9x
(0.042). the worst is avb bias at 0.9x (3.07, period 5.6 s), then prop
self weight (0.85 and 1.63), bend gain at 0.9x (1.26) and the avb gate
floor (1.16). the failure is structural, not a tuning miss: the period
scales with the constants that set the loop time scale, so a ten
percent constant shift moves the period about ten percent by
construction. the speed and amplitude are far more stable (amplitude
within 16 percent across the whole scan). the 0.05 criterion conflates
fragility with a definitional response of a limit cycle's period.
recorded as a result, not worked around.

h1.4 habituation: NOT CONFIRMED. protocol: tap every 30 s for 600 s,
five held-out seeds (101..105), control arms without tap, response is
seconds of backward velocity in the 10 s window after each tap onset.
the tapped arm is flat: late minus early 4.55 minus 4.23 s, delta
+0.32 +/- 1.86 (n 5, two seeds decline, three rise). the no tap
control rises +1.65 +/- 1.47, so the v1.2 worm generally reverses more
late in a run and the tap does not add a declining or rising component
on top. neither habituation nor the v1.0.1 sensitization reproduces at
this protocol. power caveat: n 5 with a 1.86 s ci cannot resolve a
small decline; the falsification bar of the registry is met in the
weak sense only. hypothesis for the null: the stsp depression sits on
sensory synapses, but the behavioral reversal readout is saturated by
the high baseline reversal rate (121 episodes per 300 s, see the
defect register).

h3.A/B/C: see the neural signature note in the notebook.

## neural signature results, 2026-10-29

h3.A metric_wrong: a temporal alternative was run, pearson r between
command neuron activity and head curvature, ten seeds, 300 s. at the
shipped constants avb tracks k_head at r +0.853 +/- 0.019 and ava at
-0.665 +/- 0.019, stable across seeds. that looks like a signature.
control: set cmd prop gain to zero, which removes the curvature input
wired into avb and ava. avb collapses to -0.01, -0.01, +0.00 on seeds
1, 4, 7; ava to +0.11..+0.29; aib and aiy stay near zero.
the control was rerun at the committed constants after a harness
leak, the numbers above are the committed configuration. the
correlation was the imposed input, not an emergent property of the
connectome. h3.A: no emergent temporal signature.

h3.B data_short: not run at 600 s x 50. the null above is already
stable (95 percent ci +/- 0.02 across ten seeds), so more data is
unlikely to overturn a zero that is zero to three decimals. recorded
as a resource bound, not a claim of exhaustiveness.

h3.C genuine_absence: supported. four independent probes now agree:
adaptation current does not change the cruise, command proprioception
does not drive the wave, avb ablation does not kill the rhythm, and
the only apparent temporal signature traces to a model input. the
gait is motor autonomous and the command layer gates it. this is the
standing conclusion of the v1.2 experiment.

## campaign hypotheses, registered 2026-10-30 before any code change

h-m1 extractor: fixing the p-006 extractor (metric is bend frequency
from the deadband crossings of the ava cut arm against its control)
yields a scorable verdict. falsification: the value still has no
usable control arm.

h-m2 reversal metric: counting only episodes with at least 0.1 mm net
backward displacement removes the wall slide artifacts and lowers the
varshney reversal count toward the literature order (units per
minute). falsification: the count stays above 20 per 300 s.

h-m3 wavelength: the head to tail lag metric degenerates at v1.2
because the probe separation assumed the v1.0.1 wave. recomputing the
lag at the v1.2 wavelength (0.6 to 0.9 body length) restores nonzero
wavelengths. falsification: still 0.00 on every connectome.

h-m4 exocytosis: mapping unc-13, unc-18, unc-64, unc-10 to half
effective transmission at the neuromuscular junction (coarse richmond
1999) slows the crawl to at most 0.8 of wild type. falsification:
ratio stays above 0.9.

h-m5 achr: unc-29, unc-38, unc-63 are nicotinic receptor subunits on
the body wall muscle (lewis 1980, levamisole receptor), so the honest
lever is half muscle response (nmj gain scale 0.5), not half motor
output weights. prediction: the arms slow to 0.5 to 0.8, direction
match. falsification: they speed up or sit at 1.0.

h-m6 p-005: the no food speedup dies because the avb motor gate
absorbs the serotonin gain change. test: log serotonin and the gate
along a food and no food pair; if the gate term moves opposite to the
serotonin term by the same fraction, the hypothesis holds and the fix
is to let serotonin act on the gate as well. falsification: serotonin
is flat or the gate does not move.

h-m7 smooth touch: replacing the step touch drive with receptor
kinetics (rise under press, decay after) widens the escape basin:
s5 perimeter drops below 0.30 and the mec_g transition softens.
falsification: s5 stays at or above 0.31 or the battery amplitude
falls under 2.0.

h-m8 habituation protocol: at 10 s inter tap interval (inside the
stsp recovery range) the per tap response declines across the train
on most of ten seeds. falsification: flat or rising again.

h-m9 population signature: the v1.2 neural state space has a low
dimensional rotating trajectory with a participation ratio near the
kato 2015 four dimensions. falsification: the participation ratio
exceeds 10 or the trajectory does not rotate.

h-m10 robustness criterion: scoring each constant against its
predicted first order response (time scales move the period
proportionally, drag moves speed inversely) reclassifies most of the
scan as first order; true fragility remains only where the measured
change exceeds the linear prediction by more than 50 percent.
falsification: more than half the perturbations stay above the bar.

## wave structure finding, 2026-10-30, mid campaign

h-m3 FALSIFIED and upgraded to a structural finding. the head tail
lag metric does not degenerate from a broken probe: the debug build
profile (t 118000 to 119250, seed 1) shows the whole body flipping
curvature sign in unison, a global standing mode with period about
1 to 1.5 s and no traveling wave. the v1.0.1 gait traveled
(wavelength 0.84 body lengths); the v1.2 recalibration replaced it.
the battery metrics do not distinguish standing from traveling, so
the regression passed silently. the two point correlation reads 0.95
in phase at 0.5 mm separation on every seed tested.

h-m3b wave restoration: the traveling wave lives where the backward
proprioceptive coupling dominates the local reflex. sweep
prop_back_weight up and prop_self_weight down around the v1.2 base,
gate on both the battery ranges and a nonzero head to tail lag
(wavelength above 0.3 body lengths, computed as wave speed times
period, correcting the units bug in the old metric which divided).
falsification: no point in the sweep keeps the battery inside the
targets with a traveling wave, in which case the standing mode is the
honest v1.2 phenotype and the wave restoration becomes the v1.3
structural program.

## h-m3b outcome, 2026-10-30

FALSIFIED as a single constant problem and REFRAMED. bisect from the
exact v1.0.1 constants on the v1.2 code shows the wave does not
return even with the old constants (gate off, mec_g zero): the mode
selection is basin sensitive, the code deltas of v1.2 move the seed 1
trajectory into the standing basin of the same multistable dynamics.
the v1.0.1 build at the same constants shows partial posterior
progression of the curvature maximum (6 of 11 steps advance, the
established two point metric reads 0.84 body lengths); the v1.2 build
shows a pinned maximum (0 to 4 of 11). finding: v1.2 is a standing
mode, v1.0.1 was partly traveling, and the difference is basin
selection, not one broken constant. consequences: the wavelength
metric was reporting real physics, the battery cannot distinguish
standing from traveling, and every v1.2 channel number describes a
different gait than v1.0.1. the fine basin search for a traveling
mode inside the battery ranges is the v1.3 structural program. the
standing mode is not hidden: this entry, the defects register and the
readme carry it.

## campaign results, 2026-10-30, first batch

h-m1 CONFIRMED: the fixed extractor scores p-006. verdict: REFUTED
0/10, ava cut collapses the bend frequency (median 0.77 to 0.16 hz),
the opposite of the registered prediction. the extractor bug is
closed, the prediction has its reading.

h-m4 CONFIRMED weakly: the exocytosis arms slow to 0.89x (bar: below
0.9). direction holds, magnitude milder than the 0.5 to 0.8
prediction. the stsp only knob was indeed dead; the junction term
carries the phenotype.

h-m5 FALSIFIED: the muscle response lever does not fix the achr arm.
unc-29, unc-38 and unc-63 speed the crawl to 1.15x (was 1.61x with
the wrong lever). the divergence is real and not a muscle side
artifact. hypothesis for the remainder: any drive reduction in the
v1.2 standing mode regime speeds the crawl, the same operating point
release that flipped the avb sign. the wave restoration (h-m3b) is
the root program; the achr arm follows it.

h-m2, h-m6 through h-m10: pending, the runs are scoped in the plan.

h-m9 result, 2026-10-30: the v1.2 state space is low dimensional
(participation ratio 1.83, three dimensions carry 90 percent of the
variance) but one mode carries 73 percent, unlike the kato 2015 four
dimension rotation. reading: the population signature exists and it
is the gait itself, the global motor oscillation. this upgrades the
signature answer: no single neuron signature (h3.A), but a strong
population level one, dominated by the behavior. falsification clause
(pr above 10) did not fire; the rotation clause is untested and
marked as such.

## campaign results, 2026-10-30, second batch

h-m10 PARTIALLY CONFIRMED: normalizing against the predicted first
order response reclassifies prop tau and drag t as first order (excess
0.01 to 0.05, four perturbations) and prop back weight 0.9x passes.
the honest robustness count moves from 1/20 to 5/20. the gain
constants stay fragile (avb bias excess 3.07, prop self weight 1.63,
bend gain 1.26): the ridge is real, it lives in the gains, not in the
time scales.

h-m6 PARTIALLY CONFIRMED: without food serotonin drops to zero (0.401
to 0.000, ten pairs) and the junction gain would rise 1.64x, but avb
activity drops with it and the gate loses 0.89x. the product predicts
1.46x drive and the speed stays at 0.95x. the gate absorbs a piece,
the rest is the standing mode: extra drive does not convert into
thrust. the p-005 flip is a standing mode symptom and follows the
wave restoration program.

h-m7 CONFIRMED: the smooth touch drive (rise 150 ms under press,
decay 800 ms after release, sim_step receptor kinetics) keeps the
battery intact and closes the perimeter gap. ten seeds, 300 s:
perimeter 10/10 under the target, mean 0.104 +/- 0.058 (s5 was
0.31), speed 0.246 +/- 0.004, amplitude 2.709 +/- 0.017, period
1.275 +/- 0.148. the avb ablation still slows (0.82x, 0.80x on
seeds 1 and 5). make test green.

h-m8 result, 2026-10-30: NOT CONFIRMED at 10 s inter tap interval
either. ten pairs, 600 s, 59 taps, response is backward seconds in
the 5 s window after each onset. tap arm late minus early: -0.148 +/-
0.676 (6 of 10 decline, not significant), control +0.152 +/- 0.590,
difference -0.300 within noise. the behavioral reversal channel does
not express stsp depression at any tested protocol (30 s and 10 s
isi, 120 s and 600 s trains, n 5 and n 10). closed as an honest
absence with the saturation hypothesis: the baseline reversal rate
dominates the readout at v1.2.

## campaign summary, 2026-10-30

confirmed: h-m1 (p-006 scored), h-m4 weak (exocytosis 0.89x), h-m7
(perimeter 10/10 with the smooth touch), h-m9 partial (population
signature is the gait). partially: h-m10 (5/20 normalized), h-m6
(p-005 diagnosis). falsified: h-m3, h-m3b (standing mode, basin
selection), h-m5 (achr lever), h-m8 (habituation absent). still open:
the wave restoration program (carries achr and p-005), the p-002
rescoring with the displacement floor, the errata for the metric
changes.

## campaign final, 2026-10-30

h-m3b fine search: FALSIFIED within single axis perturbations. twelve
points at plus minus 3 percent around the v1.2 base (nmj, drag t,
prop gain, bend gain, prop tau) all stay in the standing basin, the
best progression is 5 of 11 steps (drag t 0.031, bend gain 7.8). the
traveling wave cannot be recovered by nudging one constant; the v1.3
program needs a mechanism (a coupling or boundary change registered
with its own literature anchor).

p-002 with the displacement floor: REFUTED 5/10, rim cut median 54
episodes against control 46 on the held-out seeds. the corrected
counts are an order of magnitude saner than the wall slide inflated
121 per 300 s, and the verdict does not change.

closure statement: every registered hole now has either a fix
(p-006 extractor, reversal metric, exocytosis lever, perimeter on
ten seeds, config guard), a measured verdict (p-006 refuted, p-002
refuted, h-m5 h-m8 falsified, h-m10 h-m6 h-m9 partial), or a
registered program (wave restoration). the standing mode is the one
open structural fact and it is documented everywhere the numbers are
cited.

## v1.3 first probes, 2026-10-31

two more axes falsified for the wave restoration.

1. body relaxation: tau bend 110 ms and muscle tau 90 ms (the v1.0.1
   values) do not restore progression on the v1.2 base (3 of 11 at
   best, mode cycling between two pinned extrema). the wave killer is
   not the body time scales.

2. physiological initiation: a start bend of 1.0 1/mm at 0.8 body
   length wavelength (korta 2007 says the reflex carries the wave
   once initiated) does not hold. seed 1 and seed 5 show mixed
   phases, roaming stretches interleaved with pinned stretches, and
   the battery drifts out of range (speed 0.37 to 0.41). the v1.2
   dynamics accept initiation but do not sustain the traveling mode.

standing assessment after ten probes: the standing mode is not an
initiation artifact and not a single constant. the difference between
the v1.0.1 and v1.2 attractors is in the sensorimotor coupling
structure itself, and the honest v1.3 program is a coupling redesign
registered against wen 2012 and korta 2007 before any further code.

## v1.3 program registration, 2026-10-31

the wave restoration plan is registered in docs/plan_v13.md before
any code. hypotheses h-v13.0 through h-v13.8 carry falsification
bars there: h-v13.0 bisect repair (the h-m3b bisect constants no-op
every code delta, so its conclusion is logically incomplete),
h-v13.1 wen direction flip (b class reads the anterior neighbor,
coupling span 0.2 L, feedback delay tau_c approx 80 ms), h-v13.2
boyle rostrocaudal gain gradient with the posterior field kept,
h-v13.3 phase budget (wavelength 0.65 to 1.5 L), h-v13.4 command
layer in loop, h-v13.5 achr and p-005 riders follow the gait,
h-v13.6 tap depression lever, h-v13.7 robustness recalibration,
h-v13.8 fallback drag anisotropy axis. literature anchors
quantified: wen 2012 neuron 76:750 (l approx 200 um, tau_c approx
80 ms, wavelength 0.65 to 1.5 L, vab-7 direction specificity),
boyle berri cohen 2012 front comput neurosci 6:28 (gain gradient
G = (0.224 + 0.056 n)/N_out, muscle tau 100 ms, gait switched by
drag anisotropy alone, K 1.5 water to 40 agar), korta 2007
(wavelength 0.8 L). wen and boyle disagree on the receptive field
direction of the b class; both are registered as the e1 and e2
fork, the arbiter decides.

## h-v13.0 outcome, 2026-11-05

withdrawn, the bisect conclusion does not hold. three findings.

1. connectome confound. v1.0.1 defaults to the builtin network, v1.2
   defaults to varshney_full through the main.c probe, and the v1.0.1
   parser cannot read the shipped data/varshney_full.csv at all
   ("cannot parse varshney_full"). the h-m3b bisect varied constants
   but never the connectome, so its two arms were not the same animal.

2. the arbiter was not a traveling detector. on synthetic profiles
   the extremum advance count reads forward 21 backward 18 of 39
   steps for a pure traveling wave (lambda 1.2 body, 0.76 hz) and
   forward 15 backward 20 for the pure standing wave. no
   discrimination. the 6 of 11 against 0 to 4 of 11 contrast in
   h-m3b was metric noise.

3. validated replacement and measurement. tools/wave_arbiter.py,
   complex demodulation at the gait frequency over 10 s windows, node
   ratio of the amplitude envelope plus phase slope residual. the
   selftest separates synthetic traveling (node 0.94, residual 0.03)
   from standing (node 0.05, residual 1.63) at lambda 0.8 and 1.2
   body, 0.76 and 1.0 hz. full 300 s runs, 3 seeds, 57 windows per
   run: v1.2 varshney node median 0.15 (range 0.01..0.20), v1.2
   builtin 0.02 (0.00..0.04), v1.0.1 builtin 0.03 (0.00..0.05).
   traveling windows 0 percent in every condition.

reading: no condition sustains a traveling wave. varshney carries a
weak traveling component, about 18 percent of the standing amplitude
at node 0.15, builtin 2 to 3 percent. the wave was not lost between
v1.0.1 and v1.2; it was never established on builtin. the v1.3
target is restated: raise the node ratio above 0.35, a majority
traveling superposition, inside the battery corridors. the bisect
question is closed. e1 and e2 proceed against the validated gate.

## v1.3 session a results, 2026-11-05

all registered structural levers tested against the validated arbiter,
3 seeds, 120 s, node ratio median (baseline varshney 0.13..0.15):

- e8 falsified: drag anisotropy 1.5, 10, 20, 40 gives node 0.20,
  0.09, 0.14, 0.13. no point crosses the 0.35 target. the mechanics
  axis is closed.
- e1 falsified at the two tested points: b class reads anterior at
  lag 5, node 0.06 with tau 350 and 0.01 with tau 100, both below the
  baseline. lag 4 and lag 6 were not run; the wen direction fails at
  the coupling length wen reports (200 um, 5 segments) at both ends of
  the feedback time constant range.
- e2 falsified: rostrocaudal gain gradient with the posterior field
  kept, node 0.06.
- h-v13.9 registered and falsified in the same session: posterior
  half body receptive field, boyle's field span, node 0.09.
- global synchronizer probes: avb gate off node 0.18 (best result of
  the session), modulator freeze 0.12, bend gain 2 and 4 collapse the
  node ratio to 0.00, bend 16 gives 0.12. none restores the wave.

reading: no registered lever raises the node ratio above 0.20, and
the best points (gate off, drag 1.5) are still minority traveling
components. the standing mode is robust to coupling direction,
receptive field span, gain gradient, body stiffness, modulators and
the avb gate. three independent sign conventions of the reflex loop
all settle into the same in phase attractor. the remaining registered
axis is a deeper motor pathway redesign, separate b, d and a muscle
channels with their own kinetics, which is a scope decision for the
author, not a parameter.

## h-v13.10 motor pathway channels, registered 2026-11-05

motivation: every coupling and mechanics lever failed and three sign
conventions of the reflex settle into the same in-phase attractor. the
current muscle stage collapses b, d and a class outputs into one first
order drive per side (body_step, a single MUSCLE_TAU_MS for all
classes), so the inhibitory d class can only scale the excitatory
drive, not shift its phase.

hypothesis: separate channels with distinct kinetics, b fast (tau 100
ms, boyle muscle lag), a slower (250 ms, assumption), d inhibitory
slower (300 ms, assumption, gabaergic), combined as clamp(b + a - d)
before the cuticle spring, create a phase lag between excitation and
inhibition that breaks the in-phase attractor and sustains a
traveling wave.

prediction: node ratio above 0.35 on 3 of 3 seeds, 3 seeds, 120 s;
period inside 0.7..1.5 s; amplitude at or above 2.0 1/mm; avb ablation
still slows the worm. falsification: node ratio at or below 0.20, the
best lever baseline, on all seeds; or a wave appears but the battery
corridors break irreparably.

anchors: boyle 2012 muscle tau 100 ms first order; d class gabaergic
inhibition of body wall muscle [mcintire 1993]. the separate a and d
time constants are an assumption, marked as such.

status: registered before code, 2026-11-05.

## h-v13.10 outcome, 2026-11-05

falsified. three separate muscle channels, b tau 100 ms, a tau 250 ms,
d inhibitory tau 300 ms, subtractive combination clamp(b + a - d),
3 seeds, 120 s: node ratio medians 0.10, 0.08, 0.07, below the 0.13
to 0.15 baseline. the in-phase attractor is not an artifact of the
single muscle time constant. the result deepens the standing mode
instead.

## h-v13.11 receptor time constant gradient, registered 2026-11-05

motivation: every lever so far preserves one property, all segments
share the same receptor time constant. a uniform chain of identical
lagged reflex units has no phase gradient and its generic attractor is
in phase. boyle's gain gradient tested gain, not timing.

hypothesis: a linear rostrocaudal gradient of the receptor time
constant, 100 ms at the head to 600 ms at the tail, mean 350 ms,
introduces a phase gradient along the body and sustains a wave
traveling head to tail once the chain is excited.

prediction: node ratio above 0.35 on 3 of 3 seeds, 3 seeds, 120 s;
period inside 0.7..1.5 s; amplitude at or above 2.0 1/mm. falsification:
node ratio at or below 0.20 on all seeds.

anchor: the wave is initiated at the head and propagates posteriorly
through proprioceptive coupling [wen 2012]; a gradient of the receptor
lag is an assumption, marked as such.

status: registered before code, 2026-11-05.

## h-v13.11 outcome, 2026-11-05

partial, neither confirmed nor falsified. the linear receptor lag
gradient 100..600 ms, mean 350 ms, changes the qualitative signature:
phase slope -0.17 to -0.18 rad/segment, stable across 3 seeds and all
windows, implied wavelength 1.47..1.53 body lengths, inside the wen
2012 water range. node ratio medians 0.16, 0.16, 0.15, marginally
above the 0.13..0.15 baseline and far below the 0.35 target. reading:
the timing gradient is the first lever that produces a coherent phase
ramp and a physiologically plausible wavelength, so the mechanism is
in the right family, but the traveling amplitude stays a minority.
the gain, and not the existence, of the gradient is the open question.

## h-v13.12 gradient dose response, registered 2026-11-05

hypothesis: the traveling fraction grows monotonically with the
steepness of the receptor lag gradient. three registered points,
100..600 ms (mean 350), 50..900 ms (mean 475), 25..1200 ms (mean
612), same posterior b field, same uniform gains, 3 seeds, 120 s.

prediction: node ratio increases with steepness and the steepest point
crosses 0.35; phase slope stays negative and the implied wavelength
stays inside 0.65..1.5 body lengths. falsification: no monotone
increase, or the steepest point at or below 0.25 node ratio.

anchor: wave speed and wavelength change with the coupling delay in
the wen 2012 model and with viscosity in boyle 2012; the gradient is
the assumption under test.

status: registered before code, 2026-11-05.

## h-v13.12 outcome, 2026-11-05

falsified. node ratio decreases with gradient steepness: 0.16 at
100..600 ms, 0.09 at 50..900, 0.07 at 25..1200. the phase slope stays
-0.19 rad/segment and the wavelength 1.35..1.5 body lengths at every
point, so the spatial wave number is set by the reflex and mechanics,
not by the imposed gradient. the gradient tilts the phase but reduces
the traveling amplitude when steepened.

## h-v13.13 boundary reflection, registered 2026-11-05

motivation: the ends are pinned by BOUNDARY_DAMP, a strong local
relaxation of the curvature at the first and last segments. a pinned
end reflects a traveling component and a chain with two reflectors
settles into a standing mode with nodes at the ends, which is what
every probe measures. the boundary term has never been varied.

hypothesis: relaxing the end damping, from the committed value to 10
percent and to zero, lets the traveling component leave the body
instead of reflecting, raising the node ratio above 0.25 on the
baseline gait, with the same 3 seed, 120 s protocol.

prediction: node ratio increases monotonically as end damping falls
and the relaxed point exceeds 0.25; phase slope stays stable.
falsification: node ratio at or below 0.20 at both relaxed points, or
the body curls statically with zero damping and the run is unscorable.

anchor: reflections at fixed boundaries are the standard mechanism
that turns traveling waves into standing waves; the boundary term is
an assumption of the body model, marked as such.

status: registered before code, 2026-11-05.

## h-v13.13 outcome, 2026-11-05

partial, not robust. relaxed end damping 0.3 gives node medians 0.23,
0.09, 0.23 with individual windows up to 0.33; zero damping gives
0.12, 0.07, 0.04 with windows up to 0.28. the monotone increase is
absent and seed 5 does not reproduce the relaxed point. reading: the
reflecting ends contribute but do not control the standing mode; near
the relaxed setting some windows approach the 0.35 target, which makes
the boundary a candidate to combine, not a lever on its own.

## h-v13.14 combination of the two partial effects, registered 2026-11-05

hypothesis: the receptor lag gradient (100..600 ms), which supplies a
coherent phase ramp, and the relaxed end damping (0.3), which lets
part of that ramp leave the body, act on different stages and combine
additively. the combination raises the node ratio above 0.35 on 3 of
3 seeds at 120 s, with the phase slope negative and the wavelength
inside 0.65..1.5 body lengths.

prediction: node ratio above 0.35 on all 3 seeds; battery range check
follows only if the wave gate passes. falsification: node ratio at or
below 0.25 on any seed, which means the effects do not combine and
the program stops at the exploratory boundary.

anchor: the two mechanisms are registered separately (h-v13.11 and
h-v13.13) and act at different stages, receptor timing and body
boundary; the additivity is the assumption under test.

status: registered before code, 2026-11-05.

## h-v13.14 outcome, 2026-11-05

falsified. the receptor lag gradient plus relaxed end damping gives
node medians 0.19, 0.20, 0.19 with the phase slope -0.195 rad/segment
and wavelength 1.34 body lengths, stable across seeds. the traveling
component does not combine past 0.20, the same ceiling as the best
independent levers (drag 1.5 and avb gate off). the program stops at
the exploratory boundary: three independent mechanisms reach about
0.20 and none crosses 0.35.

session summary, 2026-11-05, motor pathway redesign branch: h-v13.10
three channels falsified, node 0.07..0.10; h-v13.11 receptor lag
gradient partial, coherent phase ramp with physiological wavelength
but node 0.15..0.16; h-v13.12 dose response falsified, steeper
gradient lowers the amplitude; h-v13.13 boundary relaxation partial,
single windows 0.33, medians unstable; h-v13.14 combination
falsified, node 0.19..0.20. no configuration produces a majority
traveling superposition. the standing component is not controlled by
muscle channel kinetics, phase gradient, boundary reflection, drag,
body stiffness, modulators or the avb gate.

## h-v13.15 muscle force gradient, registered 2026-11-05

motivation: every lever so far acts on the input side, receptor timing,
receptive field, coupling gains, muscle channel kinetics, or on the
boundary. the body output is symmetric: every segment converts the
same muscle imbalance into the same bend with the same gain. boyle
2012 has a posteriorly decaying muscle force, F_max from 0.70 at the
head to 0.28 at the tail, and this output asymmetry has never been
implemented here.

hypothesis: a linear muscle force scale 0.70..0.28 along the body,
normalized to unit mean so the total drive is unchanged, breaks the
head tail symmetry at the output stage and selects a preferred
direction for the reflex chain, raising the node ratio above 0.35 on
3 of 3 seeds at 120 s.

prediction: node ratio above 0.35 on all 3 seeds, phase slope
negative, wavelength inside 0.65..1.5 body lengths. falsification:
node ratio at or below 0.20 on any seed, which closes the output
asymmetry axis.

anchor: boyle berri cohen 2012, muscle force F_max = 0.70 - 0.42
(m-1)/M, posterior decay. the normalization to unit mean is an
assumption so that only the gradient, not the overall force, is under
test.

status: registered before code, 2026-11-05.

## h-v13.15 outcome, 2026-11-05

falsified. the muscle force gradient 0.70..0.28, normalized to unit
mean, gives node medians 0.01, 0.00, 0.01, far below the baseline.
output side asymmetry deepens the standing mode, it does not select a
direction. the output asymmetry axis is closed.

## h-v13.16 directed b to b proprioceptive coupling, registered 2026-11-05

motivation: the model carries the wave mechanically. each motor neuron
drives its own muscle segment and the body couples the segments, a
symmetric dissipative link whose generic attractor is in phase. wen
2012 describes the wave as a directed chain inside the motor neurons:
posterior b cells are activated by bending of the anterior region
about 200 um away, with an effective delay of about 80 ms, and b
inactivation abolishes propagation. the current code has no directed
b to b coupling; proprioception only feeds each cell from the bend
field.

hypothesis: adding a directed excitatory coupling from the b cell at
segment s to the b cell of the same class at segment s minus 5
(anterior), gain comparable to the reflex current, produces the
sequential activation chain and raises the node ratio above 0.35 on
3 of 3 seeds at 120 s.

prediction: node ratio above 0.35 on all 3 seeds, phase slope
negative (head to tail), wavelength inside 0.65..1.5 body lengths;
b inactivation still abolishes propagation. falsification: node ratio
at or below 0.20 on any seed, which closes the directed neural chain
axis in this architecture.

anchor: wen 2012, b type proprioceptive coupling, posterior activity
requires anterior bending over about 200 um, effective delay about
80 ms; the coupling gain and the exact pre synaptic filter are
assumptions, marked as such.

status: registered before code, 2026-11-05.

## h-v13.16 outcome, 2026-11-05

falsified. directed excitatory coupling from the b cell 5 segments
anterior, gain 30, gives node medians 0.07, 0.08, 0.02, below the
baseline. the directed chain does not carry a wave in this
architecture either.

branch summary, 2026-11-05: seven registered probes since the author
approved the redesign (h-v13.10 through h-v13.16, plus the boundary
and gradient combinations). none crosses the node ratio 0.20. three
input side mechanisms, one output side mechanism, one directed neural
chain, one channel kinetics change and two boundary variants all
converge to the in-phase attractor or deepen it. the phase ramp from
the receptor lag gradient is the only coherent traveling signature
and its amplitude stays a minority. conclusion: the standing mode is
a property of the model architecture, not of any single stage.
generating a traveling wave needs a different mechanism class, for
example a head pacemaker that imposes phase at the anterior end, or
an intrinsic oscillator chain with non reciprocal phase coupling.
both are architecture changes beyond the registered program and need
a new decision.

## h-v13.17 head pacemaker, registered 2026-11-05

motivation: the body cannot generate a wave from local reflex units;
every symmetric or asymmetric coupling variant settles in phase. the
real worm initiates the wave at the head and the proprioceptive chain
follows. the missing stage is an anterior intrinsic oscillator.

mechanism: the anterior most b cells, segments 0 to 3, get a tonic
depolarizing current (40 mv equivalent) and a slow activity dependent
hyperpolarization (gain 80, tau 300 ms, applied to i_prop), a
relaxation oscillator built from intrinsic dynamics, not a sine rule.
the rest of the body keeps the baseline reflex and mechanics.

hypothesis: the head oscillator entrains the anterior segments and the
reflex chain carries the phase posteriorly, raising the node ratio
above 0.35 on 3 of 3 seeds at 120 s.

prediction: node ratio above 0.35 on all 3 seeds, phase slope
negative, wavelength 0.65..1.5 body lengths, period inside 0.7..1.5 s.
falsification: node ratio at or below 0.20 on any seed, or the head
oscillation does not propagate beyond the first quarter of the body.

anchor: wave initiation at the head is established [wen 2012; korta
2007]; the specific intrinsic currents and their gains are an
assumption, marked as such.

status: registered before code, 2026-11-05.

## h-v13.18 intrinsic oscillator chain with non reciprocal coupling, registered 2026-11-05

motivation: a chain of identical oscillators with symmetric coupling
locks in phase by construction. a traveling wave needs intrinsic
oscillators plus non reciprocal coupling, where the influence forward
differs from the influence backward.

mechanism: every b cell gets the same tonic bias and slow adaptation
as h-v13.17, so each segment is an intrinsic relaxation oscillator,
and the directed b to b coupling from h-v13.16 becomes non reciprocal:
gain 30 anterior to posterior, gain 5 posterior to anterior, over 5
segments.

hypothesis: the gain asymmetry selects the head to tail direction and
the chain sustains it, raising the node ratio above 0.35 on 3 of 3
seeds at 120 s.

prediction: node ratio above 0.35 on all 3 seeds, phase slope
negative, wavelength 0.65..1.5 body lengths, period 0.7..1.5 s.
falsification: node ratio at or below 0.20 on any seed.

anchor: intrinsic oscillators and non reciprocal coupling as the
minimal traveling wave generator is a general dynamical principle;
the worm evidence for a distributed oscillator is weaker than for
the head initiation and is marked assumption [wen 2012 discusses the
reflex chain, not distributed pacemakers].

status: registered before code, 2026-11-05.

## h-v13.17 outcome, 2026-11-05

falsified. the anterior relaxation oscillator, tonic bias 40 with slow
adaptation gain 80 and tau 300 ms on the first 4 segments of the b
class, gives node medians 0.08, 0.12, 0.11 and a phase slope near
zero. the head oscillator does not entrain the reflex chain.

## h-v13.18 outcome, 2026-11-05

falsified. intrinsic relaxation oscillators in every b cell plus non
reciprocal coupling, forward gain 30 and reverse gain 5 over 5
segments, gives node medians 0.09, 0.08, 0.09 with single windows up
to 0.23. the asymmetric chain does not sustain a wave either.

final branch summary, 2026-11-05: nine registered probes after the
author approved the architecture work, h-v13.10 through h-v13.18. the
best node ratio of the program remains 0.20 against the 0.35 target.
input timing, input span, coupling gains, muscle channel kinetics,
output force gradient, boundary reflection, directed neural chain,
head pacemaker and intrinsic oscillator chain all fail. the in phase
attractor is a robust property of the model architecture. generating
a traveling wave requires replacing the neuromechanical core, for
example the boyle berri cohen 2012 architecture with 48 segments,
bistable motor neurons and a half body stretch field, which is a
reimplementation, not a patch. the alternative is to freeze the
standing mode as an honest limitation of v1.3.

## h-v13.19 core rewrite, faithful boyle stretch field, registered 2026-11-05

author decision: rewrite the neuromechanical core so the traveling wave
works. the first milestone is the wave gate; recalibration of the four
channels follows only after it passes.

mechanism: the b class drive is the sum of instantaneous curvature
over the posterior half body, not a mean and not a lagged copy, with
the boyle rostrocaudal gain gradient (0.224 + 0.056 n) normalized to
unit mean, and the muscle first order lag set to 100 ms. the d class
keeps its inhibitory sign, the a class keeps the anterior reflex. the
receptor low pass (prop tau) is removed from the b pathway because
boyle's phase comes from the muscle and the mechanics, not from a
350 ms receptor lag.

hypothesis: the faithful combination, which no previous probe tested
as a whole, produces a majority traveling wave: node ratio above 0.35
on 3 of 3 seeds at 120 s, phase slope negative, wavelength 0.65..1.5
body lengths.

falsification: node ratio at or below 0.20 on any seed. next
registered step in that case is bistable b neurons with hysteresis,
the remaining boyle ingredient absent from this model.

anchor: boyle berri cohen 2012, stretch field local plus posterior
half body, gain gradient, muscle tau 100 ms; wen 2012 for the wave
direction. the field scale factor is an assumption, one value,
registered before the run.

status: registered before code, 2026-11-05, branch v2-core.

## h-v13.20 bistable b neurons, registered 2026-11-05

motivation: the faithful stretch field produced the right phase slope
but almost no amplitude, node 0.02. boyle's remaining ingredient is
the bistable motor neuron: b cells switch on and off with hysteresis
around half activation and hold their state between thresholds, which
turns the graded reflex into a chain of switches and makes the wave a
sequence of discrete states instead of a smeared oscillation.

mechanism: the muscle drive read of db and vb cells becomes binary
with hysteresis, on above activation 0.75 and off below 0.25, state
held between. synaptic transmission and the neuron membrane stay
graded; only the muscle command is hysteretic. the stretch field,
gain gradient, muscle tau 100 ms and mechanics stay as h-v13.19.

hypothesis: hysteresis raises the node ratio above 0.35 on 3 of 3
seeds at 120 s, with the phase slope negative and the wavelength
0.65..1.5 body lengths.

falsification: node ratio at or below 0.20 on any seed. next step in
that case is the remaining core change, 48 segments and the boyle
spring mechanics, which is a larger rewrite.

anchor: boyle 2012 models b neurons as binary with hysteresis,
thresholds 0.5(1 plus minus 0.5); the activation thresholds chosen
here map that rule onto the graded sigmoid and are an assumption.

status: registered before code, 2026-11-05, branch v2-core.

## h-v13.21 elastic curvature coupling, registered 2026-11-05

motivation: the current core relaxes each segment curvature toward its
own muscle imbalance independently. adjacent segments are coupled only
through the body position and drag, not through cuticle elasticity,
so a bend cannot propagate as a mechanical wave; the symmetric drag
coupling locks the segmental oscillators in phase. boyle 2012 has
explicit elastic constants along the body.

mechanism: add a discrete laplacian term to the curvature dynamics,
dk includes kappa (k[i-1] - 2 k[i] + k[i+1]) with zero flux ends,
kappa 3.0, on top of the existing relaxation and muscle drive. the
boyle stretch field, gain gradient, muscle tau 100 ms and bistable b
command stay as h-v13.19 and h-v13.20.

hypothesis: elastic neighbour coupling lets the bend propagate and
raises the node ratio above 0.35 on 3 of 3 seeds at 120 s, with the
phase slope negative and the wavelength 0.65..1.5 body lengths.

falsification: node ratio at or below 0.20 on any seed. in that case
the remaining option is a full 48 segment spring mechanics rewrite,
which is a separate project.

anchor: cuticle elasticity and the discrete bending stiffness are
established in the body mechanics literature [boyle 2012]; the
discrete kappa value is an assumption.

status: registered before code, 2026-11-05, branch v2-core.

## h-v13.22 directional field with elastic amplitude, registered 2026-11-05

motivation: elastic coupling (h-v13.21) raises the node ratio to
0.23..0.27 with windows up to 0.41, the first amplitude near target,
but the phase slope collapses to zero, so the traveling component has
no preferred direction. the receptor lag gradient (h-v13.11) produced
a stable -0.18 rad per segment slope on its own. the two mechanisms
act on different properties, amplitude and direction.

mechanism: the boyle stretch field reads the lagged curvature k_read
instead of the instantaneous k, and k_read uses the rostrocaudal
gradient 100..600 ms from h-v13.11. field sum, gain gradient, muscle
tau 100 ms, bistable b command and elastic coupling stay as h-v13.19
through h-v13.21.

hypothesis: direction and amplitude combine, node ratio above 0.35 on
3 of 3 seeds at 120 s, phase slope negative, wavelength 0.65..1.5
body lengths.

falsification: node ratio at or below 0.25 on any seed, or the slope
stays within plus minus 0.05 rad per segment, which means the lag
gradient does not survive the field sum.

anchor: the mechanisms are registered separately, h-v13.11 and
h-v13.21; their combination is the assumption under test.

status: registered before code, 2026-11-05, branch v2-core.

## h-v13.23 steeper receptor lag gradient in the v2 stack, registered 2026-11-05

motivation: the v2 stack (boyle field, gain gradient, muscle 100 ms,
bistable b command, elastic coupling, lagged field) gives node
0.23..0.24 and the first stable negative slope -0.067, but the
wavelength is 3.7..3.9 body lengths, the wave number is too small, and
the gait frequency sits at the 1.5 hz band edge. the spatial phase
slope is set by the gradient of the receptor lag, so steepen it.

mechanism: receptor lag gradient 50..1500 ms instead of 100..600,
everything else unchanged from h-v13.22.

hypothesis: the phase slope magnitude grows above 0.12 rad per
segment, the wavelength falls into 0.65..1.5 body lengths, and the
node ratio rises above 0.35 on 3 of 3 seeds at 120 s.

falsification: node ratio at or below 0.25 on any seed, or the slope
magnitude stays below 0.08 with the wavelength outside the range.

anchor: the phase slope of a first order lag is arctan(omega tau);
steepening the tau gradient is a direct consequence, the optimum is
empirical.

status: registered before code, 2026-11-05, branch v2-core.

## h-v13.24 stronger elastic coupling, registered 2026-11-05

motivation: elastic coupling is the only mechanism that raised the
traveling amplitude, node 0.25..0.27 with windows to 0.41. with the
moderate lag gradient 100..600 the stack keeps direction -0.067 but
pays amplitude, node 0.23..0.24. stronger neighbour coupling should
restore amplitude without touching the phase gradient.

mechanism: BEND_KAPPA 6.0 instead of 3.0, receptor lag gradient back
to 100..600 ms, everything else as h-v13.22.

hypothesis: node ratio above 0.35 on 3 of 3 seeds at 120 s, phase
slope negative, wavelength 0.65..1.5 body lengths.

falsification: node ratio at or below 0.25 on any seed.

anchor: cuticle bending stiffness; the discrete kappa value is an
assumption, the direction of the effect is not.

status: registered before code, 2026-11-05, branch v2-core.

## h-v13.25 kappa dose, registered 2026-11-05

motivation: kappa 3 gives node 0.23..0.24, kappa 6 gives 0.26..0.28
with windows to 0.39 and the first traveling classified windows. the
dose response is positive and not yet saturated.

mechanism: BEND_KAPPA 10.0, receptor lag gradient 100..600 ms,
everything else as h-v13.22.

hypothesis: node ratio above 0.35 on 3 of 3 seeds at 120 s, phase
slope negative, wavelength 0.65..1.5 body lengths.

falsification: node ratio at or below 0.30 on any seed, which means
the kappa response saturates below target.

anchor: cuticle bending stiffness; the discrete value is an
assumption, the monotone direction is established by h-v13.21 and
h-v13.24.

status: registered before code, 2026-11-05, branch v2-core.

## h-v13.26 axonal conduction delay in the b field, registered 2026-11-05

motivation: kappa 10 gives node 0.29..0.30, windows to 0.43, but the
wavelength stays 3.6..3.9 body lengths because the spatial phase
gradient is too weak. the receptor lag gradient can raise the slope
only at the cost of amplitude. the missing physics is conduction
delay along the b axon: wen 2012 measures about 80 ms over 200 um,
which is 16 ms per segment here. a delay line over the posterior
field creates the phase gradient directly, independent of the
receptor filter.

mechanism: keep the boyle field sum and gain gradient, but each
posterior segment j is read at time t minus (j - seg) times 16 ms
from a ring buffer of curvature profiles, instead of the lagged
k_read. receptor tau is uniform 350 ms again (head and tail equal, no
gradient). kappa 10, bistable b command and muscle tau 100 stay.

hypothesis: the axonal delay produces a phase slope near -0.15 rad
per segment at the gait frequency, the wavelength falls into
0.65..1.5 body lengths, and the node ratio rises above 0.35 on 3 of 3
seeds at 120 s.

falsification: node ratio at or below 0.30 on any seed, or the
wavelength stays above 2 body lengths on all seeds.

anchor: axonal conduction delay is real; wen 2012 gives the effective
coupling delay about 80 ms over about 200 um. the ring buffer is the
discrete implementation, the uniform delay per segment is an
assumption.

status: registered before code, 2026-11-05, branch v2-core.

## core rewrite outcomes, 2026-11-05, branch v2-core

h-v13.19 faithful boyle field, falsified: node 0.02, phase slope
present but amplitude absent.
h-v13.20 bistable b neurons, falsified: node 0.03.
h-v13.21 elastic curvature coupling kappa 3, partial: node 0.23..0.27,
windows to 0.41, slope collapses to zero. first amplitude near target.
h-v13.22 lagged field with 100..600 ms gradient, falsified by its
bar: node 0.23..0.24, slope -0.067, wavelength 3.7..3.9 body lengths.
h-v13.23 steeper gradient 50..1500 ms, falsified: node 0.10..0.11,
slope -0.105, wavelength 2.45.
h-v13.24 kappa 6 with the 100..600 gradient, partial: node 0.26..
0.28, windows to 0.39, seed 7 has 10 percent traveling windows.
h-v13.25 kappa 10, falsified by its bar: node 0.29..0.30, windows to
0.43, 5..10 percent traveling windows.
h-v13.26 axonal conduction delay 16 ms per segment, partial and
qualitatively new: node medians 0.14..0.23 but windows reach 0.58 and
5..29 percent of windows classify as traveling. the wave is
intermittent, switching between standing and traveling stretches.

reading: the core rewrite works. elastic neighbour coupling supplies
the amplitude and the axonal delay supplies the phase gradient; the
combination produces genuine traveling windows, which no v1.x
configuration produced. the remaining problem is stability: the
traveling mode is not the global attractor, the system alternates
between modes. the next registered step is a stabilization program,
not more amplitude. candidates: bias the operating point to the
traveling basin, remove the bistable hysteresis that creates mode
switching, or slow the gait so the wavelength falls inside 0.65..1.5.
this is a separate campaign; the v2 branch is experimental and not
release quality. v1.2 remains the release.

branch state: the code carries the boyle field, gain gradient,
bistable b command, muscle tau 100 ms, elastic coupling and axonal
delay buffer. the best median configuration is kappa 10 with the
100..600 ms lag gradient, node 0.29..0.30; the best peak
configuration is the axonal delay, windows to 0.58 but intermittent.

## h-v13.27 graded b command with axonal delay, registered 2026-11-05

motivation: the axonal delay produces traveling windows up to 0.58 but
the wave is intermittent. the bistable command introduces two stable
states per cell and a mode switching channel, the likely source of the
intermittency.

mechanism: remove the b command hysteresis, keep the graded muscle
command, everything else as the axonal delay configuration: boyle
field, gain gradient, kappa 10, muscle tau 100 ms, uniform receptor
tau 350 ms, axonal delay 16 ms per segment.

hypothesis: the traveling mode becomes the dominant state, node ratio
above 0.35 median on 3 of 3 seeds and at least 50 percent traveling
windows.

falsification: node ratio median at or below 0.25 on any seed, or
traveling windows below 20 percent on every seed.

anchor: hysteresis is a boyle ingredient, but it also creates
hysteretic switching; whether it helps or hurts stability is the
question under test.

status: registered before code, 2026-11-05, branch v2-core.

## h-v13.27 outcome, 2026-11-05

falsified. removing the bistable command hysteresis drops the node
ratio to 0.06..0.08, so the hysteresis is necessary for the
traveling amplitude and the intermittency comes from elsewhere. the
branch keeps the h-v13.26 configuration as the best peak state.

## h-v13.28 remove slow global gain modulation, registered 2026-11-05

motivation: the traveling mode is intermittent on a 120 s scale. the
slowest variables in the model are the avb command gate (tau 5 s) and
the modulators (serotonin, octopamine, seconds). both multiply the
muscle drive globally, so they can slowly move the operating point
between the traveling and standing basins and explain the window to
window alternation.

mechanism: freeze the modulators (skip modulators_step) and open the
avb gate to floor 1.0, keeping the axonal delay configuration: boyle
field, gain gradient, kappa 10, bistable b command, muscle tau 100 ms,
uniform receptor tau 350 ms, delay 16 ms per segment.

hypothesis: removing the slow global gain terms makes the traveling
mode the dominant state, node ratio above 0.35 median on 3 of 3 seeds
and at least 50 percent traveling windows.

falsification: node ratio median at or below 0.25 on any seed, or
traveling windows below 20 percent on every seed.

anchor: the two terms are global multipliers in the v1.2 engine; their
removal is a probe of the switching mechanism, not a biological claim.

status: registered before code, 2026-11-05, branch v2-core.

## h-v13.28 outcome, 2026-11-05

CONFIRMED. removing the avb gate and the modulator terms stabilizes
the traveling mode. 3 seeds, 120 s: node medians 0.46, 0.40, 0.47,
traveling windows 71, 67, 81 percent, phase slope -0.256 rad per
segment, wavelength 1.02..1.03 body lengths, frequency 0.91..0.92 hz
(period 1.09 s). the gate was passed for the first time: node above
0.35 on all seeds, majority traveling, wavelength inside 0.65..1.5,
period inside 0.7..1.5 s.

reading: the slow global multipliers were the mode switch. the
traveling state existed but the avb gate and the modulator drift moved
the operating point between basins on a seconds scale. with the slow
terms fixed, the wave is the dominant state. the next validation is
the 10 seed 300 s battery, the avb ablation semantics (the gate was
the ablation mechanism and is now open), and the channels that
depend on modulators.

## h-v13.29 amplitude calibration, registered 2026-11-05

motivation: the stabilized wave passes the shape gate but the bend
amplitude is 0.77 against the 2.0..4.0 corridor, and speed 0.142 is
just under the 0.15 floor. the amplitude is the distance of the
curvature from the muscle drive; BEND_GAIN converts muscle imbalance
into curvature and is the direct amplitude lever.

mechanism: BEND_GAIN 16 and then 24, everything else as the
stabilized configuration (h-v13.28): boyle field, gain gradient,
kappa 10, bistable b command, muscle tau 100 ms, axonal delay 16 ms,
modulators frozen, avb gate open.

hypothesis: at one of the two values the head curvature amplitude
lands in 2.0..4.0 while the node ratio stays above 0.35 and the
wavelength stays 0.65..1.5 body lengths on 3 of 3 seeds at 120 s.

falsification: node ratio drops below 0.25 at both values, or the
amplitude stays below 2.0 at both.

anchor: the curvature relaxation is linear in BEND_GAIN; the value is
calibration, not a claim.

status: registered before code, 2026-11-05, branch v2-core.

## h-v13.30 drag compensation at bend gain 16, registered 2026-11-05

motivation: bend gain 16 brings the curvature amplitude to 3.23, inside
2.0..4.0, but the speed rises to 0.854, far above the 0.15..0.30
corridor. a traveling wave converts curvature into translation more
efficiently than the old standing mode. the physical compensation is
external drag: more resistance at the same body deformation lowers the
speed without touching the neural wave.

mechanism: BEND_GAIN 16 with DRAG_T 0.128 (4x the committed 0.032),
everything else as the stabilized configuration. one registered point.

hypothesis: speed falls into 0.15..0.30 while amplitude stays 2.0..4.0,
node ratio above 0.35, wavelength 0.65..1.5 body lengths on 3 of 3
seeds at 120 s.

falsification: node ratio below 0.25, or speed outside 0.15..0.30, or
amplitude outside 2.0..4.0.

anchor: low reynolds drag is linear in the drag coefficient; the value
is calibration, not a claim.

status: registered before code, 2026-11-05, branch v2-core.

## h-v13.29 outcome, 2026-11-05

partial and falsified by the wave bar. bend gain 16 raises the head
curvature amplitude to 3.23, inside 2.0..4.0, but the node ratio falls
to 0.21..0.29 and the speed rises to 0.854 mm/s, far above the
corridor. bend gain 24 collapses the wave (node 0.09..0.16) and pushes
amplitude to 5.9 and speed to 2.32. amplitude and wave stability trade
off; the wave does not survive the gain needed for the amplitude
corridor.

## h-v13.30 outcome, 2026-11-05

falsified. raising DRAG_T four times leaves the speed unchanged at
0.854 mm/s. the low reynolds force balance is homogeneous in the drag
coefficient, so absolute viscosity cannot slow a fixed gait; speed is
set by the wave kinematics and the anisotropy ratio. the next speed
lever is the gait frequency and amplitude, not the drag.

## stabilized battery, 2026-11-05

the h-v13.28 configuration (bend gain 8, drag 0.032, modulators
frozen, avb gate open), ten seeds, 300 s:
speed 0.142 +/- 0.003, amplitude 0.774 +/- 0.023, period 0.435 +/-
0.004, perimeter 0.582 +/- 0.028, ablation ratio 1.200 +/- 0.035.
corridors: speed 0.15..0.30, amplitude 2.0..4.0, period 0.7..1.5,
perimeter below 0.3, ablation below 1.0. all five miss. the period
disagrees with the spectral estimate 1.09 s from the arbiter, a
metric conflict to resolve before calibration continues. the ablation
ratio is inverted because the slow avb gate was the old ablation
mechanism and it is now open.

reading: the traveling wave is real and stable in shape, but the
phenotype is not calibrated. calibrating a traveling crawler requires
a joint frequency and amplitude setting, a new fast ablation pathway,
a perimeter retune and a corrected period metric. this is a separate
calibration campaign; the wave gate itself is passed.

## h-v13.31 period metric resolution, 2026-12-30

a metric erratum, not a biological hypothesis. the deadband crossing
count on k_head reads the second harmonic of the v2 wave: 0.435 s
against the 1.09 s fundamental the full curvature field carries
(0.92 hz). k_head alone peaks at 2.09 hz, the body field carries that
harmonic at one third the power of the 0.92 hz peak. tools/battery.py
now takes the band limited periodogram peak over 0.3..1.5 hz, the same
definition as tools/wave_arbiter.py (docs/errata.md item 5).

falsification: if the band limited peak and the full field disagree on
the majority of seeds, the band selects the answer and the metric is
withdrawn. measured seed 1: 0.98 s band limited, 1.09 s full field,
both inside the 0.7..1.5 s corridor.

## h-v13.32 joint frequency and amplitude setting, registered 2026-12-30

motivation: with the corrected period metric the stabilized v2 battery
passes period (0.98..1.09 s), perimeter at 120 s (0.20) and node
(0.47), and misses amplitude (0.774 against 2..4) and the speed floor
(0.142 against 0.15..0.30). first exploratory grid, gain 8..16 x kappa
10..40, 3 seeds, 120 s (tools/sweep.py, not a registered probe):
kappa 40 restores a full traveling state at gain 10 and 12 (node 0.62
and 0.65, traveling 100 percent) with amplitude 0.96 and 1.78, but
frequency rises to 1.24 and 1.50 hz and speed to 0.450 and 0.507. the
standing corner gain 12 kappa 20 has amplitude 2.34 but node 0.10.

mechanism: the gait frequency is set by the loop lags. the second grid
holds the traveling corner (BEND_GAIN 12, BEND_KAPPA 40) and sweeps
those lags one at a time: TAU_BEND_MS 300 and 400 (base 220),
MUSCLE_TAU_MS 150 and 200 (base 100), PROP_TAU_HEAD_MS and
PROP_TAU_TAIL_MS 500 (base 350).

hypothesis: a lag increase lowers frequency into 0.67..1.43 hz and
speed into 0.15..0.30 while amplitude stays at or above 2.0 and node
stays above 0.35 on 3 of 3 seeds at 120 s.

falsification: every lag point either drops node below 0.35, or leaves
amplitude below 2.0, or keeps speed above 0.30 with period inside the
corridor.

anchor: crawling frequency is set by the body mechanics and the stretch
reflex loop lag [wen 2012; boyle 2012]; the specific lag values are
calibration.

status: registered before code, 2026-12-30, branch v2-core.

## h-v13.32 outcome, 2026-12-30, withdrawn

the lag grid and the calibration sweeps that followed it were read
with the arbiter capped at 1.5 hz (docs/errata.md item 7). the body
field at the swept constants peaks at 2.28 hz, so the node ratio,
traveling fraction and period quoted in the sweep log are subharmonic
artifacts. re-measured at the corrected band on the h-v13.28 baseline:
f 1.91 hz, T 0.52 s, node 0.47, traveling 57 percent, amp 0.72,
net 0.154 (3 seeds, 120 s). the true v2 gait runs near 2 hz against
the 0.7..1.5 s corridor. the joint frequency and amplitude setting is
open; the next axis is slowing the loop without losing the traveling
phase, the amplitude/kappa trade is registered in docs/defects.md.

## h-v13.33 net speed metric, 2026-12-30

a metric erratum, not a hypothesis, docs/errata.md item 6. mean |vel|
counts the standing oscillation: v1.2 nets 0.040 mm/s against mean
|vel| 0.252. the battery adds net_speed_mm_s (median 10 s window
chord) and the speed corridor is read on it, the quantity the yemini
2013 crawling speed measures.

## h-v13.34 modulators on the traveling phenotype, 2026-12-30

probe. the modulators were frozen by h-v13.28 through an if (0) in
sim.c. with the step restored and the calibrated-swap constants the
wave survives (node 0.59, traveling 0.90, amp 2.98, perimeter 0.06)
but the net crawl drops to 0.074 mm/s against mean |vel| 0.870: the
slow gain modulation reintroduces the oscillation component. the
modulators stay frozen at baseline in v2, now as an explicit flag
(s->mod_frozen = 1 in sim_init) instead of a dead branch; the
mechanism level fix is open, docs/defects.md.

## h-v13.36 amplitude levers, falsified 2026-12-30

at gain 16, kappa 20, prop tau 1500 (node 0.71, traveling 1.00, amp
0.81, f 1.55 hz) every amplitude lever flips the state: nmj gain 1.6
gives amp 2.80 and node 0.03; nmj gain 2.4 gives 2.52 and 0.04; sr
scale 0.6 gives 1.33 and 0.02; prop gain 40 gives 1.97 and 0.04. the
state at node above 0.35 keeps amplitude at or below 1.2.

## h-v13.37 hysteresis latch probe, 2026-12-30

graded b (MN_HYST_HI 0.0, MN_HYST_LO 1.0, latch off): gain 8 gives
amp 0.73, node 0.10, f 2.17 hz; kappa 0 gives 1.09, 0.02; gain 16
gives amp 3.40, net 0.254, node 0.04; gain 16 kappa 20 gives 3.24,
0.08. the latch is the traveling enabler and the frequency stays near
2 hz without it.

## v2 battery record, 2026-12-30 (historical)

historical: superseded by the prerelease battery in docs/paper.md, kept
as the record of the v2 corridor conflict. do not compare the 0.105
numbers below with the released state.

baseline h-v13.28 plus avb gate floor 0.3, ten seeds, 300 s: net
0.105 +/- 0.004, amp 0.669 +/- 0.022, period 0.502 +/- 0.006,
perimeter 0.552 +/- 0.019, node 0.383 +/- 0.106, traveling 0.614 +/-
0.088, ablation 0.458 +/- 0.006. registered in docs/defects.md as the
v2 corridor conflict; docs/defects.md carries the rewrite.

## h-v14.0 outcome, 2026-12-30, falsified

48 segments with the physical scales preserved (kappa 40, field 24
segments, axonal delay 8 ms, nmj sigma 1.6, prop lag 8, boundary 6):
net 0.170, amp 0.94, T 0.51 s, perimeter 0.10, node 0.04, traveling
2 percent, f 1.95 hz, lambda 5.47. dropping kappa to 10 at 48
segments gives net 0.283, amp 0.91, node 0.07, f 1.94 hz, lam 4.36.
the segment count does not move the frequency and the 48 segment
discretization does not sustain the traveling phase at these
constants: node below 0.25 falsifies the registered bar. the segment
count is back at 24; the axis stays on the boyle spring body
(h-v14.1).

## field bisect, 2026-12-30

3 seeds, 120 s, gate 0.3, modulators as noted:

- reflex, kappa 0, graded b, muscle tau 180, modulators active:
  amp 2.70, net 0.243, f 1.76 hz, node 0.15, traveling 0. this is the
  v1.2 phenotype inside v2-core (main repo reads 1.28 hz global peak,
  the window median differs, open).
- boyle field on, kappa 0, graded b, muscle 180, modulators active:
  amp 1.41, net 0.000, f 1.65 hz, node 0.02. the field halves the
  amplitude and does not create traveling by itself.
- boyle field on, latch on, kappa 10, muscle 180, modulators active:
  amp 1.37, net 0.000, f 2.13 hz, node 0.29.
- modulators frozen vs active at the reflex point: f 1.76 both.

so the travel needs the latch plus kappa, the amplitude 2..4 lives in
the reflex standing mode, and the boyle field as coded costs amplitude
without giving travel. h-v14.1 (spring body) is the open axis.

## h-v14.3 receptor field contrast, 2026-12-30, exploratory

exploratory probes on the v2 core from the h-v13.28 point with the avb
gate 0.3, 3 seeds, 120 s. the signed half body sum of the boyle field
cancels a traveling curvature pattern; three field modes compared via
SR_FIELD_MODE:

- mode 0 signed sum (base): net 0.151, amp 0.63, T 0.51, node 0.50,
  traveling 0.76, lam 1.04.
- mode 1 own segment only: net 0.050, amp 1.92, T 0.54, node 0.23,
  traveling 0.00.
- mode 2 contrast, own segment minus the field mean: net 0.699, amp
  2.37, T 0.95, perim 0.15, node 0.28, traveling 0.00, lam 2.03.
- mode 2 + kappa 20: net 0.714, amp 2.13, T 0.93, perim 0.16, node
  0.38, traveling 1.00, lam 2.64.
- mode 2 + kappa 20 + drag 5: net 0.248, amp 2.13, T 0.93, perim 0.05,
  node 0.38, traveling 1.00, ablation 0.182.
- mode 2 + kappa 30: net 0.657, amp 2.00, T 0.92, node 0.46, traveling
  0.75.

the contrast field with kappa 20 and drag ratio 5 hands the five
corridors and the wave gate together at 120 s, 3 seeds. ten seeds
300 s battery follows. the contrast is an assumption, not boyle 2012:
boyle sums the signed stretch field. the wavelength 2.64 body lengths
is above the 0.65..1.5 load range (separate gate, not one of the five).

## h-v14.4 proprioceptive gain, 2026-12-31

external hypothesis (qwen 4 max consultation): raising the proprioceptive
gain shortens the wavelength. SR_SCALE 0.6: lam 0.92, net 0.176, amp
2.11, T 0.91, node 0.39, traveling 1.00. SR_SCALE 1.2: lam 0.90, net
0.138 (below the corridor). PROP_GAIN 50: lam 2.04, traveling 0.00.
partial: the gain lowers lam 0.95 -> 0.90..0.92 at a cost in crawl, the
worm 0.60..0.67 is not reached.

## h-v14.5 velocity dependent proprioception, 2026-12-31

external hypothesis: adding the rate of change of the contrast to the
drive (SR_VEL_W 50 and 150 ms). 50: lam 1.01, amp 1.61, net 0.130. 150:
lam 1.61, net 0.539, amp 1.91. falsified on both arms.

## h-v14.6 mid body stiffness profile, 2026-12-31

external hypothesis: stiffness rising toward the middle of the body
(BEND_STIFF_MID 0.5 and 1.0). 0.5: lam 0.97, amp 1.80, net 0.177. 1.0:
lam 1.01, amp 1.62, net 0.192. falsified: the wavelength does not fall.

## wavelength wall, 2026-12-31

three hypothesis classes from the external consultation tested on top
of 16 parameter probes: gain, velocity term and stiffness profile. the
best with all gates held is lam 0.92 at SR_SCALE 0.6 against the worm
0.59..0.62 (five recordings). the wall stands.

## h-v14.7 rate dependent latch, 2026-12-31

external hypothesis (round 2): the latch thresholds shift with the rate
of change of the activation (MN_HYST_RATE 20 and 80 ms). 20: lam 1.06,
net 0.135, amp 1.54, node 0.36, traveling 0.67. 80: the worm stops
(amp 0.09). falsified on both arms.

## h-v14.8 suppression wave, 2026-12-31

external hypothesis: a delayed inhibitory copy of the contrast subtracts
from the current one (SR_SUPP 0.5 and 1.0, delay 100 ms). 0.5: lam 1.04,
net 0.159, amp 1.52, T 0.71, node 0.61, traveling 1.00. 1.0: lam 1.56,
net 0.057. falsified on both arms.

## round 2 consultation closed, 2026-12-31

two more hypothesis classes tested (rate latch, suppression wave): 5
arms, none shortens the wavelength (1.04..1.56). with round 1 that is
five classes from the external consultation, all negative on lambda.
the wall stands: best with gates lam 0.92 against the worm 0.59..0.62.

## h-v14.9 upstream inhibition to ava, 2026-12-31

external hint: look for the reversal transient upstream (AIB/RIM -> AVA),
not in the ava adaptation. probe: the seven AIB/RIM -> AVA chemical
synapses marked inhibitory (sign -1) in the varshney connectome, 300 s
seed 1: ava mean 0.989, min 0.934, delta at reversal +0.003; avb +0.000,
aib +0.003; 27 reversal episodes. the saturation of ava does not come
from those synapses: falsified as stated.

## rabets drag probe, 2027-01-01, not adopted

steep power law drag from rabets 2014 (ratio = 20 v^-0.27, clamped
1.5..40, bend gain 17.5, other constants at the release values) was
put on the release candidate and measured on ten seeds, 300 s:
net 0.291 +/- 0.004, amp 3.229 +/- 0.005, period 0.831 +/- 0.001,
perimeter 0.188 +/- 0.030 (10 of 10 under 0.3), ablation 0.093 +/-
0.001, but node 0.355 +/- 0.001, traveling 0.675 +/- 0.035 and
wavelength 1.20 body lengths against 0.95 in the released calibration.
the rim stay closes, the amplitude envelope sits on the node 0.35 floor
(slope and residual stay clean in every window: 0.218 and 0.33) and the
wavelength moves away from the worm. the probe is not adopted: src and
results are restored to the tag prerelease (linear drag ratio 20, bend
gain 12) and the hypothesis is recorded here as open.
