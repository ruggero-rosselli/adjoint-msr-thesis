#!/usr/bin/env python3
"""
Geometric sketch of the Lagrange multiplier theorem.

This script solves the constrained optimisation problem

    min J(v1, v2)
    s.t. F(v1, v2) = 0,

where the constraint F=0 is a cubic curve.  The constrained optimum u is
computed numerically on the displayed interval, and the Lagrange multiplier
condition

    grad J(u) + lambda grad F(u) = 0

is checked afterwards.

The figure shows:
    - the constraint set K,
    - level sets of J,
    - the constrained optimum u,
    - the unconstrained optimum of J,
    - the tangent line to K at u,
    - the normal directions J'(u) and F'(u).

Dependencies:
    numpy
    scipy
    matplotlib
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from scipy.optimize import minimize_scalar

# ---------------------------------------------------------------------
# Figure and rendering parameters
# ---------------------------------------------------------------------
OUTPUT_PATH = "figures/optimisation/lagrange_multipliers.pdf"

FIGURE_SIZE = (6.6, 4.2)
GRID_POINTS = 600
CURVE_POINTS = 1000

X_MIN, X_MAX = -2.5, 2.5
Y_MIN, Y_MAX = -1.25, 2.65

# The None entry is replaced by J(u), so one contour passes exactly
# through the constrained optimum.
CONTOUR_LEVELS = (0.20, None, 0.6, 1.0, 1.5, 2, 3, 4)


def configure_matplotlib():
    """Use LaTeX text rendering so labels match the thesis typography."""
    plt.rcParams.update(
        {
            "text.usetex": True,
            "font.family": "serif",
            "font.serif": ["Computer Modern Roman"],
            "text.latex.preamble": r"\usepackage{amsmath}\usepackage{amssymb}",
        }
    )


# ---------------------------------------------------------------------
# Problem definition
# ---------------------------------------------------------------------
# Ambient space: V = R^2, with coordinates v = (v1, v2).
#
# Constraint:
#     F(v1, v2) = v2 - p(v1),
#
# so the admissible set K is the cubic curve v2 = p(v1).
A = 0.13
X_SHIFT = 0.20
B = -0.40
C = 0.55

# Objective:
#     J(v1, v2) = 1/2 ((v1-c1)/a)^2 + 1/2 ((v2-c2)/b)^2.
#
# Its level sets are ellipses centred at c, hence c is also the
# unconstrained minimiser of J.
a = 1.2
b = 0.95
c = np.array([1.0, 1.20])


def p(x):
    """Cubic defining the constraint curve v2 = p(v1)."""
    return A * (x - X_SHIFT) ** 3 + B * (x - X_SHIFT) + C


def dp(x):
    """Derivative of the cubic p."""
    return 3.0 * A * (x - X_SHIFT) ** 2 + B


def F(v):
    """Constraint function F(v)=0."""
    v1, v2 = v
    return v2 - p(v1)


def grad_F(v):
    """Gradient of F."""
    v1, _ = v
    return np.array([-dp(v1), 1.0])


def J(v):
    """Objective function."""
    v1, v2 = v
    return 0.5 * ((v1 - c[0]) / a) ** 2 + 0.5 * ((v2 - c[1]) / b) ** 2


def grad_J(v):
    """Gradient of J."""
    v1, v2 = v
    return np.array([(v1 - c[0]) / a**2, (v2 - c[1]) / b**2])


# ---------------------------------------------------------------------
# Constrained optimisation
# ---------------------------------------------------------------------
def J_on_K(x):
    """Objective restricted to the constraint curve K."""
    return J(np.array([x, p(x)]))


def find_constrained_optimum():
    """Find the best constrained optimum on the displayed interval.

    Since F(v1, v2)=0 implies v2=p(v1), the constrained problem reduces
    exactly to the one-dimensional problem min_x J(x, p(x)).

    The cubic constraint can create several local extrema of J restricted
    to K, so the search first scans the plotted interval and then refines
    each local-minimum candidate with a bounded scalar minimisation.
    """
    x_scan = np.linspace(X_MIN, X_MAX, 2501)
    J_scan = np.array([J_on_K(x) for x in x_scan])

    candidate_indices = []
    for i in range(1, len(x_scan) - 1):
        if J_scan[i] <= J_scan[i - 1] and J_scan[i] <= J_scan[i + 1]:
            candidate_indices.append(i)

    # Include endpoints in case the displayed-window minimum is at a boundary.
    candidate_indices.extend([0, len(x_scan) - 1])

    best_result = None
    dx = x_scan[1] - x_scan[0]

    for i in candidate_indices:
        left = max(X_MIN, x_scan[i] - 20 * dx)
        right = min(X_MAX, x_scan[i] + 20 * dx)

        result = minimize_scalar(J_on_K, bounds=(left, right), method="bounded")
        if best_result is None or result.fun < best_result.fun:
            best_result = result

    if best_result is None:
        raise RuntimeError("No constrained optimum candidate was found.")

    return np.array([best_result.x, p(best_result.x)])


def compute_lagrange_data(u):
    """Return gradients, multiplier, and residual for the KKT equation."""
    gJ = grad_J(u)
    gF = grad_F(u)

    # Least-squares multiplier for grad J(u) + lambda grad F(u) = 0.
    lambda_u = -np.dot(gJ, gF) / np.dot(gF, gF)
    kkt_residual = gJ + lambda_u * gF

    return gJ, gF, lambda_u, kkt_residual


def print_diagnostics(u, u_free, gJ, gF, lambda_u, kkt_residual):
    """Print numerical values used to sanity-check the figure."""
    print("Constrained optimum")
    print("-------------------")
    print(f"u = ({u[0]:.8f}, {u[1]:.8f})")
    print(f"J(u) = {J(u):.8e}")
    print(f"F(u) = {F(u):.8e}")
    print()
    print("Unconstrained optimum")
    print("---------------------")
    print(f"u_free = ({u_free[0]:.8f}, {u_free[1]:.8f})")
    print(f"J(u_free) = {J(u_free):.8e}")
    print()
    print("Lagrange multiplier check")
    print("-------------------------")
    print(f"lambda = {lambda_u:.8e}")
    print(f"grad J(u) = {gJ}")
    print(f"grad F(u) = {gF}")
    print(f"grad J(u) + lambda grad F(u) = {kkt_residual}")
    print(f"KKT residual norm = {np.linalg.norm(kkt_residual):.8e}")


# ---------------------------------------------------------------------
# Plot helpers
# ---------------------------------------------------------------------
def objective_grid():
    """Return the plotting grid and the objective values on it."""
    v1 = np.linspace(X_MIN, X_MAX, GRID_POINTS)
    v2 = np.linspace(Y_MIN, Y_MAX, GRID_POINTS)
    V1, V2 = np.meshgrid(v1, v2)
    Z = 0.5 * ((V1 - c[0]) / a) ** 2 + 0.5 * ((V2 - c[1]) / b) ** 2

    return V1, V2, Z


def contour_levels(J_u):
    """Build contour levels while keeping one contour through u."""
    return np.array([J_u if level is None else level for level in CONTOUR_LEVELS])


def add_constraint_curve(ax):
    """Draw the admissible set K."""
    x_curve = np.linspace(X_MIN, X_MAX, CURVE_POINTS)
    ax.plot(
        x_curve,
        p(x_curve),
        color="black",
        linewidth=2.0,
        label=r"$K=\{v\in V, \, F(v)=0\}$",
    )


def add_tangent_line(ax, u):
    """Draw the tangent space T_uK at the constrained optimum."""
    tangent = np.array([1.0, dp(u[0])])
    tangent = tangent / np.linalg.norm(tangent)

    tangent_length = 3
    tangent_start = u - 0.5 * tangent_length * tangent
    tangent_end = u + 0.5 * tangent_length * tangent

    ax.plot(
        [tangent_start[0], tangent_end[0]],
        [tangent_start[1], tangent_end[1]],
        color="black",
        linestyle="--",
        linewidth=1.5,
        label=r"$T_uK = \{t\in V, \, \langle F'(u),t\rangle = 0\}$",
    )


def add_normal_vectors(ax, u, gJ, gF):
    """Draw the normal directions J'(u) and F'(u)."""
    gJ_dir = gJ / np.linalg.norm(gJ)
    gF_dir = gF / np.linalg.norm(gF)

    normal_length = 0.55
    ax.arrow(
        u[0],
        u[1],
        normal_length * gJ_dir[0],
        normal_length * gJ_dir[1],
        head_width=0.035,
        head_length=0.06,
        length_includes_head=True,
    )
    ax.arrow(
        u[0],
        u[1],
        normal_length * gF_dir[0],
        normal_length * gF_dir[1],
        head_width=0.035,
        head_length=0.06,
        length_includes_head=True,
    )

    ax.annotate(
        r"$J'(u)$",
        xy=u + normal_length * gJ_dir,
        xytext=(8, 4),
        textcoords="offset points",
        fontsize=13,
    )
    ax.annotate(
        r"$F'(u)$",
        xy=u + normal_length * gF_dir,
        xytext=(4, -8),
        textcoords="offset points",
        fontsize=13,
    )


def add_optimum_markers(ax, u, u_free):
    """Mark the constrained and unconstrained minimisers."""
    ax.scatter(
        [u[0]],
        [u[1]],
        s=40,
        zorder=5,
        label=r"$\displaystyle u = \operatorname*{arg\,min}_{v\in K} J(v)$",
    )
    ax.annotate(r"$u$", xy=u, xytext=(-8, 8), textcoords="offset points", fontsize=14)

    ax.scatter(
        [u_free[0]],
        [u_free[1]],
        s=40,
        marker="x",
        linewidths=2.0,
        zorder=5,
        label=r"$\displaystyle \tilde{u} = \operatorname*{arg\,min}_{v\in V} J(v)$",
    )
    ax.annotate(
        r"$\tilde{u}$",
        xy=u_free,
        xytext=(8, 8),
        textcoords="offset points",
        fontsize=13,
    )


def add_legend(ax, lambda_u):
    """Place the legend outside the axes and append the KKT equation row."""
    formula_handle = Line2D(
        [],
        [],
        linestyle="none",
        label=rf"$J'(u)+\lambda F'(u)=0,\ \lambda = {lambda_u:.3f}$",
    )

    handles, labels = ax.get_legend_handles_labels()
    handles.append(formula_handle)
    labels.append(formula_handle.get_label())

    ax.legend(
        handles,
        labels,
        loc="center left",
        bbox_to_anchor=(1.02, 0.5),
        ncol=1,
    )


def make_figure(u, u_free, gJ, gF, lambda_u):
    """Create and save the Lagrange multiplier sketch."""
    _, ax = plt.subplots(figsize=FIGURE_SIZE)

    V1, V2, Z = objective_grid()
    contours = ax.contour(
        V1,
        V2,
        Z,
        levels=contour_levels(J(u)),
        linestyles="--",
        linewidths=1.0,
    )
    ax.clabel(
        contours,
        inline=True,
        fontsize=9,
        fmt=lambda value: rf"$J={value:.2f}$",
    )

    add_constraint_curve(ax)
    add_tangent_line(ax, u)
    add_normal_vectors(ax, u, gJ, gF)
    add_optimum_markers(ax, u, u_free)

    ax.set_xlabel(r"$v_1$")
    ax.set_ylabel(r"$v_2$")
    add_legend(ax, lambda_u)
    ax.set_aspect("equal", adjustable="box")
    ax.grid(True, alpha=0.25)

    plt.tight_layout()
    plt.savefig(OUTPUT_PATH, bbox_inches="tight")


def main():
    configure_matplotlib()

    u = find_constrained_optimum()
    u_free = c.copy()
    gJ, gF, lambda_u, kkt_residual = compute_lagrange_data(u)

    print_diagnostics(u, u_free, gJ, gF, lambda_u, kkt_residual)
    make_figure(u, u_free, gJ, gF, lambda_u)


if __name__ == "__main__":
    main()
