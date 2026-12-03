"""Render the cavity reactivity sensitivity figures at their thesis sizes."""
import csv
import math
from itertools import groupby
from pathlib import Path

import matplotlib

matplotlib.use("pdf")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from matplotlib.ticker import FuncFormatter, LogLocator, MaxNLocator, NullFormatter


ROOT = Path(__file__).resolve().parents[1]
FIGURES = ROOT / "figures/adjoint_freefem"
FORWARD = ("forward_gap", "Uniform forward FD", "s", "#9D4E86")
ADAPTED_FORWARD = ("adapted_forward_gap", "Adapted forward FD", "o", "#0072A8")
SHARP = ("sharp_gap", "Sharp lid", "o", "#0072A8")
SMOOTH = ("smooth_gap", "Smooth lid", "D", "#A15532")
BAR_SERIES = (("sharp_fd", "FD", "#525252"), ("sharp_adjoint", "Adjoint", "#0072A8"))
BAR_FAMILIES = {
    "D": ("diffusion_coefficients", r"D^g", r"\mathrm{pcm}/\mathrm{cm}", 1e3),
    "SIGMA_T": ("total_cross_sections", r"\Sigma_t^g", r"\mathrm{pcm}/\mathrm{cm}^{-1}", 1e7),
    "SIGMA_F": ("fission_cross_sections", r"\Sigma_f^g", r"\mathrm{pcm}/\mathrm{cm}^{-1}", 1e7),
    "SIGMA_S": ("sigma_s_matrix_3d", r"\Sigma_s^{g\to g'}", r"\mathrm{pcm}/\mathrm{cm}^{-1}", 1e7),
    "NU_neut": ("neutron_yield", r"\nu^g", r"\mathrm{pcm}", 1e5),
    "E_FISS": ("fission_energy", r"\kappa^g", r"\mathrm{pcm}/(\mathrm{MeV}/\mathrm{fission})", 1.602176634e-8),
    "CHI_P": ("prompt_spectrum", r"\chi_p^g", r"\mathrm{pcm}", 1e5),
    "CHI_D": ("delayed_spectrum", r"\chi_d^g", r"\mathrm{pcm}", 1e5),
    "LAMBDA": ("delayed_neutron_decay_constants", r"\lambda_i", r"\mathrm{pcm}/\mathrm{s}^{-1}", 1e5),
    "BETA": ("delayed_neutron_fractions", r"\beta^i", r"\mathrm{pcm}/\mathrm{pcm}", 1),
}


def label(row):
    return row["label"][row["label"].find("$"):]


def decade(value, _):
    exponent = round(math.log10(value))
    return rf"$10^{{{exponent}}}$" if exponent % 2 == 0 else ""


def discrepancy(candidate, reference):
    return 100 * abs(candidate - reference) / abs(reference)


def render_discrepancies(name, rows, series):
    def largest_gap(row):
        return max(row[key] for key, *_ in series)

    grouped = groupby(
        sorted((row for row in rows if row["index_zero_based"]), key=lambda row: row["family"]),
        key=lambda row: row["family"],
    )
    representatives = [max(group, key=largest_gap) for _, group in grouped]
    families = sorted(representatives, key=largest_gap, reverse=True)
    scalars = sorted((row for row in rows if not row["index_zero_based"]),
                     key=largest_gap, reverse=True)
    assert len(families) == len(BAR_FAMILIES) and len(scalars) == 9
    fields = ("family", "index_zero_based", "label", *(key for key, *_ in series))
    if FORWARD in series:
        fields += ("uniform_forward_source",)
    with (FIGURES / "data" / f"{name}.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore", lineterminator="\n")
        writer.writeheader()
        writer.writerows(families + scalars)
    rows = families + scalars
    gaps = [float(row[key]) for row in rows for key, *_ in series]
    assert all(math.isfinite(gap) and gap > 0 for gap in gaps)

    fig, axes = plt.subplots(1, 2, sharex=True, figsize=(16 / 2.54, 3.3))
    fig.subplots_adjust(left=.127, right=.985, wspace=.34, bottom=.165,
                        top=.89 if len(series) > 1 else .97)
    offsets = (0.,) if len(series) == 1 else (-.16, .16)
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
        labels = [label(row) for row in panel]
        ax.set_yticks(range(len(panel)), labels)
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


