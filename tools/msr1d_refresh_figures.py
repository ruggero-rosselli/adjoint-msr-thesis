#!/usr/bin/env python3
"""Refresh the eight Chapter 4 figures from a verified, frozen MSR1D run.

Example (use the MSR1D virtual environment):
  python tools/msr1d_refresh_figures.py --run /path/to/thesis-60000-upwind-20261005

Only saved arrays and algebraic expressions are evaluated; no PDE is solved.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import sys

THESIS = Path(__file__).resolve().parents[1]


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def numerical_source_hash(source: Path) -> str:
    paths = [source / name for name in ("model_data.py", "numerical_types.py", "utilities.py")]
    for directory in ("methods", "solvers", "runs"):
        paths.extend(sorted((source / directory).glob("*.py")))
    checksum = hashlib.sha256()
    for path in paths:
        checksum.update(path.relative_to(source).as_posix().encode())
        checksum.update(path.read_bytes())
    return checksum.hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=THESIS / "figures/msr1D")
    parser.add_argument("--provenance", type=Path)
    args = parser.parse_args()
    run, output = args.run.resolve(), args.output.resolve()
    source, data = run / "source", run / "data"
    provenance_path = args.provenance or output / "data/figure_provenance_20261005.json"
    os.environ.setdefault("MPLCONFIGDIR", str(THESIS / "build/msr1d-figure-refresh/mpl-cache"))
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(source))
    import numpy as np
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import AutoMinorLocator, MaxNLocator, MultipleLocator
    from model_data import CHI_P, FISSION_ENERGY, NU, SIGMA_F

    direct_meta = json.loads((data / "direct.json").read_text())
    adjoint_meta = json.loads((data / "adjoint.json").read_text())
    source_hash = numerical_source_hash(source)
    assert direct_meta["source_sha256"] == adjoint_meta["source_sha256"] == source_hash
    assert adjoint_meta["direct_id"] == digest(data / "direct.json")
    assert adjoint_meta["adjoint_method"] == "continuous"
    assert direct_meta["strict_acceptance"]["accepted"]
    for name, meta in (("direct", direct_meta), ("adjoint", adjoint_meta)):
        assert digest(data / f"{name}.npz") == meta["arrays_sha256"], name
    with np.load(data / "direct.npz", allow_pickle=False) as saved:
        state, direct_history = saved["state"].copy(), saved["history"].copy()
    with np.load(data / "adjoint.npz", allow_pickle=False) as saved:
        adjoint, adjoint_history = saved["adjoint"].copy(), saved["history"].copy()
    n = direct_meta["n_cells"]
    assert state.shape == adjoint.shape == (16 * n + 1,)
    assert np.isfinite(state).all() and np.isfinite(adjoint).all()
    p = direct_meta["parameters"]
    dx = p["length"] / n
    x = (np.arange(n) + .5) * dx
    phi = state[:6*n].reshape(6, n)
    c = state[6*n:12*n].reshape(6, n)
    d = state[12*n:15*n].reshape(3, n)
    temperature = state[15*n:16*n]
    phi_star = adjoint[:6*n].reshape(6, n)
    c_star = adjoint[6*n:12*n].reshape(6, n)
    stored_h_star = adjoint[12*n:15*n].reshape(3, n)
    temperature_star = adjoint[15*n:16*n]
    power_star = float(adjoint[-1])
    # The saved residual uses deposited power; the manuscript uses fission power.
    # On periodic steady solutions d* = h* + P*.
    d_star = stored_h_star + power_star
    core = (x > p["core_start"]) & (x < p["core_start"] + p["core_length"])
    exchanger = (x > p["exchanger_start"]) & (x < p["exchanger_start"] + p["exchanger_length"])
    feedback = 1 - p["alpha"] * (temperature - p["reference_temperature"])
    sigma_f = np.asarray(SIGMA_F)[:, None] * core * feedback
    fission = FISSION_ENERGY * np.sum(sigma_f * phi, axis=0)
    deposited = (1 - sum(p["beta_heat"])) * fission + np.sum(np.asarray(p["lambda_heat"])[:, None] * d, axis=0)
    removed = p["heat_transfer"] * exchanger * (temperature - p["sink_temperature"])
    area = p["volume"] / p["length"]
    normalization = float(dx * np.sum(np.sum(np.asarray(NU)[:, None] * sigma_f * phi, axis=0)
        * ((1 - sum(p["beta"])) * (np.asarray(CHI_P) @ phi_star) + np.asarray(p["beta"]) @ c_star)))
    assert abs(normalization + 1) < 1e-8, normalization
    deposited_total = float(dx * area * deposited.sum())
    assert abs(deposited_total / p["power"] - 1) < 1e-8

    plt.rcParams.update({
        "text.usetex": True, "font.family": "serif", "font.serif": ["Computer Modern Roman"],
        "font.size": 12, "axes.labelsize": 14, "legend.fontsize": 11,
        "xtick.labelsize": 12, "ytick.labelsize": 12, "lines.linewidth": 1.4,
        "axes.formatter.useoffset": False, "path.simplify": True,
    })
    output.mkdir(parents=True, exist_ok=True)
    generated = []

    def canvas(size=(4.5, 3.5)):
        fig, ax = plt.subplots(figsize=size, layout="constrained")
        ax.grid(which="both", color="0.67", linewidth=.45)
        ax.set_axisbelow(True)
        ax.xaxis.set_minor_locator(AutoMinorLocator())
        ax.yaxis.set_minor_locator(AutoMinorLocator())
        return fig, ax

    def regions(ax, height=.22, core_height=None, hx_height=None):
        ax.set_xlim(0, p["length"])
        ax.set_xlabel(r"Position (cm)")
        ax.xaxis.set_major_locator(MultipleLocator(200))
        ax.xaxis.set_minor_locator(MultipleLocator(50))
        for start, length, label, level in (
            (p["core_start"], p["core_length"], "Core", height if core_height is None else core_height),
            (p["exchanger_start"], p["exchanger_length"], "HX", height if hx_height is None else hx_height),
        ):
            ax.axvline(start, color="black", linestyle="--", linewidth=.55)
            ax.axvline(start+length, color="black", linestyle="--", linewidth=.55)
            ax.annotate("", xy=(start, level), xytext=(start+length, level),
                        xycoords=ax.get_xaxis_transform(), textcoords=ax.get_xaxis_transform(),
                        arrowprops={"arrowstyle": "<->", "linewidth": .7})
            ax.text(start+length/2, level+.035, label, transform=ax.get_xaxis_transform(),
                    ha="center", va="bottom", bbox={"facecolor": "white", "edgecolor": ".8", "boxstyle": "round,pad=.15"})

    def save(fig, name):
        path = output / f"{name}.pdf"
        fig.savefig(path, bbox_inches="tight", pad_inches=.035,
                    metadata={"Creator": "msr1d_refresh_figures.py", "CreationDate": None, "ModDate": None})
        plt.close(fig)
        generated.append(path)
        print(path)

    fig, ax = canvas()
    for group, values in enumerate(phi / 1e15, 1):
        ax.plot(x, values, label=rf"$\phi_{{{group}}}$")
    ax.set_ylabel(r"Neutron flux ($10^{15}\,\mathrm{cm}^{-2}\,\mathrm{s}^{-1}$)")
    ax.yaxis.set_major_locator(MultipleLocator(.5))
    regions(ax, core_height=.70, hx_height=.80)
    ax.legend(loc="center right")
    save(fig, "msr1d_all_flux_groups")

    fig, ax = canvas((5.3, 3.5))
    for group, values in enumerate(np.asarray(p["lambda_d"])[:, None] * c / 1e10, 1):
        ax.plot(x, values, label=rf"$\lambda_{{{group}}}c_{{{group}}}$")
    ax.set_ylabel(r"Activity density ($10^{10}\,\mathrm{Bq}\,\mathrm{cm}^{-3}$)")
    ax.yaxis.set_major_locator(MultipleLocator(.5))
    regions(ax, height=.73)
    ax.legend(loc="upper left", bbox_to_anchor=(1.01, 1), borderaxespad=0)
    save(fig, "msr1d_all_dnp_groups")

    fig, ax = canvas((5.1, 4.0))
    right = ax.twinx()
    ax.plot(x, temperature - 273.15, color="black", label=r"$T$")
    right.plot(x, deposited, color="red", label=r"$p$")
    right.plot(x, removed, color="blue", label=r"$H(T-T_{\mathrm{HX}})$")
    ax.set_ylabel(r"Temperature (${}^\circ\mathrm{C}$)")
    right.set_ylabel(r"Power density ($\mathrm{W}\,\mathrm{cm}^{-3}$)")
    ax.yaxis.set_major_locator(MultipleLocator(20))
    right.yaxis.set_major_locator(MultipleLocator(200))
    regions(ax, height=.69)
    handles, labels = ax.get_legend_handles_labels()
    other, names = right.get_legend_handles_labels()
    ax.legend(handles+other, labels+names, loc="lower center", bbox_to_anchor=(.5, 1.02), ncols=3,
              handlelength=1.5, columnspacing=.8)
    save(fig, "msr1d_coupled_power_temperature")

    fig, ax = canvas()
    calls = direct_meta["continuation_calls"]
    phase_starts = np.cumsum([0] + [item["iterations"] for item in calls[:-1]])
    field_change = direct_history[:, 2].copy()
    field_change[phase_starts] = np.nan  # first row of each solve is the marker 1, not a measured change
    keff_change = np.r_[np.nan, np.abs(np.diff(direct_history[:, 1])) / np.abs(direct_history[:-1, 1])]
    iteration = direct_history[:, 0]
    for values, label, style in ((keff_change, r"$k_{\mathrm{eff}}$ change", "o-"),
                                 (field_change, "Max. field change", "s-"),
                                 (direct_history[:, 3], "Equation residual", "d-")):
        values = np.where(values > 0, values, np.nan)
        ax.semilogy(iteration, values, style, markersize=3, label=label)
    for index, start in enumerate(phase_starts):
        if index:
            ax.axvline(start+.5, color=".4", linestyle="--", linewidth=.6)
        end = start + calls[index]["iterations"]
        ax.text((start+1+end)/2, .02, "Initial" if index == 0 else f"W{index}",
                transform=ax.get_xaxis_transform(), ha="center", va="bottom", fontsize=9,
                bbox={"facecolor": "white", "edgecolor": "none", "alpha": .85, "pad": 1})
    ax.set(xlabel="Cumulative iteration", ylabel="Relative change / residual", xlim=(.7, len(iteration)+.3))
    ax.xaxis.set_major_locator(MaxNLocator(integer=True))
    ax.grid(False, which="minor", axis="x")
    ax.legend(loc="upper right", fontsize=9)
    save(fig, "msr1d_coupled_residuals")

    fig, ax = canvas()
    for column, label in ((1, r"$\phi^*$"), (2, r"$c^*$"), (3, r"$d^*$"), (4, r"$T^*$"), (5, "Equation residual")):
        values = np.where(adjoint_history[:, column] > 0, adjoint_history[:, column], np.nan)
        ax.semilogy(adjoint_history[:, 0], values, "o-", markersize=3, label=label)
    ax.set(xlabel="Iteration", ylabel="Relative change / residual")
    ax.xaxis.set_major_locator(MaxNLocator(integer=True))
    ax.grid(False, which="minor", axis="x")
    ax.legend(loc="upper right", fontsize=10)
    save(fig, "msr1d_adjoint_results")

    fig, ax = canvas()
    for group, values in enumerate(phi_star / -1e-16, 1):
        ax.plot(x, values, label=rf"$\phi_{{{group}}}^*$")
    ax.set_ylabel(r"Adjoint flux ($\times -10^{-16}$)")
    ax.yaxis.set_major_locator(MultipleLocator(.5))
    regions(ax, height=.18)
    ax.legend(loc="upper right")
    save(fig, "msr1d_all_adjoint_flux_groups")

    fig, ax = canvas()
    for group, values in enumerate(c_star / -1e-16, 1):
        ax.plot(x, values, label=rf"$c_{{{group}}}^*$")
    ax.set_ylabel(r"Adjoint conc. ($\times -10^{-16}$)")
    ax.yaxis.set_major_locator(MultipleLocator(.25))
    regions(ax, height=.18)
    ax.legend(loc="upper right", ncols=3, columnspacing=.7, handlelength=1.3)
    save(fig, "msr1d_all_adjoint_dnp_groups")

    fig, ax = canvas()
    ax.plot(x, temperature_star/1e-8, color="green", label=r"$T^*$")
    for group, color in enumerate(("#684431", "#ba7049", "#ffa574")):
        ax.plot(x, d_star[group]/1e-8, color=color, label=rf"$d_{{{group+1}}}^*$")
    ax.set_ylabel(r"Adjoint variable ($10^{-8}\,\mathrm{J}^{-1}$)")
    ax.yaxis.set_major_locator(MultipleLocator(.5))
    regions(ax, height=.10)
    ax.legend(loc="upper center")
    save(fig, "msr1d_adjoint_temp_dhps")

    provenance = {
        "run": str(run), "source_sha256": source_hash,
        "run_git_commit": json.loads((run / "launch.json").read_text())["git_commit"],
        "wrapper_sha256": direct_meta["wrapper_sha256"], "helper_sha256": digest(Path(__file__)),
        "python": sys.version, "numpy": np.__version__, "matplotlib": matplotlib.__version__,
        "inputs": {str(data / name): digest(data / name) for name in ("direct.json", "direct.npz", "adjoint.json", "adjoint.npz")},
        "cells": n, "scheme": direct_meta["scheme"], "keff": direct_meta["keff"],
        "fission_pairing": normalization, "deposited_power_W": deposited_total,
        "normalization": "Dimensionless reactivity objective, f(phi,phi*)=-1. Saved adjoint values are unchanged.",
        "adjoint_mapping": "d*=stored_h*+saved_P*; T*,phi*,c* unchanged. d* is the manuscript fission-power-constraint multiplier.",
        "adjoint_axis_labels": {"phi_star": "Adjoint flux (x -10^-16)", "c_star": "Adjoint conc. (x -10^-16)", "T_star_and_d_star": "Adjoint variable (10^-8 J^-1)"},
        "adjoint_axis_convention": "Original manuscript labels restored at the author's request. These labels retain the manuscript convention rather than defining the dimensions of the archived line-integrated multipliers.",
        "direct_convergence": {"phase_starts_zero_based": phase_starts.tolist(),
            "phase_iterations": [item["iterations"] for item in calls],
            "field_trace": "Maximum relative change of the four saved field blocks; artificial first-row=1 markers omitted in every phase.",
            "keff_trace": "Absolute change divided by the previous recorded keff; undefined first value omitted.",
            "residual_trace": "Recorded equation residual; all iterations retained.",
            "warm_start_labels": "W1, W2, W3, ...; dashed boundaries separate raw solver calls.",
            "raw_residual_tolerance": direct_meta["tolerance"], "strict_acceptance": direct_meta["strict_acceptance"]},
        "adjoint_convergence": {"iterations": adjoint_meta["iterations"], "accepted_tolerance": adjoint_meta["tolerance"],
            "retry": adjoint_meta["retry"], "history": "Only the accepted solve; earlier rejected 100-iteration attempt is not plotted.",
            "heat_change": "The saved heat_change column already measures the internal manuscript variable d*, before storage as h*=d*-P*."},
        "outputs": {path.name: digest(path) for path in generated},
    }
    provenance_path.parent.mkdir(parents=True, exist_ok=True)
    provenance_path.write_text(json.dumps(provenance, indent=2, allow_nan=False) + "\n")
    print(provenance_path)


if __name__ == "__main__":
    main()
