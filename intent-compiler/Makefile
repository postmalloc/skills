.PHONY: validate test package all

validate:
	python scripts/validate_skill.py .

test:
	python -m unittest discover -s tests

package:
	python scripts/package_skill.py

all: validate test package
