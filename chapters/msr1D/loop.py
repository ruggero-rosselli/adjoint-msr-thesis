#!/usr/bin/env python3
"""Draw the closed one-dimensional fuel-salt circuit used in the MSR model."""

import argparse
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle

REPO_ROOT = Path(__file__).resolve().parents[2]
OUTPUT_DIR = REPO_ROOT / "figures" / "msr1D"

# Font sizes in points. Keeping them here makes the figure typography
# adjustable without searching through the drawing code.
DEFAULT_FONTSIZE = 11
FLOW_LABEL_FONTSIZE = 11
COMPONENT_LABEL_FONTSIZE = 11
COMPONENT_PROPERTY_FONTSIZE = 11
CORE_BOUNDARY_LABEL_FONTSIZE = 11
LEG_LABEL_FONTSIZE = 11
DOMAIN_LABEL_FONTSIZE = 14
FIELD_LABEL_FONTSIZE = 11
CUT_LABEL_FONTSIZE = 11
COORDINATE_LABEL_FONTSIZE = 11


mpl.rcParams.update(
    {
        "text.usetex": True,
        "font.family": "serif",
        "font.serif": ["Computer Modern Roman"],
        "font.size": DEFAULT_FONTSIZE,
        "text.latex.preamble": r"\usepackage{amsmath}" + r"\usepackage{physics}",
        "hatch.linewidth": 0.5,
    }
)


def add_flow_arrow(ax, start, end):
    """Add a salt-velocity arrow on the loop centreline."""
    ax.add_patch(
        FancyArrowPatch(
            start,
            end,
            arrowstyle="->",
            mutation_scale=12,
            linewidth=1.05,
            color="black",
            zorder=5,
        )
    )


def parse_args():
    parser = argparse.ArgumentParser(
        description="Draw the closed one-dimensional fuel-salt circuit."
    )
    parser.add_argument(
        "--simple",
        action="store_true",
        help="omit core-boundary and material-property annotations",
    )
    return parser.parse_args()


