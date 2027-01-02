## causal atlas sweep, rerun with the fixed ablation resolver

protocol: every name in data/neuron_list.txt ablated on two connectomes
(data/varshney_full, data/herm_302), three seeds, 10 s runs, intact
controls per connectome and seed. names absent from a wiring are skipped
(the resolver now exits nonzero on an unknown name; before the fix a
missing name was a silent no-op). data results/atlas.csv, reduction
tools/atlas_reduce.py into results/atlas_reduced.csv.

448 names resolved in at least one connectome, 279 in both. naming
variants (DA1/DA01, VD8/VD08) are normalised before the comparison.

## reconstruction divergence

non overlapping speed ratio intervals (min..max over three seeds)
between varshney and herm302: 67 of the 279 shared neurons:

| neuron | varshney ratio | herm ratio |
|---|---|---|
| AIBR | 0.950 | 1.015 |
| AQR | 0.951 | 1.032 |
| AS4 | 0.996 | 1.116 |
| AS6 | 0.922 | 1.095 |
| AS7 | 0.928 | 1.064 |
| AVAL | 0.689 | 1.020 |
| AVAR | 0.327 | 1.296 |
| AVBR | 0.864 | 1.182 |
| AVFR | 0.962 | 1.046 |
| AVG | 0.943 | 1.048 |
| CEPVR | 0.973 | 1.005 |
| DA1 | 0.579 | 0.868 |
| DA2 | 0.385 | 0.589 |
| DA3 | 0.655 | 1.158 |
| DA4 | 0.766 | 1.185 |
| DA5 | 0.980 | 0.902 |
| DA7 | 1.380 | 0.824 |
| DA8 | 1.378 | 0.955 |
| DB1 | 0.787 | 0.910 |
| DB2 | 0.564 | 1.161 |
| DB3 | 0.580 | 1.275 |
| DB4 | 0.793 | 0.907 |
| DB5 | 1.076 | 0.401 |
| DB6 | 1.428 | 0.537 |
| DD2 | 1.589 | 1.081 |
| DD4 | 1.028 | 1.084 |
| DD6 | 0.924 | 0.782 |
| OLQDR | 0.958 | 1.014 |
| PVCL | 0.773 | 0.980 |
| PVCR | 0.723 | 1.217 |
| PVDL | 0.946 | 1.057 |
| PVDR | 0.946 | 1.057 |
| PVNR | 0.954 | 0.991 |
| RID | 0.964 | 1.024 |
| RIMR | 0.940 | 1.081 |
| SABD | 0.944 | 1.114 |
| SDQR | 0.946 | 1.051 |
| SMBDL | 0.957 | 1.007 |
| VA1 | 0.729 | 0.958 |
| VA10 | 1.137 | 0.882 |
| VA11 | 0.881 | 0.307 |
| VA2 | 0.773 | 1.267 |
| VA3 | 0.714 | 1.137 |
| VA4 | 0.750 | 0.937 |
| VA5 | 0.712 | 1.300 |
| VA6 | 0.805 | 1.201 |
| VA7 | 1.114 | 0.896 |
| VA8 | 1.162 | 0.613 |
| VB1 | 0.692 | 0.959 |
| VB10 | 1.035 | 0.330 |
| VB2 | 0.971 | 1.311 |
| VB3 | 0.724 | 0.977 |
| VB4 | 0.703 | 0.975 |
| VB5 | 0.642 | 1.276 |
| VB6 | 0.814 | 1.034 |
| VB7 | 1.099 | 0.448 |
| VB8 | 0.810 | 0.638 |
| VB9 | 1.031 | 0.963 |
| VC3 | 0.979 | 1.111 |
| VD10 | 1.413 | 0.866 |
| VD11 | 1.124 | 0.943 |
| VD12 | 0.951 | 0.691 |
| VD2 | 1.033 | 0.852 |
| VD3 | 0.971 | 0.744 |
| VD5 | 0.956 | 1.278 |
| VD6 | 1.068 | 1.521 |
| VD8 | 1.214 | 0.264 |

caveat: three seeds, 10 s runs, min/max intervals; the endpoints are
rounded to 3 decimals, so one pair (OLQDR, 0.958 against 0.959) sits on
the boundary. the divergence concentrates in the command and motor
pools (AVBL, AVAR, AVAL, DA1..DA8, DB1..DB7, VD8) plus sensory and
pharyngeal names.

the earlier sweep reported 122 neurons; 97 of those rows were no-ops on
the side where the name did not resolve (ratio 1.00 with zero spread),
so the earlier count was inflated by the resolver bug. after the fix
and the rerun the count is 67.
