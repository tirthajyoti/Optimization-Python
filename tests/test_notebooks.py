"""Execute original teaching notebooks and check their mathematical contracts."""

from pathlib import Path
import shutil

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import nbformat
import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS = sorted(ROOT.glob("*.ipynb"))


@pytest.mark.parametrize("path", NOTEBOOKS, ids=lambda p: p.stem)
def test_notebook(path, tmp_path, monkeypatch):
    shutil.copytree(ROOT / "Data", tmp_path / "Data")
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(plt, "show", lambda: None)
    namespace = {"__name__": "__main__"}
    nb = nbformat.read(path, as_version=4)
    snapshots = {}
    try:
        for i, cell in enumerate(nb.cells):
            if cell.cell_type == "code":
                exec(compile(cell.source, f"<{path.name}:cell-{i}>", "exec"), namespace)
                # Record the original result by reference before subsequent solves
                # overwrite the notebook variable.
                if path.name == "PuLP_practice.ipynb" and i == 7:
                    snapshots["small_stats"] = namespace["stats"]
                    snapshots["small_problem"] = namespace["prob"]
        n = namespace
        if path.name.startswith("Balanced_Diet"):
            assert n["stats"].status == n["LpSolveStatus"].Optimal
            assert n["stats"].has_solution
            assert n["prob"].valid(1e-5)
            # Regression values are mathematical objective values for the
            # historical optimization exercise, not dietary advice.
            baseline = {"Balanced_Diet_Problem_Simple.ipynb": 4.3371168097,
                        "Balanced_Diet_Problem_Medium.ipynb": 5.5182292838,
                        "Balanced_Diet_Problem_Complex.ipynb": 4.5125433985}
            assert n["stats"].objective == pytest.approx(baseline[path.name], abs=1e-5)
            if "food_chosen" in n:
                assert all(abs(v.varValue - round(v.varValue)) < 1e-6
                           for v in n["food_chosen"].values())
        elif path.name == "Portfolio_optimization.ipynb":
            assert n["prob"].status == n["OPTIMAL"]
            assert n["mr"].shape == (23, 3)
            weights = np.asarray(n["x"].value)
            assert weights.sum() == pytest.approx(1, abs=1e-6)
            assert weights.min() >= -1e-6
            assert n["r"] @ weights >= n["req_return"] - 1e-6
            assert n["risk"].value == pytest.approx(weights @ n["C"] @ weights)
            assert n["risk"].value == pytest.approx(0.001463485097, rel=1e-4)
        elif path.name == "PuLP_practice.ipynb":
            assert snapshots["small_stats"].status == n["LpSolveStatus"].Optimal
            assert snapshots["small_problem"].valid(1e-6)
            assert n["stats"].status == n["LpSolveStatus"].Optimal
            assert n["prob"].valid(1e-6)
            assert n["stats"].objective == pytest.approx(0.52)
        elif path.name == "Scipy-Linear-Programming.ipynb":
            res = n["lp_opt"]
            assert res.success
            assert np.all(np.asarray(n["lhs"]) @ res.x <= np.asarray(n["rhs"]) + 1e-7)
            assert -res.fun == pytest.approx(1033.3333333333)
            assert res.x.min() >= 0
        elif path.name == "SciPy_optimization.ipynb":
            res = n["result"]
            assert res.success
            assert res.fun == pytest.approx(-2.4662766703, abs=1e-5)
            assert res.x == pytest.approx([-1, .3, 0], abs=1e-3)
        elif path.name == "Simulation-interpolation.ipynb":
            domain, values = n["domain"], n["init_results"]
            assert np.allclose(n["cubic_interpolator"](domain, values)(domain), values)
            # Assert interpolation approximates the analytic reference without
            # testing artificial sleep timings or relying on a random seed.
            assert 0 <= n["optimum_interp"] <= 10
            assert abs(n["optimum_simu"] - n["x"][np.argmax(n["y"])]) <= 1
            x, y = n["random_experiments"]((0, 10), n=5)
            assert len(x) == len(y) == 5
        else:
            pytest.fail(f"Missing regression assertions for {path.name}")
    finally:
        plt.close("all")
