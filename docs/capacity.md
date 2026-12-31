# connectome as a reservoir: two negative probes

the soma tools (separate repository) run two probes on the connectome
used outside the body: memory capacity as a fixed reservoir and the
effect of weight quantization on the crawl. both are recorded here
because they answer the question the defect register keeps asking:
what does the wiring hold, and where does it break when the weights
get coarse.

## memory capacity

a fixed graded rate reservoir (graded units, readout only trained, 3
seeds) must recall the input from k steps ago, k = 1, 2, 3, 5, 8, 13,
21; capacity is the sum of r2. arms: real wiring, degree preserving
shuffle, random graph of the same size.

| connectome | n | edges | real | shuffled | random |
|---|---|---|---|---|---|
| herm_302 | 448 | 6040 | 1.250 +/- 0.099 | 1.307 +/- 0.144 | 1.426 +/- 0.149 |
| varshney | 281 | 6417 | 1.132 +/- 0.164 | 1.119 +/- 0.144 | 1.270 +/- 0.153 |

sensory input only (input weights on the sensory neurons by name
prefix): herm 1.207 / 1.175 / 1.312, varshney 1.077 / 0.972 / 1.150.
parity of three input signs r2 0.00..0.08 in every arm.

reading: the real wiring carries no more short term memory than its
shuffle and less than a random graph of the same size, and the
nonlinear task is out of reach for every arm. the wiring is selected
for behaviour, not for generic memory. script: capacity.py from the soma repository (a companion project, not published yet),
report: soma/CAPACITY.md.

## weight quantization and the crawl

varshney_full, three seeds 120 s, record v2 configuration, weights
quantized:

| mode | mean abs v mm/s | bend amp 1/mm | net crawl mm/s |
|---|---|---|---|
| none | 0.304 | 2.07 | 0.237 |
| int4 (clamp 15) | 0.384 | 2.12 | 0.329 |
| ternary (0 or 1) | 0.902 | 1.73 | 0.579 |

int8 is a no-op (no weight exceeds 255). int4 raises the net crawl 39
percent (0.237 to 0.329), ternary doubles it (0.579) and cuts the
amplitude from 2.07 to 1.73, the engine reversal count rises from 30
to 117: coarse weights make the worm faster and less coordinated.
script: soma/quantize_effect.py, report: soma/QUANTIZATION.md.
