# Autonomous Cyber Defense Simulator

## Overview

This is an **educational Python-based simulator** that demonstrates cybersecurity concepts through an autonomous Red Team vs Blue Team environment. The simulator is completely **ethical and educational** - all attacks and defenses are simulated with no real-world network interaction.

### Educational Purpose

This project is designed to help understand:
- **Attack patterns** and reconnaissance techniques
- **Defensive strategies** and incident response
- **Detection systems** and alerting mechanisms
- **Adaptation and learning** in security contexts
- **System design** for cybersecurity monitoring

---

## Project Structure

```
autonomous-cyber-defense-simulator/
├── src/
│   ├── network/                    # Network simulation
│   │   ├── __init__.py
│   │   └── network_simulator.py   # Core network engine
│   ├── red_team/                   # Offensive team
│   │   ├── __init__.py
│   │   ├── red_team_agent.py      # Attack agent
│   │   └── attack_strategies.py   # Attack planning
│   ├── blue_team/                  # Defensive team
│   │   ├── __init__.py
│   │   ├── blue_team_agent.py     # Defense agent
│   │   └── detection_rules.py     # Detection logic
│   ├── ai_engine/                  # Intelligence & learning
│   │   ├── __init__.py
│   │   └── intelligence_engine.py # Database & analytics
│   └── dashboards/                 # Visualization
│       ├── __init__.py
│       ├── visualization.py        # Matplotlib charts
│       └── streamlit_dashboard.py # Web dashboard
├── demo/                           # Demo scripts
│   ├── demo_basic_simulation.py
│   ├── demo_advanced_visualization.py
│   └── demo_data_analysis.py
├── docs/                           # Documentation
├── data/                           # Simulation databases
├── outputs/                        # Generated charts
├── sim_runner.py                   # Main simulation runner
├── app.py                          # Streamlit web app
├── requirements.txt
└── README.md
```

---

## Installation

### Prerequisites
- Python 3.8+
- pip or conda

### Setup

1. **Clone & Navigate:**
```bash
cd autonomous-cyber-defense-simulator
```

2. **Create Virtual Environment (optional but recommended):**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install Dependencies:**
```bash
pip install -r requirements.txt
```

---

## Components

### 1. **Network Simulator** (`src/network/`)
Represents a simplified network environment with:
- **Hosts:** Virtual servers with attributes (name, status, services)
- **Services:** Network services (HTTP, SSH, FTP, Database, DNS, etc.)
- **Events:** Network security events (scans, attacks, blocks, alerts)
- **State Management:** Tracks network status, compromised hosts, blocked IPs

### 2. **Red Team Agent** (`src/red_team/`)
Autonomous offensive agent that:
- **Performs reconnaissance** through simulated port scanning
- **Plans attack chains** based on discovered information
- **Executes attacks** with success probability models
- **Adapts strategies** based on Blue Team responses
- **Learns** which targets and techniques are effective

**Attack Strategies:**
- Port scanning and service discovery
- Brute force attempts on services
- Exploit attempts on vulnerable services
- Data exfiltration from compromised hosts
- Lateral movement through the network

### 3. **Blue Team Agent** (`src/blue_team/`)
Autonomous defensive agent that:
- **Monitors network events** in real-time
- **Detects threats** using rule-based detection engine
- **Responds automatically** through defensive actions
- **Adapts detection rules** based on threat levels
- **Learns** from past incidents

**Defense Actions:**
- Block attacking IP addresses
- Close exposed ports
- Raise security alerts
- Correlate events for advanced detection

**Detection Rules:**
- Brute force attack detection (multiple failed attempts)
- Port scan detection (rapid port access)
- Unauthorized access detection (successful compromises)
- Data exfiltration detection

### 4. **Intelligence Engine** (`src/ai_engine/`)
Central data and analytics system:
- **SQLite Database** for persistent event storage
- **Statistics** computation (success rates, detection rates)
- **Event Tracking** for all attack and defense actions
- **Timeline Analysis** for temporal patterns
- **Learning Data** for team adaptation

### 5. **Visualization** (`src/dashboards/`)
Two visualization approaches:

#### Matplotlib Visualizations
- Attack timeline charts
- Red vs Blue team performance comparison
- Success rate pie charts
- Port targeting heatmaps
- Host status indicators

#### Streamlit Web Dashboard
- Real-time simulation monitoring
- Interactive controls (run steps, reset)
- Live event logs
- Team performance metrics
- Host status visualization
- Professional SOC-style interface

---

## Getting Started

### Quick Start: Basic Simulation

```bash
python sim_runner.py --steps 100
```

