PYTHON     = python3
MAIN       = a_maze_ing.py
CONFIG     = config.txt

.PHONY: install run debug clean lint lint-strict build-pkg

install:
	$(PYTHON) -m pip install flake8 mypy pytest build 
	$(PYTHON) -m pip install mazegen-1.0.0.tar.gz

run:
	$(PYTHON) $(MAIN) $(CONFIG)

debug:
	$(PYTHON) -m pdb $(MAIN) $(CONFIG)

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".mypy_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name "*.egg-info"  -exec rm -rf {} + 2>/dev/null || true
	find . -name "*.pyc" -delete

lint:
	flake8 .
	mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports \
	       --disallow-untyped-defs --check-untyped-defs

lint-strict:
	flake8 .
	mypy . --strict

build-pkg:
	$(PYTHON) -m build
	cp ./mazegen-*.tar.gz .
