#!/usr/bin/env python3
# v1.2 gait battery: ten seeds, 300 s, control and avb ablated.
# period, node ratio and traveling fraction come from the full curvature
# field via tools/wave_arbiter.py (loop debug build), the csv metrics
# from tools/battery-style parsing. writes results/v12_battery.csv.
import cmath, csv, math, os, statistics as st, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import wave_arbiter

ROOT = os.path.dirname(HERE)
BIN = os.path.join(ROOT, "petri")
CONN = os.path.join(ROOT, "data", "varshney_full.csv")
OUT = os.environ.get("PETRI_OUT",
                      os.path.join(ROOT, "results", "v12_battery.csv"))
SEEDS = range(1, int(os.environ.get("PETRI_SEEDS", "10")) + 1)
DUR = int(os.environ.get("PETRI_DUR", "300"))
CFLAGS_DBG = ("-std=c99 -Wall -Wextra -pedantic -O2 -ffp-contract=off "
              "-DCE_LOOP_DEBUG")


def build(debug):
    subprocess.run(["make", "clean"], cwd=ROOT, capture_output=True)
    cf = CFLAGS_DBG if debug else None
    cmd = ["make"] + (["CFLAGS=" + cf] if cf else [])
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True)
    if r.returncode != 0:
        raise SystemExit("build failed: " + r.stderr.decode()[-400:])


def run(seed, extra):
    csvp = tempfile.mktemp(suffix=".csv", prefix="v12_%d_" % seed)
    logp = tempfile.mktemp(suffix=".log", prefix="v12_%d_" % seed)
    with open(csvp, "w") as f, open(logp, "w") as lf:
        subprocess.run([BIN, "--headless", "--connectome", CONN,
                        "-d", str(DUR), "--seed", str(seed)] + extra.split(),
                       stdout=f, stderr=lf, check=True)
    return csvp, logp


def measure(path):
    rows = [x for x in csv.DictReader(open(path))]
    on = [x for x in rows if float(x["serotonin"]) < 0.3 and float(x["t_s"]) > 5]
    if not on:
        return dict(speed=0.0, amp=0.0, perim=1.0, net=0.0, n=0)
    kh = [float(x["k_head"]) for x in on]
    vel = [abs(float(x["vel_mm_s"])) for x in on]
    mean = sum(kh) / len(kh)
    amp = math.sqrt(sum((x - mean) ** 2 for x in kh) / len(kh))
    perim = sum(1 for x in on
                if not (1.0 <= float(x["head_x_mm"]) <= 23.0 and
                        1.0 <= float(x["head_y_mm"]) <= 15.0)) / len(on)
    return dict(speed=sum(vel) / len(vel), amp=amp, perim=perim,
                net=net_speed(on), n=len(on),
                period=csv_period(rows))


