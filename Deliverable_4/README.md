# Deliverable 4 - Temperatures and fractions

Authors: Max Carl Andresen and Sam Mirtaheri.

Repository: https://github.com/madmax502/inf201-h26-deliverables

A `Temperature` class that converts and compares temperatures in Celsius,
Fahrenheit and Kelvin (Task 1), and a `Fraction` class with comparisons and
arithmetic (Task 2). Both classes are tested with `pytest`.

## Run the notebook

Use Python 3.12 and a separate virtual environment for this deliverable.
Run these commands from `Deliverable_4/`:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Open `Deliverable_4.ipynb`, select `.venv/Scripts/python.exe` as the kernel,
and run all cells from the top. The notebook runs `pytest` on both test
scripts and shows the output.

## Files

- `Deliverable_4.py`: the `Temperature` class (Task 1) and the `Fraction`
  class (Task 2).
- `Deliverable_4.ipynb`: the output from `pytest` for both tasks.
- `test_temperature.py`: pytest tests for `Temperature` (Task 1).
- `test_fractions.py`: pytest tests for `Fraction` (Task 2).
- `requirements.txt`: pinned dependencies; Python 3.12.
- `ai_bruk.md`: description of AI use in English.

The submission also contains a PDF of the notebook, a link to the repository
and a Git commit-log snapshot. These submission-only files are kept outside
the repository.

## Collaboration

We meet in person and write the code together on one computer. Both group
members contribute to solving the tasks. Because we use one computer and Git
account, the commits are recorded under one person even though the work is
shared.
