#!/usr/bin/env python3
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]

import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch

OUTPUT_PATH = REPO_ROOT / "figures" / "optimisation" / "blob.pdf"

mpl.rcParams.update(
    {
        "text.usetex": True,
        "font.family": "serif",
        "font.serif": ["Computer Modern Roman"],
        "text.latex.preamble": r"\usepackage{amsmath}",
    }
)

fig, ax = plt.subplots(
    figsize=(3.6, 3.6),
)

L = 1.0

# Keep the actual axes origin at the lower-left corner.
ax.set_xlim(0, L)
ax.set_ylim(0, L)
ax.set_aspect("equal", adjustable="box")
ax.set_axis_off()

# ------------------------------------------------------------------
# Irregular blob-shaped domain boundary
# ------------------------------------------------------------------
theta = np.linspace(0, 2 * np.pi, 600, endpoint=False)

cx, cy = 0.54, 0.54
r = 0.36 * (1 + 0.18 * np.sin(3 * theta + 0.4) + 0.10 * np.cos(5 * theta - 0.7))

x = cx + 1.02 * r * np.cos(theta)
y = cy + 0.92 * r * np.sin(theta)


def curve_tangent(index):
    prev_index = (index - 1) % len(theta)
    next_index = (index + 1) % len(theta)
    tangent = np.array([x[next_index] - x[prev_index], y[next_index] - y[prev_index]])
    return tangent / np.linalg.norm(tangent)


def curve_normal(index):
    tangent = curve_tangent(index)
    normal = np.array([tangent[1], -tangent[0]])
    radial_direction = np.array([x[index] - cx, y[index] - cy])
    if np.dot(normal, radial_direction) < 0:
        normal = -normal
    return normal / np.linalg.norm(normal)

# Split the boundary into:
#   Gamma_d = solid left half
#   Gamma_n = dashed right half
theta_d_0 = 0.5 * np.pi
theta_d_1 = 1.5 * np.pi

i0 = np.searchsorted(theta, theta_d_0)
i1 = np.searchsorted(theta, theta_d_1)

# Neumann boundary (dashed)
ax.plot(
    x[: i0 + 1],
    y[: i0 + 1],
    "--",
    color="black",
    linewidth=1.15,
    dashes=(4, 3),
    zorder=2,
)
ax.plot(
    x[i1:],
    y[i1:],
    "--",
    color="black",
    linewidth=1.15,
    dashes=(4, 3),
    zorder=2,
)

# Dirichlet boundary (solid)
ax.plot(
    x[i0 : i1 + 1],
    y[i0 : i1 + 1],
    "-",
    color="black",
    linewidth=1.4,
    zorder=3,
)

# Separation markers between Gamma_d and Gamma_n.
ax.plot(
    [x[i0], x[i1]],
    [y[i0], y[i1]],
    linestyle="None",
    marker="|",
    color="black",
    markersize=11,
    markeredgewidth=1.2,
    zorder=5,
)

# ------------------------------------------------------------------
# Region label
# ------------------------------------------------------------------
ax.text(
    0.56,
    0.50,
    r"$\Omega$",
    ha="center",
    va="center",
    fontsize=16,
)

# ------------------------------------------------------------------
# Dirichlet boundary annotation: Gamma_d and imposed velocity u = u_D
# ------------------------------------------------------------------
iu = np.argmin(np.abs(theta - 2.35))
arrow_start = np.array([x[iu], y[iu]])
u_tangent = curve_tangent(iu)
u_normal = curve_normal(iu)
arrow_end = arrow_start + 0.17 * u_tangent

ax.plot(
    *arrow_start,
    "ko",
    ms=3.4,
    zorder=7,
    clip_on=False,
)

ax.add_patch(
    FancyArrowPatch(
        tuple(arrow_start),
        tuple(arrow_end),
        arrowstyle="->",
        mutation_scale=13,
        linewidth=1.15,
        color="black",
        zorder=6,
        clip_on=False,
    )
)

ax.text(
    *((arrow_start + arrow_end) / 2 + 0.08 * u_normal + np.array([0.00, 0.01])),
    r"$u = u_D$",
    ha="center",
    va="bottom",
    fontsize=12,
    clip_on=False,
)

id_label = np.argmin(np.abs(theta - np.pi))
gd_pos = np.array([x[id_label], y[id_label]])
gd_normal = curve_normal(id_label)

