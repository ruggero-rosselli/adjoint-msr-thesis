#!/usr/bin/env python3
"""Draw separate coupling and solution-workflow figures for an MSR core model."""

import argparse
from dataclasses import dataclass
from pathlib import Path
import subprocess

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Polygon


REPO_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_COUPLING_OUTPUT_PATH = (
    REPO_ROOT / "figures" / "benchmark" / "coupling_hierarchy.pdf"
)
DEFAULT_WORKFLOW_OUTPUT_PATH = (
    REPO_ROOT / "figures" / "benchmark" / "solution_strategy.pdf"
)

# main.tex uses A4 paper with 25 mm margins, hence a 160 mm \linewidth.
LINEWIDTH_MM = 160.0
FIGURE_WIDTH_IN = LINEWIDTH_MM / 25.4

# These are the only two font sizes used anywhere in either figure.
TEXT_FONTSIZE = 11.0
HEADING_FONTSIZE = 12.0

LATIN_MODERN_FONT_FILES = (
    "lmroman12-regular.otf",
    "lmroman12-bold.otf",
    "lmroman12-italic.otf",
    "lmroman12-bolditalic.otf",
)

# Restrained colours that remain distinguishable in grayscale.
NEUTRONICS_FILL = "#e9f0f6"
FLOW_FILL = "#f1ede5"
ENERGY_FILL = "#f6e9e7"
NEUTRAL_FILL = "#f2f2f2"
THERMAL_HYDRAULICS_FILL = "#eaf1e7"
PANEL_FILL = "#fbfbfb"
PANEL_EDGE = "#a8a8a8"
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
WEAKER_STYLE = {
    "color": "#6a6a6a",
    "linewidth": 1.0,
    "linestyle": (0, (1.0, 1.6)),
}


@dataclass(frozen=True)
class Node:
    patch: object
    centre: tuple[float, float]


def parse_args():
    parser = argparse.ArgumentParser(
        description=(
            "Draw the physical coupling hierarchy and the initialisation/"
            "iteration strategy for a stationary MSR core calculation."
        )
    )
    parser.add_argument(
        "--coupling-output",
        type=Path,
        default=DEFAULT_COUPLING_OUTPUT_PATH,
        help=(
            "coupling-hierarchy PDF path "
            f"(default: {DEFAULT_COUPLING_OUTPUT_PATH})"
        ),
    )
    parser.add_argument(
        "--workflow-output",
        type=Path,
        default=DEFAULT_WORKFLOW_OUTPUT_PATH,
        help=(
            "solution-workflow PDF path "
            f"(default: {DEFAULT_WORKFLOW_OUTPUT_PATH})"
        ),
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
        help=(
            "render text through an external LaTeX installation "
            "(default: enabled; use --no-usetex for Matplotlib mathtext)"
        ),
    )
    return parser.parse_args()


def register_latin_modern():
    """Register the same Latin Modern optical size used by the 12 pt thesis."""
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


def panel_frame(ax, x, y, width, height, title, font_scale):
    ax.add_patch(
        FancyBboxPatch(
            (x, y),
            width,
            height,
            boxstyle="round,pad=0.02,rounding_size=0.12",
            facecolor=PANEL_FILL,
            edgecolor=PANEL_EDGE,
            linewidth=0.9,
            zorder=0,
        )
    )
    ax.text(
        x + 0.24,
        y + height - 0.24,
        title,
        ha="left",
        va="top",
        fontsize=HEADING_FONTSIZE * font_scale,
        fontweight="bold",
        zorder=6,
    )


def rounded_box(
    ax,
    x,
    y,
    width,
    height,
    title,
    detail="",
    *,
    boxstyle="round,pad=0.03,rounding_size=0.10",
    facecolor=NEUTRAL_FILL,
    edgecolor="#555555",
    linewidth=1.0,
    font_scale=1.0,
):
    patch = FancyBboxPatch(
        (x, y),
        width,
        height,
        boxstyle=boxstyle,
        facecolor=facecolor,
        edgecolor=edgecolor,
        linewidth=linewidth,
        zorder=3,
    )
    ax.add_patch(patch)

    centre_x = x + width / 2
    if detail:
        multiline_detail = "\n" in detail
        title_fraction = 0.84 if multiline_detail else 0.76
        detail_fraction = 0.38 if multiline_detail else 0.26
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
            y + detail_fraction * height,
            detail,
            ha="center",
            va="center",
            fontsize=TEXT_FONTSIZE * font_scale,
            linespacing=1.05 if multiline_detail else 1.18,
            zorder=6,
        )
    else:
        ax.text(
            centre_x,
            y + height / 2,
            title,
            ha="center",
            va="center",
            fontsize=HEADING_FONTSIZE * font_scale,
            fontweight="bold",
            zorder=6,
        )
    return Node(patch=patch, centre=(centre_x, y + height / 2))


