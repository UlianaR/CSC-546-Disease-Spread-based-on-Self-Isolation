# CSC 546 Project: The Impact of Self-Isolation on Influenza-like Disease Spread
Group members: Alicia Kim, Uliana Ryazanova

## Running the simulation on Windows

Open PowerShell in the project folder (the folder containing this README).

### First-time setup

If the project already has a configured `.venv`, skip to the run commands. Otherwise, create the environment and install the dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install numpy scipy matplotlib
```

### Run a single simulation

```powershell
.\.venv\Scripts\python.exe .\src\main.py
```

The terminal prints the number of simulated days from the initial infection until no active cases remain.

### Compare self-isolation probabilities

```powershell
.\.venv\Scripts\python.exe .\src\plot_spread.py
```

This script runs independently and compares 0%, 25%, 50%, 75%, and 100% self-isolation. It saves the following files in `results/`:

- `spread_curves.png` plots daily new infections and marks the first day each curve reaches its peak.
- `peaks.csv` lists the peak day, peak number of new infections, and total duration in days for each probability.
- `daily_cases.csv` lists new and active cases by day for each probability.



![Daily new infections by self-isolation probability](results/spread_curves.png)
