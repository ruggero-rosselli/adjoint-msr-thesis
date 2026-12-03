#!/usr/bin/env python
"""Cross-platform PDF and latexdiff builds for the thesis."""

from __future__ import annotations

import argparse
import filecmp
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
from typing import BinaryIO


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_ROOT_DOCUMENT = REPOSITORY_ROOT / "main.tex"
SUBMITTED_REVISION = "cf11a17019edc4a6d12786f942c11a5453132fee"
COVER_DOCUMENTS = tuple(
    REPOSITORY_ROOT / "frontmatter" / "covers" / f"{name}.tex"
    for name in ("front", "back")
)
COVER_OUTPUT_DIRECTORY = REPOSITORY_ROOT / "build" / "covers"
COVER_AUXILIARY_DIRECTORY = COVER_OUTPUT_DIRECTORY / "latex"


class BuildError(RuntimeError):
    """A user-facing manuscript build error."""


def required_command(environment_name: str, default: str) -> str:
    configured = os.environ.get(environment_name, "").strip()
    command = configured or default
    resolved = shutil.which(command)
    if resolved:
        return resolved

    candidate = Path(command).expanduser()
    if candidate.is_file():
        return str(candidate.resolve())

    if configured:
        raise BuildError(
            f"{environment_name} does not identify an executable: {configured}"
        )
    raise BuildError(
        f"Required command not found on PATH: {default}; "
        f"set {environment_name} explicitly"
    )


def run(
    command: list[str],
    *,
    cwd: Path = REPOSITORY_ROOT,
    capture_output: bool = False,
    stdout: BinaryIO | None = None,
) -> subprocess.CompletedProcess[str] | subprocess.CompletedProcess[bytes]:
    try:
        if capture_output:
            return subprocess.run(
                command,
                cwd=cwd,
                check=True,
                text=True,
                capture_output=True,
            )
        return subprocess.run(
            command,
            cwd=cwd,
            check=True,
            stdout=stdout,
        )
    except FileNotFoundError as error:
        raise BuildError(f"Required command not found: {command[0]}") from error
    except subprocess.CalledProcessError as error:
        rendered = " ".join(command)
        detail = ""
        if isinstance(error.stderr, str):
            detail = error.stderr.strip()
        elif isinstance(error.stdout, str):
            detail = error.stdout.strip()
        if detail:
            raise BuildError(f"Command failed: {rendered}\n{detail}") from error
        raise BuildError(f"Command failed: {rendered}") from error


def resolve_root_document(value: str | Path) -> Path:
    candidate = Path(value).expanduser()
    if not candidate.is_absolute():
        candidate = REPOSITORY_ROOT / candidate
    if not candidate.is_file() and candidate.suffix.lower() != ".tex":
        tex_candidate = candidate.with_suffix(".tex")
        if tex_candidate.is_file():
            candidate = tex_candidate
    if not candidate.is_file():
        raise BuildError(f"LaTeX root document not found: {candidate}")

    root_document = candidate.resolve()
    try:
        root_document.relative_to(REPOSITORY_ROOT)
    except ValueError as error:
        raise BuildError(
            f"The LaTeX root document must be inside {REPOSITORY_ROOT}"
        ) from error
    return root_document


def compile_pdf(
    root_document: Path,
    output_directory: Path,
    auxiliary_directory: Path,
    *,
    print_version: bool = False,
) -> Path:
    latexmk = required_command("LATEXMK", "latexmk")
    output_stem = root_document.stem + ("-print" if print_version else "")
    output_pdf = output_directory / f"{output_stem}.pdf"
    output_directory.mkdir(parents=True, exist_ok=True)
    auxiliary_directory.mkdir(parents=True, exist_ok=True)
    variant_options = (
        [f"-jobname={output_stem}", r"-usepretex=\def\ThesisPrintVersion{1}"]
        if print_version
        else []
    )

    run(
        [
            latexmk,
            "-synctex=1",
            "-interaction=nonstopmode",
            "-file-line-error",
            "-halt-on-error",
            "-pdf",
            "-emulate-aux-dir",
            f"-outdir={output_directory}",
            f"-auxdir={auxiliary_directory}",
            *variant_options,
            str(root_document),
        ]
    )
    if not output_pdf.is_file():
        raise BuildError(f"LaTeX build completed without producing {output_pdf}")
    return output_pdf


def build_covers() -> list[Path]:
    return [
        compile_pdf(
            resolve_root_document(root_document),
            COVER_OUTPUT_DIRECTORY,
            COVER_AUXILIARY_DIRECTORY,
        )
        for root_document in COVER_DOCUMENTS
    ]


