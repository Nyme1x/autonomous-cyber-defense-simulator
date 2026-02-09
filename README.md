# Autonomous Cyber Defense Simulator

![Status](https://img.shields.io/badge/Status-Educational-brightgreen)
![Python](https://img.shields.io/badge/Python-3.8+-blue)
![License](https://img.shields.io/badge/License-Educational-purple)

> An educational Python-based simulator demonstrating autonomous Red Team vs Blue Team cybersecurity concepts in a completely ethical, controlled environment.

## 🎯 Overview

This project provides a comprehensive **educational platform** for understanding cybersecurity attack and defense dynamics through simulation. It features:

- **🔴 Red Team Agent:** Autonomous attacker performing reconnaissance and executing simulated attacks
- **🔵 Blue Team Agent:** Autonomous defender detecting threats and responding with defensive actions
- **🖥️ Network Simulation:** Simplified network environment with hosts and services
- **📊 Intelligence Engine:** SQLite-based database for tracking all events and statistics
- **📈 Visualization:** Matplotlib charts + interactive Streamlit web dashboard
- **🔄 Adaptive Logic:** Both teams learn and adapt strategies based on outcomes

## ⚠️ Important Notice

**This is purely educational software. No real-world exploitation occurs.**
- All attacks are simulated with probability models
- No actual network packets sent
- No real password cracking or exploitation
- Focus on understanding cybersecurity concepts

## ✨ Key Features

### Offensive Simulation (Red Team)
- Network reconnaissance with simulated port scanning
- Service discovery and vulnerability assessment  
- Multi-stage attack planning and execution
- Attack outcome tracking and historical learning
- Adaptive strategy based on Blue Team responses

### Defensive Simulation (Blue Team)
- Real-time network event monitoring
- Rule-based threat detection engine  
- Automated incident response procedures
- IP blocking and port closure mechanisms
- Detection rule adaptation based on threat levels

### Analytics & Intelligence
- SQLite database for comprehensive event logging
- Success rate calculations and metrics
- Timeline analysis of attack-defense interactions
- Export capabilities for reporting

### Visualization
- **Matplotlib:** Static charts for offline analysis
- **Streamlit:** Interactive web dashboard for real-time monitoring
- Attack timelines and team performance metrics
- Network host status visualization
- Port targeting heatmaps

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone <repo-url>
cd autonomous-cyber-defense-simulator

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Run Basic Simulation

```bash
python sim_runner.py --steps 100
```

### Launch Interactive Dashboard

```bash
streamlit run app.py
```

Then open http://localhost:8501

### Run Demos

```bash
# Demo 1: Basic simulation
python demo/demo_basic_simulation.py

# Demo 2: Generate visualizations
python demo/demo_advanced_visualization.py

# Demo 3: Data analysis
python demo/demo_data_analysis.py
```

## 📁 Project Structure

```
autonomous-cyber-defense-simulator/
├── src/
│   ├── network/                      # Network simulation core
│   │   └── network_simulator.py      # Hosts, services, events
│   ├── red_team/                     # Offensive operations
│   │   ├── red_team_agent.py         # Attack planning & execution
│   │   └── attack_strategies.py      # Attack definitions
│   ├── blue_team/                    # Defensive operations
│   │   ├── blue_team_agent.py        # Monitoring & response
│   │   └── detection_rules.py        # Detection engine
│   ├── ai_engine/
│   │   └── intelligence_engine.py    # SQLite storage & analytics
│   └── dashboards/
│       ├── visualization.py          # Matplotlib charts
│       └── streamlit_dashboard.py    # Web interface
├── demo/                             # Demo scripts
├── docs/                             # Comprehensive documentation
├── data/                             # Simulation databases
├── sim_runner.py                     # Main simulation runner
├── app.py                            # Streamlit web app
└── requirements.txt
```

## 📖 Documentation

See [docs/README.md](docs/README.md) for:
- Detailed component descriptions
- Configuration options
- Customization guide
- Learning outcomes
- Advanced usage examples

## 🎮 How It Works

Each simulation step:

```
1. Red Team Phase (reconnaissance & attacks)
   └─ Scan network → Plan attacks → Execute attacks

2. Blue Team Phase (monitoring & response)
   └─ Analyze events → Detect threats → Respond

3. Intelligence Phase
   └─ Store events → Update metrics → Trigger adaptation

4. Time Advances (30 seconds per step)
```

## 🛠️ Technology Stack

| Component | Technology |
|-----------|-----------|
| Core Simulation | Python 3.8+ |
| Database | SQLite3 |
| Visualization | Matplotlib + Streamlit |
| Architecture | Object-oriented Python |

## 🎓 Educational Learning Outcomes

Students will understand:
- How reconnaissance precedes attacks
- Why defense-in-depth is important
- Role of monitoring and alerting
- Adaptive security strategies
- System design for resilience

## 🚫 Ethical Guidelines

✅ **This project:**
- Teaches cybersecurity concepts educationally
- Uses simulated attacks with probability models
- Operates in controlled, local environment
- Focuses on defense and understanding

❌ **This project does NOT:**
- Contain real exploitation code
- Perform actual network attacks
- Send real network packets
- Enable unauthorized access

## 📝 Code Quality

- Comprehensive docstrings and comments
- Type hints throughout
- Modular, maintainable architecture
- Clean separation of concerns
- Professional code structure suitable for public GitHub

## 🔧 Customization

- **Modify network:** Edit hosts in `sim_runner.py`
- **Change attack strategies:** Adjust `src/red_team/red_team_agent.py`
- **Configure detection:** Edit `src/blue_team/detection_rules.py`
- **Database location:** Use `--db` flag with `sim_runner.py`

## 📊 Output & Results

- **Console reports** with real-time statistics
- **SQLite database** with complete event history
- **Generated charts** (timeline, scores, heatmaps)
- **Web dashboard** for interactive monitoring

## 🤝 Use Cases

- Computer Science Courses - Cybersecurity fundamentals
- IT Security Training - Hands-on attack/defense concepts
- Security Awareness Programs - Understanding threats
- Software Architecture - Design patterns and scalability
- Self-Study - Learn security through simulation

## 🐛 Troubleshooting

**ModuleNotFoundError?**
```bash
pip install -r requirements.txt
```

**Streamlit not installed?**
```bash
pip install streamlit
```

---

**Made with ❤️ for educational cybersecurity learning**

For detailed documentation, see [docs/README.md](docs/README.md)

⚠️ **Disclaimer:** This is an educational simulator only. No real exploitation techniques, real network interaction, or unethical tools. Use responsibly for learning purposes.
