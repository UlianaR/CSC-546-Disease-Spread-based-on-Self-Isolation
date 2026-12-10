@echo off

echo Setting up Python environment...

python -m venv .venv

.venv\Scripts\python.exe -m pip install --upgrade pip
.venv\Scripts\python.exe -m pip install -r requirements.txt

echo.
echo Setup complete!
echo Run the simulation plot using:
echo .venv\Scripts\python.exe src\plot_spread.py

pause