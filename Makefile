.PHONY: validate docs-check

validate:
	python3 scripts/validate_workspace.py

docs-check:
	python3 scripts/validate_workspace.py