ax.text(
    *(gd_pos + 0.06 * gd_normal),
    r"$\Gamma_D$",
    ha="center",
    va="center",
    fontsize=13,
    clip_on=False,
)

ax.text(
    x[i1],
    y[i1] - 0.03,
    r"$\partial\Omega$",
    ha="center",
    va="top",
    fontsize=13,
    clip_on=False,
)

# ------------------------------------------------------------------
# Neumann boundary annotation: Gamma_n and sigma·n = h
# ------------------------------------------------------------------
theta_n = 5.90
jn = np.argmin(np.abs(theta - theta_n))

qx, qy = x[jn], y[jn]

nvec_n = curve_normal(jn)

# Point on boundary
ax.plot(
    qx,
    qy,
    "ko",
    ms=3.8,
    zorder=5,
    clip_on=False,
)

# Outward normal arrow
n_end = np.array([qx, qy]) + 0.13 * nvec_n
ax.add_patch(
    FancyArrowPatch(
        (qx, qy),
        tuple(n_end),
        arrowstyle="->",
        mutation_scale=12,
        linewidth=1.0,
        color="black",
        zorder=5,
        clip_on=False,
    )
)

ax.text(
    *(n_end + np.array([0.015, -0.005])),
    r"$n$",
    ha="left",
    va="center",
    fontsize=12,
    clip_on=False,
)

# Traction h arrow (arbitrary direction, same starting point)
h_end = np.array([qx, qy]) + np.array([0.07, 0.10])
ax.add_patch(
    FancyArrowPatch(
        (qx, qy),
        tuple(h_end),
        arrowstyle="->",
        mutation_scale=12,
        linewidth=1.0,
        color="black",
        zorder=5,
        clip_on=False,
    )
)

ax.text(
    *(h_end + np.array([0.01, 0.01])),
    r"$h$",
    ha="left",
    va="bottom",
    fontsize=12,
    clip_on=False,
)

ax.text(
    qx + 0.05,
    qy + 0.01,
    r"$\sigma \cdot n = h$",
    ha="left",
    va="top",
    fontsize=12,
    clip_on=False,
)

gamma_n_label = np.argmin(np.abs(theta - 0.62))
ax.text(
    x[gamma_n_label] + 0.04,
    y[gamma_n_label] + 0.045,
    r"$\Gamma_N$",
    ha="center",
    va="center",
    fontsize=13,
    clip_on=False,
)

# ------------------------------------------------------------------
# Body force inside the domain
# ------------------------------------------------------------------
f_start = np.array([0.42, 0.58])
f_end = f_start + np.array([0.00, -0.16])

ax.add_patch(
    FancyArrowPatch(
        tuple(f_start),
        tuple(f_end),
        arrowstyle="->",
        mutation_scale=13,
        linewidth=1.0,
        color="black",
        zorder=4,
    )
)

ax.text(
    *(f_end + np.array([-0.015, -0.005])),
    r"$f$",
    ha="right",
    va="top",
    fontsize=12,
)

# ------------------------------------------------------------------
# Schematic axes
# ------------------------------------------------------------------
axis_crossing = np.array([0.075, 0.075])
axis_tail = 0.03
x_axis_start = axis_crossing - np.array([axis_tail, 0.00])
y_axis_start = axis_crossing - np.array([0.00, axis_tail])
x_axis_end = axis_crossing + np.array([0.18, 0.00])
y_axis_end = axis_crossing + np.array([0.00, 0.18])

ax.add_patch(
    FancyArrowPatch(
        tuple(x_axis_start),
        tuple(x_axis_end),
        arrowstyle="->",
        mutation_scale=10,
        linewidth=0.9,
        color="black",
        zorder=1,
        clip_on=False,
    )
)
ax.add_patch(
    FancyArrowPatch(
        tuple(y_axis_start),
        tuple(y_axis_end),
        arrowstyle="->",
        mutation_scale=10,
        linewidth=0.9,
        color="black",
        zorder=1,
        clip_on=False,
    )
)

ax.text(
    *(x_axis_end + np.array([0.025, -0.005])),
    r"$x_1$",
    ha="left",
    va="top",
    fontsize=12,
)
ax.text(
    *(y_axis_end + np.array([-0.005, 0.025])),
    r"$x_2$",
    ha="right",
    va="bottom",
    fontsize=12,
)

fig.subplots_adjust(left=0.04, bottom=0.04, right=0.96, top=0.96)

OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
plt.savefig(OUTPUT_PATH, bbox_inches="tight")
