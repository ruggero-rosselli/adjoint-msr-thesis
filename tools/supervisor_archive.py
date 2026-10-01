#!/usr/bin/env python
"""Build, archive, validate, and optionally publish supervisor PDFs."""

from __future__ import annotations

import argparse
import csv
import hashlib
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import date, datetime
from xml.etree import ElementTree

from thesis_build import (
    BuildError,
    COVER_AUXILIARY_DIRECTORY,
    COVER_DOCUMENTS,
    COVER_OUTPUT_DIRECTORY,
    build_pdf as build_manuscript_pdf,
)


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = REPOSITORY_ROOT / "versions" / "manifest.tsv"
MAIN_TEX = REPOSITORY_ROOT / "main.tex"
MAIN_PDF = REPOSITORY_ROOT / "main.pdf"
BUILD_DIRECTORY = REPOSITORY_ROOT / "build" / "latex"
FLS_PATH = BUILD_DIRECTORY / "main.fls"
BCF_PATH = BUILD_DIRECTORY / "main.bcf"

MANIFEST_FIELDS = [
    "snapshot_id",
    "event_date",
    "event_type",
    "scope",
    "reviewer",
    "file_path",
    "sent_snapshot_id",
    "head_commit",
    "git_tag",
    "repository_state",
    "source_state",
    "sha256",
    "release_url",
    "notes",
]

SLUG_PATTERN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._+-]*$")
SHA256_PATTERN = re.compile(r"^[0-9a-f]{64}$")
TRUE_VALUES = {"1", "true", "yes", "on"}


class ArchiveError(RuntimeError):
    """A user-facing workflow error."""


def environment_boolean(name: str) -> bool:
    return os.environ.get(name, "").strip().lower() in TRUE_VALUES


def run(
    command: list[str],
    *,
    capture_output: bool = False,
    check: bool = True,
) -> subprocess.CompletedProcess[str]:
    try:
        return subprocess.run(
            command,
            cwd=REPOSITORY_ROOT,
            check=check,
            text=True,
            capture_output=capture_output,
        )
    except FileNotFoundError as error:
        raise ArchiveError(f"Required command not found: {command[0]}") from error
    except subprocess.CalledProcessError as error:
        rendered = " ".join(command)
        detail = (error.stderr or error.stdout or "").strip()
        if detail:
            raise ArchiveError(f"Command failed: {rendered}\n{detail}") from error
        raise ArchiveError(f"Command failed: {rendered}") from error


def git(
    *arguments: str,
    capture_output: bool = False,
    check: bool = True,
) -> subprocess.CompletedProcess[str]:
    return run(
        ["git", *arguments],
        capture_output=capture_output,
        check=check,
    )


def clean_text(value: str, field_name: str) -> str:
    if "\t" in value or "\n" in value or "\r" in value:
        raise ArchiveError(f"{field_name} must be a single line without tabs")
    return value.strip()


def require_slug(value: str, field_name: str) -> str:
    value = clean_text(value, field_name)
    if not SLUG_PATTERN.fullmatch(value):
        raise ArchiveError(
            f"{field_name} must contain only letters, numbers, '.', '_', '+', or '-'"
        )
    if ".." in value:
        raise ArchiveError(f"{field_name} must not contain '..'")
    return value


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def relative_repository_path(path: Path) -> str:
    try:
        return path.resolve().relative_to(REPOSITORY_ROOT).as_posix()
    except ValueError as error:
        raise ArchiveError(f"Path is outside the repository: {path}") from error


def read_manifest() -> list[dict[str, str]]:
    if not MANIFEST_PATH.is_file():
        raise ArchiveError(f"Manifest not found: {MANIFEST_PATH}")

    with MANIFEST_PATH.open("r", encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream, delimiter="\t")
        if reader.fieldnames != MANIFEST_FIELDS:
            found = ", ".join(reader.fieldnames or [])
            expected = ", ".join(MANIFEST_FIELDS)
            raise ArchiveError(
                "Manifest header does not match the expected schema.\n"
                f"Expected: {expected}\nFound: {found}"
            )
        rows = list(reader)

    return rows


