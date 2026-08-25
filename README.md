# PhD thesis

LaTeX sources for Ruggero Rosselli's doctoral thesis:

> *Méthode de Sensibilité Adjointe pour la Modélisation Multi-physique d'un Réacteur à Sels Fondus*

The manuscript develops adjoint sensitivity methods for coupled molten-salt-reactor modelling. The active chapters cover the optimisation and Lagrangian framework, a simplified one-dimensional MSR model, and a multidimensional FreeFEM benchmark.

## Build

The root document is `main.tex`. The current toolchain uses TeX Live 2026, pdfLaTeX, Biber, `latexmk`, Minted 3, GNU Make, and Python 3.10 or newer.

```bash
make pdf
```

The final document is written to `main.pdf`; auxiliary files remain under `build/latex/`. The local LaTeX Workshop recipe uses the same output layout. Broad `-shell-escape` access is not required with the current Minted and TeX Live versions.

## Repository layout

- `main.tex`: root document and chapter selection
- `chapters/`: thesis chapters, with prose in per-chapter `sections/` directories
- `appendices/`: optimisation and one-dimensional-model appendices
- `frontmatter/`: acronyms, notation, and other front matter
- `bibliography/`: BibLaTeX databases
- `figures/`: manuscript figures grouped by chapter
- `Modele_these_IP_Paris/`: Institut Polytechnique de Paris cover sources and assets
- `Notes/`: working derivations and standalone notes
- `versions/`: sent manuscripts, returned annotated PDFs, and their manifest
- `tools/`: repository workflow helpers
- `build/`: ignored LaTeX and review-build intermediates

## Supervisor review workflow

Create an archived PDF from the current working tree:

```bash
make supervisor-snapshot SCOPE=full
```

A dirty working tree is allowed. The command records both the state of the complete repository and the state of the manuscript inputs actually used by LaTeX and Biber. Consequently, unrelated uncommitted notes do not make an otherwise committed manuscript appear source-dirty.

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
python3 tools/supervisor_archive.py snapshot --scope full --publish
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
