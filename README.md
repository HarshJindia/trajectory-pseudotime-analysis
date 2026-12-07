# Trajectory and pseudotime analysis

This workflow summarizes how feature scores change across pseudotime. It also includes a Monocle3 template for running the trajectory with a specified root.

![Synthetic example](examples/output/overview.svg)

*Illustrative synthetic results only; no private research data or unpublished findings.*

## Repository contents

- `pseudotime.py`: reusable analysis functions
- `run_demo.py`: deterministic synthetic demonstration
- `examples/output/`: generated example figure and tables
- `tests/`: validation of important edge cases
- `R/`: optional R workflows

## Quick start

```bash
git clone https://github.com/HarshJindia/trajectory-pseudotime-analysis.git
cd trajectory-pseudotime-analysis
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m unittest discover -s tests -v
python run_demo.py
```

## Inputs and outputs

A table containing pseudotime, numeric scores, and group labels. The Monocle3 script expects a gene-by-cell raw count RDS, cell metadata with `cell_id`/`group`, and a user-defined root group.

`R/monocle3_pseudotime.R` requires Monocle3 and ggplot2; it is an optional template not runtime-tested here.

The pseudotime axis represents an inferred order of cells, rather than measured time. The output includes a record of cells that could not be reached and bins with too few cells. Standard errors describe the variation in each bin.

The example uses simulated cell identifiers and a fixed seed. The tests check the binning and data handling. No unpublished data or institution-specific code is included.

[Back to the computational biology portfolio](https://github.com/HarshJindia)

## Source notes

This example was adapted from earlier HPC workflows and uses public or simulated inputs. The [source history](historical-source/README.md) records the original file timestamps; Git commits record the public release.
