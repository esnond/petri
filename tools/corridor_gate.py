#!/usr/bin/env python3
# slow ci gate: the released phenotype corridors must still hold when
# the code changes. runs tools/battery.py (loop debug build) into a
# temporary csv and checks the ten seed means against the published
# corridors. env: PETRI_SEEDS (default 3), PETRI_DUR (default 300).
import csv
import os
import statistics as st
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

CHECKS = [
    # name, key, lo, hi, gate
    ("net crawl", "net_speed_mm_s", 0.15, 0.30, True),
    ("bend amplitude", "bend_amp", 2.0, 4.0, True),
    ("period", "period_s", 0.7, 1.5, True),
    ("node ratio", "node_ratio", 0.35, None, True),
    ("traveling fraction", "traveling_frac", 0.90, None, True),
    ("ablation ratio", "ablation_speed_ratio", 0.0, 1.0, True),
]


def main():
    env = os.environ.copy()
    env.setdefault("PETRI_SEEDS", "3")
    env.setdefault("PETRI_DUR", "300")
    tmp = tempfile.mkdtemp(prefix="corridor_")
    env["PETRI_OUT"] = os.path.join(tmp, "battery.csv")
    subprocess.run([sys.executable, os.path.join(HERE, "battery.py")],
                   cwd=ROOT, env=env, check=True)
    rows = list(csv.DictReader(open(env["PETRI_OUT"])))
    if not rows:
        print("FAIL: empty battery")
        return 1
    failed = 0
    for name, key, lo, hi, gate in CHECKS:
        v = [float(r[key]) for r in rows]
        m = st.mean(v)
        ok = True
        if lo is not None and m < lo:
            ok = False
        if hi is not None and m > hi:
            ok = False
        if gate and not ok:
            failed += 1
        print("%-20s mean %.4f  range %s..%s  %s"
              % (name, m, lo, hi, "pass" if ok else "FAIL"))
    if failed:
        print("CORRIDOR_GATE_FAIL: %d channel(s) out of the corridor"
              % failed)
        return 1
    print("CORRIDOR_GATE_PASS: %d seeds, %s s"
          % (len(rows), env.get("PETRI_DUR", "300")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
