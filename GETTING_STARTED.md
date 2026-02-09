# Getting Started - Quick Guide

## 60-Second Setup

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run Simulation
```bash
python3 sim_runner.py --steps 100
```

### Step 3: View Dashboard (Optional)
```bash
streamlit run app.py
```

---

## What You'll See

### Console Output
```
============================================================
Starting Cyber Defense Simulation (100 steps)
============================================================

Step   1: Red Actions= 0 | Blue Actions= 0 | Events= 0
Step  10: Red Actions= 3 | Blue Actions= 0 | Events= 0
Step  50: Red Actions= 5 | Blue Actions= 2 | Events= 15
...

🔴 RED TEAM (OFFENSIVE)
  Total Attacks: 254
  Successful Attacks: 64
  Success Rate: 25.2%

🔵 BLUE TEAM (DEFENSIVE)
  Alerts Raised: 187
  Threats Blocked: 34
```

### Database Created
- Location: `data/simulation.db`
- Contains: All events and statistics

### Web Dashboard (If Using Streamlit)
- URL: http://localhost:8501
- Features:
  - Real-time metrics
  - Event log
  - Team statistics
  - Network status

---

## Command Options

### Run for Different Durations
```bash
# Short run (20 steps)
python3 sim_runner.py --steps 20

# Long run (500 steps)
python3 sim_runner.py --steps 500

# With custom database
python3 sim_runner.py --steps 100 --db data/my_sim.db
```

### Launch Dashboard
```bash
# Start dashboard (specify port if needed)
streamlit run app.py

# With custom port
streamlit run app.py --server.port 8502
```

### Run Demos
```bash
cd demo

# Basic simulation demo
python3 demo_basic_simulation.py

# Generate visualizations
python3 demo_advanced_visualization.py

# Analyze data
python3 demo_data_analysis.py
```

---

## Troubleshooting

### Python version issues
```bash
# Check your Python version
python3 --version

# Should be 3.8 or higher
```

### Module not found
```bash
# Reinstall requirements
pip install -r requirements.txt --upgrade
```

### Streamlit not found
```bash
# Install Streamlit specifically
pip install streamlit
```

### Permission denied
```bash
# Make files executable (Linux/macOS)
chmod +x sim_runner.py app.py
```

---

## Understanding the Output

### Simulation Report

```
Simulation Steps Completed: 100
```
Total simulation cycles run.

```
🔴 RED TEAM (OFFENSIVE)
  Total Attacks: 254        # All attack attempts
  Successful Attacks: 64    # Attacks that succeeded
  Success Rate: 25.2%       # Percentage of successful attacks
  Hosts Compromised: 3      # Number of hosts taken over
```

```
🔵 BLUE TEAM (DEFENSIVE)
  Alerts Raised: 187        # Security alerts generated
  Threats Blocked: 34       # Threats prevented
  IPs Blocked: 8            # Attacking IPs blocked
```

```
🖥️ NETWORK STATUS
  Total Hosts: 5            # All computers in network
  Healthy Hosts: 2          # Not compromised
  Compromised Hosts: 3      # Taken over by Red Team
  Total Services: 10        # All services running
  Red Team Events: 254      # Attack log entries
  Blue Team Events: 187     # Defense log entries
```

```
📊 INTELLIGENCE SUMMARY
  Detection Rate: 63.4%     # % of attacks detected
  Red Success Rate: 25.2%   # Red Team success
```

---

## What's Happening in the Simulation?

### Red Team (Attacker)
1. **Reconnaissance Phase** (every 2 steps)
   - Scans the network for hosts
   - Discovers services on each host
   - Records vulnerable ports

2. **Attack Phase**
   - Plans attack strategy
   - Chooses target
   - Attempts brute force or exploitation
   - Success depends on vulnerability and Blue Team interference

3. **Adaptation**
   - Learns from successful/failed attacks
   - Focuses on vulnerable services
   - Avoids blocked IPs

### Blue Team (Defender)
1. **Monitoring Phase** (continuous)
   - Watches for suspicious activity
   - Analyzes event patterns

2. **Detection Phase** (every 3 steps)
   - Looks for brute force attacks
   - Detects port scans
   - Identifies compromises

3. **Response Phase**
   - Blocks attacking IP addresses
   - Closes vulnerable ports
   - Raises security alerts
   - Adapts detection rules

---

## Next Steps

1. **Run a simulation:** `python3 sim_runner.py --steps 50`
2. **View the dashboard:** `streamlit run app.py`
3. **Read full docs:** See [docs/README.md](docs/README.md)
4. **Modify the system:** Edit host/service configuration in `sim_runner.py`
5. **Generate charts:** Run `demo/demo_advanced_visualization.py`

---

## Architecture Overview

```
┌─────────────────────────────────────────┐
│     Network Simulation Environment      │
│ (5 hosts with 10 services)              │
└────────────────┬────────────────────────┘
                 │
        ┌────────┴────────┐
        │                 │
    ┌───▼────┐        ┌───▼────┐
    │ Red    │        │ Blue   │
    │ Team   │◄---────│ Team   │
    │        │        │        │
    │Attack  │        │Detect& │
    │        │        │Response│
    └───┬────┘        └───┬────┘
        │                 │
        └────────┬────────┘
                 │
        ┌────────▼────────┐
        │ Intelligence    │
        │ Engine / SQLite │
        │ Database        │
        └────────┬────────┘
                 │
    ┌────────────┬──────────────┐
    │            │              │
┌───▼──┐  ┌──────▼────┐  ┌─────▼───┐
│Console│  │Matplotlib │  │Streamlit│
│Report │  │Charts     │  │Dashboard│
└───────┘  └───────────┘  └─────────┘
```

---

## Example: Analyzing Results

After running a simulation, query the database:

```python
from src.ai_engine import IntelligenceEngine

# Open database
db = IntelligenceEngine("data/simulation.db")

# Get statistics
red_stats = db.get_red_team_statistics()
print(f"Attack Success Rate: {red_stats['success_rate']:.1f}%")

# Get recent events
events = db.get_recent_events(limit=10)
for event in events:
    print(f"{event['team']} - {event['event_type']}")

db.close()
```

---

## Tips & Tricks

### Run Longer Simulations
```bash
# 1000-step simulation (takes a minute)
python3 sim_runner.py --steps 1000
```

### Generate Reports
```bash
# Run simulation and analysis
python3 demo/demo_advanced_visualization.py
# Charts saved to outputs/figures/
```

### Reset Between Runs
```bash
# Delete old databases
rm data/*.db

# Run fresh simulation
python3 sim_runner.py --steps 100
```

### Customize Network
Edit `sim_runner.py` and modify the `_setup_network()` method:
```python
# Add more hosts or services
hosts_config = [
    {
        "host_id": "custom_host",
        "name": "My Custom Server",
        ...
    }
]
```

---

## Support & Questions

- **Setup issues?** See [INSTALL.md](INSTALL.md)
- **API questions?** See [docs/API_REFERENCE.md](docs/API_REFERENCE.md)
- **Deep dive?** See [docs/README.md](docs/README.md)
- **Feature checklist?** See [FEATURE_CHECKLIST.md](FEATURE_CHECKLIST.md)

---

**Ready to simulate cybersecurity? Run: `python3 sim_runner.py --steps 100`**
