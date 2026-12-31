#!/usr/bin/env python3
# v2 calibration sweep: patch config.h constants, rebuild with the loop
# debug flag, run the seeds, report gait metrics and the wave arbiter.
# usage: tools/sweep.py NAME=VAL ...   writes one csv row to stdout
# config.h is restored on exit, including on failure.
import csv, os, re, statistics as st, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS)
sys.path.insert(0, TOOLS)
import battery, wave_arbiter

CFG = os.path.join(ROOT, "src", "config.h")
BIN = os.path.join(ROOT, "petri")
CONN = os.environ.get("CONN", os.path.join(ROOT, "data", "varshney_full.csv"))
SEEDS = (1, 2, 3)
DUR = 120
CFLAGS = ("-std=c99 -Wall -Wextra -pedantic -O2 -ffp-contract=off "
          "-DCE_LOOP_DEBUG")


def patch(params):
    text = open(CFG).read()
    for name, val in params.items():
        pat = re.compile(r"(static const (?:float|int)\s+%s\s*=\s*)[-0-9.f]+"
                         % re.escape(name))
        new, n = pat.subn(lambda m: m.group(1) + val, text)
        if n != 1:
            raise SystemExit("parameter %s matched %d times" % (name, n))
        text = new
    open(CFG, "w").write(text)


def build():
    r = subprocess.run(["make", "CFLAGS=" + CFLAGS], cwd=ROOT,
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit("build failed: " + r.stderr[-400:])


def run_seed(seed, extra=()):
    csvp = tempfile.mktemp(suffix=".csv", prefix="sw%d_" % seed)
    logp = tempfile.mktemp(suffix=".log", prefix="sw%d_" % seed)
    with open(csvp, "w") as f, open(logp, "w") as lf:
        subprocess.run([BIN, "--headless", "--connectome", CONN,
                        "-d", str(DUR), "--seed", str(seed)] + list(extra),
                       stdout=f, stderr=lf, check=True)
    return csvp, logp


def main():
    params = dict(a.split("=", 1) for a in sys.argv[1:])
    if not params:
        raise SystemExit("usage: sweep.py NAME=VAL ...")
    abl = params.pop("ABLATE", None)
    backup = open(CFG).read()
    try:
        patch(params)
        build()
        with ThreadPoolExecutor(max_workers=3) as ex:
            outs = list(ex.map(run_seed, SEEDS))
            abl_outs = (list(ex.map(lambda s: run_seed(s, ["--ablate", abl]),
                                    SEEDS)) if abl else [])
        rows = []
        for csvp, logp in outs:
            m = battery.measure(csvp)
            stats = wave_arbiter.scan(wave_arbiter.load(logp))
            node = st.median([s["node"] for s in stats]) if stats else 0.0
            trav = (sum(1 for s in stats if s["traveling"]) / len(stats)
                    if stats else 0.0)
            freq = st.median([s["freq"] for s in stats]) if stats else 0.0
            lam = st.median([2 * 3.14159265 / abs(s["slope"]) / 24
                             for s in stats if abs(s["slope"]) > 1e-6]) if stats else 0.0
            rows.append((m, node, trav, freq, lam))
            os.unlink(csvp)
            os.unlink(logp)
        aspeed = []
        for csvp, logp in abl_outs:
            aspeed.append(battery.measure(csvp)["speed"])
            os.unlink(csvp)
            os.unlink(logp)
    finally:
        open(CFG, "w").write(backup)
        subprocess.run(["make"], cwd=ROOT, capture_output=True)

    speed = st.mean(r[0]["speed"] for r in rows)
    net = st.mean(r[0]["net"] for r in rows)
    amp = st.mean(r[0]["amp"] for r in rows)
    perim = st.mean(r[0]["perim"] for r in rows)
    node = st.mean(r[1] for r in rows)
    trav = st.mean(r[2] for r in rows)
    freq = st.mean(r[3] for r in rows)
    period = 1.0 / freq if freq else 0.0
    lam = st.mean(r[4] for r in rows)
    name = " ".join("%s %s" % kv for kv in sorted(params.items()))
    extra = ""
    if abl:
        extra = " abl_%s %.3f" % (abl, st.mean(aspeed) / speed if speed else 0.0)
    print("%-52s spd %.3f net %.3f amp %.2f T %.2f perim %.2f node %.2f "
          "trav %.2f f %.2f lam %.2f%s"
          % (name, speed, net, amp, period, perim, node, trav, freq, lam, extra),
          flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
