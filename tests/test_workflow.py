import unittest
import numpy as np
import pandas as pd
from pseudotime import bin_trajectories


class WorkflowTests(unittest.TestCase):
    def test_common_bins_preserve_endpoint_and_minimum(self):
        t = pd.DataFrame({"g": ["A"] * 3, "pseudotime": [0, .1, 1], "score": [1, 3, 4]})
        s = bin_trajectories(t, ["g"], bins=2, min_cells=2)
        self.assertEqual(s.loc[s["bin"] == 0, "mean"].item(), 2)
        self.assertTrue(np.isnan(s.loc[s["bin"] == 1, "mean"].item()))


if __name__ == "__main__":
    unittest.main()
