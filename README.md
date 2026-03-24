# PhD Thesis LaTeX Structure

This project contains a simple, ready-to-extend PhD thesis structure in LaTeX.

## Layout

- `main.tex`: main entry point
- `frontmatter/`: title page, abstract, acknowledgements
- `chapters/`: main thesis chapters
- `appendices/`: appendices
- `bibliography/`: BibLaTeX bibliography database
- `figures/`: image assets

## Compile

Use a LaTeX workflow that supports `biber`, for example:

```powershell
pdflatex main.tex
biber main
pdflatex main.tex
pdflatex main.tex
```

Or with `latexmk`:

```powershell
latexmk -pdf main.tex
```
