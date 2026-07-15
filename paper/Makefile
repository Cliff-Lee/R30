PYTHON ?= python3
LATEXMK ?= latexmk

.PHONY: all assets pdf clean distclean check-data

all: pdf

assets:
	$(PYTHON) scripts/generate_assets.py --repository ..

check-data:
	$(PYTHON) scripts/generate_assets.py --repository .. --check-only

pdf: assets
	$(LATEXMK) -pdf -interaction=nonstopmode -halt-on-error main.tex

clean:
	$(LATEXMK) -c main.tex

distclean:
	$(LATEXMK) -C main.tex
