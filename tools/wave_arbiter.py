#!/usr/bin/env python3
# wave arbiter, validated 2026-11-05.
# complex demodulation of the curvature profile at the gait frequency
# over 10 s windows of 250 ms snapshots from a -DCE_LOOP_DEBUG build.
# primary readout is the node ratio of the amplitude envelope:
#   flat envelope (ratio near 1) = traveling wave
#   deep nodes (ratio near 0) = standing wave
# phase slope gives direction when the wave travels, its residual
# separates a clean linear phase ramp from a standing pattern.
# the extremum advance count used before this tool was falsified:
# on synthetic waves it reads forward 21 backward 18 for a pure
# traveling wave and forward 15 backward 20 for a pure standing wave.
# usage:
#   tools/wave_arbiter.py --selftest
#   tools/wave_arbiter.py run.log [run2.log ...]
import cmath
import math
import statistics
import sys

N = 24        # fallback, the segment count is read from the snapshots
WIN = 40      # 10 s at 250 ms
STEP = 20     # 5 s

def load(path):
    out = []
    n = None
    for line in open(path):
        if not line.startswith("t="):
            continue
        txt = line.split(":", 1)[1].replace("|", " ").split()
        vals = [float(v) for v in txt]
        if n is None:
            n = len(vals)
        if len(vals) == n:
            out.append(vals)
    return out

def window_stats(snaps, dt=0.25):
    nt = len(snaps)
    n = len(snaps[0])
    if nt < 20:
        return None
    # gait frequency from the per segment periodogram. the 0.25 s
    # snapshot cadence aliases every line above the 2 hz nyquist: the
    # 1.07 hz line and its 2.93 hz alias carry equal power and the
    # argmax flipped between them across seeds (errata 9). the band is
    # 0.20..1.9 hz, the unaliased part of the snapshot spectrum
    best_w, best_p = 0.0, -1.0
    w = 2 * math.pi * 0.20
    while w <= 2 * math.pi * 1.9:
        p = 0.0
        for j in range(n):
            z = sum(snaps[t][j] * cmath.exp(-1j * w * t * dt) for t in range(nt))
            p += abs(z) ** 2
        if p > best_p:
            best_p, best_w = p, w
        w += 2 * math.pi * 0.005
    # complex demodulation at the gait frequency
    zs = [sum(snaps[t][j] * cmath.exp(-1j * best_w * t * dt) for t in range(nt))
          for j in range(n)]
    amps = [abs(z) for z in zs]
    amax = max(amps)
    if amax < 1e-9:
        return None
    node = min(amps) / amax
    # phase slope, unwrapped along the body
    ph = [cmath.phase(z) for z in zs]
    unw = [ph[0]]
    for p in ph[1:]:
        d = p - unw[-1]
        while d > math.pi:
            d -= 2 * math.pi
        while d < -math.pi:
            d += 2 * math.pi
        unw.append(unw[-1] + d)
    mj = (n - 1) / 2.0
    mp = sum(unw) / n
    num = sum((j - mj) * (unw[j] - mp) for j in range(n))
    den = sum((j - mj) ** 2 for j in range(n))
    slope = num / den
    resid = max(abs(unw[j] - (mp + slope * (j - mj))) for j in range(n))
    return dict(freq=best_w / (2 * math.pi), node=node, slope=slope,
                resid=resid, n=n,
                traveling=node > 0.35 and abs(slope) > 0.08 and resid < 2.0)

def scan(snaps):
    stats = []
    for i in range(0, len(snaps) - WIN + 1, STEP):
        r = window_stats(snaps[i:i + WIN])
        if r:
            stats.append(r)
    return stats

def report(path):
    snaps = load(path)
    stats = scan(snaps)
    if not stats:
        print("%s: FAIL, %d snapshots" % (path, len(snaps)))
        return
    frac = sum(1 for r in stats if r["traveling"]) / len(stats)
    nodes = [r["node"] for r in stats]
    slopes = [r["slope"] for r in stats]
    freqs = [r["freq"] for r in stats]
    n = stats[0]["n"]
    lam = [2 * math.pi / abs(s) / n for s in slopes if abs(s) > 1e-6]
    print("%s: windows %d | traveling %.0f%% | node med %.2f "
          "[%.2f..%.2f] | slope med %+.3f | lambda med %.2f | freq med %.2f hz"
          % (path.split("/")[-1], len(stats), 100 * frac,
             statistics.median(nodes), min(nodes), max(nodes),
             statistics.median(slopes),
             statistics.median(lam) if lam else float("inf"),
             statistics.median(freqs)))

def selftest():
    import random
    random.seed(1)
    nt = WIN
    cases = [
        ("traveling lambda 1.2 body 0.76 hz",
         lambda t, j: math.cos(2 * math.pi * j / (1.2 * N)
                               - 2 * math.pi * 0.76 * 0.25 * t), True),
        ("standing lambda 1.2 body 0.76 hz",
         lambda t, j: math.cos(2 * math.pi * j / (1.2 * N))
         * math.cos(2 * math.pi * 0.76 * 0.25 * t), False),
        ("traveling lambda 0.8 body 1.0 hz",
         lambda t, j: math.cos(2 * math.pi * j / (0.8 * N)
                               - 2 * math.pi * 1.0 * 0.25 * t), True),
        ("standing lambda 0.8 body 1.0 hz",
         lambda t, j: math.cos(2 * math.pi * j / (0.8 * N))
         * math.cos(2 * math.pi * 1.0 * 0.25 * t), False),
    ]
    ok = True
    for name, fn, want in cases:
        snaps = [[fn(t, j) + 0.05 * random.gauss(0, 1) for j in range(N)]
                 for t in range(nt)]
        r = window_stats(snaps)
        good = r is not None and r["traveling"] == want
        ok = ok and good
        print("%-34s node %.2f resid %.2f -> %s %s"
              % (name, r["node"], r["resid"],
                 "traveling" if r["traveling"] else "standing",
                 "ok" if good else "FAIL"))
    return 0 if ok else 1

def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--selftest":
        return selftest()
    if len(sys.argv) < 2:
        print("usage: wave_arbiter.py --selftest | run.log ...")
        return 1
    for path in sys.argv[1:]:
        report(path)
    return 0

if __name__ == "__main__":
    sys.exit(main())
