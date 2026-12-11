# The plan's targets (refactoring.md §7): build · test · results · figures · supplement.
#
#   make build     compile the C core (csrc/) and install the package in editable mode
#   make test      run the tests
#   make results   run every report and draw the notebook's plots (results/, figures/diagnostics/)
#   make figures   draw the paper's figures (figures/out/); reads results/numbers.json
#   make supplement build the technical supplement (thesis/latex/technical_supplement.pdf) from docs/;
#                  needs pandoc and xelatex or tectonic
#   make clean     remove what `make build` and the tests write; keeps results/ and figures/
#
# Without the compiled core the package still runs, on src/pcsr/reference.py (slower);
# PCSR_PURE=1 forces that. If the build fails to link on macOS, pass an SDK the linker can read,
# one of those in /Library/Developer/CommandLineTools/SDKs/, for example:
#   make build SDKROOT=/Library/Developer/CommandLineTools/SDKs/MacOSX15.4.sdk

PYTHON ?= .venv/bin/python

ifdef SDKROOT
export SDKROOT
endif

.PHONY: build test results figures supplement clean

build:
	$(PYTHON) -m pip install --no-build-isolation --no-deps -e .

test:
	$(PYTHON) -m pytest tests

results:
	$(PYTHON) -m pcsr run all --plots

figures:
	$(PYTHON) figures/make_figures.py

supplement:
	$(PYTHON) thesis/latex/build_tex.py --doc supplement

clean:
	rm -f src/pcsr/_core*.so src/pcsr/_core.c src/pcsr/_core.o
	rm -rf build src/pcsr.egg-info .pytest_cache
	find src tests tools -name __pycache__ -type d -prune -exec rm -rf {} +
