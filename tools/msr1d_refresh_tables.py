#!/usr/bin/env python3
"""Regenerate the Chapter 4 sensitivity tables from the October 6 FD references.

Use --import-reference PATH to archive a completed power-ten-reference study.
Ordinary regeneration uses only the checked-in JSON files, validates their hashes,
and reconstructs every centred FD estimate from its saved response pair.
The October 5 comparison remains a separate, unchanged historical archive.
This script does not run the MSR solver or choose perturbation steps.
"""

import argparse
import hashlib
import json
import math
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "figures/msr1D/data"
PREVIOUS = DATA / "sensitivity_comparison_20261005.json"
PROVENANCE = DATA / "sensitivity_reference_provenance_20261006.json"
ARCHIVES = {
    "comparison.json": "sensitivity_comparison_20261006.json",
    "results.json": "sensitivity_fd_references_20261006.json",
    "selection.json": "sensitivity_fd_selection_20261006.json",
}


def digest(content):
    """Hash original file bytes, including their formatting."""
    return hashlib.sha256(content).hexdigest()


def indexed(rows, key):
    """Reject ambiguous duplicate rows in an archived result."""
    result = {row[key]: row for row in rows}
    if len(result) != len(rows):
        raise ValueError(f"Duplicate archived {key}")
    return result


def validate_documents(documents, contents):
    """Check numerical consistency and the frozen calculation's provenance."""
    comparison = documents["comparison.json"]
    references = documents["results.json"]
    selection = documents["selection.json"]
    previous = json.loads(PREVIOUS.read_text())
    provenance = comparison["provenance"]
    if not comparison["complete"] or not references["complete"]:
        raise ValueError("The reference calculation is incomplete")
    if provenance["reference_results_sha256"] != digest(contents["results.json"]):
        raise ValueError("Reference response archive hash mismatch")
    selection_hash = digest(contents["selection.json"])
    if provenance["selection_sha256"] != selection_hash or references["selection_sha256"] != selection_hash:
        raise ValueError("Reference selection archive hash mismatch")
    for field in ("source_sha256", "nominal_direct_id", "production_wrapper_sha256"):
        if provenance[field] != selection[field]:
            raise ValueError(f"Inconsistent reference provenance: {field}")
    if provenance["source_sha256"] != previous["source_sha256"]:
        raise ValueError("The reference calculation uses another solver source")
    if provenance["nominal_direct_id"] != previous["files"]["data/direct.json"]:
        raise ValueError("The reference calculation uses another nominal state")
    if provenance["adjoint_metadata_sha256"] != previous["files"]["data/adjoint.json"]:
        raise ValueError("The reference calculation uses another adjoint state")

    comparisons = indexed(comparison["rows"], "parameter")
    reference_rows = indexed(references["rows"], "key")
    selections = indexed(selection["selection"], "parameter")
    previous_rows = indexed(previous["main_comparisons"], "parameter")
    if set(comparisons) != set(previous_rows) or set(selections) != set(comparisons) or len(comparisons) != 16:
        raise ValueError("Expected the same sixteen sensitivity parameters")
    if len(reference_rows) != len(comparisons):
        raise ValueError("Expected one accepted FD reference per parameter")
    for parameter, row in comparisons.items():
        reference = reference_rows[row["reference_key"]]
        selected = selections[parameter]
        if reference["status"] != "accepted" or reference["parameter"] != parameter:
            raise ValueError(f"Unaccepted or mismatched reference for {parameter}")
        if selected["reference_key"] != row["reference_key"]:
            raise ValueError(f"Inconsistent selected reference for {parameter}")
        exponent = row["relative_step_exponent"]
        if not isinstance(exponent, int) or not math.isclose(row["relative_step"], 10.0**exponent, rel_tol=1e-14):
            raise ValueError(f"Expected an integer power-of-ten step for {parameter}")
        for field in ("relative_step", "step", "nominal_value", "scaled_pcm_fd"):
            if not math.isclose(row[field], reference[field], rel_tol=2e-14):
                raise ValueError(f"Inconsistent {field} for {parameter}")
        if not math.isclose(row["step"], abs(row["nominal_value"]) * row["relative_step"], rel_tol=2e-14):
            raise ValueError(f"Inconsistent dimensional step for {parameter}")
        fd, adjoint = row["scaled_pcm_fd"], row["scaled_pcm_adjoint"]
        reconstructed = 1e5 * (reference["rho_plus"] - reference["rho_minus"]) / (2 * row["relative_step"])
        if not math.isclose(fd, reconstructed, rel_tol=2e-14):
            raise ValueError(f"Inconsistent centred finite difference for {parameter}")
        if adjoint != previous_rows[parameter]["scaled_pcm_adjoint"]:
            raise ValueError(f"Unexpected change to the adjoint sensitivity for {parameter}")
        if not math.isclose(abs(adjoint - fd), row["absolute_gap_pcm"], rel_tol=2e-14):
            raise ValueError(f"Inconsistent absolute difference for {parameter}")
        if not math.isclose(100 * abs((adjoint - fd) / fd), row["relative_gap_percent"], rel_tol=2e-14):
            raise ValueError(f"Inconsistent relative difference for {parameter}")
    return comparisons


