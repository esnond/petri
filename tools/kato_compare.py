#!/usr/bin/env python3
# neural signature check against Kato et al. 2015 (Cell 163:656, whole
# brain calcium imaging, WT_NoStim). compares the command neuron
# activation around spontaneous reversal onset in the worm with the
# model columns of the frozen csv contract.
#
# needs h5py (mat v7.3), run with the venv:
#   ~/.venv_kato/bin/python tools/kato_compare.py \
#       data/external/kato2015/WT_NoStim.mat results/v2record_s1.csv
import math
import sys

try:
    import h5py
    import numpy as np
except ImportError:
    raise SystemExit("needs h5py and numpy, run with the venv python")


def s_from_codes(a):
    return "".join(chr(int(c)) for c in np.asarray(a).ravel() if int(c) > 0)


def load_kato(path):
    """returns per session: names, traces (neurons x time), tv, states"""
    f = h5py.File(path, "r")
    g = f["WT_NoStim"]
    sessions = []
    n = g["dataset"].shape[0]
    for i in range(n):
        try:
            ref = g["NeuronNames"][i].flat[0]
            row = f[ref][:]
            names = [s_from_codes(f[row[k].flat[0]][:])
                     for k in range(row.shape[0])]
        except Exception:
            names = []
        if not names:
            continue
        tr_ref = g["deltaFOverF_bc"][i].flat[0]
        traces = np.array(f[tr_ref][:], dtype=float)
        tv = np.array(f[g["tv"][i].flat[0]][:], dtype=float).ravel()
        st = f[g["States"][i].flat[0]]
        states = {k: np.array(st[k][:]).ravel() for k in st.keys()}
        sessions.append(dict(names=names, traces=traces, tv=tv,
                             states=states))
    return sessions


def pair_mean(traces, names, pre1, pre2):
    idx = [names.index(n) for n in (pre1, pre2) if n in names]
    if not idx:
        return None
    return traces[idx].mean(axis=0)


def reversal_onsets(states):
    rev = (states["rev1"] + states["rev2"] + states["revsus"]) > 0.5
    return np.where(rev[1:] & ~rev[:-1])[0] + 1


def kato_profile(sessions, win_s=10.0):
    """mean df/f before vs after reversal onset, per neuron class"""
    out = {}
    for sess in sessions:
        names = sess["names"]
        tv = sess["tv"]
        dt = tv[1] - tv[0] if len(tv) > 1 else 0.34
        n_pre = int(round(win_s / dt))
        n_post = int(round(win_s / dt))
        onsets = reversal_onsets(sess["states"])
        for key, a, b in (("ava", "AVAL", "AVAR"), ("avb", "AVBL", "AVBR"),
                          ("aib", "AIBL", "AIBR")):
            tr = pair_mean(sess["traces"], names, a, b)
            if tr is None:
                continue
            pre, post = [], []
            for o in onsets:
                if o - n_pre >= 0:
                    pre.append(tr[o - n_pre:o].mean())
                if o + n_post <= len(tr):
                    post.append(tr[o:o + n_post].mean())
            if pre and post:
                out.setdefault(key, []).append(
                    (float(np.mean(pre)), float(np.mean(post)),
                     len(onsets)))
    agg = {}
    for k, v in out.items():
        pre = np.mean([a for a, b, n in v]) if False else sum(a for a, b, n in v) / len(v)
        post = sum(b for a, b, n in v) / len(v)
        agg[k] = (pre, post, post - pre)
    return agg


def petri_profile(csv_path, win_s=10.0):
    rows = [l.split(",") for l in open(csv_path).read().strip().split("\n")[1:]
            if l]
    t = [float(r[0]) for r in rows]
    vel = [float(r[1]) for r in rows]
    cols = {"ava": 5, "avb": 6, "aib": 7, "aiy": 8}
    # reversal episodes like the engine counts them: a contiguous run
    # below -0.02 mm/s lasting at least 0.5 s
    on = []
    i = 0
    while i < len(vel):
        if vel[i] < -0.02:
            j = i
            while j < len(vel) and vel[j] < -0.02:
                j += 1
            if t[j - 1] - t[i] >= 0.5:
                on.append(i)
            i = j
        else:
            i += 1
    out = {}
    for k, c in cols.items():
        pre, post = [], []
        for i in on:
            a, b = t[i], t[i - 1]
            j0 = i
            while j0 > 0 and a - t[j0] < win_s:
                j0 -= 1
            j1 = i
            while j1 < len(t) - 1 and t[j1] - a < win_s:
                j1 += 1
            if j1 > i and j0 < i:
                pre.append(sum(float(rows[j][c]) for j in range(j0, i)) / (i - j0))
                post.append(sum(float(rows[j][c]) for j in range(i, j1)) / (j1 - i))
        if pre:
            out[k] = (sum(pre) / len(pre), sum(post) / len(post),
                      sum(p - q for p, q in zip(post, pre)) / len(pre))
    return out, len(on)


def main():
    mat = sys.argv[1] if len(sys.argv) > 1 else \
        "data/external/kato2015/WT_NoStim.mat"
    csvp = sys.argv[2] if len(sys.argv) > 2 else "results/v2record_s1.csv"
    sessions = load_kato(mat)
    k = kato_profile(sessions)
    p, nrev = petri_profile(csvp)
    print("kato 2015 WT_NoStim, sessions %d, reversal windows 10 s" % len(sessions))
    print("| class | worm before | worm after | worm delta | model before "
          "| model after | model delta |")
    print("|---|---|---|---|---|---|---|")
    for cls in ("ava", "avb", "aib"):
        w = k.get(cls, (0, 0, 0))
        m = p.get(cls, (0, 0, 0))
        print("| %s | %+.3f | %+.3f | %+.3f | %.3f | %.3f | %+.3f |"
              % (cls, w[0], w[1], w[2], m[0], m[1], m[2]))
    print("\nmodel reversals: %d" % nrev)


if __name__ == "__main__":
    main()
