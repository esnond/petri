#!/usr/bin/env python3
# v2 figures: gates against the corridors, wavelength against the worm
# recordings, the kato command transient and the capacity arms. pure
# local data: results/v12_battery.csv and docs/validation.md numbers.
import csv
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "figures")


def gates():
    rows = list(csv.DictReader(open(os.path.join(ROOT,
                                                 "results/v12_battery.csv"))))
    def mean(k):
        return sum(float(r[k]) for r in rows) / len(rows)
    items = [("net mm/s", mean("net_speed_mm_s"), 0.15, 0.30),
             ("bend 1/mm", mean("bend_amp"), 2.0, 4.0),
             ("period s", mean("period_s"), 0.7, 1.5),
             ("ablation x", mean("ablation_speed_ratio"), 0.0, 1.0),
             ("node ratio", mean("node_ratio"), 0.35, 1.0),
             ("wavelength BL", 0.95, 0.65, 1.5)]
    fig, axes = plt.subplots(2, 3, figsize=(9, 5))
    for ax, (name, val, lo, hi) in zip(axes.flat, items):
        ax.bar(["model"], [val], color="#2a6f97")
        ax.axhspan(lo, hi, color="#90be6d", alpha=0.35, label="corridor")
        ax.set_title(name, fontsize=10)
        ax.set_ylim(0, max(hi * 1.25, val * 1.25))
        ax.tick_params(labelsize=8)
    axes.flat[0].legend(fontsize=7, loc="upper right")
    fig.suptitle("petri v2: ten seeds, 300 s, model against the literature corridors",
                 fontsize=10)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "v2_gates.png"), dpi=130)
    plt.close(fig)


def wavelength():
    worm = [0.62, 0.60, 0.59, 0.60, 0.59]
    labels = ["CB4856", "N2 2016", "N2 2009a", "N2 2009b", "N2 2010"]
    fig, ax = plt.subplots(figsize=(6, 3.4))
    ax.bar(labels, worm, color="#90be6d", label="worm (tierpsy)")
    ax.axhline(0.95, color="#2a6f97", linestyle="--", label="model 0.95")
    ax.set_ylabel("wavelength, body lengths")
    ax.set_ylim(0, 1.2)
    ax.set_title("wavelength: worm 0.59..0.62, model 0.95 (1.5x)")
    ax.tick_params(labelsize=8)
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "v2_wavelength.png"), dpi=130)
    plt.close(fig)


def kato():
    worm = [0.407, 0.141, -0.077]
    model = [0.002, 0.002, 0.001]
    x = range(3)
    fig, ax = plt.subplots(figsize=(6, 3.4))
    ax.bar([i - 0.2 for i in x], worm, 0.4, color="#90be6d", label="worm (kato 2015)")
    ax.bar([i + 0.2 for i in x], model, 0.4, color="#2a6f97", label="model")
    ax.set_xticks(list(x))
    ax.set_xticklabels(["ava", "aib", "avb"])
    ax.axhline(0, color="black", linewidth=0.6)
    ax.set_ylabel("change across reversal onset")
    ax.set_title("command transient at spontaneous reversal")
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "v2_kato.png"), dpi=130)
    plt.close(fig)


def capacity():
    arms = ["real", "shuffled", "same degree", "random"]
    cap = [1.192, 1.159, 1.149, 1.282]
    narma = [0.298, 0.252, 0.239, 0.285]
    x = range(len(arms))
    fig, ax = plt.subplots(figsize=(6, 3.4))
    ax.bar([i - 0.2 for i in x], cap, 0.4, color="#2a6f97", label="memory capacity")
    ax.bar([i + 0.2 for i in x], narma, 0.4, color="#f4a261", label="NARMA-10")
    ax.set_xticks(list(x))
    ax.set_xticklabels(arms, fontsize=8)
    ax.set_title("connectome as a reservoir: no topology advantage")
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "v2_capacity.png"), dpi=130)
    plt.close(fig)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    gates()
    wavelength()
    kato()
    capacity()
    print("wrote figures/v2_gates.png v2_wavelength.png v2_kato.png v2_capacity.png")
