.PHONY: test smoke lean

test:
	python -m pytest

smoke:
	python -m rule30proof cross-check --trials 100 --steps 50 --seed 30

lean:
	cd lean && lake build

