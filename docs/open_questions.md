# open questions

three measured disagreements between petri (a deterministic c. elegans
locomotion model) and worm data: the model is faster than all five
open worm recordings, the wavelength is 1.5x long, and the reversal
command sequence is absent (the forward fraction, 0.09..0.12 against
0.86, is recorded in docs/validation.md). numbers, how they were measured and
what was already tried are below. nobody has to trust the model: the
point is whether the reasoning or the measurements are wrong.

## question 1: wavelength

| quantity | worm (5 recordings, tierpsy) | model (10 seeds, 300 s) |
|---|---|---|
| wavelength | 0.59..0.62 body lengths | 0.95 |
| bends along the body | 3 | 2 |
| period | n/a | 0.921 s |
| curvature amplitude | n/a | 2.07 1/mm |
| net crawl | 0.13..0.24 mm/s | 0.257 mm/s (net), 0.324 mean abs: above the range |

the model: 24 segments, curvature dynamics with local relaxation
(tau_b 220 ms, G 12, kappa 20), proprioceptive drive as a contrast of
low-passed curvature, k_read[i] - k_read[i+2] (tau_r 500 ms), muscles
tau_m 100 ms, bistable b class latch (0.5 / 0.25), quasi-static drag
anisotropy 20. the wavelength follows from the phase slope of the
curvature field.

tried and failed to shorten it below 0.90 body lengths while keeping
the gates (period 0.7..1.5 s, amplitude 2..4 1/mm, net 0.15..0.30
mm/s, wave node ratio above 0.35): contrast lag 1..8, kappa 20..45,
receptor tau 200..500, bend tau 180..220, muscle tau 80..100, receptor
tau gradient, axonal delay 0..40 ms, signed field (sum), 48 segments,
angle torque spring body, gain scaling, velocity term, mid body
stiffness profile, rate dependent latch, delayed suppression.

question: what mechanism in a published model gives a 0.6 body length
wavelength on agar, and what equation would you change first?

## question 2: command sequence at reversal

kato 2015 WT_NoStim (4 sessions, 2.9 fps, 10 s window before and after
spontaneous reversal onset):

| class | worm before | worm after | delta | model before | model after | delta |
|---|---|---|---|---|---|---|
| ava | +0.458 | +0.866 | +0.407 | 0.986 | 0.988 | +0.002 |
| avb | +0.265 | +0.188 | -0.077 | 0.717 | 0.718 | +0.001 |
| aib | +0.488 | +0.629 | +0.141 | 0.444 | 0.446 | +0.002 |

88 reversal episodes in the model over 300 s. the model command neurons
sit near saturation and do not change across the reversal. restoring
the command adaptation current (gain 9..120 mV) lowers the mean ava
level but leaves the delta at zero.

question: which mechanism creates the command transient in the worm,
and is it expected for a graded potential model to produce one?

## how to reproduce

repo: https://github.com/esnond/petri (build: make; val: make test;
data tables in docs/validation.md; full negative record in
docs/hypotheses.md and docs/defects.md).