def render_bars(rows):
    for family, (filename, symbol, units, factor) in BAR_FAMILIES.items():
        group = [row for row in rows if row["family"] == family]
        if family == "SIGMA_S":
            group.sort(key=lambda row: tuple(map(int, row["index_zero_based"].split(","))))
        else:
            group.sort(key=lambda row: int(row["index_zero_based"]))
        is_matrix = family == "SIGMA_S"
        exponent = 6 if family.startswith("SIGMA_") else 0
        scale = rf"10^{{{exponent}}}\," if exponent else ""
        axis_label = rf"$\partial\varrho/\partial {symbol}\;[{scale}{units}]$"
        fig = plt.figure(figsize=(7.84 / 2.54, 3.2))
        if is_matrix:
            ax = fig.add_axes((.015, .04, .81, .83), projection="3d")
            ax.view_init(elev=25, azim=-55)
            source, destination = zip(*(tuple(int(i) + 1 for i in row["index_zero_based"].split(","))
                                        for row in group))
            for offset, (key, _, colour) in zip((-.34, 0), BAR_SERIES):
                heights = [row[key] * factor / 10**exponent for row in group]
                ax.bar3d([i + offset for i in destination], [i - .33 for i in source],
                         [0] * len(group), .33, .66, heights, color=colour,
                         edgecolor="white", linewidth=.22)
            ax.set(xticks=range(1, 7), yticks=range(1, 7))
            ax.set_xlabel(r"Destination $g'$", labelpad=0)
            ax.set_ylabel(r"Source $g$", labelpad=0)
            ax.zaxis.set_major_locator(MaxNLocator(4))
            ax.tick_params(pad=0)
            fig.text(.955, .46, axis_label, rotation=90, ha="center", va="center")
        else:
            ax = fig.add_axes((.29, .15, .68, .68))
            positions = [int(row["index_zero_based"]) + 1 for row in group]
            for offset, (key, _, colour) in zip((-.2, .2), BAR_SERIES):
                ax.bar([i + offset for i in positions],
                       [row[key] * factor / 10**exponent for row in group],
                       width=.40, color=colour, linewidth=0)
            group_label = r"Precursor group $i$" if family in {"BETA", "LAMBDA"} else r"Neutron group $g$"
            ax.set(xticks=positions, xlabel=group_label, ylabel=axis_label)
            ax.yaxis.set_major_locator(MaxNLocator(5))
            ax.tick_params(axis="both", pad=2)
            ax.grid(axis="y", color="#E3E8ED", linewidth=.55)
            ax.set_axisbelow(True)
            ax.axhline(0, color="#525252", linewidth=.6)
        handles = [Patch(color=colour, label=legend) for _, legend, colour in BAR_SERIES]
        fig.legend(handles=handles, loc="upper center", bbox_to_anchor=(.56, .985),
                   frameon=False, ncol=2, handlelength=.85, columnspacing=.9,
                   handletextpad=.45)
        fig.savefig(FIGURES / "sensitivities" / f"{filename}.pdf", facecolor="white")
        plt.close(fig)


def main():
    plt.rcParams.update({
        "text.usetex": True,
        "font.family": "serif",
        "text.latex.preamble": r"\usepackage[T1]{fontenc}\usepackage{lmodern}\usepackage{amsmath}",
        "font.size": 10.5,
        "axes.edgecolor": "#778391",
    })
    with (FIGURES / "data" / "reactivity-sensitivities.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == len({(row["family"], row["index_zero_based"]) for row in rows}) == 103
    for row in rows:
        for field in ("uniform_forward", "adapted_forward", "sharp_fd", "smooth_fd", "sharp_adjoint", "smooth_adjoint"):
            row[field] = float(row[field])
        row["forward_gap"] = discrepancy(row["uniform_forward"], row["sharp_fd"])
        row["adapted_forward_gap"] = discrepancy(row["adapted_forward"], row["sharp_fd"])
        row["sharp_gap"] = discrepancy(row["sharp_adjoint"], row["sharp_fd"])
        row["smooth_gap"] = discrepancy(row["smooth_adjoint"], row["smooth_fd"])
    render_discrepancies("forward-fd-vs-centred-fd", rows, (FORWARD, ADAPTED_FORWARD))
    render_bars(rows)
    render_discrepancies("sharp-vs-smooth-lid-sensitivities", rows, (SHARP, SMOOTH))


if __name__ == "__main__":
    main()
