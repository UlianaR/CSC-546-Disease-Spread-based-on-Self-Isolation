# CSC-546-Disease-Spread-based-on-Self-Isolation

![Daily new infections by self-isolation probability](results/spread_curves.png)


## Setup

First, clone or download this repository and open a terminal in the project folder.

Run the appropriate setup script for your operating system.

**Windows (PowerShell):**

```powershell
.\setup.bat
```

**macOS/Linux:**

```bash
chmod +x setup.sh
./setup.sh
```

The setup script creates a Python virtual environment (`.venv`) and installs all dependencies listed in `requirements.txt`.

You only need to run setup once. If the dependencies change, run the setup script again.

## Running the simulation plot

After completing setup, run the following command from the project folder.

**Windows (PowerShell):**

```powershell
.\.venv\Scripts\python.exe .\src\plot_spread.py
```

**macOS\Linux:**

```bash
.venv/bin/python src/plot_spread.py
```


This script runs independently and compares 0%, 25%, 50%, 75%, and 100% self-isolation. It saves the following files in `results/`:

- `spread_curves.png` plots daily new infections and marks the first day each curve reaches its peak.
- `peaks.csv` lists the peak day, peak number of new infections, and total duration in days for each probability.
- `daily_cases.csv` lists new and active cases by day for each probability.
