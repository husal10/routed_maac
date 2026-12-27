"""Redraw Figure 5 of the ICAART 2027 camera-ready (fig_scaling_b8.pdf) with print-size labels.

Run from the repository root:

    python make_fig5.py figs

It reuses plot_figures.py and the 15 Oct sweep (results/2026-10-15_gpu_sweep/bench_gpu.csv), draws the figure
6.2 in wide (the full text width of the SCITEPRESS template) so that the fonts set below are the printed sizes,
shows the eleven critics of the paper, and leaves out the GPU stamp because the caption names the GPU.
It also writes fig_scaling_b16 and fig_scaling_b32 in the same style."""
import sys

import matplotlib.pyplot as plt

import plot_figures as pf

pf.DBL = 6.2

PAPER_MODES = ["dense_loop", "dense_loop_shared", "dense_flash", "block", "hybrid", "centroid", "knn", "random",
               "cluster", "lsh", "meanfield"]


def style():
    plt.rcParams.update({
        "font.family": "serif", "font.serif": ["DejaVu Serif", "Times New Roman"], "font.size": 9,
        "axes.labelsize": 9, "axes.titlesize": 9, "legend.fontsize": 8, "xtick.labelsize": 8.5, "ytick.labelsize": 8.5,
        "axes.linewidth": 0.6, "lines.linewidth": 1.3, "lines.markersize": 4.5, "axes.grid": True,
        "grid.alpha": 0.25, "grid.linewidth": 0.4, "legend.frameon": False, "pdf.fonttype": 42, "ps.fonttype": 42,
        "figure.dpi": 150, "savefig.dpi": 300, "savefig.bbox": "tight", "axes.spines.top": False,
        "axes.spines.right": False})


_legend_below = pf.legend_below
_fig_scaling = pf.fig_scaling


def legend_below(fig, axes, ncol=4):
    _legend_below(fig, axes, ncol=4)


def fig_scaling(df, out, tag, fit_min_n=512, sfx=""):
    return _fig_scaling(df, out, None, fit_min_n, sfx)


pf.style = style
pf.legend_below = legend_below
pf.fig_scaling = fig_scaling
pf.fig_speedup = lambda *a, **k: None
pf.fig_batch = lambda *a, **k: None

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "figs"
    sys.argv = ["plot_figures.py", "--bench", "results/2026-10-15_gpu_sweep/bench_gpu.csv", "--out", out,
                "--modes", *PAPER_MODES]
    pf.main()
