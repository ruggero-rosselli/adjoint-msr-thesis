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
    parser.add_argument("--direct-updates", type=Path,
                        default=THESIS / "figures/msr1D/data/direct_updates_20261005.json")
    parser.add_argument("--convergence-only", action="store_true",
                        help="Retain the six verified field PDFs and refresh only convergence plots.")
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
    from matplotlib.ticker import (AutoMinorLocator, LogLocator,
                                  MultipleLocator, NullLocator)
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
    inputs = {str(data / name): digest(data / name)
              for name in ("direct.json", "direct.npz", "adjoint.json", "adjoint.npz")}
    updates_path = args.direct_updates.resolve()
    direct_updates = json.loads(updates_path.read_text())
    assert direct_updates["source_sha256"] == source_hash
    assert direct_updates["reference_direct_json_sha256"] == digest(data / "direct.json")
    assert direct_updates["reference_direct_arrays_sha256"] == direct_meta["arrays_sha256"]
    assert direct_updates["n_cells"] == direct_meta["n_cells"]
    assert direct_updates["scheme"] == direct_meta["scheme"]
    assert direct_updates["parameters"] == direct_meta["parameters"]
    assert direct_updates["iterations"] == direct_meta["iterations"]
    assert direct_updates["field_update_tolerance"] == direct_meta["strict_acceptance"]["field_tolerance"]
    convergence_names = {"msr1d_coupled_residuals", "msr1d_adjoint_results"}
    if args.convergence_only:
        previous = json.loads(provenance_path.read_text())
        assert previous["inputs"] == inputs
        for name, checksum in previous["outputs"].items():
            if Path(name).stem not in convergence_names:
                assert digest(output / name) == checksum, name
    with np.load(data / "direct.npz", allow_pickle=False) as saved:
        state = saved["state"].copy()
        assert np.array_equal(direct_updates["raw_solver_history"], saved["history"])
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

    # Match the Chapter 5/6 figures: FreeFEM plotting/common.py and
    # plotting/diagnostics/convergence.py. Keep the style local to these plots.
    convergence_styles = {
        "keff": ("#000000", (0, (3, 1, 1, 1))),
        "flux": ("#CC79A7", ":"),
        "neutron_precursors": ("#E69F00", (0, (5, 2))),
        # Decay-heat precursors have no counterpart in the FreeFEM plots.
        "heat_precursors": ("#0072B2", "-"),
        "temperature": ("#009E73", "-."),
    }
    convergence_limits = (1e-15, 1e1)  # Include the smallest 1D updates.

    def convergence_plot(iteration, series, tolerance, title, name, *, tolerance_label_side="left"):
        with plt.rc_context({
            "font.family": "serif", "font.serif": ["Computer Modern Roman"],
            "font.size": 12, "axes.titlesize": 12, "axes.labelsize": 12,
            "xtick.labelsize": 12, "ytick.labelsize": 12, "legend.fontsize": 12,
            "text.usetex": True,
            "text.latex.preamble": (
                r"\usepackage{amsmath}"
                r"\usepackage[scientific-notation=true,print-unity-mantissa=false]{siunitx}"
            ),
            "axes.grid": True, "axes.grid.which": "both", "grid.alpha": .45,
            "grid.linewidth": .35, "xtick.minor.visible": True,
            "ytick.minor.visible": True, "legend.handlelength": 1.2,
            "legend.handletextpad": .4, "legend.columnspacing": .8,
        }):
            fig = plt.figure(figsize=(128 / 25.4, 82 / 25.4))
            ax = fig.add_axes((18.5 / 128, 15 / 82, 54 / 128, 54 / 82))
            for key, label, values in series:
                color, linestyle = convergence_styles[key]
                ax.plot(iteration, values, color=color, linestyle=linestyle,
                        linewidth=1.1, label=label)
            ax.axhline(tolerance, color="black", linestyle=(0, (2, 2)),
                       linewidth=.85, zorder=0)
            exponent = int(np.floor(np.log10(tolerance)))
            mantissa = tolerance / 10.0**exponent
            value = (rf"10^{{{exponent}}}" if np.isclose(mantissa, 1)
                     else rf"{mantissa:g}\times 10^{{{exponent}}}")
            label_x = (iteration[-1] - .08 if tolerance_label_side == "right"
                       else iteration[0] + .08)
            ax.text(label_x, tolerance * 1.45,
                    rf"$\varepsilon={value}$", ha=tolerance_label_side, va="bottom", fontsize=10)
            ax.set_yscale("log")
            ax.set_xlim(1, iteration[-1])
            ax.set_ylim(*convergence_limits)
            ax.set_xticks(iteration)
            ax.minorticks_on()
            ax.xaxis.set_minor_locator(NullLocator())
            ax.yaxis.set_minor_locator(LogLocator(base=10, subs=np.arange(2, 10), numticks=200))
            ax.tick_params(axis="x", which="minor", bottom=False, top=False)
            ax.grid(False, axis="x", which="minor")
            ax.grid(True, axis="y", which="minor", linestyle="-", alpha=.16, linewidth=.22)
            ax.grid(True, which="major", alpha=.38, linewidth=.35)
            ax.set(xlabel="Iteration", ylabel="Relative fixed-point update", title=title)
            ax.legend(loc="center left", bbox_to_anchor=(1.08, .5), ncol=1,
                      fontsize=11, frameon=False, borderaxespad=0,
                      labelspacing=.45, handlelength=1.7, handletextpad=.45)
            save(fig, name)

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
        if not args.convergence_only or name in convergence_names:
            crop = {} if name in convergence_names else {"bbox_inches": "tight", "pad_inches": .035}
            fig.savefig(path, **crop,
                        metadata={"Creator": "msr1d_refresh_figures.py", "CreationDate": None, "ModDate": None})
            print(path)
        plt.close(fig)
        generated.append(path)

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

    rows = direct_updates["history_rows"]
    assert direct_updates["initial_comparison"]["temperature"] == p["reference_temperature"]
    iteration = [row["iteration"] for row in rows]
    series = []
    for key, label in (("keff", r"$k_{\mathrm{eff}}$"), ("flux", r"$\phi$"),
                       ("neutron_precursors", r"$c$"), ("heat_precursors", r"$d$"),
                       ("temperature", r"$T$")):
        values = np.asarray([row["relative_updates_new_norm"][key] for row in rows], dtype=float)
        assert np.isfinite(values).all(), key
        values = np.where(values > 0, values, np.nan)
        series.append((key, label, values))
    field_tolerance = direct_updates["field_update_tolerance"]
    convergence_plot(iteration, series, field_tolerance, "Direct problem", "msr1d_coupled_residuals",
                     tolerance_label_side="right")

    series = []
    for column, key, label in ((1, "flux", r"$\phi^*$"), (2, "neutron_precursors", r"$c^*$"),
                                (3, "heat_precursors", r"$d^*$"), (4, "temperature", r"$T^*$")):
        values = np.where(adjoint_history[:, column] > 0, adjoint_history[:, column], np.nan)
        series.append((key, label, values))
    adjoint_tolerance = adjoint_meta["tolerance"]
    convergence_plot(adjoint_history[:, 0], series, adjoint_tolerance,
                     "Adjoint problem", "msr1d_adjoint_results")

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
        "inputs": inputs,
        "cells": n, "scheme": direct_meta["scheme"], "keff": direct_meta["keff"],
        "fission_pairing": normalization, "deposited_power_W": deposited_total,
        "normalization": "Dimensionless reactivity objective, f(phi,phi*)=-1. Saved adjoint values are unchanged.",
        "adjoint_mapping": "d*=stored_h*+saved_P*; T*,phi*,c* unchanged. d* is the manuscript fission-power-constraint multiplier.",
        "adjoint_axis_labels": {"phi_star": "Adjoint flux (x -10^-16)", "c_star": "Adjoint conc. (x -10^-16)", "T_star_and_d_star": "Adjoint variable (10^-8 J^-1)"},
        "adjoint_axis_convention": "Original manuscript labels restored at the author's request. These labels retain the manuscript convention rather than defining the dimensions of the archived line-integrated multipliers.",
        "relative_update_definitions": {
            "direct": "L2(new-old) / L2(new); absolute value for keff. Matches the direct solver's field-update normalization.",
            "adjoint": "L2(new-old) / max(L2(new), L2(old)).",
            "fields": "All groups in each field block are included."},
        "direct_convergence": {"history_file": str(updates_path), "history_sha256": digest(updates_path),
            "iterations": direct_updates["iterations"],
            "plotted_fields": ["keff", "flux", "neutron_precursors", "heat_precursors", "temperature"],
            "history": "All ten archived iterations, exactly reproduced. The first point uses the documented initial comparison; later points use the previous completed state, including across solver calls. No solver startup markers or equation residuals are plotted.",
            "initial_comparison": direct_updates["initial_comparison"],
            "field_update_tolerance": field_tolerance,
            "criterion_note": "The dashed line shows the final field-update tolerance. Reactivity, power balance and equation residual checks remain in the calculation archive.",
            "tolerance_label": "Right-aligned above the right end of the criterion line, clear of the curves.",
            "integer_ticks_only": True,
            "reference_checks": direct_updates["reference_checks"]},
        "adjoint_convergence": {"iterations": adjoint_meta["iterations"], "accepted_tolerance": adjoint_meta["tolerance"],
            "retry": adjoint_meta["retry"], "history": "Only the accepted solve; earlier rejected 100-iteration attempt is not plotted.",
            "plotted_columns": ["flux_change", "precursor_change", "heat_change", "temperature_change"],
            "field_update_tolerance": adjoint_tolerance, "integer_ticks_only": True,
            "heat_change": "The saved heat_change column already measures the internal manuscript variable d*, before storage as h*=d*-P*."},
        "convergence_axis_style": {
            "reference": "Chapter 5/6 FreeFEM convergence figures; plotting/common.py and plotting/diagnostics/convergence.py.",
            "figure_size_mm": [128, 82], "panel_size_mm": [54, 54],
            "panel_left_bottom_mm": [18.5, 15], "tight_bbox": False,
            "font": "Computer Modern Roman, LaTeX", "font_size_pt": 12,
            "legend_font_size_pt": 11, "tolerance_font_size_pt": 10,
            "legend": "Outside, centre left at (1.08, 0.5), without frame.",
            "curve_linewidth_pt": 1.1, "quantity_styles": convergence_styles,
            "x": "Integer major ticks and major grid only.",
            "y": "Logarithmic, default major locator and labels; minor ticks and grid at 2 through 9 within each decade.",
            "y_limits": convergence_limits,
            "y_limits_note": "One decade below the FreeFEM lower limit to retain the smallest 1D updates.",
            "major_grid_linewidth_pt": .35, "minor_grid_linewidth_pt": .22,
            "major_grid_alpha": .38, "minor_grid_alpha": .16,
        },
        "outputs": {path.name: digest(path) for path in generated},
    }
    if args.convergence_only:
        provenance["retained_figures"] = "The six field-profile PDFs retain their previous verified files. Only the two convergence plots were regenerated."
    provenance_path.parent.mkdir(parents=True, exist_ok=True)
    provenance_path.write_text(json.dumps(provenance, indent=2, allow_nan=False) + "\n")
    print(provenance_path)


if __name__ == "__main__":
    main()