**Output:**
- Simulation runs for 100 steps
- Displays step-by-step progress
- Prints final report with statistics
- Saves data to SQLite database

### Arguments:
```bash
python sim_runner.py --help

Options:
  --steps     Number of simulation steps (default: 100)
  --db        Database path (default: data/simulation.db)
  --dashboard Launch Streamlit dashboard after simulation
```

### Run Demo Scripts

**Demo 1: Basic Simulation**
```bash
cd demo
python demo_basic_simulation.py
```
Shows fundamental simulation mechanics.

**Demo 2: Advanced Visualization**
```bash
python demo_advanced_visualization.py
```
Generates comprehensive charts and analysis.

**Demo 3: Data Analysis**
```bash
python demo_data_analysis.py
```
Demonstrates database querying and analytics.

### Launch Interactive Dashboard

```bash
streamlit run app.py
```

Then open http://localhost:8501 in your browser.

**Dashboard Features:**
- Real-time simulation control
- Attack and defense timeline
- Team success metrics
- Network host status
- Event log viewer
- Professional dark-themed interface

---

## How the Simulation Works

### Simulation Loop

```
Step:
1. Red Team Phase (every 2 steps)
   └─ Reconnaissance → Plan Attacks → Execute Attacks
   
2. Blue Team Phase (every 3 steps)
   └─ Monitor Events → Detect Threats → Respond
   
3. Intelligence Phase
   └─ Store Events → Update Statistics → Trigger Adaptation
   
4. Advance Time (30 seconds per step)
```

### Red Team Workflow

```
Reconnaissance
    ↓
(Discover hosts and services)
    ↓
Plan Attacks
    ↓
(Generate attack chains based on discovered info)
    ↓
Execute Attacks
    ↓
(Simulate attacks with probability models)
    ↓
Learn & Adapt
    ↓
(Adjust strategies based on success/failure)
```

### Blue Team Workflow

```
Monitor Network Events
    ↓
Analyze Patterns
    ↓
Apply Detection Rules
    ↓
Generate Alerts
    ↓
Respond Automatically
    ├─ Block IPs
    ├─ Close Ports
    └─ Raise Alerts
    ↓
Learn & Adapt
    ↓
(Adjust detection thresholds)
```

---

## Key Concepts

### Educational Focus

1. **Attack Patterns**
   - Reconnaissance precedes attacks
   - Attackers avoid blocked resources
   - Adaptation based on detection

2. **Defense Mechanisms**
   - Multi-layered detection rules
   - Automated response procedures
   - Threshold-based alerting

3. **Interaction Dynamics**
   - Red Team success decreases as Blue Team improves
   - Detection effectiveness evolves over time
   - Adaptation creates system feedback loops

### No Real-World Exploitation

✅ **What This Simulator Does:**
- Simulates attacks with probability models
- Uses fictional IP addresses
- Operates entirely in-memory or in local database
- Models security concepts educationally

❌ **What This Simulator Does NOT Do:**
- Perform actual network scanning
- Attempt real password cracking
- Send real network packets
- Interact with real systems
- Contain any real exploitation code

---

## Configuration & Customization

### Network Setup
Edit network hosts in `sim_runner.py`:

```python
hosts_config = [
    {
        "host_id": "host_001",
        "name": "Web Server",
        "services": [
            Service("HTTP", ServiceType.HTTP, 80, is_vulnerable=True),
            Service("HTTPS", ServiceType.HTTPS, 443, is_vulnerable=False),
        ],
    },
    # Add more hosts...
]
```

### Modify Attack Strategies
Edit `src/red_team/red_team_agent.py`:
- Adjust `success_probability` for difficulty
- Modify attack planning logic
- Add new attack types

### Customize Detection Rules
Edit `src/blue_team/detection_rules.py`:
- Adjust detection thresholds
- Add new detection patterns
- Modify alert severities

### Database Storage
Data is stored in SQLite with tables:
- `events` - All network events
- `incidents` - Detected threats
- `metrics` - Performance snapshots
- `learning` - Adaptation records

Query examples:
```python
from src.ai_engine import IntelligenceEngine

intel = IntelligenceEngine("data/simulation.db")
stats = intel.get_red_team_statistics()
events = intel.get_recent_events(limit=50)
```

---

## Output & Analysis

### Console Output
```
Step  50: Red Events=105 (22 successful) | Blue Events=18
```

### Final Report
```
🔴 RED TEAM (OFFENSIVE)
  Total Attacks: 254
  Successful Attacks: 64
  Success Rate: 25.2%
  Hosts Compromised: 3

🔵 BLUE TEAM (DEFENSIVE)
  Alerts Raised: 187
  Threats Blocked: 34
  IPs Blocked: 8

📊 INTELLIGENCE SUMMARY
  Detection Rate: 63.4%
```