def data_state_box(*args, **kwargs):
    """Draw a square-cornered data or state node."""
    return rounded_box(
        *args,
        boxstyle="square,pad=0.03",
        **kwargs,
    )


def arrow(
    ax,
    start,
    end,
    *,
    style=STRONG_STYLE,
    connectionstyle="arc3,rad=0",
    arrowstyle="->",
    mutation_scale=11,
    zorder=4,
    patch_a=None,
    patch_b=None,
):
    patch = FancyArrowPatch(
        start,
        end,
        arrowstyle=arrowstyle,
        mutation_scale=mutation_scale,
        connectionstyle=connectionstyle,
        patchA=patch_a,
        patchB=patch_b,
        shrinkA=0,
        shrinkB=0,
        zorder=zorder,
        **style,
    )
    ax.add_patch(patch)
    return patch


def arrow_between(
    ax,
    source,
    target,
    *,
    start_offset=(0.0, 0.0),
    end_offset=(0.0, 0.0),
    **kwargs,
):
    start = (
        source.centre[0] + start_offset[0],
        source.centre[1] + start_offset[1],
    )
    end = (
        target.centre[0] + end_offset[0],
        target.centre[1] + end_offset[1],
    )
    return arrow(
        ax,
        start,
        end,
        patch_a=source.patch,
        patch_b=target.patch,
        **kwargs,
    )


def arrow_label(
    ax,
    x,
    y,
    text,
    *,
    font_scale=1.0,
    ha="center",
    va="center",
):
    ax.text(
        x,
        y,
        text,
        ha=ha,
        va=va,
        fontsize=TEXT_FONTSIZE * font_scale,
        zorder=7,
    )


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
        linespacing=1.1,
        zorder=6,
    )
    return Node(patch=patch, centre=centre)


def draw_coupling_panel(ax, font_scale):
    # Geometry and material data are a shared context, not a one-way coupling.
    ax.add_patch(
        FancyBboxPatch(
            (0.25, 0.15),
            8.65,
            4.95,
            boxstyle="round,pad=0.02,rounding_size=0.12",
            facecolor="#fbfbfa",
            edgecolor=PANEL_EDGE,
            linewidth=0.9,
            linestyle="-",
            zorder=0,
        )
    )
    ax.text(
        0.52,
        4.85,
        "Common geometry and material layout",
        ha="left",
        va="top",
        fontsize=HEADING_FONTSIZE * font_scale,
        fontweight="bold",
        color="#4f4f4f",
        zorder=6,
    )

    # Physics nodes.
    neutronics = rounded_box(
        ax,
        3.05,
        2.90,
        2.95,
        1.25,
        "Neutronics",
        r"$(\phi,c,k_{\mathrm{eff}})$",
        facecolor=NEUTRONICS_FILL,
        font_scale=font_scale,
    )
    flow = rounded_box(
        ax,
        0.95,
        0.60,
        3.10,
        1.25,
        "Navier Stokes",
        r"$(u,p)$",
        facecolor=FLOW_FILL,
        font_scale=font_scale,
    )
    energy = rounded_box(
        ax,
        5.35,
        0.60,
        3.10,
        1.25,
        "Energy balance",
        r"$T$",
        facecolor=ENERGY_FILL,
        font_scale=font_scale,
    )

    # Neutronics -> energy: fission power source.
    arrow_between(
        ax,
        neutronics,
        energy,
        start_offset=(0.75, -0.32),
        end_offset=(-0.65, 0.32),
        style=STRONG_STYLE,
    )
    arrow_label(
        ax,
        5.56,
        2.34,
        r"$p_{\mathrm{fis}}$",
        font_scale=font_scale,
        ha="right",
    )

    # Energy -> neutronics: temperature feedback.
    arrow_between(
        ax,
        energy,
        neutronics,
        start_offset=(0.60, 0.32),
        end_offset=(0.75, 0.10),
        style=WEAK_STYLE,
    )
    arrow_label(
        ax,
        6.88,
        2.52,
        r"$T$",
        font_scale=font_scale,
        ha="left",
    )

    # Flow -> neutronics: DNP advection.
    arrow_between(
        ax,
        flow,
        neutronics,
        start_offset=(0.78, 0.32),
        end_offset=(-0.75, -0.32),
        style=WEAKER_STYLE,
    )
    arrow_label(
        ax,
        3.32,
        2.40,
        r"$u$",
        font_scale=font_scale,
        ha="right",
    )

    # Strong two-way thermal-hydraulic coupling.
    arrow_between(
        ax,
        flow,
        energy,
        start_offset=(0.90, 0.18),
        end_offset=(-0.90, 0.18),
        style=STRONG_STYLE,
    )
    arrow_label(
        ax,
        4.70,
        1.65,
        r"$u$",
        font_scale=font_scale,
    )
    arrow_between(
        ax,
        energy,
        flow,
        start_offset=(-0.90, -0.18),
        end_offset=(0.90, -0.18),
        style=STRONG_STYLE,
    )
    arrow_label(
        ax,
        4.70,
        0.78,
        r"$T$",
        font_scale=font_scale,
    )

    # Relative-strength legend.
    legend_x0, legend_x1 = 9.25, 10.35
    legend_y = 4.28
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
        (WEAKER_STYLE, "weaker"),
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


