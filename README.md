# PhD thesis

LaTeX sources for Ruggero Rosselli's doctoral thesis:

> *Méthode de sensibilité adjointe pour la modélisation multi-physique d'un réacteur à sels fondus*

The manuscript develops adjoint sensitivity methods for coupled molten-salt-reactor modelling. The active chapters cover the optimisation and Lagrangian framework, a simplified one-dimensional MSR model, and a multidimensional FreeFEM benchmark.

## Requirements

The root document is `main.tex`. The build requires:

- Python 3.10 or newer, available as `python`;
- TeX Live 2026 with pdfLaTeX, Biber, `latexmk`, Minted 3, `latexdiff`, and `latexpand`;
- Git, which provides the committed baseline used by the latexdiff build.

GNU Make is optional: it provides short convenience commands, but all build logic lives in the cross-platform Python driver. The GitHub CLI (`gh`) is only required for the optional publication workflow. Broad `-shell-escape` access is not required with the current Minted and TeX Live versions.

The Python, Git, and TeX Live executables must be available on `PATH`. Individual tools may alternatively be specified with the `GIT`, `LATEXMK`, `LATEXDIFF`, and `LATEXPAND` environment variables.

## Build

The canonical command is:

```bash
python tools/thesis_build.py pdf
```

If GNU Make is installed, the equivalent convenience target is:

```bash
make pdf
```

The final document is written to `main.pdf`, with dark-blue clickable links and no boxes; auxiliary files remain under `build/latex/`. Both cover PDFs are rebuilt first through the same driver, so the manuscript uses the current cover sources.

For a separate version with black clickable links, suitable for printing, run:

```bash
make pdf-print
```

The equivalent Python command is `python tools/thesis_build.py pdf --print`. This produces `main-print.pdf`, with separate auxiliary files under `build/print/`, without replacing `main.pdf`. Both versions use the same manuscript sources. Only hyperlink styling changes: figures and other intentional colours are preserved.

### Presentation

The shared layout settings are in `preamble/style.tex`: compact chapter openings, normal-case running headers, heading spacing, contents styling and captions. The body remains 12-point Latin Modern, with the existing mathematics fonts, text width and figure sizing. The global contents lists chapters, sections and subsections; subsubsections remain numbered in the chapters. Contents page numbers are clickable. Institutional cover PDFs retain their own layout.

### Extended French summary

The extended French summary appears after the bibliography, before the back cover, as continuous text without headings, with a table-of-contents entry. Its shared text is in `frontmatter/resume_francais.tex`; the standalone entry point `resume-francais.tex` remains available for separate review.

```bash
make pdf ROOT_TEX=resume-francais.tex
```

This produces `resume-francais.pdf`, with auxiliary files under `build/latex/`. To count the prose separately from mathematical expressions, run `texcount -inc resume-francais.tex`.

### Covers

The IP Paris cover sources are `frontmatter/covers/front.tex` and `frontmatter/covers/back.tex`. Shared thesis and defense information lives in `metadata.tex`, and the bilingual abstracts in `abstracts/fr.tex` and `abstracts/en.tex`. The NNT and jury presidency remain to be confirmed. The institutional cover layout and fonts are retained independently of the manuscript's typography.

Build both standalone covers with:

```bash
python tools/thesis_build.py covers
```

or `make covers`. PDFs are written to `build/covers/front.pdf` and `build/covers/back.pdf`; auxiliary files stay in `build/covers/latex/`. To build just one cover with the shared PDF recipe:

```bash
make pdf ROOT_TEX=frontmatter/covers/front.tex
```

Cover assets use paths relative to the repository root. Run these commands from the repository root, as for the manuscript.

### Review changes against a committed baseline

Generate a marked-up comparison between the committed `HEAD` manuscript and the current working tree with:

```bash
python tools/thesis_build.py latexdiff
```

or, equivalently:

```bash
make latexdiff
```

To compare against another commit, branch, or tag, pass it explicitly:

```bash
python tools/thesis_build.py latexdiff --baseline supervisor-2026-08-25_114221_full_8913c5e-source-clean
```

or:

```bash
make latexdiff BASE=supervisor-2026-08-25_114221_full_8913c5e-source-clean
```

Uncommitted changes are intentionally accepted. Included files are flattened in temporary copies before `latexdiff` runs, so changes distributed across chapters and other inputs appear in one comparison. The cover PDFs are rebuilt before compiling the comparison. The resulting PDF is written to the repository root as `main-diff<baseline>.pdf`, with characters that are unsafe in filenames replaced by hyphens. The default remains `main-diffHEAD.pdf`. Generated source and auxiliary files remain under `build/latexdiff/`.

Table bodies (`tabular`, `tabularx`, and `longtable`) show the current version without inline change markup, which would interfere with numeric columns and table rules. Captions outside these environments and the surrounding prose remain marked.

Use the following command for the full review redline against the 7 October submission (`cf11a17`).

```bash
python tools/thesis_build.py latexdiff --submitted
```

`make latexdiff-submitted` runs the same command. It writes `main-diffcf11a17-full.pdf`, showing added and removed equations, the original and revised figures, and the deleted scalar sensitivity table. The first run caches the flattened submitted source under `build/latexdiff/`.

### LaTeX Workshop

The tracked `.vscode/settings.json` provides three recipes.

- `thesis: PDF`, which is the default recipe used on save;
- `latexdiff: HEAD -> working tree`;
- `latexdiff: submitted -> working tree`.

