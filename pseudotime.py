"""Common pseudotime binning with explicit coverage."""

import numpy as np
import pandas as pd


def bin_trajectories(table, group_by, *, pt="pseudotime", value="score", bins=20,
                     min_cells=20, bounds=None):
    """Summarize all groups on one common pseudotime scale.

    Bins with too few observations retain coverage counts and an NA mean.
    Means and standard errors here are descriptive, not donor-level inference.
    """
    if bins < 2 or min_cells < 1:
        raise ValueError("Invalid bin or minimum-cell setting")
    group_by = list(group_by)
    if not group_by:
        raise ValueError("At least one grouping column is required")
    d = table.loc[np.isfinite(table[pt]), group_by + [pt, value]].copy()
    if d.empty:
        raise ValueError("No finite pseudotime")
    low, high = bounds if bounds is not None else (d[pt].min(), d[pt].max())
    if not np.isfinite([low, high]).all() or high <= low or not d[pt].between(low, high).all():
        raise ValueError("Pseudotime range must be finite, nonconstant and cover the data")
    d["bin"] = np.minimum(bins - 1, np.floor(bins * (d[pt] - low) / (high - low))).astype(int)
    d[value] = d[value].replace([np.inf, -np.inf], np.nan)
    if d[group_by].isna().any().any():
        raise ValueError("Missing group labels")
    result = d.groupby(group_by + ["bin"], observed=True)[value].agg(
        n_cells="count", mean="mean", sem="sem").reset_index()
    grid = d[group_by].drop_duplicates().merge(pd.DataFrame({"bin": range(bins)}), how="cross")
    result = grid.merge(result, on=group_by + ["bin"], how="left")
    result["n_cells"] = result["n_cells"].fillna(0).astype(int)
    result["relative_pseudotime"] = (result["bin"] + .5) / bins
    result.loc[result.n_cells < min_cells, ["mean", "sem"]] = np.nan
    return result
