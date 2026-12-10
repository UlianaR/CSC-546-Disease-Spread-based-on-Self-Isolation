#!/bin/bash

echo "Setting up Python environment..."

python3 -m venv .venv

.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r requirements.txt

echo ""
echo "Setup complete!"
echo "Run the simulation plot using:"
echo ".venv/bin/python src/plot_spread.py"