def write_manifest(rows: list[dict[str, str]]) -> None:
    MANIFEST_PATH.parent.mkdir(parents=True, exist_ok=True)
    temporary_path = MANIFEST_PATH.with_suffix(".tsv.tmp")
    with temporary_path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(
            stream,
            fieldnames=MANIFEST_FIELDS,
            delimiter="\t",
            lineterminator="\n",
        )
        writer.writeheader()
        writer.writerows(rows)
    temporary_path.replace(MANIFEST_PATH)


def row_by_id(rows: list[dict[str, str]], snapshot_id: str) -> dict[str, str]:
    matches = [row for row in rows if row["snapshot_id"] == snapshot_id]
    if not matches:
        raise ArchiveError(f"Snapshot not found in manifest: {snapshot_id}")
    if len(matches) > 1:
        raise ArchiveError(f"Duplicate snapshot ID in manifest: {snapshot_id}")
    return matches[0]


def validate_manifest(*, quiet: bool = False) -> list[dict[str, str]]:
    rows = read_manifest()
    seen_ids: set[str] = set()

    for line_number, row in enumerate(rows, start=2):
        snapshot_id = row["snapshot_id"]
        if not snapshot_id:
            raise ArchiveError(f"Manifest row {line_number} has no snapshot_id")
        if snapshot_id in seen_ids:
            raise ArchiveError(f"Duplicate snapshot ID: {snapshot_id}")
        seen_ids.add(snapshot_id)

        try:
            date.fromisoformat(row["event_date"])
        except ValueError as error:
            raise ArchiveError(
                f"Invalid ISO date on manifest row {line_number}: {row['event_date']}"
            ) from error

        event_type = row["event_type"]
        if event_type not in {"sent", "feedback"}:
            raise ArchiveError(
                f"Invalid event_type on manifest row {line_number}: {event_type}"
            )
        if event_type == "sent" and row["reviewer"]:
            raise ArchiveError(
                f"Sent snapshot {snapshot_id} must not identify one reviewer"
            )
        if event_type == "feedback" and not row["reviewer"]:
            raise ArchiveError(f"Feedback snapshot {snapshot_id} has no reviewer")

        digest = row["sha256"]
        if not SHA256_PATTERN.fullmatch(digest):
            raise ArchiveError(f"Invalid SHA-256 for snapshot {snapshot_id}")

        archived_path = REPOSITORY_ROOT / row["file_path"]
        if not archived_path.is_file():
            raise ArchiveError(f"Archived file is missing: {row['file_path']}")
        actual_digest = sha256(archived_path)
        if actual_digest != digest:
            raise ArchiveError(
                f"Checksum mismatch for {row['file_path']}: "
                f"expected {digest}, found {actual_digest}"
            )

    for row in rows:
        sent_snapshot_id = row["sent_snapshot_id"]
        if not sent_snapshot_id:
            continue
        sent_row = row_by_id(rows, sent_snapshot_id)
        if sent_row["event_type"] != "sent":
            raise ArchiveError(
                f"{row['snapshot_id']} points to non-sent row {sent_snapshot_id}"
            )

    if not quiet:
        print(f"Manifest OK: {len(rows)} rows and all checksums match")
    return rows


def repository_state() -> str:
    status = git(
        "status",
        "--porcelain=v1",
        "--untracked-files=normal",
        capture_output=True,
    ).stdout
    return "dirty" if status.strip() else "clean"


