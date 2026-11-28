"""Render the three cavity reactivity sensitivity figures at thesis text width."""
import csv
import math
from pathlib import Path

import matplotlib

matplotlib.use("pdf")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import FuncFormatter, LogLocator, NullFormatter


ROOT = Path(__file__).resolve().parents[1]
FIGURES = ROOT / "figures/adjoint_freefem"
ORIGINAL = ("baseline", "Original adjoint", "o", "#263548")
ADVECTION = ("advection", "Precursor advection", "D", "#007DB3")
POWER = ("interpolated_power", "Advection + interpolated power", "^", "#217453")
SMOOTH = ("smooth_lid", "Smooth lid", "D", "#9D4E86")


def label(row):
    symbol = row["label"][row["label"].find("$"):]
    if row.get("uniform_forward_source", "").endswith("rerun"):
        return symbol[:-1] + r"{}^\dagger$"
    return symbol


def decade(value, _):
    exponent = round(math.log10(value))
    return rf"$10^{{{exponent}}}$" if exponent % 2 == 0 else ""


def render(name, series):
    with (FIGURES / "data" / f"{name}.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    families = [row for row in rows if row["index_zero_based"]]
    scalars = [row for row in rows if not row["index_zero_based"]]
    assert len(families) == 10 and len(scalars) == 9
    gaps = [float(row[key]) for row in rows for key, *_ in series]
    assert all(math.isfinite(gap) and gap > 0 for gap in gaps)

    fig, axes = plt.subplots(1, 2, sharex=True, figsize=(16 / 2.54, 3.3))
    fig.subplots_adjust(left=.127, right=.985, wspace=.34, bottom=.165,
                        top=.89 if len(series) > 1 else .97)
    offsets = {1: (0.,), 2: (-.16, .16), 3: (-.24, 0., .24)}[len(series)]
    for ax, panel in zip(axes, (families, scalars)):
        if len(series) > 1:
            for y, row in enumerate(panel):
                ax.plot([float(row[key]) for key, *_ in series],
                        [y + offset for offset in offsets],
                        color="#9AA6B3", lw=.6, zorder=2)
        for (key, _, marker, colour), offset in zip(series, offsets):
            ax.scatter([float(row[key]) for row in panel],
                       [y + offset for y in range(len(panel))],
                       marker=marker, s=17, linewidths=.85,
                       facecolors="white" if len(series) == 1 else colour,
                       edgecolors=colour, zorder=3)
        ax.set_xscale("log")
        ax.set_xlim(min(gaps) / 1.55, max(gaps) * 1.55)
        ax.xaxis.set_major_locator(LogLocator(base=10, subs=(1,), numticks=100))
        ax.xaxis.set_major_formatter(FuncFormatter(decade))
        ax.xaxis.set_minor_locator(LogLocator(base=10, subs=tuple(range(2, 10)), numticks=100))
        ax.xaxis.set_minor_formatter(NullFormatter())
        ax.set_yticks(range(len(panel)), [label(row) for row in panel])
        ax.set_ylim(9.47, -.47)
        ax.tick_params(axis="y", length=0, pad=4)
        ax.tick_params(axis="x", which="major", length=3, pad=3)
        ax.tick_params(axis="x", which="minor", length=1.5, width=.55)
        ax.grid(axis="x", which="major", color="#B9C3CD", linewidth=.68)
        ax.grid(axis="x", which="minor", color="#E3E8ED", linewidth=.42)
        ax.grid(axis="y", which="major", color="#E7EBF0", linewidth=.53)
        ax.set_axisbelow(True)
        ax.spines[["top", "right", "left"]].set_visible(False)

    if len(series) > 1:
        handles = [Line2D([], [], linestyle="none", marker=marker, label=text,
                          markersize=4.5, markerfacecolor=colour, markeredgecolor=colour)
                   for _, text, marker, colour in series]
        fig.legend(handles=handles, loc="upper center", bbox_to_anchor=(.54, 1.),
                   ncol=len(series), frameon=False, columnspacing=1.25, handletextpad=.35,
                   fontsize=9.5)
    fig.supxlabel(r"Relative discrepancy (\%)", x=.55, y=.025, fontsize=11)
    fig.savefig(FIGURES / f"{name}.pdf", facecolor="white")
    plt.close(fig)


def main():
    plt.rcParams.update({
        "text.usetex": True,
        "font.family": "serif",
        "text.latex.preamble": r"\usepackage[T1]{fontenc}\usepackage{lmodern}\usepackage{amsmath}",
        "font.size": 10.5,
        "axes.edgecolor": "#778391",
    })
    render("forward-fd-vs-centred-fd", (("uniform_forward", "", "s", "#9D4E86"),))
    render("adjoints-vs-centred-fd", (ORIGINAL, ADVECTION, POWER))
    render("sharp-vs-smooth-lid-sensitivities",
           (("interpolated_power", "Sharp lid", "^", "#217453"), SMOOTH))


if __name__ == "__main__":
    main()