def build_pdf(
    root_document: str | Path = DEFAULT_ROOT_DOCUMENT, *, print_version: bool = False
) -> Path:
    root_document = resolve_root_document(root_document)
    if root_document in COVER_DOCUMENTS:
        return compile_pdf(
            root_document,
            COVER_OUTPUT_DIRECTORY,
            COVER_AUXILIARY_DIRECTORY,
            print_version=print_version,
        )
    if root_document == DEFAULT_ROOT_DOCUMENT:
        build_covers()
    return compile_pdf(
        root_document,
        REPOSITORY_ROOT,
        REPOSITORY_ROOT / "build" / ("print" if print_version else "latex"),
        print_version=print_version,
    )


def resolve_revision(git: str, revision: str) -> str:
    revision = revision.strip()
    if not revision:
        raise BuildError("The latexdiff baseline cannot be empty")

    result = run(
        [
            git,
            "-C",
            str(REPOSITORY_ROOT),
            "rev-parse",
            "--verify",
            "--end-of-options",
            f"{revision}^{{commit}}",
        ],
        capture_output=True,
    )
    return result.stdout.strip()


def revision_suffix(revision: str) -> str:
    suffix = re.sub(r"[^A-Za-z0-9._-]+", "-", revision.strip())
    suffix = suffix.strip(".-_")
    return suffix or "baseline"


def extract_revision_tree(
    git: str, revision: str, destination: Path, archive_path: Path
) -> None:
    with archive_path.open("wb") as archive_stream:
        run(
            [
                git,
                "-C",
                str(REPOSITORY_ROOT),
                "archive",
                "--format=tar",
                revision,
            ],
            stdout=archive_stream,
        )

    destination.mkdir(parents=True, exist_ok=True)
    with tarfile.open(archive_path, mode="r") as archive:
        destination_root = destination.resolve()
        for member in archive.getmembers():
            member_path = (destination / member.name).resolve()
            if (
                member_path != destination_root
                and destination_root not in member_path.parents
            ):
                raise BuildError(f"Unsafe path in Git archive: {member.name}")
        archive.extractall(destination)


def flatten_document(latexpand: str, root_relative: Path, cwd: Path, output: Path) -> None:
    with output.open("wb") as output_stream:
        run(
            [latexpand, root_relative.as_posix()],
            cwd=cwd,
            stdout=output_stream,
        )


def archive_submitted_graphics(source: str, baseline_tree: Path, destination: Path) -> str:
    """Keep the original artwork available when a figure file was replaced."""
    baseline_tree = baseline_tree.resolve()
    search_paths = [Path(".")]
    commands = re.compile(
        r"\\graphicspath\{(?P<paths>(?:\{[^{}\n]+\})*)\}"
        r"|(?P<include>\\includegraphics\*?(?:\[[^\]\n]*\])?\{)(?P<file>[^{}\n]+)\}"
    )

    def replace(match: re.Match[str]) -> str:
        if match["paths"] is not None:
            search_paths[1:] = [Path(name) for name in re.findall(r"\{([^{}]+)\}", match["paths"])]
            return match[0]
        name = Path(match["file"])
        suffixes = ("",) if name.suffix else (".pdf", ".png", ".jpg", ".jpeg", ".mps", ".eps")
        for directory in search_paths:
            for suffix in suffixes:
                relative = directory / (str(name) + suffix)
                original = (baseline_tree / relative).resolve()
                if not original.is_relative_to(baseline_tree) or not original.is_file():
                    continue
                relative = original.relative_to(baseline_tree)
                current = REPOSITORY_ROOT / relative
                if current.is_file() and filecmp.cmp(original, current, shallow=False):
                    return match[0]
                archived = destination / relative
                archived.parent.mkdir(parents=True, exist_ok=True)
                if not archived.is_file() or not filecmp.cmp(original, archived, shallow=False):
                    shutil.copyfile(original, archived)
                return match["include"] + archived.relative_to(REPOSITORY_ROOT).as_posix() + "}"
        return match[0]

    return commands.sub(replace, source)