def build_pdf() -> None:
    try:
        build_manuscript_pdf(MAIN_TEX)
    except BuildError as error:
        raise ArchiveError(str(error)) from error
    if not MAIN_PDF.is_file():
        raise ArchiveError("LaTeX build completed without producing main.pdf")
    if not FLS_PATH.is_file():
        raise ArchiveError("LaTeX build completed without producing build/latex/main.fls")
    if not BCF_PATH.is_file():
        raise ArchiveError("LaTeX build completed without producing build/latex/main.bcf")


def add_repository_input(paths: set[str], raw_path: str) -> None:
    candidate = Path(raw_path)
    if not candidate.is_absolute():
        candidate = REPOSITORY_ROOT / candidate
    try:
        relative = candidate.resolve().relative_to(REPOSITORY_ROOT)
    except ValueError:
        return
    if not relative.parts:
        return
    if relative.parts[0] in {".git", "build", "versions"}:
        return
    if relative.as_posix() in {"main.pdf", "main.synctex.gz"}:
        return
    if candidate.is_file():
        paths.add(relative.as_posix())


def biber_datasource_paths() -> list[str]:
    try:
        root = ElementTree.parse(BCF_PATH).getroot()
    except ElementTree.ParseError as error:
        raise ArchiveError(f"Could not parse Biber control file: {BCF_PATH}") from error

    paths: set[str] = set()
    for element in root.iter():
        if not element.tag.endswith("}datasource"):
            continue
        if element.attrib.get("type") != "file" or not element.text:
            continue
        add_repository_input(paths, element.text.strip())
    return sorted(paths)


def recorder_input_paths(recorder: Path) -> list[str]:
    if not recorder.is_file():
        raise ArchiveError(f"LaTeX input recorder not found: {recorder}")
    with recorder.open("r", encoding="utf-8", errors="replace") as stream:
        return [line[6:].strip() for line in stream if line.startswith("INPUT ")]


def manuscript_input_paths() -> list[str]:
    paths: set[str] = set()
    cover_recorders = {}
    for cover in COVER_DOCUMENTS:
        cover_pdf = (COVER_OUTPUT_DIRECTORY / f"{cover.stem}.pdf").resolve()
        cover_recorders[cover_pdf] = COVER_AUXILIARY_DIRECTORY / f"{cover.stem}.fls"
    used_cover_recorders: set[Path] = set()
    for raw_path in recorder_input_paths(FLS_PATH):
        add_repository_input(paths, raw_path)
        candidate = Path(raw_path)
        if not candidate.is_absolute():
            candidate = REPOSITORY_ROOT / candidate
        recorder = cover_recorders.get(candidate.resolve())
        if recorder is not None:
            used_cover_recorders.add(recorder)
    for recorder in sorted(used_cover_recorders):
        for raw_path in recorder_input_paths(recorder):
            add_repository_input(paths, raw_path)
    paths.update(biber_datasource_paths())
    if not paths:
        raise ArchiveError("No repository inputs were found in build/latex/main.fls")
    return sorted(paths)


def source_state() -> str:
    for relative_path in manuscript_input_paths():
        tracked = git(
            "ls-files",
            "--error-unmatch",
            "--",
            relative_path,
            capture_output=True,
            check=False,
        )
        if tracked.returncode != 0:
            return "dirty"
        changed = git(
            "diff",
            "--quiet",
            "HEAD",
            "--",
            relative_path,
            check=False,
        )
        if changed.returncode == 1:
            return "dirty"
        if changed.returncode != 0:
            raise ArchiveError(f"Could not inspect manuscript input: {relative_path}")
    return "clean"


def manifest_note(note: str) -> str:
    return clean_text(note, "NOTE") if note else ""


