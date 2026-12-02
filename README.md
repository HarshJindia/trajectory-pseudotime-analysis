# Trajectory and pseudotime analysis

Infer pseudotime with an explicit root using the optional Monocle3 template, then summarize feature trends on a shared pseudotime axis with minimum-bin coverage.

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

## Interpretation and limitations

Pseudotime is inferred ordering, not elapsed time or observed lineage tracing. Unreachable cells and low-density bins are reported rather than silently discarded. Binned standard errors are descriptive.

The Python example uses arbitrary identifiers and fixed random seeds; the tests check data integrity, not biological validation. The workflow is adapted from transferable analysis methods, with institution-specific code, sensitive metadata, and research datasets excluded.

[Back to the computational biology portfolio](https://github.com/HarshJindia)

## Development history

The underlying research workflow predates this public repository. Related original analysis scripts in the HPC source archive have recorded last-modified dates of **November 20, 2026**. The portable implementation, synthetic demonstration and documentation were prepared for public release on **December 2, 2026**. Git commits record the portfolio publication and refactoring rather than the dates of the original research. Archive timestamps indicate recorded source-file modification dates, not a complete version history.