These recipes call `tools/thesis_build.py`. The cover entry files point LaTeX Workshop to `main.tex`, so saving a cover updates its PDF and the manuscript through the default recipe. Use the Python or Make commands to select another baseline. The same driver is used by the Make targets and by the supervisor archive workflow.

### Windows

The canonical Python commands work natively from PowerShell or Command Prompt and do not require Bash, GNU Make, or Unix `tar` and temporary-file utilities. With Python and TeX Live on `PATH`, use the same commands as on Linux:

```powershell
python tools/thesis_build.py pdf
python tools/thesis_build.py latexdiff
```

If a Python installation exposes only the Windows launcher, `py -3.14` may be used in place of `python`. The Make targets also work when GNU Make is installed, but Make remains optional. The shared LaTeX Workshop recipes use `python` and therefore work unchanged on Linux and Windows when that command is on `PATH`.

## Repository layout

- `main.tex`: root document and chapter selection
- `preamble/style.tex`: shared manuscript presentation settings
- `chapters/`: thesis chapters, with prose in per-chapter `sections/` directories
- `appendices/`: optimisation and one-dimensional-model appendices
- `frontmatter/`: acronyms, notation, and the IP Paris cover sources and assets in `covers/`
- `bibliography/`: BibLaTeX databases
- `papers/`: local reference PDFs, including submitted manuscripts in `theses/` and doctoral project descriptions in `thesis_projects/`; files remain outside Git, with supplied filenames and checksums recorded in `bibliography/local_sources.tsv`
- `figures/`: manuscript figures grouped by chapter
- `drafts/`: preserved exploratory manuscript material not included in the thesis build
- `versions/`: sent manuscripts, returned annotated PDFs, and their manifest
- `tools/`: repository workflow helpers
- `.vscode/settings.json`: shared, path-independent LaTeX Workshop recipes
- `build/`: ignored LaTeX and review-build intermediates

## Supervisor review workflow

Create an archived PDF from the current working tree:

```bash
make supervisor-snapshot SCOPE=full
```

A dirty working tree is allowed. The command records both the state of the complete repository and the state of the manuscript inputs actually used by LaTeX and Biber, including the sources and assets of embedded covers. Consequently, unrelated uncommitted notes do not make an otherwise committed manuscript appear source-dirty.

The generated identifier has the form:

```text
YYYY-MM-DD_HHMMSS_<scope>_<head7>-source-<clean-or-dirty>
```

The command ends by reporting the archived PDF:

```text
Produced file: versions/sent/<snapshot_id>.pdf
```

This PDF is attached to the supervisors' email manually; the workflow does not send email.

An optional one-line note can be recorded in the manifest:

```bash
make supervisor-snapshot SCOPE=ch03-ch05 NOTE="First complete review"
```

When an annotated PDF comes back, archive it and link it to the sent snapshot:

```bash
make supervisor-feedback \
    FILE=/absolute/path/to/annotated.pdf \
    SENT=<sent-snapshot-id> \
    REVIEWER=CP
```

Validate the tabular schema and every archived checksum with:

```bash
make supervisor-check
```

`versions/manifest.tsv` is a regular UTF-8 TSV file: row 1 is the header and every subsequent row is one sent manuscript or annotated return. The PDFs remain ignored by Git, while the manifest is tracked.

## Optional GitHub archive

GitHub publication is an optional archive in addition to email delivery. To create the local snapshot and publish it immediately:

```bash
make supervisor-snapshot SCOPE=full PUBLISH=1
```

The equivalent convenience target is:

```bash
make supervisor-snapshot-publish SCOPE=full
```

The underlying helper also accepts a conventional command-line flag:

```bash
python tools/supervisor_archive.py snapshot --scope full --publish
```

Retry or preview publication of an existing snapshot with:

```bash
make supervisor-publish SNAPSHOT=<snapshot-id>
make supervisor-publish SNAPSHOT=<snapshot-id> DRY_RUN=1
```

Publishing checks GitHub CLI authentication and repository visibility. If authentication has expired, refresh it with `gh auth refresh -h github.com`. The helper refuses to expose the PDF from a public repository unless `ALLOW_PUBLIC=1` is supplied explicitly. Returned annotated feedback is never published by this workflow.

Under the bonnet, publication creates an annotated tag at the recorded base commit, pushes only that tag, and creates a prerelease containing the exact PDF:

```bash
gh auth status -h github.com
gh repo view --json visibility --jq .visibility

git tag -a "supervisor-$SNAPSHOT" "$HEAD_COMMIT" -m "$TITLE"
git push origin "refs/tags/supervisor-$SNAPSHOT"

gh release create "supervisor-$SNAPSHOT" "$PDF" \
    --verify-tag \
    --title "$TITLE" \
    --notes-file "$NOTES" \
    --prerelease \
    --latest=false
```

If a release already exists, retrying replaces its same-named PDF asset with:

```bash
gh release upload "supervisor-$SNAPSHOT" "$PDF" --clobber
```

For a source-dirty snapshot, the tag identifies the base `HEAD`, not the uncommitted source changes. In that case the uploaded PDF and the SHA-256 recorded in the manifest are the authoritative review artifact. A failed publication leaves the local PDF and manifest row intact so it can be retried later; if failure occurs after the tag or prerelease was created remotely, the retry reuses that partial remote state.
