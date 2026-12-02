# Extra deliverable - Mass-spring oscillations

Author: Max Carl Andresen (individual deliverable).

Repository: https://github.com/madmax502/inf201-h26-deliverables

An undamped mass-spring system, 2 kg on a 200 N/m spring
($2\ddot{x} + 200x = 0$), with $x(0) = 1.5$ m and $\dot{x}(0) = 0$ m/s.

- **Exact solution (`sympy`):** `dsolve` gives $x(t) = 1.5\cos(10t)$, with
  natural frequency $f_0 \approx 1.592$ Hz. The solution is converted to a
  NumPy function with `lambdify`.
- **Frequency analysis (`scipy.fft`):** the single-sided amplitude spectrum
  of the noisy sensor signal has two peaks, at 1.6 Hz (the oscillator) and
  60 Hz (electrical interference).
- **Filtering (`scipy.signal`):** a 4th-order Butterworth low-pass filter at
  10 Hz with zero-phase `filtfilt` removes the interference. The RMSE drops
  from 0.625 m to 0.093 m.
- **Visualization:** raw signal, amplitude spectrum with the filter cutoff,
  and a comparison of raw, recovered and clean signal for $t \in [0, 2]$ s.

## Run the notebook

Use Python 3.13 and a separate virtual environment for this deliverable.
Run these commands from `Deliverable_5_extra/`:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Open `Deliverable_5_extra.ipynb`, select `.venv/Scripts/python.exe` as the
kernel, and run all cells from the top.

## Files

- `Deliverable_5_extra.ipynb`: code, results and discussion.
- `deliverable_extra.ipynb`: the assignment text, unchanged.
- `generate_data.py`: given script that simulates the noisy sensor data
  (60 Hz interference and Gaussian noise, fixed random seed).
- `requirements.txt`: pinned dependencies; Python 3.13.
- `ai_bruk.md`: description of AI use in English.

The submission also contains a PDF of the notebook, a link to the repository
and a Git commit-log snapshot. These submission-only files are kept outside
the repository.