def main(simple=False):
    fig, ax = plt.subplots(figsize=(4.8, 3.6))
    ax.set_xlim(0.0, 6.5)
    ax.set_ylim(1.90, 5.75)
    ax.set_aspect("equal", adjustable="box")
    ax.set_axis_off()

    # ------------------------------------------------------------------
    # Closed-loop representation.  The embedding in the plane is only a
    # schematic: the physical coordinate x follows the loop centreline.
    # ------------------------------------------------------------------
    x_left, x_right = 1.35, 5.15
    y_bottom, y_top = 2.55, 5.10
    corner_radius = 0.38
    component_width = 0.30

    # Active core region: Sigma_f is non-zero only here.
    ax.add_patch(
        Rectangle(
            (x_left - component_width / 2, y_bottom + corner_radius),
            component_width,
            y_top - y_bottom - 2 * corner_radius,
            facecolor="0.88",
            edgecolor="0.55",
            linewidth=0.7,
            zorder=1,
        )
    )

    # Heat-exchanger region: H is non-zero only here.
    ax.add_patch(
        Rectangle(
            (x_right - component_width / 2, y_bottom + corner_radius),
            component_width,
            y_top - y_bottom - 2 * corner_radius,
            facecolor="white",
            edgecolor="0.45",
            hatch="////",
            linewidth=0.7,
            zorder=1,
        )
    )

    # One-dimensional loop centreline.
    ax.add_patch(
        FancyBboxPatch(
            (x_left, y_bottom),
            x_right - x_left,
            y_top - y_bottom,
            boxstyle=f"round,pad=0,rounding_size={corner_radius}",
            facecolor="none",
            edgecolor="black",
            linewidth=1.35,
            zorder=3,
        )
    )

    # Clockwise coordinate and salt-flow direction.
    add_flow_arrow(ax, (x_left, 3.28), (x_left, 4.02))
    add_flow_arrow(ax, (2.55, y_top), (3.45, y_top))
    add_flow_arrow(ax, (x_right, 4.35), (x_right, 3.62))
    add_flow_arrow(ax, (3.95, y_bottom), (3.05, y_bottom))

    ax.text(
        3.25,
        y_top - 0.11,
        r"$u > 0$",
        ha="center",
        va="top",
        fontsize=FLOW_LABEL_FONTSIZE,
    )

    # Component and domain annotations.
    ax.text(
        x_left - 0.28,
        3.82,
        "Core",
        ha="right",
        va="center",
        fontsize=COMPONENT_LABEL_FONTSIZE,
    )
    if not simple:
        ax.text(
            x_left - 0.28,
            3.53,
            r"$\Sigma_f^g > 0$",
            ha="right",
            va="center",
            fontsize=COMPONENT_PROPERTY_FONTSIZE,
        )

        # Core boundaries, ordered along the increasing x direction.
        core_inlet = (x_left, y_bottom + corner_radius)
        core_outlet = (x_left, y_top - corner_radius)
        ax.plot(
            [core_inlet[0], core_outlet[0]],
            [core_inlet[1], core_outlet[1]],
            linestyle="None",
            marker="o",
            color="black",
            markersize=4,
            zorder=6,
        )
        ax.text(
            core_inlet[0] + 0.16,
            core_inlet[1] - 0.03,
            r"$x_{\mathrm{in}}$",
            ha="left",
            va="top",
            fontsize=CORE_BOUNDARY_LABEL_FONTSIZE,
        )
        ax.text(
            core_outlet[0] + 0.16,
            core_outlet[1] + 0.03,
            r"$x_{\mathrm{out}}$",
            ha="left",
            va="bottom",
            fontsize=CORE_BOUNDARY_LABEL_FONTSIZE,
        )

    ax.text(
        x_right + 0.28,
        3.82,
        r"Heat\\Exchanger" if simple else "HX",
        ha="left",
        va="center",
        fontsize=COMPONENT_LABEL_FONTSIZE,
    )
    if not simple:
        ax.text(
            x_right + 0.28,
            3.53,
            r"$H > 0$",
            ha="left",
            va="center",
            fontsize=COMPONENT_PROPERTY_FONTSIZE,
        )
    ax.text(
        3.25,
        y_top + 0.24,
        "Hot leg",
        ha="center",
        va="bottom",
        fontsize=LEG_LABEL_FONTSIZE,
    )
    ax.text(
        3.25,
        y_bottom - 0.24,
        "Cold leg",
        ha="center",
        va="top",
        fontsize=LEG_LABEL_FONTSIZE,
    )
    ax.text(
        3.25,
        3.88,
        r"$\Omega=\bqty{0,\ell_{\mathrm{tot}}}$",
        ha="center",
        va="center",
        fontsize=DOMAIN_LABEL_FONTSIZE,
    )
    # ax.text(
    #     3.25,
    #     3.49,
    #     r"$\phi_g,\ c_i,\ d_i,\ T \in H^1_\text{per}\pqty{\Omega}$",
    #     ha="center",
    #     va="center",
    #     fontsize=FIELD_LABEL_FONTSIZE,
    # )

    # Direction of the one-dimensional periodic coordinate.  At the cut,
    # increasing x follows the lower branch to the left and then enters the core.
    x_arrow_y = y_bottom - 0.17
    x_arrow_tail = (2.52, x_arrow_y)
    x_arrow_head = (1.91, x_arrow_y)

    # Mark the cut at which the periodic loop is represented as an interval.
    # Its point is vertically aligned with the tail of the x-direction arrow.
    cut = (x_arrow_tail[0], y_bottom)
    ax.plot(*cut, "ko", markersize=3.5, zorder=6)
    ax.annotate(
        r"$x=0\equiv\ell_{\mathrm{tot}}$",
        xy=cut,
        xytext=(cut[0] + 0.10, y_bottom + 0.20),
        ha="left",
        va="bottom",
        fontsize=CUT_LABEL_FONTSIZE,
    )

    ax.add_patch(
        FancyArrowPatch(
            x_arrow_tail,
            x_arrow_head,
            arrowstyle="->",
            mutation_scale=11,
            linewidth=0.9,
            color="black",
            zorder=5,
        )
    )
    ax.text(
        2.57,
        x_arrow_y,
        r"$x$",
        ha="left",
        va="center",
        fontsize=COORDINATE_LABEL_FONTSIZE,
    )

    fig.subplots_adjust(left=0.03, bottom=0.03, right=0.97, top=0.97)
    output_path = OUTPUT_DIR / ("simple_loop.pdf" if simple else "loop.pdf")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    args = parse_args()
    main(simple=args.simple)