def draw_workflow_panel(ax, font_scale):
    # Group only the solver operations used to construct the initial state.
    panel_frame(
        ax,
        0.15,
        8.35,
        11.70,
        5.45,
        "Initialisation",
        font_scale,
    )

    # Shared problem inputs.
    fixed_inputs = data_state_box(
        ax,
        2.80,
        14.15,
        7.40,
        1.00,
        "Problem data",
        r"Mesh, neutronics data, fluid properties, BCs; $T_{\mathrm{ref}},P_{\mathrm{fis}}$",
        facecolor=NEUTRAL_FILL,
        font_scale=font_scale,
    )

    # Independent neutronics and flow initialisations.
    reference_neutronics = rounded_box(
        ax,
        0.35,
        10.90,
        4.90,
        1.20,
        "Neutronics initialisation",
        r"Solve for $\left(\phi,c,k_{\mathrm{eff}}\right)^0$",
        facecolor=NEUTRONICS_FILL,
        font_scale=font_scale,
    )
    stokes = rounded_box(
        ax,
        6.55,
        12.15,
        4.90,
        1.10,
        "First flow initialisation",
        r"Solve Stokes for $\left(u^{\mathrm{S}},p^{\mathrm{S}}\right)$",
        facecolor=FLOW_FILL,
        font_scale=font_scale,
    )
    navier_stokes = rounded_box(
        ax,
        6.35,
        10.50,
        5.30,
        1.20,
        "Second flow initialisation",
        r"Iteratively solve Navier-Stokes for $\left(u,p\right)^0$",
        facecolor=FLOW_FILL,
        font_scale=font_scale,
    )

    arrow_between(
        ax,
        fixed_inputs,
        reference_neutronics,
        start_offset=(-1.25, -0.20),
        end_offset=(0.65, 0.25),
    )
    arrow_label(
        ax,
        2.60,
        12.75,
        r"$T=T_{\mathrm{ref}},\ u=0$",
        font_scale=font_scale,
    )
    arrow_between(
        ax,
        fixed_inputs,
        stokes,
        start_offset=(1.25, -0.20),
        end_offset=(-0.80, 0.25),
    )
    arrow_label(
        ax,
        8.8,
        13.50,
        "flow BCs",
        font_scale=font_scale,
    )
    arrow_between(ax, stokes, navier_stokes)
    arrow_label(
        ax,
        9.2,
        11.9,
        r"$\left(u^{\mathrm{S}},p^{\mathrm{S}}\right)$",
        font_scale=font_scale,
        ha="left",
    )

    # Merge both branches in the initial energy solve.
    initial_energy = rounded_box(
        ax,
        3.60,
        8.85,
        4.80,
        1.15,
        "Temperature initialisation",
        r"Solve energy balance for $T^0$",
        facecolor=ENERGY_FILL,
        font_scale=font_scale,
    )
    arrow_between(
        ax,
        reference_neutronics,
        initial_energy,
        start_offset=(0.70, -0.30),
        end_offset=(-0.85, 0.30),
    )
    arrow_between(
        ax,
        navier_stokes,
        initial_energy,
        start_offset=(-0.70, -0.30),
        end_offset=(0.85, 0.30),
    )
    arrow_label(
        ax,
        4.00,
        10.38,
        r"$p_{\mathrm{fis}}^0$",
        font_scale=font_scale,
    )
    arrow_label(
        ax,
        8.35,
        10.18,
        r"$u^0$",
        font_scale=font_scale,
    )

    # Collect the independently calculated fields into the first iterate.
    initial_fields = data_state_box(
        ax,
        3.60,
        7.00,
        4.80,
        0.95,
        "Initial uncoupled state",
        r"$\left(\phi,c,k_{\mathrm{eff}},u,p,T\right)^0$",
        facecolor=NEUTRAL_FILL,
        font_scale=font_scale,
    )
    arrow_between(ax, initial_energy, initial_fields)
    arrow_label(
        ax,
        6.35,
        8.58,
        r"$T^0$",
        font_scale=font_scale,
        ha="left",
    )

    # Retain the neutronic fields from their independent initialisation.
    neutronics_state_route_x = 2.80
    arrow(
        ax,
        reference_neutronics.centre,
        (neutronics_state_route_x, initial_fields.centre[1]),
        patch_a=reference_neutronics.patch,
        arrowstyle="-",
    )
    arrow(
        ax,
        (neutronics_state_route_x, initial_fields.centre[1]),
        initial_fields.centre,
        patch_b=initial_fields.patch,
    )
    arrow_label(
        ax,
        2.55,
        9.55,
        r"$\left(\phi,c,k_{\mathrm{eff}}\right)^0$",
        font_scale=font_scale,
        ha="right",
    )

    # Retain velocity and pressure from the Navier--Stokes initialisation.
    state_route_x = 10.55
    arrow(
        ax,
        (state_route_x, navier_stokes.centre[1]),
        (state_route_x, initial_fields.centre[1]),
        patch_a=navier_stokes.patch,
        arrowstyle="-",
    )
    arrow(
        ax,
        (state_route_x, initial_fields.centre[1]),
        initial_fields.centre,
        patch_b=initial_fields.patch,
    )
    arrow_label(
        ax,
        9.35,
        7.82,
        r"$\left(u,p\right)^0$",
        font_scale=font_scale,
    )

    # Outer partitioned iteration, drawn vertically.
    outer_x, outer_y, outer_w, outer_h = 0.15, 1.25, 11.70, 5.45
    ax.add_patch(
        FancyBboxPatch(
            (outer_x, outer_y),
            outer_w,
            outer_h,
            boxstyle="round,pad=0.03,rounding_size=0.12",
            facecolor=PANEL_FILL,
            edgecolor=PANEL_EDGE,
            linewidth=1.0,
            linestyle=(0, (5, 3)),
            zorder=1,
        )
    )
    ax.text(
        outer_x + 0.22,
        outer_y + outer_h - 0.20,
        r"Outer Picard iteration ($n=0,1,\ldots$)",
        ha="left",
        va="top",
        fontsize=HEADING_FONTSIZE * font_scale,
        fontweight="bold",
        color="#4f4f4f",
        zorder=6,
    )

    neutronics = rounded_box(
        ax,
        4.00,
        5.05,
        4.00,
        1.00,
        "Neutronics",
        r"Solve for $(\phi,c,k_{\mathrm{eff}})^{n+1}$",
        facecolor=NEUTRONICS_FILL,
        font_scale=font_scale,
    )
    thermal_hydraulics = rounded_box(
        ax,
        4.00,
        3.40,
        4.00,
        1.00,
        "Thermal hydraulics",
        r"Solve for $(u,p,T)^{n+1}$",
        facecolor=THERMAL_HYDRAULICS_FILL,
        font_scale=font_scale,
    )
    convergence = diamond(
        ax,
        (6.00, 2.15),
        1.45,
        0.55,
        "Converged?",
        font_scale,
    )
    stationary_state = data_state_box(
        ax,
        3.70,
        0.10,
        4.60,
        0.85,
        "Coupled stationary state",
        r"$(\phi,c,k_{\mathrm{eff}},u,p,T)$",
        facecolor=NEUTRAL_FILL,
        edgecolor="#555555",
        linewidth=1.25,
        font_scale=font_scale,
    )

    # Initialisation, vertical forward sweep and convergence decision.
    arrow_between(
        ax,
        initial_fields,
        neutronics,
        # start_offset=(1.00, -0.20),
        # end_offset=(1.00, 0.30),
    )
    arrow_label(
        ax,
        6.2,
        6.45,
        r"$\left(T,u\right)^0$",
        font_scale=font_scale,
        ha="left",
    )
    arrow_between(ax, neutronics, thermal_hydraulics)
    arrow_label(
        ax,
        6.2,
        4.72,
        r"$\left(p_{\mathrm{fis}}^{n+1},u^n,T^n\right)$",
        font_scale=font_scale,
        ha="left",
    )
    arrow_between(ax, thermal_hydraulics, convergence)
    arrow_label(
        ax,
        6.2,
        3.05,
        r"$(u,p,T)^{n+1}$",
        font_scale=font_scale,
        ha="left",
    )
    arrow_between(ax, convergence, stationary_state)
    arrow_label(
        ax,
        6.2,
        1.43,
        "yes",
        font_scale=font_scale,
        ha="left",
    )

    # The non-converged branch increments the Picard index before returning.
    return_x = 9.35
    arrow(
        ax,
        convergence.centre,
        (return_x, convergence.centre[1]),
        patch_a=convergence.patch,
        arrowstyle="-",
    )
    ax.plot(
        [return_x, return_x],
        [convergence.centre[1], neutronics.centre[1]],
        color=STRONG_STYLE["color"],
        linewidth=STRONG_STYLE["linewidth"],
        linestyle=STRONG_STYLE["linestyle"],
        zorder=4,
    )
    arrow(
        ax,
        (return_x, neutronics.centre[1]),
        neutronics.centre,
        patch_b=neutronics.patch,
    )
    arrow_label(
        ax,
        7.75,
        2.46,
        "no",
        font_scale=font_scale,
    )
    arrow_label(
        ax,
        8.15,
        5.9,
        r"$\left(T,u\right)^n$",
        font_scale=font_scale,
        ha="left",
    )
    arrow_label(
        ax,
        11.05,
        3.80,
        r"$n\leftarrow n+1$",
        font_scale=font_scale,
        ha="right",
    )


