PYTHON ?= python
LATEXMK ?= latexmk
LATEXDIFF ?= latexdiff
LATEXPAND ?= latexpand
ROOT_TEX ?= main.tex
BASE ?= HEAD

SCOPE ?= full
NOTE ?=
PUBLISH ?= 0
ALLOW_PUBLIC ?= 0
FILE ?=
SENT ?=
REVIEWER ?=
SNAPSHOT ?=
DRY_RUN ?= 0

export PYTHON LATEXMK LATEXDIFF LATEXPAND SCOPE NOTE PUBLISH ALLOW_PUBLIC FILE SENT REVIEWER SNAPSHOT DRY_RUN

.DEFAULT_GOAL := help

.PHONY: help pdf pdf-print covers latexdiff latexdiff-submitted supervisor-snapshot supervisor-snapshot-publish supervisor-feedback supervisor-publish supervisor-check supervisor-manifest-check

define HELP_TEXT
make pdf [ROOT_TEX=main.tex]
    Build the manuscript and its covers; auxiliary files stay under build/.

make pdf-print [ROOT_TEX=main.tex]
    Build main-print.pdf with black links; figure colours are preserved.

make covers
    Build front.pdf and back.pdf under build/covers/.

make latexdiff [BASE=HEAD] [ROOT_TEX=main.tex]
    Compare BASE with the working tree and build main-diff<BASE>.pdf.

make latexdiff-submitted
    Build the full redline against the 7 October submission.

make supervisor-snapshot SCOPE=full [NOTE="..."] [PUBLISH=1]
    Build and archive the current manuscript; dirty trees are allowed.

make supervisor-snapshot-publish SCOPE=full
    Build, archive, and publish in one command.

make supervisor-feedback FILE=/path/to/annotated.pdf SENT=<id> REVIEWER=<initials>
    Archive an annotated PDF and link it to the sent snapshot.

make supervisor-publish SNAPSHOT=<id> [DRY_RUN=1]
    Publish or preview publication of an existing sent snapshot.

make supervisor-check
    Validate the manifest schema and all archived PDF checksums.
endef

help:
	$(info $(HELP_TEXT))
	@$(PYTHON) -c "pass"

pdf:
	@$(PYTHON) tools/thesis_build.py pdf --root "$(ROOT_TEX)"

pdf-print:
	@$(PYTHON) tools/thesis_build.py pdf --root "$(ROOT_TEX)" --print

covers:
	@$(PYTHON) tools/thesis_build.py covers

latexdiff:
	@$(PYTHON) tools/thesis_build.py latexdiff --root "$(ROOT_TEX)" --baseline "$(BASE)"

latexdiff-submitted:
	@$(PYTHON) tools/thesis_build.py latexdiff --submitted

supervisor-snapshot:
	@$(PYTHON) tools/supervisor_archive.py snapshot

supervisor-snapshot-publish:
	@$(PYTHON) tools/supervisor_archive.py snapshot --publish

supervisor-feedback:
	@$(PYTHON) tools/supervisor_archive.py feedback

supervisor-publish:
	@$(PYTHON) tools/supervisor_archive.py publish

supervisor-check supervisor-manifest-check:
	@$(PYTHON) tools/supervisor_archive.py check