def csv_period(rows, dt=0.1, f_lo=0.2, f_hi=3.5):
    # gait period from the 10 hz csv periodogram of the head curvature:
    # the 0.25 s arbiter snapshots alias above 2 hz (errata 9)
    on = [x for x in rows if float(x["serotonin"]) < 0.3 and float(x["t_s"]) > 5]
    if not on:
        return 0.0
    sig = [float(x["k_head"]) for x in on]
    n = len(sig)
    mean = sum(sig) / n
    sig = [x - mean for x in sig]
    best_f, best_p = 0.0, -1.0
    for k in range(1, n // 2):
        f = k / (n * dt)
        if f < f_lo or f > f_hi:
            continue
        re = sum(sig[i] * math.cos(2.0 * math.pi * k * i / n) for i in range(n))
        im = sum(sig[i] * math.sin(2.0 * math.pi * k * i / n) for i in range(n))
        p = re * re + im * im
        if p > best_p:
            best_f, best_p = f, p
    return 1.0 / best_f if best_f else 0.0


def net_speed(on, win_s=10.0):
    # net crawl speed: per window chord displacement over window time,
    # median over windows. mean |vel| counts a standing oscillation as
    # speed (docs/errata.md item 6)
    ii = int(win_s * 10)
    vals = []
    for i in range(0, len(on) - ii + 1, ii):
        w = on[i:i + ii]
        x0, y0 = float(w[0]["head_x_mm"]), float(w[0]["head_y_mm"])
        x1, y1 = float(w[-1]["head_x_mm"]), float(w[-1]["head_y_mm"])
        dt = float(w[-1]["t_s"]) - float(w[0]["t_s"])
        if dt > 0:
            vals.append(math.hypot(x1 - x0, y1 - y0) / dt)
    vals.sort()
    return vals[len(vals) // 2] if vals else 0.0


def global_freq(snaps, dt=0.25, f_lo=0.2, f_hi=3.5):
    # global periodogram of the whole curvature field over the crawl
    # windows. the window median frequency flips to a harmonic on
    # half the seeds (errata 8); the global peak is the gait
    nt = len(snaps)
    ns = len(snaps[0])

    def power(f):
        step = cmath.exp(-1j * 2 * math.pi * f * dt)
        p = 0.0
        for j in range(ns):
            acc = 0j
            z = 1.0 + 0j
            for t in range(nt):
                acc += snaps[t][j] * z
                z *= step
            p += acc.real * acc.real + acc.imag * acc.imag
        return p

    best_f, best_p = 0.0, -1.0
    f = f_lo
    while f <= f_hi:
        p = power(f)
        if p > best_p:
            best_f, best_p = f, p
        f += 0.02
    f = max(f_lo, best_f - 0.03)
    while f <= min(f_hi, best_f + 0.03):
        p = power(f)
        if p > best_p:
            best_f, best_p = f, p
        f += 0.001
    return best_f, best_p


def gait(logpath):
    # full field gait readout: period from the global field periodogram,
    # node ratio and traveling fraction from the window scan
    snaps = wave_arbiter.load(logpath)
    stats = wave_arbiter.scan(snaps)
    if not stats:
        return dict(period=0.0, node=0.0, trav=0.0, lam=0.0, fpow=0.0)
    freq, fpow = global_freq(snaps)
    _ = freq
    lam = [2 * math.pi / abs(s["slope"]) / wave_arbiter.N
           for s in stats if abs(s["slope"]) > 1e-6]
    return dict(node=st.median([s["node"] for s in stats]),
                trav=sum(1 for s in stats if s["traveling"]) / len(stats),
                lam=st.median(lam) if lam else 0.0, fpow=fpow)


def ci(v):
    m = st.mean(v)
    h = 1.96 * st.stdev(v) / (len(v) ** 0.5) if len(v) > 1 else 0.0
    return m, h


def main():
    if not os.path.exists(os.path.dirname(OUT)):
        os.makedirs(os.path.dirname(OUT))
    build(True)
    rows = []
    for seed in SEEDS:
        c_csv, c_log = run(seed, "")
        a_csv, a_log = run(seed, "--ablate AVB")
        c = measure(c_csv)
        c.update(gait(c_log))  # adds node, trav, lam; period stays csv
        a = measure(a_csv)
        ratio = a["speed"] / c["speed"] if c["speed"] else 0.0
        rows.append((seed, c, a, ratio))
        print("s%-2d net %.3f amp %.2f T %.2f per %.2f node %.2f trav %.0f%% "
              "| ab %.2f"
              % (seed, c["net"], c["amp"], c["period"], c["perim"],
                 c["node"], 100 * c["trav"], ratio), flush=True)
        for p in (c_csv, c_log, a_csv, a_log):
            os.unlink(p)
    build(False)
    with open(OUT, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["seed", "speed_mm_s", "net_speed_mm_s", "bend_amp",
                    "period_s", "perimeter_ratio", "node_ratio",
                    "traveling_frac", "ablate_speed_mm_s",
                    "ablate_perimeter_ratio", "ablation_speed_ratio"])
        for seed, c, a, ratio in rows:
            w.writerow([seed, "%.4f" % c["speed"], "%.4f" % c["net"],
                        "%.4f" % c["amp"], "%.4f" % c["period"],
                        "%.4f" % c["perim"], "%.4f" % c["node"],
                        "%.4f" % c["trav"], "%.4f" % a["speed"],
                        "%.4f" % a["perim"], "%.4f" % ratio])
    print("\nmetric        mean +/- 95% ci")
    for name, key in [("speed", "speed"), ("net", "net"), ("amp", "amp"),
                      ("period", "period"), ("perim", "perim"),
                      ("node", "node"), ("trav", "trav")]:
        m, h = ci([r[1][key] for r in rows])
        print("%-12s %.3f +/- %.3f" % (name, m, h))
    m, h = ci([r[3] for r in rows])
    print("%-12s %.3f +/- %.3f" % ("ablation", m, h))
    ok = sum(1 for r in rows if r[1]["perim"] < 0.3)
    slow = sum(1 for r in rows if r[3] < 1.0)
    print("\nperim<0.3: %d/10   ablation<1.0: %d/10" % (ok, slow))
    print("wrote %s" % OUT)


if __name__ == "__main__":
    sys.exit(main())
