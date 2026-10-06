#!/usr/bin/env python3
"""Record separate field updates throughout the archived nominal MSR1D solve.

Run with the MSR1D virtual environment and its frozen calculation directory::

    python tools/msr1d_record_updates.py --run /path/to/thesis-60000-upwind-20261005

The Model subclass only copies each packed iterate. Every archived solver call
is replayed with its original controls, and both its history and the final state
must match exactly. No solution arrays or production files are written.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import sys
import time


THESIS = Path(__file__).resolve().parents[1]
FIELD_NAMES = ("flux", "neutron_precursors", "heat_precursors", "temperature")


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", required=True, type=Path)
    parser.add_argument(
        "--output", type=Path,
        default=THESIS / "figures/msr1D/data/direct_updates_20261005.json",
    )
    args = parser.parse_args()
    run = args.run.resolve()
    output = args.output.resolve()
    source, data = run / "source", run / "data"
    for name in (
        "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"
    ):
        os.environ[name] = "1"
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(source))
    import numpy as np
    from solvers.model import Model
    from utilities import check_source, load_direct, source_hash, versions

    expected_source = source_hash()
    protected_files = [data / f"{name}.{suffix}"
                       for name in ("direct", "adjoint") for suffix in ("json", "npz")]
    protected_files.append(run / "pipeline.py")
    hashes_before = {str(path): digest(path) for path in protected_files}
    reference_model, reference_arrays, metadata = load_direct(data)
    if metadata["n_cells"] != 60000 or metadata["scheme"] != "upwind":
        raise ValueError("Expected the 60,000-cell upwind reference calculation")
    if versions() != metadata["versions"]:
        raise ValueError("Use the numerical environment recorded in the reference")
    first_call = metadata["continuation_calls"][0]
    if first_call["warm_start"]:
        raise ValueError("The reference must begin with a cold nominal solve")

    class RecordingModel(Model):
        """Observe completed iterates without changing their values or lifetime."""

        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            self.iterates = []

        def pack(self, *args, **kwargs):
            state = super().pack(*args, **kwargs)
            self.iterates.append(state.copy())
            return state

    model = RecordingModel(reference_model.parameters, model_n := metadata["n_cells"],
                           metadata["scheme"])
    # Diagnostic comparison only: this state is never passed to the solver.
    # Temperature is its actual cold-start value; the other fields use zero
    # references and keff uses one, since no completed outer iterate exists yet.
    initial_comparison = Model.pack(
        model, np.zeros((6, model_n)), np.zeros((6, model_n)),
        np.zeros((3, model_n)), np.full(model_n, model.parameters.reference_temperature),
        0.0,
    )
    tolerance = metadata["raw_tolerance"]
    max_iterations = metadata["raw_max_iterations_per_call"]
    started = time.monotonic()
    previous = None
    history_chunks = []
    calls = []
    for expected in metadata["continuation_calls"]:
        start = len(model.iterates)
        if expected["warm_start"] != (previous is not None):
            raise RuntimeError("Initial state does not match the archived call")
        result = model.solve(tolerance=tolerance, max_iterations=max_iterations, initial_state=previous)
        if len(model.iterates) - start != result["iterations"]:
            raise RuntimeError("Observation count differs from the solver iteration count")
        if not np.array_equal(result["history"], expected["history"]):
            raise RuntimeError(f"Solver history differs from archived call {expected['call']}")
        history = np.asarray(result["history"]).copy()
        history[:, 0] += start
        history_chunks.append(history)
        calls.append({"call": expected["call"], "first_iteration": start + 1,
                      "last_iteration": len(model.iterates), "history_matches_exactly": True})
        previous = result["state"]
    elapsed = time.monotonic() - started
    if not np.array_equal(model.iterates[-1], result["state"]):
        raise RuntimeError("Last observed state differs from the returned solution")
    if len(model.iterates) != metadata["iterations"]:
        raise RuntimeError("Nominal solve did not reproduce the archived iteration count")
    if not np.array_equal(result["state"], reference_arrays["state"]):
        raise RuntimeError("Final state differs from the accepted nominal solution")

    def relative_updates(new, old, normalization):
        new_fields, old_fields = model.unpack(new), model.unpack(old)
        new_values = (*new_fields[:-1], 1 / (1 - new_fields[-1]))
        old_values = (*old_fields[:-1], 1 / (1 - old_fields[-1]))
        changes = {}
        for name, newer, older in zip((*FIELD_NAMES, "keff"), new_values, old_values, strict=True):
            old_norm = float(np.linalg.norm(older))
            new_norm = float(np.linalg.norm(newer))
            divisor = {"old": old_norm, "new": new_norm, "max": max(old_norm, new_norm)}[normalization]
            changes[name] = (float(np.linalg.norm(newer - older) / divisor)
                             if divisor > 0 else None)
        return changes

    rows = []
    for index, state in enumerate(model.iterates):
        previous_state = model.iterates[index - 1] if index else initial_comparison
        rows.append({
            "iteration": index + 1,
            "keff": float(1 / (1 - state[-1])),
            **{f"relative_updates_{normalization}_norm": (
                relative_updates(state, previous_state, normalization)
            ) for normalization in ("old", "new", "max")},
        })

    raw_history = np.concatenate(history_chunks)
    archived_history = reference_arrays["history"]
    if not np.array_equal(raw_history, archived_history):
        raise RuntimeError("Complete history differs from the accepted nominal archive")
    history_deltas = np.max(np.abs(raw_history - archived_history), axis=0)
    final_state = result["state"]
    accepted_state = reference_arrays["state"]
    comparisons = {
        "raw_history_matches_archived_nominal_exactly": bool(np.array_equal(raw_history, archived_history)),
        "final_state_matches_accepted_nominal_exactly": bool(np.array_equal(final_state, accepted_state)),
        "raw_history_max_absolute_differences": dict(zip(result["history_columns"], history_deltas.tolist(), strict=True)),
        "relative_fields_vs_accepted_nominal": {
            name: float(np.linalg.norm(new - old) / np.linalg.norm(old))
            for name, new, old in zip(FIELD_NAMES, model.unpack(final_state)[:-1],
                                      model.unpack(accepted_state)[:-1], strict=True)
        },
        "absolute_rho_difference_vs_accepted_nominal": float(abs(final_state[-1] - accepted_state[-1])),
        "absolute_keff_difference_vs_accepted_nominal": float(abs(result["keff"] - metadata["keff"])),
    }
    check_source(expected_source)
    hashes_after = {str(path): digest(path) for path in protected_files}
    if hashes_after != hashes_before:
        raise RuntimeError("Reference calculation files changed during recording")
    record = {
        "schema": 3,
        "purpose": "Separate field updates for the complete accepted nominal calculation, with continuous iteration numbering.",
        "run": str(run),
        "recorded_utc": datetime.now(timezone.utc).isoformat(),
        "source_sha256": expected_source,
        "helper_sha256": digest(Path(__file__)),
        "reference_direct_json_sha256": digest(data / "direct.json"),
        "reference_direct_arrays_sha256": digest(data / "direct.npz"),
        "versions": versions(),
        "n_cells": model_n,
        "scheme": metadata["scheme"],
        "parameters": metadata["parameters"],
        "solver": "Frozen Model.solve, observed by a subclass that copies each packed state.",
        "initial_state": None,
        "initial_comparison": {
            "flux": 0.0, "neutron_precursors": 0.0, "heat_precursors": 0.0,
            "temperature": model.parameters.reference_temperature, "keff": 1.0,
            "purpose": "Diagnostic reference for the first plotted update, not a solver input. Temperature is the actual cold-start value; zero fields and unit keff are comparison conventions.",
        },
        "solve_calls": len(calls),
        "calls": calls,
        "tolerance": tolerance,
        "field_update_tolerance": metadata["strict_acceptance"]["field_tolerance"],
        "reactivity_tolerance": metadata["strict_acceptance"]["rho_tolerance"],
        "power_balance_tolerance": metadata["strict_acceptance"]["power_balance_tolerance"],
        "max_iterations": max_iterations,
        "iterations": len(model.iterates),
        "elapsed_seconds": elapsed,
        "definitions": {
            "relative_updates_old_norm": "L2(new-old) / L2(old); absolute value for keff.",
            "relative_updates_new_norm": "L2(new-old) / L2(new); absolute value for keff. Matches the direct solver's field-update criterion.",
            "relative_updates_max_norm": "L2(new-old) / max(L2(new), L2(old)); absolute value for keff.",
            "first_iteration": "Compared with initial_comparison. New-norm and max-norm updates are defined for every field; old-norm updates are null for zero comparison fields.",
            "fields": "All groups within each field block are included in its norm. On this uniform mesh the cell width cancels.",
            "scope": "All archived nominal calls, including measured differences across call boundaries. No solver first-row markers are used as update data. The accepted state and sensitivity data are unchanged.",
        },
        "history_rows": rows,
        "raw_solver_history_columns": result["history_columns"],
        "raw_solver_history": raw_history.tolist(),
        "final_keff": float(result["keff"]),
        "final_rho": float(result["rho"]),
        "final_residual_norm": float(result["residual_norm"]),
        "final_power_balance": result["power_balance"],
        "reference_checks": comparisons,
        "protected_reference_files_sha256": hashes_before,
        "source_and_reference_files_unchanged": True,
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(record, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps({"output": str(output), "iterations": len(model.iterates),
                      "elapsed_seconds": elapsed, "reference_checks": comparisons}, indent=2))


if __name__ == "__main__":
    main()