def format_submitted_markup(source: str, baseline_tree: Path) -> str:
    """Keep the submitted sensitivity tables and figure grids legible in the redline."""
    source = source.replace(
        r"\color{blue}\fbox{\DIFOincludegraphics",
        r"\setlength{\fboxsep}{0.6pt}\color{blue}\fbox{\DIFOincludegraphics",
        1,
    )
    source = source.replace(
        r"\DIFaddFL{\includegraphics[width=\linewidth]",
        r"\DIFaddFL{\includegraphics[width=0.994\linewidth]",
    )
    # Preserve the row breaks in the submitted Chapter 6 grids, which latexdiff
    # comments out along with the surrounding figure floats.
    row_endings = (
        "total_cross_sections", "sigma_s_matrix_3d", "fission_energy",
        "delayed_spectrum", "delayed_neutron_fractions",
    )
    pattern = (
        r"(\\DIFdelFL\{\\includegraphics[^\n]*"
        rf"/(?:{'|'.join(row_endings)})\.pdf\}}\s*\}})"
    )
    source = re.sub(pattern, lambda match: match[0] + r"\par\smallskip", source)

    # Keep siunitx cells intact. The submitted scalar table is a whole deletion,
    # so reinsert the archived table with a red caption and body.
    label = r"\label{tab:freefem-adjoint-fd-scalars}"
    marker = "%DIFDELCMD < " + label
    if marker in source:
        previous = source.index(marker)
        start = source.rfind(r"%DIFDELCMD < \begin{table}", 0, previous)
        end = source.find(r"%DIFDELCMD < \end{table}", previous)
        if start < 0 or end < 0:
            raise BuildError("Could not locate the deleted scalar sensitivity table in the redline")
        end = source.index("\n", end)
        table = (baseline_tree / "chapters/adjoint_freefem/tables/scalars_reactivity.tex").read_text(
            encoding="utf-8"
        )
        table = table.replace(r"\centering", r"\centering\color{red}")
        table = table.replace(
            r"\caption[Adjoint and finite-difference scalar sensitivities]{",
            r"\caption*{\textcolor{red}{\textbf{Deleted table 6.1.} ",
        )
        table = table.replace("\n    " + label, "}")
        source = source[:start] + table.rstrip() + source[end:]

    for label, kind, number in (
        ("tab:freefem-adjoint-fd-scalars", "table", "6.1"),
        ("fig:freefem-adjoint-fd-operators", "fig.", "6.7"),
        ("fig:freefem-adjoint-fd-production", "fig.", "6.8"),
        ("fig:freefem-adjoint-fd-delayed", "fig.", "6.9"),
        ("fig:freefem-adjoint-fd-operators,fig:freefem-adjoint-fd-production,"
         "fig:freefem-adjoint-fd-delayed", "figs.", "6.7--6.9"),
    ):
        if all(not re.search(r"(?m)^[ \t]*\\label\{" + re.escape(key) + r"\}", source)
               for key in label.split(",")):
            source = source.replace(r"\cref{" + label + "}", kind + "~" + number)
            source = source.replace(r"\Cref{" + label + "}", kind.capitalize() + "~" + number)

    for label in ("tab:freefem-fd-steps", "tab:freefem-adjoint-fd-smooth-scalars"):
        closing = source.find(r"\label{" + label + "}")
        if closing < 0:
            continue
        tables = list(re.finditer(r"(?m)^[ \t]*\\begin\{table\}\[[^\]\n]+\][ \t]*$", source[:closing]))
        if not tables or r"\end{table}" in source[tables[-1].end():closing]:
            raise BuildError(f"Could not locate the new table {label} in the redline")
        position = tables[-1].end()
        source = source[:position] + "\n    " + r"\color{blue}" + source[position:]
    return source


