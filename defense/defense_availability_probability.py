import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import AutoMinorLocator

plt.rcdefaults()

M = np.arange(1, 51)
M_mark = 30

scenarios = [
    ("Everyone", 11, 0.6883116883),
    ("Without Jean", 10, 0.7357142857),
    ("Without Jean & Marco", 9, 0.7857142857),
]

fig, ax = plt.subplots()

curve_data = []
for label, N, a in scenarios:
    q = a**N
    P = 1 - (1 - q)**M
    P30 = 1 - (1 - q)**M_mark
    line, = ax.plot(M, P)
    curve_data.append((label, N, a, P, P30, line))

# Mark M = 30
ax.axvline(M_mark, linestyle="--", color="black")
ax.text(M_mark + 0.6, 0.03, "M = 30", rotation=90, va="bottom")

# Axes
ax.set_xlabel("Number of proposed slots, M")
ax.set_ylabel(r"$P(G \geq 1)$")
ax.set_title("Probability of at least one slot suitable for everyone")

ax.set_xlim(1, 50)
ax.set_ylim(0, 1)
ax.set_box_aspect(1)

# Minor ticks and fine subgrid
ax.xaxis.set_minor_locator(AutoMinorLocator())
ax.yaxis.set_minor_locator(AutoMinorLocator())
ax.grid(which="major", linewidth=0.6, alpha=0.25)
ax.grid(which="minor", linewidth=0.25, alpha=0.12)

# Leave room on the right for annotations
fig.subplots_adjust(left=0.10, right=0.68, bottom=0.12, top=0.90)

# Positions of the three scenario labels
label_y_positions = {
    "Without Jean & Marco": 0.965,
    "Without Jean": 0.855,
    "Everyone": 0.575,
}

# Scenario labels with coloured bounding boxes
for label, N, a, P, P30, line in curve_data:
    ax.text(
        1.02,
        label_y_positions[label],
        f"{label}\n"
        f"N={N}, a={a:.3f}, P(G≥1 | M=30)={P30:.3f}",
        transform=ax.transAxes,
        ha="left",
        va="center",
        color="black",
        clip_on=False,
        bbox=dict(
            boxstyle="round,pad=0.2",
            facecolor="white",
            alpha=0.9,
            edgecolor=line.get_color(),
        ),
    )

# Model description
formula_text = (
    "Model:\n"
    r"$a$ = average availability" "\n"
    r"$q = P(\mathrm{one\ slot\ works\ for\ everyone}) = a^N$" "\n"
    r"$G \sim \mathrm{Binomial}(M,q)$" "\n"
    r"$P(G \geq 1) = 1-(1-q)^M$" "\n"
    "\n"
    r"$N$ = number of participants" "\n"
    r"$M$ = number of proposed slots"
)

ax.text(
    1.02,
    0.02,
    formula_text,
    transform=ax.transAxes,
    va="bottom",
    ha="left",
    bbox=dict(
        boxstyle="round",
        facecolor="white",
        alpha=0.9,
    ),
    clip_on=False,
)

plt.savefig("defense/probability.pdf", bbox_inches="tight")
