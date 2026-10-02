#!/usr/bin/env python3
"""Draw the coupling structure of the periodic 1D MSR model."""

import argparse
from dataclasses import dataclass
from pathlib import Path
import subprocess

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

REPO_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_OUTPUT_PATH = REPO_ROOT / "figures" / "msr1D" / "coupling.pdf"

# main.tex uses A4 paper with 25 mm margins, hence a 160 mm \linewidth.
LINEWIDTH_MM = 160.0
FIGURE_WIDTH_IN = LINEWIDTH_MM / 25.4

TEXT_FONTSIZE = 12
HEADING_FONTSIZE = 12

LATIN_MODERN_FONT_FILES = (
    "lmroman12-regular.otf",
    "lmroman12-bold.otf",
    "lmroman12-italic.otf",
    "lmroman12-bolditalic.otf",
)

# Use the same physics colours as the Chapter 2 and cavity diagrams.
NEUTRONICS_FILL = "#e9f0f6"
DECAY_HEAT_FILL = "#f4ebda"
ENERGY_FILL = "#f6e9e7"
PANEL_FILL = "#fbfbfa"
PANEL_EDGE = "#a8a8a8"
BOX_EDGE = "#555555"
TEXT_COLOUR = "#202020"

STRONG_STYLE = {
    "color": "#202020",
    "linewidth": 1.0,
    "linestyle": "-",
}
WEAK_STYLE = {
    "color": "#505050",
    "linewidth": 1.0,
    "linestyle": (0, (5, 3)),
}


@dataclass(frozen=True)
class Node:
    patch: object
    centre: tuple[float, float]


def parse_args():
    parser = argparse.ArgumentParser(
        description="Draw the coupling structure of the periodic 1D MSR model."
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT_PATH,
        help=f"output PDF path (default: {DEFAULT_OUTPUT_PATH})",
    )
    parser.add_argument(
        "--font-scale",
        type=float,
        default=1.0,
        help="multiply every figure font size by this value (default: 1.0)",
    )
    parser.add_argument(
        "--usetex",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="render text through LaTeX (default: enabled)",
    )
    return parser.parse_args()


def register_latin_modern():
    """Register the Latin Modern optical size used by the thesis."""
    registered = False
    for filename in LATIN_MODERN_FONT_FILES:
        try:
            result = subprocess.run(
                ["kpsewhich", filename],
                check=False,
                capture_output=True,
                text=True,
            )
        except FileNotFoundError:
            break

        font_path = Path(result.stdout.strip())
        if result.returncode == 0 and font_path.is_file():
            font_manager.fontManager.addfont(font_path)
            registered = True

    return registered


def configure_matplotlib(font_scale, use_tex):
    if font_scale <= 0:
        raise ValueError("--font-scale must be strictly positive")

    font_family = "Latin Modern Roman" if register_latin_modern() else "cmr10"
    settings = {
        "text.usetex": use_tex,
        "font.family": font_family,
        "font.size": TEXT_FONTSIZE * font_scale,
        "mathtext.fontset": "cm",
        "text.color": TEXT_COLOUR,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
    }
    if use_tex:
        settings["text.latex.preamble"] = (
            r"\usepackage[T1]{fontenc}"
            r"\usepackage{lmodern}"
            r"\usepackage{amsmath}"
            r"\usepackage{amssymb}"
            r"\usepackage{physics}"
        )
    mpl.rcParams.update(settings)


def rounded_box(
    ax,
    x,
    y,
    width,
    height,
    title,
    detail,
    *,
    facecolor,
    font_scale,
    square=False,
):
    boxstyle = "square,pad=0.03" if square else "round,pad=0.03,rounding_size=0.10"
    patch = FancyBboxPatch(
        (x, y),
        width,
        height,
        boxstyle=boxstyle,
        facecolor=facecolor,
        edgecolor=BOX_EDGE,
        linewidth=1.0,
        zorder=3,
    )
    ax.add_patch(patch)

    centre_x = x + width / 2
    title_fraction = 0.84 if "\n" in detail else 0.76
    ax.text(
        centre_x,
        y + title_fraction * height,
        title,
        ha="center",
        va="center",
        fontsize=HEADING_FONTSIZE * font_scale,
        fontweight="bold",
        zorder=6,
    )
    ax.text(
        centre_x,
        y + 0.31 * height,
        detail,
        ha="center",
        va="center",
        fontsize=TEXT_FONTSIZE * font_scale,
        linespacing=1.05,
        zorder=6,
    )
    return Node(patch=patch, centre=(centre_x, y + height / 2))


def arrow_between(
    ax,
    source,
    target,
    *,
    start_offset=(0.0, 0.0),
    end_offset=(0.0, 0.0),
    style=STRONG_STYLE,
    connectionstyle="arc3,rad=0",
    mutation_scale=11,
):
    start = (
        source.centre[0] + start_offset[0],
        source.centre[1] + start_offset[1],
    )
    end = (
        target.centre[0] + end_offset[0],
        target.centre[1] + end_offset[1],
    )
    patch = FancyArrowPatch(
        start,
        end,
        arrowstyle="->",
        mutation_scale=mutation_scale,
        connectionstyle=connectionstyle,
        patchA=source.patch,
        patchB=target.patch,
        shrinkA=0,
        shrinkB=0,
        zorder=4,
        **style,
    )
    ax.add_patch(patch)
    return patch


def arrow_label(ax, x, y, text, font_scale, *, ha="center", va="center"):
    ax.text(
        x,
        y,
        text,
        ha=ha,
        va=va,
        fontsize=TEXT_FONTSIZE * font_scale,
        zorder=7,
    )