def build_latexdiff(
    root_document: str | Path = DEFAULT_ROOT_DOCUMENT, baseline: str = "HEAD", *,
    submitted: bool = False,
) -> Path:
    root_document = resolve_root_document(root_document)
    if root_document == DEFAULT_ROOT_DOCUMENT:
        build_covers()
    git = required_command("GIT", "git")
    latexmk = required_command("LATEXMK", "latexmk")
    latexdiff = required_command("LATEXDIFF", "latexdiff")
    latexpand = required_command("LATEXPAND", "latexpand")

    baseline_commit = resolve_revision(git, SUBMITTED_REVISION if submitted else baseline)
    baseline_name = f"{baseline_commit[:7]}-full" if submitted else revision_suffix(baseline)
    root_relative = root_document.relative_to(REPOSITORY_ROOT)
    root_stem = root_document.stem
    diff_directory = REPOSITORY_ROOT / "build" / "latexdiff"
    diff_tex = diff_directory / f"{root_stem}-diff{baseline_name}.tex"
    diff_pdf = REPOSITORY_ROOT / f"{root_stem}-diff{baseline_name}.pdf"
    diff_directory.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="thesis-latexdiff-") as temporary:
        temporary_root = Path(temporary)
        baseline_tree = temporary_root / "baseline"
        archive_path = temporary_root / "baseline.tar"
        old_flat = temporary_root / f"{root_stem}-baseline-flat.tex"
        new_flat = temporary_root / f"{root_stem}-working-flat.tex"
        markup = temporary_root / "comparison.tex"

        print(f"[latexdiff] Preparing baseline {baseline_commit[:12]}...", flush=True)
        extract_revision_tree(git, baseline_commit, baseline_tree, archive_path)
        if submitted:
            # The submitted commit is immutable. Cache its flattened source by
            # commit and root document, but always read current artwork afresh.
            submitted_directory = diff_directory / f"submitted-{baseline_commit}"
            baseline_flat = submitted_directory / root_relative.with_suffix(".flat.tex")
            if not baseline_flat.is_file():
                print("[latexdiff] Expanding the submitted manuscript...", flush=True)
                flatten_document(latexpand, root_relative, baseline_tree, old_flat)
                baseline_flat.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(old_flat, baseline_flat)
            old_flat.write_text(
                archive_submitted_graphics(
                    baseline_flat.read_text(encoding="utf-8"), baseline_tree,
                    submitted_directory / "artwork",
                ),
                encoding="utf-8",
            )
        else:
            print("[latexdiff] Expanding the baseline's included files...", flush=True)
            flatten_document(latexpand, root_relative, baseline_tree, old_flat)
        print("[latexdiff] Expanding the working tree's included files...", flush=True)
        flatten_document(latexpand, root_relative, REPOSITORY_ROOT, new_flat)

        print(
            "[latexdiff] Generating change markup; this can take a few minutes "
            "without further output...",
            flush=True,
        )

        with markup.open("wb") as diff_stream:
            run(
                [
                    latexdiff,
                    "--type=CFONT",
                    "--math-markup=whole" if submitted else "--math-markup=off",
                    "--graphics-markup=both" if submitted else "--graphics-markup=new-only",
                    "--disable-citation-markup",
                    # Numeric-column parsers and booktabs rules cannot contain
                    # inline change commands. Keep the current table body intact;
                    # captions and surrounding prose still receive diff markup.
                    "--add-to-config=PICTUREENV=tabular;tabularx;longtable",
                    "--label=Submitted (7 October 2026)" if submitted else f"--label={baseline}",
                    "--label=working tree",
                    str(old_flat),
                    str(new_flat),
                ],
                stdout=diff_stream,
            )
        if submitted:
            diff_tex.write_text(
                format_submitted_markup(markup.read_text(encoding="utf-8"), baseline_tree),
                encoding="utf-8",
            )
        else:
            shutil.copyfile(markup, diff_tex)

    print("[latexdiff] Compiling the comparison PDF...", flush=True)
    layout_options = [
        "-emulate-aux-dir",
        f"-outdir={REPOSITORY_ROOT}",
        f"-auxdir={diff_directory}",
    ]
    if not submitted:
        run([latexmk, "-C", *layout_options, str(diff_tex)])
    run(
        [
            latexmk,
            "-pdf",
            "-interaction=nonstopmode",
            "-file-line-error",
            "-halt-on-error",
            *(["-e", "$max_repeat = 8;"] if submitted else []),
            *layout_options,
            str(diff_tex),
        ]
    )
    if not diff_pdf.is_file():
        raise BuildError(f"Latexdiff build completed without producing {diff_pdf}")
    return diff_pdf


def relative_output(path: Path) -> str:
    try:
        return path.relative_to(REPOSITORY_ROOT).as_posix()
    except ValueError:
        return str(path)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)

    pdf_parser = subparsers.add_parser("pdf", help="build a manuscript or cover PDF")
    pdf_parser.add_argument("--root", default=str(DEFAULT_ROOT_DOCUMENT))
    pdf_parser.add_argument(
        "--print",
        dest="print_version",
        action="store_true",
        help="build a separate PDF with black links, keeping figure colours",
    )

    subparsers.add_parser("covers", help="build both standalone cover PDFs")

    diff_parser = subparsers.add_parser(
        "latexdiff", help="compare a committed baseline with the working tree"
    )
    diff_parser.add_argument("--root", default=str(DEFAULT_ROOT_DOCUMENT))
    baseline_options = diff_parser.add_mutually_exclusive_group()
    baseline_options.add_argument(
        "--baseline",
        default="HEAD",
        help="Git commit, branch, or tag to compare against (default: HEAD)",
    )
    baseline_options.add_argument(
        "--submitted",
        action="store_true",
        help="full markup against the manuscript submitted on 7 October 2026",
    )
    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        if args.command == "pdf":
            outputs = [build_pdf(args.root, print_version=args.print_version)]
        elif args.command == "covers":
            outputs = build_covers()
        elif args.command == "latexdiff":
            outputs = [build_latexdiff(args.root, args.baseline, submitted=args.submitted)]
        else:
            raise BuildError(f"Unknown build command: {args.command}")
    except BuildError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    for output in outputs:
        print(f"Produced file: {relative_output(output)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
