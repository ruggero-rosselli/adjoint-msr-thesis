PYTHON ?= python3
LATEXMK ?= latexmk

SCOPE ?= full
NOTE ?=
PUBLISH ?= 0
ALLOW_PUBLIC ?= 0
FILE ?=
SENT ?=
REVIEWER ?=
SNAPSHOT ?=
DRY_RUN ?= 0

export PYTHON LATEXMK SCOPE NOTE PUBLISH ALLOW_PUBLIC FILE SENT REVIEWER SNAPSHOT DRY_RUN

.DEFAULT_GOAL := help

.PHONY: help pdf supervisor-snapshot supervisor-snapshot-publish supervisor-feedback supervisor-publish supervisor-check supervisor-manifest-check

help:
	@printf '%s\n' \
		'make pdf' \
		'    Build main.pdf with auxiliary files under build/latex/.' \
		'' \
		'make supervisor-snapshot SCOPE=full [NOTE="..."] [PUBLISH=1]' \
		'    Build and archive the current manuscript; dirty trees are allowed.' \
		'' \
		'make supervisor-snapshot-publish SCOPE=full' \
		'    Build, archive, and publish in one command.' \
		'' \
		'make supervisor-feedback FILE=/path/to/annotated.pdf SENT=<id> REVIEWER=<initials>' \
		'    Archive an annotated PDF and link it to the sent snapshot.' \
		'' \
		'make supervisor-publish SNAPSHOT=<id> [DRY_RUN=1]' \
		'    Publish or preview publication of an existing sent snapshot.' \
		'' \
		'make supervisor-check' \
		'    Validate the manifest schema and all archived PDF checksums.'

pdf:
	@$(PYTHON) tools/supervisor_archive.py build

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
