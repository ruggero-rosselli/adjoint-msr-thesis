#!/usr/bin/env python3
from pathlib import Path as FilePath

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.patches import Rectangle, FancyArrowPatch, PathPatch
from matplotlib.path import Path

REPO_ROOT = FilePath(__file__).resolve().parents[3]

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
    figsize=(4.8, 4.8),
)

small_fontsize = 20
big_fontsize = 24
tick_fontsize = small_fontsize
axis_label_fontsize = small_fontsize
lid_fontsize = small_fontsize
velocity_label_fontsize = small_fontsize
cut_label_fontsize = small_fontsize
boundary_label_fontsize = small_fontsize
region_label_fontsize = big_fontsize

L = 2.0
h = 0.07

top_center_x = L / 2
top_center_y = L
top_arrow_center_dx = 0.0
top_arrow_y_offset = 0.15
top_arrow_half_length = 0.30
top_arrow_label_gap = 0.00

# Keep the actual axes origin at the lower-left cavity corner, with
# a little extra room for axis arrowheads.
axis_tip = 2.15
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

# Cavity boundary: exactly [0,2] x [0,2].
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
    1.96,
    "lid",
    ha="center",
    va="top",
    fontsize=lid_fontsize,
    clip_on=False,
)

top_arrow_center_x = top_center_x + top_arrow_center_dx
top_arrow_y = top_center_y + top_arrow_y_offset
top_arrow_start = top_arrow_center_x - top_arrow_half_length
top_arrow_end = top_arrow_center_x + top_arrow_half_length

ax.add_patch(
    FancyArrowPatch(
        (top_arrow_start, top_arrow_y),
        (top_arrow_end, top_arrow_y),
        arrowstyle="->",
        mutation_scale=13,
        linewidth=1,
        color="black",
        zorder=4,
        clip_on=False,
    )
)

ax.text(
    top_arrow_end + top_arrow_label_gap,
    top_arrow_y,
    r"$u_\text{lid}$",
    ha="left",
    va="center",
    fontsize=velocity_label_fontsize,
)

# Benchmark cuts.
cut_pos = L / 2
cut_margin = 0.00
cut_style = (0, (7, 5, 1.5, 5))
ax.plot(
    [cut_margin, L - cut_margin],
    [cut_pos, cut_pos],
    color="black",
    linewidth=0.9,
    linestyle=cut_style,
    zorder=2,
    clip_on=False,
)
ax.plot(
    [cut_pos, cut_pos],
    [cut_margin, L - cut_margin],
    color="black",
    linewidth=0.9,
    linestyle=cut_style,
    zorder=2,
    clip_on=False,
)

ax.text(0.03, 1.03, r"$A$", ha="left", va="bottom", fontsize=cut_label_fontsize, clip_on=False)
ax.text(1.97, 1.03, r"$A'$", ha="right", va="bottom", fontsize=cut_label_fontsize, clip_on=False)
ax.text(1.03, 1.97, r"$B$", ha="left", va="top", fontsize=cut_label_fontsize, clip_on=False)
ax.text(1.03, 0.03, r"$B'$", ha="left", va="bottom", fontsize=cut_label_fontsize, clip_on=False)

# Region and boundary labels.
ax.text(
    1.25,
    0.75,
    r"$\Omega$",
    ha="center",
    va="center",
    fontsize=region_label_fontsize,
)

ax.text(
    0.5,
    0.03,
    r"$\partial\Omega$",
    ha="center",
    va="bottom",
    fontsize=boundary_label_fontsize,
    clip_on=False,
)

# Axes.
ax.set_xlabel(r"$x_1$", fontsize=axis_label_fontsize)
ax.set_ylabel(r"$x_2$", fontsize=axis_label_fontsize)

ax.set_xticks([0, L])
ax.set_yticks([0, L])

# Avoid two overlapping zero labels at the origin.
ax.set_xticklabels([r"$0$", r"$2$"], fontsize=tick_fontsize)
ax.set_yticklabels([r"", r"$2$"], fontsize=tick_fontsize)

ax.tick_params(direction="out", length=3, width=0.8, labelsize=tick_fontsize)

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
    REPO_ROOT / "figures" / "benchmark" / "benchmark_cavity.pdf",
    bbox_inches="tight",
    # pad_inches=0.04,
)

# Representative view of the structured mesh used by the cavity solvers.
# ``pymedit.square`` numbers the four vertices of each cell from the
# lower-left corner and creates the triangles (lower-left, lower-right,
# upper-right) and (lower-left, upper-right, upper-left).  Thus every cell is
# split along the lower-left--upper-right diagonal.  Eight cells per side keep
# that construction legible; the calculations use 100 cells per side.
n_mesh = 8
spacing = L / n_mesh
segments = []
for i in range(n_mesh + 1):
    coordinate = i * spacing
    segments.extend(
        [
            ((coordinate, 0.0), (coordinate, L)),
            ((0.0, coordinate), (L, coordinate)),
        ]
    )
for i in range(n_mesh):
    for j in range(n_mesh):
        segments.append(
            (
                (i * spacing, j * spacing),
                ((i + 1) * spacing, (j + 1) * spacing),
            )
        )

fig_mesh, ax_mesh = plt.subplots(figsize=(4.8, 4.8))
ax_mesh.add_collection(LineCollection(segments, colors="black", linewidths=0.55))
ax_mesh.set_xlim(0.0, L)
ax_mesh.set_ylim(0.0, L)
ax_mesh.set_aspect("equal", adjustable="box")
ax_mesh.set_xlabel(r"$x_1$", fontsize=axis_label_fontsize)
ax_mesh.set_ylabel(r"$x_2$", fontsize=axis_label_fontsize)
ax_mesh.set_xticks([0.0, L])
ax_mesh.set_yticks([0.0, L])
ax_mesh.tick_params(direction="out", length=3, width=0.8, labelsize=tick_fontsize)
fig_mesh.savefig(
    REPO_ROOT / "figures" / "benchmark" / "benchmark_mesh.pdf",
    bbox_inches="tight",
)