def create_snapshot(args: argparse.Namespace) -> None:
    scope = require_slug(args.scope, "SCOPE")
    note = manifest_note(args.note) or "Supervisor manuscript snapshot"
    rows = validate_manifest(quiet=True)

    state_before_build = repository_state()
    build_pdf()
    manuscript_state = source_state()
    head_commit = git("rev-parse", "HEAD", capture_output=True).stdout.strip()
    built_digest = sha256(MAIN_PDF)
    now = datetime.now().astimezone()
    snapshot_id = (
        f"{now:%Y-%m-%d_%H%M%S}_{scope}_{head_commit[:7]}-source-{manuscript_state}"
    )
    destination = REPOSITORY_ROOT / "versions" / "sent" / f"{snapshot_id}.pdf"

    if any(row["snapshot_id"] == snapshot_id for row in rows):
        raise ArchiveError(f"Snapshot ID already exists: {snapshot_id}")
    if destination.exists():
        raise ArchiveError(f"Refusing to overwrite existing archive: {destination}")

    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(MAIN_PDF, destination)
    relative_destination = relative_repository_path(destination)

    row = {
        "snapshot_id": snapshot_id,
        "event_date": now.date().isoformat(),
        "event_type": "sent",
        "scope": scope,
        "reviewer": "",
        "file_path": relative_destination,
        "sent_snapshot_id": "",
        "head_commit": head_commit,
        "git_tag": "",
        "repository_state": state_before_build,
        "source_state": manuscript_state,
        "sha256": built_digest,
        "release_url": "",
        "notes": note,
    }
    rows.append(row)
    write_manifest(rows)

    print(f"Snapshot ID: {snapshot_id}")
    print(f"Repository state: {state_before_build}")
    print(f"Manuscript source state: {manuscript_state}")
    print(f"Produced file: {relative_destination}")

    if args.publish:
        try:
            publish_snapshot(
                snapshot_id,
                allow_public=args.allow_public,
                dry_run=False,
            )
        except ArchiveError:
            print(
                "Publication failed; the local snapshot and manifest row were preserved.",
                file=sys.stderr,
            )
            raise


def archive_feedback(args: argparse.Namespace) -> None:
    if not args.file:
        raise ArchiveError("FILE is required")
    if not args.sent:
        raise ArchiveError("SENT is required")
    if not args.reviewer:
        raise ArchiveError("REVIEWER is required")
    reviewer = require_slug(args.reviewer, "REVIEWER")
    note = manifest_note(args.note) or "Annotated supervisor feedback"
    rows = validate_manifest(quiet=True)
    sent_row = row_by_id(rows, args.sent)
    if sent_row["event_type"] != "sent":
        raise ArchiveError(f"SENT does not identify a sent manuscript: {args.sent}")

    source = Path(args.file).expanduser().resolve()
    if not source.is_file():
        raise ArchiveError(f"Feedback PDF not found: {source}")
    if source.suffix.lower() != ".pdf":
        raise ArchiveError(f"Feedback file is not a PDF: {source}")

    feedback_digest = sha256(source)
    now = datetime.now().astimezone()
    reviewer_slug = reviewer.lower()
    snapshot_id = (
        f"{now:%Y-%m-%d_%H%M%S}_{sent_row['scope']}_feedback-{reviewer_slug}"
    )
    destination = (
        REPOSITORY_ROOT / "versions" / "feedback" / f"{snapshot_id}.pdf"
    )
    if any(row["snapshot_id"] == snapshot_id for row in rows):
        raise ArchiveError(f"Snapshot ID already exists: {snapshot_id}")
    if destination.exists():
        raise ArchiveError(f"Refusing to overwrite existing archive: {destination}")

    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, destination)
    relative_destination = relative_repository_path(destination)
    rows.append(
        {
            "snapshot_id": snapshot_id,
            "event_date": now.date().isoformat(),
            "event_type": "feedback",
            "scope": sent_row["scope"],
            "reviewer": reviewer,
            "file_path": relative_destination,
            "sent_snapshot_id": sent_row["snapshot_id"],
            "head_commit": "",
            "git_tag": "",
            "repository_state": "",
            "source_state": "",
            "sha256": feedback_digest,
            "release_url": "",
            "notes": note,
        }
    )
    write_manifest(rows)
    print(f"Feedback ID: {snapshot_id}")
    print(f"Produced file: {relative_destination}")


