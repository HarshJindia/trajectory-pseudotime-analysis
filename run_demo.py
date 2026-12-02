import matplotlib
matplotlib.use("Agg")


def save(fig, out):
    import matplotlib.pyplot as plt
    plt.rcParams["svg.fonttype"] = "none"
    plt.rcParams["svg.hashsalt"] = "portfolio"
    fig.savefig(out / "overview.svg", metadata={"Date": None})
    plt.close(fig)

from pseudotime import bin_trajectories
import numpy as np
import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
rng=np.random.default_rng(42)
pt=rng.uniform(0,1,800); group=np.repeat(["A","B"],400)
t=pd.DataFrame({"group":group,"pseudotime":pt,"score":np.where(group=="A",np.sin(pt*2.4),pt*1.1)+rng.normal(0,.16,len(pt))})
r=bin_trajectories(t,["group"],bins=12,min_cells=15,bounds=(0,1))
out=Path("examples/output");out.mkdir(parents=True,exist_ok=True);r.to_csv(out/"pseudotime_bins.csv",index=False)
fig,ax=plt.subplots(figsize=(8,4.2),layout="constrained")
for g,d in r.groupby("group"):
 d=d.sort_values("relative_pseudotime"); ax.plot(d.relative_pseudotime,d["mean"],marker="o",label=g);ax.fill_between(d.relative_pseudotime,d["mean"]-d["sem"],d["mean"]+d["sem"],alpha=.15)
ax.legend(frameon=False);ax.set(title="Synthetic pseudotime trends",xlabel="Relative pseudotime",ylabel="Binned mean score")
save(fig,out)
