#!/usr/bin/env python3
"""Draw the partitioned solution workflow for the coupled MSR adjoint."""

import argparse
from dataclasses import dataclass
from pathlib import Path
import subprocess

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Polygon


REPO_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_OUTPUT_PATH = (
    REPO_ROOT / "figures" / "adjoint_freefem" / "solution_strategy.pdf"
)

# main.tex uses A4 paper with 25 mm margins, hence a 160 mm \linewidth.
LINEWIDTH_MM = 160.0
FIGURE_WIDTH_IN = LINEWIDTH_MM / 25.4
TEXT_FONTSIZE = 11.0
HEADING_FONTSIZE = 12.0

LATIN_MODERN_FONT_FILES = (
    "lmroman12-regular.otf",
    "lmroman12-bold.otf",
    "lmroman12-italic.otf",
    "lmroman12-bolditalic.otf",
)

NEUTRONICS_FILL = "#e9f0f6"
THERMAL_HYDRAULICS_FILL = "#eaf1e7"
CONSTRAINT_FILL = "#f1ede5"
NEUTRAL_FILL = "#f2f2f2"
PANEL_FILL = "#fbfbfb"
PANEL_EDGE = "#a8a8a8"
TEXT_COLOUR = "#202020"
ARROW_STYLE = {"color": TEXT_COLOUR, "linewidth": 1.0}


@dataclass(frozen=True)
class Node:
    patch: object
    centre: tuple[float, float]


def parse_args():
    parser = argparse.ArgumentParser(
        description="Draw the initialisation and block iteration of the adjoint solver."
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
        help="render text with LaTeX (default: enabled)",
    )
    return parser.parse_args()


def register_latin_modern():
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
        )
    mpl.rcParams.update(settings)


def panel(ax, x, y, width, height, title, font_scale, dashed=False):
    ax.add_patch(
        FancyBboxPatch(
            (x, y),
            width,
            height,
            boxstyle="round,pad=0.03,rounding_size=0.12",
            facecolor=PANEL_FILL,
            edgecolor=PANEL_EDGE,
            linewidth=1.0,
            linestyle=(0, (5, 3)) if dashed else "-",
            zorder=0,
        )
    )
    ax.text(
        x + 0.22,
        y + height - 0.20,
        title,
        ha="left",
        va="top",
        fontsize=HEADING_FONTSIZE * font_scale,
        fontweight="bold",
        color="#4f4f4f",
        zorder=6,
    )


def box(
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
    linewidth=1.0,
):
    patch = FancyBboxPatch(
        (x, y),
        width,
        height,
        boxstyle=(
            "square,pad=0.03"
            if square
            else "round,pad=0.03,rounding_size=0.10"
        ),
        facecolor=facecolor,
        edgecolor="#555555",
        linewidth=linewidth,
        zorder=3,
    )
    ax.add_patch(patch)
    centre_x = x + width / 2
    ax.text(
        centre_x,
        y + 0.72 * height,
        title,
        ha="center",
        va="center",
        fontsize=HEADING_FONTSIZE * font_scale,
        fontweight="bold",
        zorder=6,
    )
    ax.text(
        centre_x,
        y + 0.27 * height,
        detail,
        ha="center",
        va="center",
        fontsize=TEXT_FONTSIZE * font_scale,
        zorder=6,
    )
    return Node(patch, (centre_x, y + height / 2))


def diamond(ax, centre, half_width, half_height, text, font_scale):
    cx, cy = centre
    vertices = [
        (cx, cy + half_height),
        (cx + half_width, cy),
        (cx, cy - half_height),
        (cx - half_width, cy),
    ]
    patch = Polygon(
        vertices,
        closed=True,
        facecolor=NEUTRAL_FILL,
        edgecolor="#555555",
        linewidth=1.0,
        zorder=3,
    )
    ax.add_patch(patch)
    ax.text(
        cx,
        cy,
        text,
        ha="center",
        va="center",
        fontsize=TEXT_FONTSIZE * font_scale,
        fontweight="bold",
        zorder=6,
    )
    return Node(patch, centre)