def tag_target(tag: str) -> str | None:
    result = git(
        "rev-parse",
        "--verify",
        f"refs/tags/{tag}^{{commit}}",
        capture_output=True,
        check=False,
    )
    return result.stdout.strip() if result.returncode == 0 else None


def release_notes(row: dict[str, str]) -> str:
    source_explanation = (
        "The tag identifies the exact manuscript sources used for this PDF."
        if row["source_state"] == "clean"
        else (
            "The tag identifies the base HEAD commit only. The manuscript contained "
            "uncommitted source changes, so the PDF asset and SHA-256 are authoritative."
        )
    )
    return "\n".join(
        [
            f"Supervisor manuscript snapshot `{row['snapshot_id']}`.",
            "",
            f"- Scope: `{row['scope']}`",
            f"- Base commit: `{row['head_commit']}`",
            f"- Repository state: `{row['repository_state']}`",
            f"- Manuscript source state: `{row['source_state']}`",
            f"- PDF SHA-256: `{row['sha256']}`",
            "",
            source_explanation,
            "Delivery to the supervisory team is performed separately by email.",
        ]
    )


def print_publish_commands(
    tag: str,
    row: dict[str, str],
    notes_path: str,
) -> None:
    print("Publication commands:")
    print(
        f'git tag -a "{tag}" "{row["head_commit"]}" '
        f'-m "Supervisor manuscript {row["event_date"]} ({row["scope"]})"'
    )
    print(f'git push origin "refs/tags/{tag}"')
    print(
        f'gh release create "{tag}" "{row["file_path"]}" --verify-tag '
        f'--title "Supervisor manuscript {row["event_date"]} ({row["scope"]})" '
        f'--notes-file "{notes_path}" --prerelease --latest=false'
    )


def publish_snapshot(
    snapshot_id: str,
    *,
    allow_public: bool,
    dry_run: bool,
) -> None:
    rows = validate_manifest(quiet=True)
    row = row_by_id(rows, snapshot_id)
    if row["event_type"] != "sent":
        raise ArchiveError(f"Only sent manuscripts can be published: {snapshot_id}")
    if not row["head_commit"]:
        raise ArchiveError(
            "This legacy row has no recorded commit and cannot be published automatically"
        )

    archived_pdf = REPOSITORY_ROOT / row["file_path"]
    if sha256(archived_pdf) != row["sha256"]:
        raise ArchiveError(f"Checksum mismatch for {row['file_path']}")

    tag = row["git_tag"] or f"supervisor-{snapshot_id}"
    valid_tag = git(
        "check-ref-format",
        f"refs/tags/{tag}",
        check=False,
    )
    if valid_tag.returncode != 0:
        raise ArchiveError(f"Generated Git tag is invalid: {tag}")
    title = f"Supervisor manuscript {row['event_date']} ({row['scope']})"
    notes = release_notes(row)

    if dry_run:
        print_publish_commands(tag, row, "<temporary-release-notes.md>")
        print(f"Produced file: {row['file_path']}")
        return

    run(["gh", "auth", "status", "-h", "github.com"])
    visibility = run(
        ["gh", "repo", "view", "--json", "visibility", "--jq", ".visibility"],
        capture_output=True,
    ).stdout.strip().upper()
    if visibility == "PUBLIC" and not allow_public:
        raise ArchiveError(
            "Refusing to publish a thesis PDF from a public repository. "
            "Pass --allow-public only if that exposure is intentional."
        )

    commit_exists = git(
        "cat-file",
        "-e",
        f"{row['head_commit']}^{{commit}}",
        check=False,
    )
    if commit_exists.returncode != 0:
        raise ArchiveError(f"Recorded commit is not available: {row['head_commit']}")

    existing_target = tag_target(tag)
    if existing_target and existing_target != row["head_commit"]:
        raise ArchiveError(
            f"Tag {tag} already points to {existing_target}, not {row['head_commit']}"
        )
    if not existing_target:
        git(
            "tag",
            "-a",
            tag,
            row["head_commit"],
            "-m",
            title,
        )

    git("push", "origin", f"refs/tags/{tag}")

    existing_release = run(
        ["gh", "release", "view", tag, "--json", "url", "--jq", ".url"],
        capture_output=True,
        check=False,
    )
    if existing_release.returncode == 0:
        run(["gh", "release", "upload", tag, str(archived_pdf), "--clobber"])
    else:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            suffix=".md",
            delete=False,
        ) as notes_stream:
            notes_stream.write(notes)
            notes_path = Path(notes_stream.name)
        try:
            run(
                [
                    "gh",
                    "release",
                    "create",
                    tag,
                    str(archived_pdf),
                    "--verify-tag",
                    "--title",
                    title,
                    "--notes-file",
                    str(notes_path),
                    "--prerelease",
                    "--latest=false",
                ]
            )
        finally:
            notes_path.unlink(missing_ok=True)

    release_url = run(
        ["gh", "release", "view", tag, "--json", "url", "--jq", ".url"],
        capture_output=True,
    ).stdout.strip()
    row["git_tag"] = tag
    row["release_url"] = release_url
    write_manifest(rows)
    print(f"Published release: {release_url}")
    print(f"Produced file: {row['file_path']}")


