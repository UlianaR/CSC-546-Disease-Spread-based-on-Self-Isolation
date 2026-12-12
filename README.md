# CSC 546 Project: The Impact of Self-Isolation on Influenza-like Disease Spread
**Group Members:** Alicia Kim and Uliana Ryazanova

## Running the simulation

Open a terminal in the folder containing this README. Use the commands for your operating system.

### First-time setup

If you already installed the dependencies in this virtual environment, go to **Run Simulation**. If the environment exists but dependencies are missing, skip the creation command and run the install command.

**Windows (Command Prompt or PowerShell)**

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

If the Windows install command reports `No module named pip`, install pip in the same environment and retry:

```cmd
.\.venv\Scripts\python.exe -m ensurepip --upgrade
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

**macOS / Linux:**

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```


### Run Simulation Script
The simulation script is plot_spread.py
Note that the simulation may take a few minutes to run.

**Windows (Command Prompt or PowerShell)**

```powershell
.\.venv\Scripts\python.exe .\src\plot_spread.py
```

**macOS / Linux:**

```bash
.venv/bin/python src/plot_spread.py
```

## Generated Data and Results

The plot_spread script runs independently and compares 0%, 25%, 50%, 75%, and 100% self-isolation. It saves the following files in `results/`:

- `spread_curves.png` plots daily new infections and marks the first day each curve reaches its peak.
- `peaks.csv` lists the peak day, peak number of new infections, and total duration in days for each probability.
- `daily_cases.csv` lists new and active cases by day for each probability.
- `summary.csv` summary statistics implemented in our report.



![Daily new infections by self-isolation probability](results/spread_curves.png)
