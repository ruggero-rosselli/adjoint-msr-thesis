#!/usr/bin/env python3
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch, PathPatch
from matplotlib.path import Path

mpl.rcParams.update(
    {
        "text.usetex": True,
        "font.family": "serif",
        "font.serif": ["Computer Modern Roman"],
        "text.latex.preamble": r"\usepackage{amsmath}",
        # "axes.linewidth": 0.8,
        "hatch.linewidth": 0.5,
    }
)

fig, ax = plt.subplots(
    figsize=(3.6, 3.6),
)

L = 1.0
h = 0.035

# Keep the actual axes origin at the lower-left cavity corner, with
# a little extra room for axis arrowheads.
axis_tip = 1.15
ax.set_xlim(0, axis_tip)
ax.set_ylim(0, axis_tip)
ax.set_aspect("equal", adjustable="box")

# U-shaped no-slip exterior region:
# left + bottom + right, including the two bottom corners.
verts = [
    (-h, -h),
    (L + h, -h),
    (L + h, L),
    (L, L),
    (L, 0),
    (0, 0),
    (0, L),
    (-h, L),
    (-h, -h),
]

codes = [
    Path.MOVETO,
    Path.LINETO,
    Path.LINETO,
    Path.LINETO,
    Path.LINETO,
    Path.LINETO,
    Path.LINETO,
    Path.LINETO,
    Path.CLOSEPOLY,
]

# Single hatched patch for continuous hatching.
# linewidth=0 removes the hatch-region border line.
ax.add_patch(
    PathPatch(
        Path(verts, codes),
        facecolor="none",
        edgecolor="gray",
        hatch="////",
        linewidth=0.0,
        zorder=0,
        clip_on=False,
    )
)

# Cavity boundary: exactly [0,1] x [0,1].
ax.add_patch(
    Rectangle(
        (0, 0),
        L,
        L,
        facecolor="none",
        edgecolor="black",
        linewidth=1.15,
        zorder=3,
        clip_on=False,
    )
)

# Lid label above; imposed velocity arrow below.
ax.text(
    0.5,
    0.98,
    "lid",
    ha="center",
    va="top",
    fontsize=12,
    clip_on=False,
)

arrow_y = 1.042
ax.add_patch(
    FancyArrowPatch(
        (0.35, arrow_y),
        (0.65, arrow_y),
        arrowstyle="->",
        mutation_scale=13,
        linewidth=1,
        color="black",
        zorder=4,
        clip_on=False,
    )
)

ax.text(
    0.65,
    arrow_y,
    r"$u_D$",
    ha="left",
    va="center",
    fontsize=12,
)

# Region and boundary labels.
ax.text(
    0.5,
    0.50,
    r"$\Omega$",
    ha="center",
    va="center",
    fontsize=16,
)

ax.text(
    0.98,
    0.50,
    r"$\partial\Omega$",
    ha="right",
    va="center",
    fontsize=13,
    clip_on=False,
)

# Axes.
ax.set_xlabel(r"$x_1$", fontsize=13)
ax.set_ylabel(r"$x_2$", fontsize=13)

ax.set_xticks([0, 1])
ax.set_yticks([0, 1])

# Avoid two overlapping zero labels at the origin.
ax.set_yticklabels([r"", r"$1$"])

ax.tick_params(direction="out", length=3, width=0.8)

# The cavity edges are drawn by the rectangle; draw the coordinate axes
# separately so they can end in arrowheads beyond the cavity.
for spine in ax.spines.values():
    spine.set_visible(False)

ax.add_patch(
    FancyArrowPatch(
        (0, 0),
        (axis_tip, 0),
        arrowstyle="->",
        mutation_scale=10,
        linewidth=0.8,
        color="black",
        zorder=5,
        clip_on=False,
    )
)
ax.add_patch(
    FancyArrowPatch(
        (0, 0),
        (0, axis_tip),
        arrowstyle="->",
        mutation_scale=10,
        linewidth=0.8,
        color="black",
        zorder=5,
        clip_on=False,
    )
)

fig.subplots_adjust(left=0.20, bottom=0.18, right=0.88, top=0.88)

plt.savefig(
    "figures/optimisation/lid_driven_cavity.pdf",
    bbox_inches="tight",
    # pad_inches=0.04,
)