def publish_command(args: argparse.Namespace) -> None:
    if not args.snapshot:
        raise ArchiveError("SNAPSHOT is required")
    publish_snapshot(
        args.snapshot,
        allow_public=args.allow_public,
        dry_run=args.dry_run,
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Archive thesis PDFs sent to supervisors and returned feedback"
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("build", help="compile main.tex using the project layout")
    subparsers.add_parser("check", help="validate the TSV schema and every checksum")

    snapshot_parser = subparsers.add_parser(
        "snapshot", help="build and archive a manuscript PDF"
    )
    snapshot_parser.add_argument("--scope", default=os.environ.get("SCOPE", "full"))
    snapshot_parser.add_argument("--note", default=os.environ.get("NOTE", ""))
    snapshot_parser.add_argument(
        "--publish",
        action="store_true",
        default=environment_boolean("PUBLISH"),
    )
    snapshot_parser.add_argument(
        "--allow-public",
        action="store_true",
        default=environment_boolean("ALLOW_PUBLIC"),
    )

    feedback_parser = subparsers.add_parser(
        "feedback", help="archive an annotated PDF returned by a supervisor"
    )
    feedback_parser.add_argument("--file", default=os.environ.get("FILE", ""))
    feedback_parser.add_argument("--sent", default=os.environ.get("SENT", ""))
    feedback_parser.add_argument("--reviewer", default=os.environ.get("REVIEWER", ""))
    feedback_parser.add_argument("--note", default=os.environ.get("NOTE", ""))

    publish_parser = subparsers.add_parser(
        "publish", help="publish an existing sent snapshot as a GitHub release"
    )
    publish_parser.add_argument("--snapshot", default=os.environ.get("SNAPSHOT", ""))
    publish_parser.add_argument(
        "--allow-public",
        action="store_true",
        default=environment_boolean("ALLOW_PUBLIC"),
    )
    publish_parser.add_argument(
        "--dry-run",
        action="store_true",
        default=environment_boolean("DRY_RUN"),
    )

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        if args.command == "build":
            build_pdf()
            print(f"Produced file: {relative_repository_path(MAIN_PDF)}")
        elif args.command == "check":
            validate_manifest()
        elif args.command == "snapshot":
            create_snapshot(args)
        elif args.command == "feedback":
            archive_feedback(args)
        elif args.command == "publish":
            publish_command(args)
        else:
            parser.error(f"Unknown command: {args.command}")
    except ArchiveError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
