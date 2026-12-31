# Modernization report — Optimization-Python

## Changes

- All eight existing teaching notebooks, original datasets, article references and mathematical examples are retained; stale historical notebook outputs are cleared.
- Migrated the four PuLP notebooks to PuLP 4 model-owned variables, HiGHS Python solver binding, explicit optimality checks and the returned solve statistics. The historical mathematical constraint sets are unchanged; inactive alternate constraints in the medium diet notebook are labeled as such.
- Corrected dataset paths to the existing Data directory. Replaced the deprecated pandas xlrd engine with the calamine reader, preserving original .xls workbooks.
- Modernized the portfolio notebook: pandas pct_change/to_numpy, NumPy ndarray covariance, CVXPY matrix-product syntax and Clarabel with explicit solver status. The original price dataset and return threshold are retained.
- Migrated the factory LP to SciPy HiGHS; corrected the explanation of modern integer-programming capability.
- Corrected the displayed scalar-function formula and matched Gaussian exponent denominators to the plotted Gaussian functions. The multivariate optimization is explicitly described as a separable response example.
- Migrated interpolation to CubicSpline, sorting random sampling coordinates, honoring the requested sample size, using a seeded generator, and pairing random coordinates with their own measured values. Deliberate timing delays and the comparison remain intact.
- Added dependency ranges, development dependencies, numerical regression tests, an isolated fresh-kernel notebook runner, GitHub Actions Python 3.12/3.13 matrix, artifact upload and setup instructions.

## Validation scope

The local regression suite executes each notebook's code cells in order in a fresh namespace. It checks optimal solver status and primal feasibility, objective values, the portfolio weight and return constraints, the factory LP result, the Gaussian optimization result and interpolation consistency. Timing is not asserted.

The full fresh-kernel notebook runner is exercised by GitHub Actions, which saves executed notebooks including plots. See the PR's Actions run for the actual remote outcome.

The bundled diet and portfolio examples are educational mathematical models, not validated nutrition plans or investment advice. No current market data, external data service, or real dietary recommendation was added.

Local results: Python 3.12.16 and Python 3.13.5 each passed all eight numerical regression tests and dependency checks. All 185 code cells were executed in the tests. Current versions used include PuLP 4.4.0, HiGHS 1.16.1, SciPy 1.18.1, CVXPY 1.10.0, pandas 3.1.2, NumPy 2.6.0 and Matplotlib 3.11.2. The three Excel examples emit a third-party pandas/calamine warning concerning a future merged-cell default; data values and model tests pass.