### Generated Charts
- **timeline.png** - Attack and defense events over time
- **scores.png** - Team performance comparison
- **success_rate.png** - Red Team success percentage
- **port_heatmap.png** - Most targeted ports

### Database Queries
```python
intel = IntelligenceEngine("data/simulation.db")

# Get statistics
red_stats = intel.get_red_team_statistics()
detection_rate = intel.get_detection_rate()

# Get event data
events_by_host = intel.get_events_by_host("host_001")
recent_events = intel.get_recent_events(limit=100)

# Export data
all_data = intel.export_simulation_data()
```

---

## Learning Outcomes

Students using this simulator will understand:

1. **Cybersecurity Fundamentals**
   - How reconnaissance precedes attacks
   - Why defense-in-depth is important
   - Role of monitoring and alerting

2. **System Design**
   - Event-driven architecture
   - State machine concepts
   - Data persistence and analytics

3. **Algorithm Concepts**
   - Rule-based decision making
   - Probability models
   - Pattern detection
   - Adaptation algorithms

4. **Professional Tools**
   - SQLite database design
   - Data visualization
   - Web dashboard creation
   - Python software architecture

---

## Troubleshooting

### "ModuleNotFoundError" when running demos
**Solution:** Ensure you're in the project root directory and have installed requirements.txt

```bash
pip install -r requirements.txt
```

### Streamlit dashboard not starting
**Solution:** Install Streamlit specifically

```bash
pip install streamlit
```

### No data in visualizations
**Solution:** Run simulation first to generate events

```bash
python sim_runner.py --steps 100
```

### Database locked error
**Solution:** Close other connections to the database file and try again

---

## Code Quality

✅ **Implemented:**
- Comprehensive docstrings on all modules
- Type hints throughout
- Clear variable naming
- Modular architecture
- Separation of concerns

📚 **Documentation:**
- Inline code comments
- Module-level docstrings
- Class and method descriptions
- Usage examples in docstrings

🧪 **Testing:**
- Can be extended with pytest
- Data validation in each module
- No external dependency errors

---

## Future Enhancements

Potential improvements for extended learning:

1. **Advanced Detection**
   - Machine learning-based anomaly detection
   - Correlation rules for complex attacks
   - Behavioral profiling

2. **Sophisticated Attacks**
   - Multi-stage attack chains
   - Persistence mechanisms
   - Privilege escalation simulations

3. **Network Complexity**
   - Multi-network environments
   - Firewall simulation
   - VPN and encryption concepts

4. **Visualization**
   - Real-time 3D network topology
   - Geographic threat mapping
   - Real-time animation

5. **Integration**
   - SIEM-like interface
   - Alert forwarding
   - External threat intelligence

---

## Educational Use

This simulator is appropriate for:
- **Computer Science Courses:** Cybersecurity fundamentals
- **IT Security Training:** Hands-on attack/defense concepts
- **Security Awareness:** Understanding threats and responses
- **Software Architecture:** Design patterns and scalability
- **Self-Study:** Learn cybersecurity through simulation

---

## Ethical Considerations

✅ **Ethical Guidelines Followed:**
- Educational and defensive purpose emphasized
- No real exploitation techniques
- Controlled simulation environment
- Clear labeling of educational context
- Focus on defensive learning outcomes

**This is NOT a tool for:**
- Real hacking or exploitation
- Unauthorized network access
- Malicious activities
- Real-world attack planning

---

## License

This educational project is provided for learning purposes. Modify and distribute freely for educational contexts.

---

## Support & Questions

For questions about specific components:
- **Network Simulation:** See `src/network/README.md`
- **Red Team Logic:** See `src/red_team/README.md`
- **Blue Team Logic:** See `src/blue_team/README.md`
- **Visualization:** See `src/dashboards/README.md`

---

## Disclaimer

This is an **educational simulator only**. It does not contain real exploitation code, real network packets, or any unethical hacking techniques. All scenarios are educational and designed to teach cybersecurity concepts in an ethical and responsible manner.

**The simulator demonstrates:**
- How attacks are simulated
- How defenses work
- How systems adapt and learn
- How to build secure architectures

**Use this project to:**
- Learn cybersecurity concepts
- Understand attack/defense dynamics
- Study system design
- Develop security awareness
- Practice with educational tools

---

**Version:** 1.0  
**Last Updated:** 2026-02-08  
**Status:** Educational Release
