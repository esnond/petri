#!/usr/bin/env python3
# behavioural comparison against one Open Worm Movement Database
# recording (yemini 2013 protocol, tierpsy features, *_features.hdf5).
# needs h5py, run with the venv: ~/.venv_kato/bin/python
# usage: tools/yemini_compare.py data/external/yemini/*_features.hdf5
import sys

try:
    import h5py
    import numpy as np
except ImportError:
    raise SystemExit("needs h5py and numpy, run with the venv python")


def main():
    path = sys.argv[1]
    f = h5py.File(path, "r")
    ts = f["features_timeseries"][:]
    length = float(np.nanmedian(ts["length"]))
    speed = ts["midbody_speed"]
    fwd = ts["motion_modes"] > 0
    wl = ts["primary_wavelength"]
    print("recording: %s" % path.split("/")[-1])
    print("frames %d, length median %.0f um (%.2f mm)"
          % (len(ts), length, length / 1000.0))
    print("midbody speed median %.1f um/s = %.3f mm/s (forward %.3f)"
          % (np.nanmedian(speed), np.nanmedian(speed) / 1000.0,
             np.nanmedian(speed[fwd]) / 1000.0))
    print("wavelength median %.0f um = %.2f body lengths"
          % (np.nanmedian(wl), np.nanmedian(wl) / length))
    print("amplitude median %.1f, bend count median %.1f, forward frac %.2f"
          % (np.nanmedian(ts["max_amplitude"]),
             np.nanmedian(ts["bend_count"]), float(fwd.mean())))


if __name__ == "__main__":
    main()