def draw_model(ax, font_scale):
    ax.add_patch(
        FancyBboxPatch(
            (0.25, 0.15),
            8.65,
            5.50,
            boxstyle="round,pad=0.02,rounding_size=0.12",
            facecolor=PANEL_FILL,
            edgecolor=PANEL_EDGE,
            linewidth=0.9,
            zorder=0,
        )
    )
    ax.text(
        0.52,
        5.40,
        (
            r"Common periodic 1D fuel-salt loop "
            r"$\Omega=\bqty{0,\ell_{\mathrm{tot}}}$,"
            "\n"
            r"flow velocity $u$, and salt material properties"
        ),
        ha="left",
        va="top",
        fontsize=TEXT_FONTSIZE * font_scale,
        linespacing=1.25,
        color="#4f4f4f",
        zorder=6,
    )

    neutronics = rounded_box(
        ax,
        3.00,
        3.35,
        2.95,
        1.10,
        "Neutronics",
        r"$(\phi,c,k_{\mathrm{eff}})$",
        facecolor=NEUTRONICS_FILL,
        font_scale=font_scale,
    )
    decay_heat = rounded_box(
        ax,
        0.75,
        0.55,
        2.60,
        1.20,
        "Decay heat",
        r"$d=(d_i)_{i=1,\ldots,N_h}$",
        facecolor=DECAY_HEAT_FILL,
        font_scale=font_scale,
    )
    energy = rounded_box(
        ax,
        5.55,
        0.55,
        2.60,
        1.20,
        "Energy balance",
        r"$T$",
        facecolor=ENERGY_FILL,
        font_scale=font_scale,
    )

    # Neutronics -> decay heat: this is the source of the DHP balance.
    arrow_between(
        ax,
        neutronics,
        decay_heat,
        start_offset=(-1.15, -0.15),
        end_offset=(-0.40, 0.25),
        style=STRONG_STYLE,
        connectionstyle="arc3,rad=0.08",
    )
    arrow_label(
        ax,
        2.15,
        2.67,
        r"$\beta_i^h p_{\mathrm{fis}}$",
        font_scale,
        ha="right",
    )

    # Neutronics -> energy balance: dominant prompt-fission contribution.
    arrow_between(
        ax,
        neutronics,
        energy,
        start_offset=(1.05, -0.15),
        end_offset=(0.10, 0.25),
        style=STRONG_STYLE,
        connectionstyle="arc3,rad=-0.06",
    )
    arrow_label(
        ax,
        6.00,
        2.60,
        r"$\pqty{1-\sum_i\beta_i^h}p_{\mathrm{fis}}$",
        font_scale,
        ha="right",
    )

    # Decay heat -> energy balance: delayed contribution to the heat source.
    arrow_between(
        ax,
        decay_heat,
        energy,
        start_offset=(0.80, 0.05),
        end_offset=(-0.80, 0.05),
        style=WEAK_STYLE,
        connectionstyle="arc3,rad=0.08",
    )
    arrow_label(
        ax,
        4.45,
        1.47,
        r"$\sum_i\lambda_i^h d_i$",
        font_scale,
        ha="center",
    )

    # Energy -> neutronics: temperature-dependent nuclear data.
    arrow_between(
        ax,
        energy,
        neutronics,
        start_offset=(0.75, 0.22),
        end_offset=(1.20, 0.00),
        style=WEAK_STYLE,
        connectionstyle="arc3,rad=0.08",
    )
    arrow_label(ax, 7.08, 2.76, r"$T$", font_scale, ha="left")

    # Relative-strength legend, as in the benchmark coupling hierarchy.
    legend_x0, legend_x1 = 9.25, 10.35
    legend_y = 4.83
    ax.text(
        legend_x0,
        legend_y + 0.38,
        "Relative influence",
        ha="left",
        va="center",
        fontsize=HEADING_FONTSIZE * font_scale,
        fontweight="bold",
        zorder=6,
    )
    legend_items = [
        (STRONG_STYLE, "strong"),
        (WEAK_STYLE, "weak"),
    ]
    for index, (style, label) in enumerate(legend_items):
        y = legend_y - 0.40 * index
        ax.plot(
            [legend_x0, legend_x1],
            [y, y],
            color=style["color"],
            linewidth=style["linewidth"],
            linestyle=style["linestyle"],
            zorder=4,
        )
        ax.text(
            legend_x1 + 0.14,
            y,
            label,
            ha="left",
            va="center",
            fontsize=TEXT_FONTSIZE * font_scale,
            zorder=6,
        )


def save_figure(figure, output_path):
    output_path = output_path.expanduser()
    if not output_path.is_absolute():
        output_path = Path.cwd() / output_path
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Preserve the declared 160 mm canvas exactly; LaTeX includes it at
    # \linewidth without rescaling the text.
    figure.subplots_adjust(left=0.0, bottom=0.0, right=1.0, top=1.0)
    figure.savefig(output_path, bbox_inches=None, pad_inches=0)
    plt.close(figure)


def main(output_path, font_scale, use_tex):
    configure_matplotlib(font_scale, use_tex)
    figure_height = FIGURE_WIDTH_IN * 5.80 / 12.0
    figure, axis = plt.subplots(figsize=(FIGURE_WIDTH_IN, figure_height))
    axis.set_xlim(0.0, 12.0)
    axis.set_ylim(0.0, 5.80)
    axis.set_aspect("equal", adjustable="box")
    axis.set_axis_off()
    draw_model(axis, font_scale)
    save_figure(figure, output_path)


if __name__ == "__main__":
    arguments = parse_args()
    main(arguments.output, arguments.font_scale, arguments.usetex)
