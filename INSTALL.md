# Installation & Setup Guide

## System Requirements

- **Python:** 3.8 or higher
- **OS:** Windows, macOS, or Linux
- **RAM:** 4GB+ recommended
- **Disk Space:** 500MB for installation and databases

## Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/autonomous-cyber-defense-simulator.git
cd autonomous-cyber-defense-simulator
```

## Step 2: Create Virtual Environment (Recommended)

### macOS/Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

### Windows:
```bash
python -m venv venv
venv\Scripts\activate
```

## Step 3: Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Optional: Development Tools
```bash
pip install pytest black flake8 mypy
```

## Step 4: Verify Installation

```bash
# Check Python version
python --version

# Check key packages
python -c "import streamlit; import matplotlib; import pandas; print('✓ All dependencies installed')"
```

## Running the Simulator

### Option 1: Command-Line Simulation
```bash
# Run 100 simulation steps
python sim_runner.py --steps 100

# Run with custom database
python sim_runner.py --steps 50 --db data/my_simulation.db
```

### Option 2: Interactive Web Dashboard
```bash
# Launch Streamlit dashboard
streamlit run app.py
```

Then open: http://localhost:8501

### Option 3: Demo Scripts
```bash
cd demo

# Demo 1: Basic simulation
python demo_basic_simulation.py

# Demo 2: Visualization
python demo_advanced_visualization.py

# Demo 3: Data analysis
python demo_data_analysis.py
```

## Troubleshooting

### Python version issues
```bash
# Check version
python --version

# If using multiple Python versions, use python3 explicitly
python3 sim_runner.py --steps 100
```

### Module not found errors
```bash
# Reinstall requirements
pip install -r requirements.txt --force-reinstall

# Or install missing package
pip install streamlit
```

### Streamlit dashboard won't start
```bash
# Clear Streamlit cache
streamlit cache clear

# Run again
streamlit run app.py
```

### Database locked error
```bash
# If database is in use, remove old databases
rm data/*.db

# Run simulation again
python sim_runner.py --steps 100
```

### Permission denied (Linux/macOS)
```bash
# Make scripts executable
chmod +x sim_runner.py
chmod +x app.py

# Or run with python explicitly
python sim_runner.py --steps 100
```

## Project Directory Verification

Verify the project structure is complete:

```bash
# List all source files
find src -type f -name "*.py" | head -20

# Verify main files exist
ls -la | grep -E "sim_runner|app.py|requirements"

# Check demo scripts
ls -la demo/*.py
```

Expected output should show all Python files organized in the src/ directory structure.

## Next Steps

1. **Read the documentation:** [docs/README.md](docs/README.md)
2. **Run a demo:** `python demo/demo_basic_simulation.py`
3. **Launch dashboard:** `streamlit run app.py`
4. **Customize settings:** Edit `sim_runner.py` and module files
5. **Generate visualizations:** `python demo/demo_advanced_visualization.py`

## Quick Reference Commands

```bash
# Basic simulation (100 steps)
python sim_runner.py

# Custom simulation (50 steps, custom database)
python sim_runner.py --steps 50 --db data/test.db

# Launch web dashboard
streamlit run app.py

# Run demo 1
python demo/demo_basic_simulation.py

# Run all demos
python demo/demo_basic_simulation.py && \
python demo/demo_advanced_visualization.py && \
python demo/demo_data_analysis.py
```

## Package Versions

The project is compatible with:
- **Python:** 3.8 - 3.11+
- **Streamlit:** 1.28.0+
- **Matplotlib:** 3.4.0+
- **Pandas:** 1.3.0+
- **NumPy:** 1.21.0+

See `requirements.txt` for exact versions.

## Getting Help

- Check [docs/README.md](docs/README.md) for detailed documentation
- Review demo scripts for code examples
- Check error messages carefully - they usually indicate the cause
- Ensure all dependencies are installed with `pip list`

## Uninstall

To remove the project:

```bash
# Deactivate virtual environment
deactivate

# Delete project directory
rm -rf autonomous-cyber-defense-simulator

# Delete virtual environment
rm -rf venv
```

---

Installation complete! Now proceed to [Quick Start](README.md#-quick-start)
