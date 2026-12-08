PYTHON     = python3
MAIN       = fly-in.py
CONFIG     = testconfig.txt

.PHONY: install run debug clean lint lint-strict build-pkg

run:
	$(PYTHON) $(MAIN) $(CONFIG)

run_all_simple:
	$(PYTHON) $(MAIN) maps/easy/01_linear_path.txt
	$(PYTHON) $(MAIN) maps/easy/02_simple_fork.txt
	$(PYTHON) $(MAIN) maps/easy/03_basic_capacity.txt

run_all_medium:
	$(PYTHON) $(MAIN) maps/medium/01_dead_end_trap.txt
	$(PYTHON) $(MAIN) maps/medium/02_circular_loop.txt
	$(PYTHON) $(MAIN) maps/medium/03_priority_puzzle.txt

run_all_hard:
	$(PYTHON) $(MAIN) maps/hard/01_maze_nightmare.txt
	$(PYTHON) $(MAIN) maps/hard/02_capacity_hell.txt
	$(PYTHON) $(MAIN) maps/hard/03_ultimate_challenge.txt

run_all:
	make run_all_simple
	make run_all_medium
	make run_all_hard
	$(PYTHON) $(MAIN) maps/challenger/01_the_impossible_dream.txt

debug:
	$(PYTHON) -m pdb $(MAIN) $(CONFIG)

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".mypy_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -name "*.pyc" -delete

lint:
	flake8 .
	mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports \
	       --disallow-untyped-defs --check-untyped-defs

lint-strict:
	flake8 .
	mypy . --strict