def save_figure(fig, output_path):
    output_path = output_path.expanduser()
    if not output_path.is_absolute():
        output_path = Path.cwd() / output_path
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Preserve the declared 160 mm canvas exactly; LaTeX then includes it at
    # \linewidth without any additional rescaling.
    fig.subplots_adjust(left=0.0, bottom=0.0, right=1.0, top=1.0)
    fig.savefig(output_path, bbox_inches=None, pad_inches=0)
    plt.close(fig)


def main(coupling_output_path, workflow_output_path, font_scale, use_tex):
    configure_matplotlib(font_scale, use_tex)

    coupling_height = FIGURE_WIDTH_IN * 5.25 / 12.0
    coupling_fig, coupling_ax = plt.subplots(
        figsize=(FIGURE_WIDTH_IN, coupling_height)
    )
    coupling_ax.set_xlim(0.0, 12.0)
    coupling_ax.set_ylim(0.0, 5.25)
    coupling_ax.set_aspect("equal", adjustable="box")
    coupling_ax.set_axis_off()
    draw_coupling_panel(coupling_ax, font_scale)
    save_figure(coupling_fig, coupling_output_path)

    workflow_height = FIGURE_WIDTH_IN * 15.3 / 12.0
    workflow_fig, workflow_ax = plt.subplots(
        figsize=(FIGURE_WIDTH_IN, workflow_height)
    )
    workflow_ax.set_xlim(0.0, 12.0)
    workflow_ax.set_ylim(0.0, 15.3)
    workflow_ax.set_aspect("equal", adjustable="box")
    workflow_ax.set_axis_off()
    draw_workflow_panel(workflow_ax, font_scale)
    save_figure(workflow_fig, workflow_output_path)


if __name__ == "__main__":
    arguments = parse_args()
    main(
        arguments.coupling_output,
        arguments.workflow_output,
        arguments.font_scale,
        arguments.usetex,
    )
