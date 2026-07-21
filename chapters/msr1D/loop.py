#!/usr/bin/env python3
"""Draw the closed one-dimensional fuel-salt circuit used in the MSR model."""

from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle


REPO_ROOT = Path(__file__).resolve().parents[2]
OUTPUT_PATH = REPO_ROOT / "figures" / "msr_1d_loop.pdf"


mpl.rcParams.update(
    {
        "text.usetex": True,
        "font.family": "serif",
        "font.serif": ["Computer Modern Roman"],
        "text.latex.preamble": r"\usepackage{amsmath}",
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


def add_length_arrow(ax, x_start, x_end, y, label):
    """Dimension one segment of the unwrapped one-dimensional domain."""
    ax.add_patch(
        FancyArrowPatch(
            (x_start, y),
            (x_end, y),
            arrowstyle="<->",
            mutation_scale=8,
            linewidth=0.75,
            color="black",
        )
    )
    ax.text(
        0.5 * (x_start + x_end),
        y - 0.10,
        label,
        ha="center",
        va="top",
        fontsize=10,
    )


def main():
    fig, ax = plt.subplots(figsize=(6.6, 5.4))
    ax.set_xlim(0.0, 6.5)
    ax.set_ylim(0.25, 5.75)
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
        3.48,
        y_top + 0.11,
        r"$u>0$",
        ha="left",
        va="bottom",
        fontsize=11,
    )

    # Component and domain annotations.
    ax.text(
        x_left - 0.28,
        3.82,
        "core",
        ha="right",
        va="center",
        fontsize=12,
    )
    ax.text(
        x_left - 0.28,
        3.53,
        r"$\Sigma_f^g\ne 0$",
        ha="right",
        va="center",
        fontsize=11,
    )
    ax.text(
        x_right + 0.28,
        3.82,
        "heat exchanger",
        ha="left",
        va="center",
        fontsize=12,
    )
    ax.text(
        x_right + 0.28,
        3.53,
        r"$H\ne 0$",
        ha="left",
        va="center",
        fontsize=11,
    )
    ax.text(
        3.25,
        y_top + 0.36,
        "hot leg",
        ha="center",
        va="bottom",
        fontsize=11,
    )
    ax.text(
        3.25,
        y_bottom - 0.24,
        "cold leg",
        ha="center",
        va="top",
        fontsize=11,
    )
    ax.text(
        3.25,
        3.88,
        r"$\Omega=[0,\ell_{\mathrm{tot}}]$",
        ha="center",
        va="center",
        fontsize=14,
    )
    ax.text(
        3.25,
        3.49,
        r"$\phi_g,\ c_i,\ d_i,\ T$ periodic",
        ha="center",
        va="center",
        fontsize=11,
    )

    # Mark the cut at which the periodic loop is represented as an interval.
    cut = (x_left + corner_radius, y_bottom)
    ax.plot(*cut, "ko", markersize=3.5, zorder=6)
    ax.annotate(
        r"$x=0\equiv\ell_{\mathrm{tot}}$",
        xy=cut,
        xytext=(x_left + 0.05, y_bottom - 0.44),
        ha="right",
        va="top",
        fontsize=10.5,
        arrowprops={"arrowstyle": "-", "linewidth": 0.7, "color": "black"},
    )

    # ------------------------------------------------------------------
    # Equivalent unwrapped interval, drawn to scale using the model data:
    # l_core = 3 m, l_HX = 2 m, and two l_leg = 0.5 m sections.
    # ------------------------------------------------------------------
    x0 = 0.25
    bar_y = 1.22
    bar_height = 0.30

    segments = [
        (0.0, 3.0, "0.88", None, "core"),
        (3.0, 3.5, "white", None, ""),
        (3.5, 5.5, "white", "////", "HX"),
        (5.5, 6.0, "white", None, ""),
    ]

    for start, stop, facecolor, hatch, label in segments:
        ax.add_patch(
            Rectangle(
                (x0 + start, bar_y),
                stop - start,
                bar_height,
                facecolor=facecolor,
                edgecolor="black",
                hatch=hatch,
                linewidth=0.8,
            )
        )
        if label:
            ax.text(
                x0 + 0.5 * (start + stop),
                bar_y + 0.5 * bar_height,
                label,
                ha="center",
                va="center",
                fontsize=10,
            )

    ax.text(
        x0 - 0.05,
        bar_y + 0.5 * bar_height,
        r"$x=0$",
        ha="right",
        va="center",
        fontsize=10.5,
    )
    ax.text(
        x0 + 6.05,
        bar_y + 0.5 * bar_height,
        r"$x=\ell_{\mathrm{tot}}\equiv 0$",
        ha="left",
        va="center",
        fontsize=10.5,
    )

    dimension_y = 0.80
    add_length_arrow(ax, x0 + 0.0, x0 + 3.0, dimension_y, r"$\ell_{\mathrm{core}}$")
    add_length_arrow(ax, x0 + 3.0, x0 + 3.5, dimension_y, r"$\ell_{\mathrm{leg}}$")
    add_length_arrow(ax, x0 + 3.5, x0 + 5.5, dimension_y, r"$\ell_{\mathrm{HX}}$")
    add_length_arrow(ax, x0 + 5.5, x0 + 6.0, dimension_y, r"$\ell_{\mathrm{leg}}$")

    ax.text(
        3.25,
        0.30,
        r"$\ell_{\mathrm{tot}}"
        r"=\ell_{\mathrm{core}}+2\ell_{\mathrm{leg}}+\ell_{\mathrm{HX}}$",
        ha="center",
        va="bottom",
        fontsize=11,
    )

    fig.subplots_adjust(left=0.03, bottom=0.03, right=0.97, top=0.97)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUTPUT_PATH, bbox_inches="tight")


if __name__ == "__main__":
    main()
