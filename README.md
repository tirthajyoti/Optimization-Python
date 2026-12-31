# Optimization-Python

## General optimization (LP, MIP, QP etc.) examples using Python.

![lp1](https://people.richland.edu/james/lecture/m116/systems/linear.png)

## Fast optimization for complex simulations using Scipy interpolate
![simu-interpolate](https://raw.githubusercontent.com/tirthajyoti/Optimization-Python/master/images/Simu-interpolate-Header.png)

### Please feel free to [connect with me here on LinkedIn](https://www.linkedin.com/in/tirthajyoti-sarkar-2127aa7/) if you are interested in data science, machine learning.

---

## Requirements and reproducibility

Use Python 3.12 or 3.13. The original eight notebooks and bundled datasets run without external data services. PuLP 4.x uses the platform-independent HiGHS Python solver binding; CVXPY uses Clarabel. The historical Excel files use the calamine reader.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter notebook
```

Run the notebooks from the repository root, where the `Data/` folder is available. The historic diet and portfolio examples illustrate mathematical optimization, not dietary recommendations or current investment advice.

## Regression testing

```bash
python -m pip install -r requirements-dev.txt
python -m pip check
python -m pytest -q
python scripts/run_notebooks.py
```

GitHub Actions runs numerical checks and executes all eight notebooks in fresh kernels on Python 3.12 and 3.13, uploading executed notebooks as CI artifacts. Generated artifacts and solver LP files are ignored by Git.

See [MODERNIZATION_REPORT.md](MODERNIZATION_REPORT.md) for modernization details and validation scope.

---

## My Medium articles on optimization

**[Read my article on Medium about optimization in machine learning algorithms](https://towardsdatascience.com/a-quick-overview-of-optimization-models-for-machine-learning-and-statistics-38e3a7d13138)**

**[Read my article on Medium about optimization with SciPy](https://towardsdatascience.com/optimization-with-scipy-and-application-ideas-to-machine-learning-81d39c7938b8)**

**[Read my article on Medium about stock market portfolio optimization with CVXPY](https://towardsdatascience.com/optimization-with-python-how-to-make-the-most-amount-of-money-with-the-least-amount-of-risk-1ebebf5b2f29)**

**[Read my article on Medium about linear programming with PuLP](https://towardsdatascience.com/linear-programming-and-discrete-optimization-with-python-using-pulp-449f3c5f6e99)**