def import_reference(path):
    """Copy the completed study verbatim and record its external origin."""
    directory = path.resolve() if path.is_dir() else path.resolve().parent
    contents = {name: (directory / name).read_bytes() for name in ARCHIVES}
    documents = {name: json.loads(content) for name, content in contents.items()}
    validate_documents(documents, contents)
    provenance = {
        "description": "October 6 FD references at parameter-specific integer powers of ten, selected from the FD-only plateaux; the October 5 adjoint is unchanged.",
        "origin_directory": str(directory),
        "cells": 60000,
        "scheme": "upwind",
        "preserved_previous_archive": {
            "path": str(PREVIOUS.relative_to(ROOT)),
            "sha256": digest(PREVIOUS.read_bytes()),
        },
        "files": {
            name: {"archive": archived, "sha256": digest(contents[name])}
            for name, archived in ARCHIVES.items()
        },
    }
    for name, archived in ARCHIVES.items():
        (DATA / archived).write_bytes(contents[name])
    PROVENANCE.write_text(json.dumps(provenance, indent=2) + "\n")


def load_comparisons():
    """Regenerate offline from the checked-in reference and endpoint archives."""
    provenance = json.loads(PROVENANCE.read_text())
    if digest(PREVIOUS.read_bytes()) != provenance["preserved_previous_archive"]["sha256"]:
        raise ValueError("The preserved October 5 archive changed")
    contents = {name: (DATA / archived).read_bytes() for name, archived in ARCHIVES.items()}
    for name, content in contents.items():
        if digest(content) != provenance["files"][name]["sha256"]:
            raise ValueError(f"Archived reference hash mismatch: {name}")
    documents = {name: json.loads(content) for name, content in contents.items()}
    return validate_documents(documents, contents)


def write_table(filename, label, caption, parameters, comparisons):
    """Write signed differences and relative discrepancies using FD as reference."""
    lines = [
        "% Generated by tools/msr1d_refresh_tables.py from the October 6 reference archive.",
        r"\begin{table}[htbp]",
        r"  \centering",
        rf"  \caption{{{caption}}}",
        rf"  \label{{{label}}}",
        r"  \small",
        r"  \setlength{\tabcolsep}{3pt}",
        r"  \begin{tabular}{lc",
        r"      *{2}{S[round-mode=figures, round-precision=7, table-alignment-mode=none]}",
        r"      *{2}{S[round-mode=figures, round-precision=2, scientific-notation=true]}}",
        r"    \toprule",
        r"    Parameter & \shortstack{Relative\\FD step} & {FD} & {Adjoint} & {$\text{Adj.} - \text{FD}$} & {\shortstack{Rel. diff.\\(\si{\percent})}} \\",
        r"    \midrule",
    ]
    for parameter, symbol in parameters:
        row = comparisons[parameter]
        fd, adjoint = row["scaled_pcm_fd"], row["scaled_pcm_adjoint"]
        difference = adjoint - fd
        relative = 100 * abs(difference / fd)
        lines.append(
            f"    ${symbol}$ & $10^{{{row['relative_step_exponent']}}}$ & {fd:.15g} & {adjoint:.15g}"
            f" & {difference:.15g} & {relative:.15g} " + r"\\"
        )
    lines.extend([r"    \bottomrule", r"  \end{tabular}", r"\end{table}", ""])
    (ROOT / "chapters/msr1D/tables" / filename).write_text("\n".join(lines))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--import-reference", type=Path, help="Completed study directory or its comparison.json")
    args = parser.parse_args()
    if args.import_reference:
        import_reference(args.import_reference)
    comparisons = load_comparisons()
    write_table(
        "sens_various.tex",
        "tab:sens_various",
        r"Scaled reactivity sensitivities $S_\alpha$ (\si{\pcm}) to reactor parameters.",
        [
            ("core_length", r"\ell_\text{core}"),
            ("alpha", r"\alpha_V"),
            ("power", r"P_\text{fis}"),
            ("sink_temperature", r"T_\text{HX}"),
            ("heat_transfer", "H"),
            ("velocity", "u"),
            ("precursor_diffusion", "D"),
        ],
        comparisons,
    )
    write_table(
        "sens_dnps.tex",
        "tab:sens_beta",
        r"Scaled reactivity sensitivities $S_{\beta_i}$ (\si{\pcm}) to the six \ac{DNP} fractions.",
        [(f"beta_{i}", rf"\beta_{i}") for i in range(1, 7)],
        comparisons,
    )
    write_table(
        "sens_dhps.tex",
        "tab:sens_beta_dhp",
        r"Scaled reactivity sensitivities $S_{\beta_i^h}$ (\si{\pcm}) to the three \ac{DHP} fractions.",
        [(f"beta_heat_{i}", rf"\beta_{i}^h") for i in range(1, 4)],
        comparisons,
    )


if __name__ == "__main__":
    main()