def arrow(ax, start, end, *, patch_a=None, patch_b=None, arrowstyle="->"):
    result = FancyArrowPatch(
        start,
        end,
        patchA=patch_a,
        patchB=patch_b,
        arrowstyle=arrowstyle,
        mutation_scale=11,
        shrinkA=0,
        shrinkB=0,
        zorder=4,
        **ARROW_STYLE,
    )
    ax.add_patch(result)
    return result


def arrow_between(
    ax,
    source,
    target,
    *,
    start_offset=(0.0, 0.0),
    end_offset=(0.0, 0.0),
):
    return arrow(
        ax,
        (
            source.centre[0] + start_offset[0],
            source.centre[1] + start_offset[1],
        ),
        (
            target.centre[0] + end_offset[0],
            target.centre[1] + end_offset[1],
        ),
        patch_a=source.patch,
        patch_b=target.patch,
    )


def label(ax, x, y, text, font_scale, *, ha="left"):
    ax.text(
        x,
        y,
        text,
        ha=ha,
        va="center",
        fontsize=TEXT_FONTSIZE * font_scale,
        zorder=7,
    )


def draw_workflow(ax, font_scale):
    # Shared inputs, placed above the initialisation panel as in the direct
    # solution-strategy figure.
    direct = box(
        ax,
        2.25,
        15.65,
        7.50,
        0.95,
        "Problem data and converged direct solution",
        r"Mesh and coefficients; $(k_{\mathrm{eff}},\varphi,u,T,p_{\mathrm{fis}})$",
        facecolor=NEUTRAL_FILL,
        font_scale=font_scale,
        square=True,
    )

    panel(ax, 0.15, 10.55, 11.70, 4.80, "Initialisation", font_scale)

    eigenmode = box(
        ax,
        0.40,
        13.05,
        5.25,
        1.15,
        "Adjoint neutronics initialisation",
        r"Shifted eigenproblem ($\sigma=1$): $(\phi_0^*,c_0^*)$",
        facecolor=NEUTRONICS_FILL,
        font_scale=font_scale,
    )
    normalise_initial = box(
        ax,
        0.55,
        10.90,
        4.95,
        1.10,
        "Response normalisation",
        r"Scale $(\phi_0^*,c_0^*)$ so that $f(\varphi,\varphi^*)=-1$",
        facecolor=CONSTRAINT_FILL,
        font_scale=font_scale,
    )
    zero_initial = box(
        ax,
        6.50,
        12.25,
        5.00,
        1.10,
        "Other adjoint variables",
        r"$(u^*,p^*,T^*)^0=0,\qquad P^{*,0}=0$",
        facecolor=THERMAL_HYDRAULICS_FILL,
        font_scale=font_scale,
    )
    initial_state = box(
        ax,
        3.50,
        9.25,
        5.00,
        0.95,
        "Initial adjoint state",
        r"$(\phi^*,c^*,u^*,p^*,T^*,P^*)^0$",
        facecolor=NEUTRAL_FILL,
        font_scale=font_scale,
        square=True,
        linewidth=1.25,
    )

    arrow_between(
        ax,
        direct,
        eigenmode,
        start_offset=(-2.00, -0.18),
        end_offset=(-0.85, 0.25),
    )
    label(ax, 3.60, 14.75, r"fixed $u,T$", font_scale)
    arrow_between(
        ax,
        direct,
        zero_initial,
        start_offset=(1.35, -0.18),
        end_offset=(-0.75, 0.25),
    )
    arrow_between(ax, eigenmode, normalise_initial)
    label(ax, 3.25, 12.42, r"$(\phi_0^*,c_0^*)$", font_scale)
    arrow_between(
        ax,
        normalise_initial,
        initial_state,
        start_offset=(0.75, -0.20),
        end_offset=(-0.75, 0.20),
    )
    arrow_between(
        ax,
        zero_initial,
        initial_state,
        start_offset=(-0.75, -0.20),
        end_offset=(0.75, 0.20),
    )

    panel(
        ax,
        0.15,
        1.20,
        11.70,
        7.70,
        "Block Gauss--Seidel iteration",
        font_scale,
        dashed=True,
    )
    label(ax, 11.40, 8.60, r"$n=0,1,\ldots$", font_scale, ha="right")

    thermal_hydraulics = box(
        ax,
        3.30,
        7.45,
        5.40,
        0.85,
        "Thermal-hydraulics adjoint",
        r"Solve for $(u^*,p^*,T^*)^{n+1}$",
        facecolor=THERMAL_HYDRAULICS_FILL,
        font_scale=font_scale,
    )
    power = box(
        ax,
        3.30,
        6.20,
        5.40,
        0.85,
        "Power multiplier update",
        r"$P^{*,n+1}=\int_\Omega T^{*,n+1}p_{\mathrm{fis}}/P_{\mathrm{fis}}\,\mathrm{d}x$",
        facecolor=CONSTRAINT_FILL,
        font_scale=font_scale,
    )
    flux = box(
        ax,
        3.30,
        4.95,
        5.40,
        0.85,
        "Adjoint flux solve",
        r"Solve for $\phi^{*,n+1}$",
        facecolor=NEUTRONICS_FILL,
        font_scale=font_scale,
    )
    precursors = box(
        ax,
        3.30,
        3.70,
        5.40,
        0.85,
        "Adjoint precursor solve",
        r"Solve for $c^{*,n+1}$",
        facecolor=NEUTRONICS_FILL,
        font_scale=font_scale,
    )
    normalise = box(
        ax,
        3.30,
        2.45,
        5.40,
        0.85,
        "Response normalisation",
        r"Rescale $(\phi^*,c^*)^{n+1}$ so that $f(\varphi,\varphi^*)=-1$",
        facecolor=CONSTRAINT_FILL,
        font_scale=font_scale,
    )
    convergence = diamond(
        ax,
        (6.00, 1.77),
        1.45,
        0.36,
        "Converged?",
        font_scale,
    )
    converged_state = box(
        ax,
        3.50,
        -0.10,
        5.00,
        0.75,
        "Converged adjoint state",
        r"$(\phi^*,c^*,u^*,p^*,T^*,P^*)$",
        facecolor=NEUTRAL_FILL,
        font_scale=font_scale,
        square=True,
        linewidth=1.25,
    )

    arrow_between(ax, initial_state, thermal_hydraulics)
    arrow_between(ax, thermal_hydraulics, power)
    arrow_between(ax, power, flux)
    arrow_between(ax, flux, precursors)
    arrow_between(ax, precursors, normalise)
    arrow_between(ax, normalise, convergence)
    arrow_between(ax, convergence, converged_state)
    label(ax, 6.40, 0.96, "yes", font_scale)

    return_x = 9.90
    arrow(
        ax,
        convergence.centre,
        (return_x, convergence.centre[1]),
        patch_a=convergence.patch,
        arrowstyle="-",
    )
    ax.plot(
        [return_x, return_x],
        [convergence.centre[1], thermal_hydraulics.centre[1]],
        zorder=4,
        **ARROW_STYLE,
    )
    arrow(
        ax,
        (return_x, thermal_hydraulics.centre[1]),
        thermal_hydraulics.centre,
        patch_b=thermal_hydraulics.patch,
    )
    label(ax, 7.75, 1.97, "no", font_scale)
    label(ax, 10.15, 4.75, r"$n\leftarrow n+1$", font_scale)


def save_figure(fig, output_path):
    output_path = output_path.expanduser()
    if not output_path.is_absolute():
        output_path = Path.cwd() / output_path
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.subplots_adjust(left=0.0, bottom=0.0, right=1.0, top=1.0)
    fig.savefig(output_path, bbox_inches=None, pad_inches=0)
    plt.close(fig)
    print(f"Produced file: {output_path}")


def main(output_path, font_scale, use_tex):
    configure_matplotlib(font_scale, use_tex)
    figure_height = FIGURE_WIDTH_IN * 17.10 / 12.0
    fig, ax = plt.subplots(figsize=(FIGURE_WIDTH_IN, figure_height))
    ax.set_xlim(0.0, 12.0)
    ax.set_ylim(-0.35, 16.75)
    ax.set_aspect("equal", adjustable="box")
    ax.set_axis_off()
    draw_workflow(ax, font_scale)
    save_figure(fig, output_path)


if __name__ == "__main__":
    arguments = parse_args()
    main(arguments.output, arguments.font_scale, arguments.usetex)
