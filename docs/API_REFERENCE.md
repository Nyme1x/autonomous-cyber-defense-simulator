# API Reference & Module Guide

## Overview

This document provides a quick reference for the key classes and functions in the Cyber Defense Simulator.

## Core Modules

### Network Simulation (`src/network/`)

#### `NetworkSimulator`
Main network environment manager.

```python
from src.network import NetworkSimulator, Host, Service, ServiceType

# Initialize
network = NetworkSimulator()

# Add hosts
host = Host(host_id="host_001", name="Web Server")
network.add_host(host)

# Get hosts
all_hosts = network.get_all_hosts()
specific_host = network.get_host("host_001")

# Log events
event = network.log_event(
    event_type=EventType.PORT_SCAN,
    source_ip="192.168.1.100",
    target_host="host_001",
    target_port=80,
    success=True,
    details="Port scan detected"
)

# Get events
all_events = network.get_events()
red_events = network.get_events(team="RED", limit=50)

# Statistics
stats = network.get_network_statistics()
```

#### `Host`
Represents a network host.

```python
from src.network import Host, Service, ServiceType

host = Host(
    host_id="host_001",
    name="Web Server",
    is_protected=True,
    is_compromised=False
)

# Add service
service = Service("HTTP", ServiceType.HTTP, 80, is_vulnerable=True)
host.add_service(service)

# Service management
host.remove_service("HTTP")

# IP blocking
host.add_blocked_ip("192.168.1.100")
is_blocked = host.is_ip_blocked("192.168.1.100")
```

### Red Team (`src/red_team/`)

#### `RedTeamAgent`
Autonomous offensive agent.

```python
from src.red_team import RedTeamAgent

red_team = RedTeamAgent(network, agent_id="RT_001")

# Reconnaissance
red_team.perform_reconnaissance()

# Plan attacks
attacks = red_team.plan_attacks()

# Execute attack
attack_plan = attacks[0]
success = red_team.execute_attack(attack_plan)

# Get status
report = red_team.report_status()
# Returns: {
#   'agent_id': 'RT_001',
#   'total_attacks': 50,
#   'successful_attacks': 12,
#   'success_rate': 24.0,
#   'hosts_compromised': 2,
#   'compromised_hosts': ['host_001', 'host_002']
# }
```

#### `AttackStrategy` (Enum)
Available attack types:

```python
from src.red_team import AttackStrategy

# Reconnaissance
AttackStrategy.RECONNAISSANCE

# Brute force
AttackStrategy.BRUTE_FORCE

# Exploitation
AttackStrategy.EXPLOIT

# Data exfiltration
AttackStrategy.DATA_EXFILTRATION

# Lateral movement
AttackStrategy.LATERAL_MOVEMENT
```

### Blue Team (`src/blue_team/`)

#### `BlueTeamAgent`
Autonomous defensive agent.

```python
from src.blue_team import BlueTeamAgent

blue_team = BlueTeamAgent(network, agent_id="BT_001")

# Monitor network
threats = blue_team.monitor_network()

# Respond to threat
for threat in threats:
    blue_team.respond_to_threat(threat)

# Execute defense cycle
result = blue_team.execute_defense_cycle()
# Returns: {
#   'threats_detected': 3,
#   'actions_taken': 3,
#   'ips_blocked': 8,
#   'alerts_raised': 42
# }

# Adapt detection rules
blue_team.learn_and_adapt()

# Get status
report = blue_team.report_status()
# Returns: {
#   'agent_id': 'BT_001',
#   'alerts_raised': 50,
#   'threats_blocked': 12,
#   'ips_blocked': 8,
#   'blocked_ips': [...],
#   'response_actions_log': [...]
# }
```

#### `DetectionEngine`
Rule-based threat detection.

```python
from src.blue_team.detection_rules import DetectionEngine, AlertSeverity

engine = DetectionEngine()

# Get detection rules
rules = engine.rules

# Analyze events for threats
threats = engine.analyze_events(network.get_events())

# Check specific threats
has_brute_force = engine.check_brute_force(events, "host_001")
has_port_scan = engine.check_port_scan(events, "host_001")
has_data_exfil = engine.check_data_exfiltration(events, "host_001")
```

### Intelligence Engine (`src/ai_engine/`)

#### `IntelligenceEngine`
Central database and analytics system.

```python
from src.ai_engine import IntelligenceEngine

# Initialize
intelligence = IntelligenceEngine("data/simulation.db")

# Store event
event_dict = event.to_dict()  # From network event
intelligence.store_event(event_dict)

# Get statistics
red_stats = intelligence.get_red_team_statistics()
# Returns: {
#   'total_attacks': 254,
#   'successful_attacks': 64,
#   'success_rate': 25.19...
# }

blue_stats = intelligence.get_blue_team_statistics()
# Returns: {
#   'total_defensive_actions': 187
# }

# Get detection rate
detection_rate = intelligence.get_detection_rate()  # Float 0-100

# Get events
recent = intelligence.get_recent_events(limit=100)
host_events = intelligence.get_events_by_host("host_001")

# Export data
all_data = intelligence.export_simulation_data()

# Timeline data for visualization
timeline = intelligence.get_attack_timeline()

# Always close connection
intelligence.close()
```

### Visualization (`src/dashboards/`)

#### `SimulationVisualizer`
Generate matplotlib charts.

```python
from src.dashboards import SimulationVisualizer

visualizer = SimulationVisualizer(figsize=(14, 10))

# Timeline chart
visualizer.plot_attack_timeline(events, "outputs/timeline.png")

# Team scores
visualizer.plot_team_scores(red_stats, blue_stats, "outputs/scores.png")

# Success rates
visualizer.plot_success_rates(red_stats, "outputs/success_rate.png")

# Port heatmap
visualizer.plot_port_heatmap(events, "outputs/heatmap.png")

# Create summary dashboard (all charts)
visualizer.create_summary_dashboard(
    red_stats, blue_stats, events, hosts, "outputs/"
)
```

#### `run_dashboard`
Streamlit web dashboard.

```python
from src.dashboards import run_dashboard

run_dashboard(network, red_team, blue_team, intelligence)
```

## Main Runner

### `CyberDefenseSimulation`
Main orchestrator class.

```python
from sim_runner import CyberDefenseSimulation

# Initialize
sim = CyberDefenseSimulation(db_path="data/simulation.db")

# Run simulation
sim.run_simulation(steps=100)

# Get report
report = sim.get_final_report()

# Print report
sim.print_final_report()

# Cleanup
sim.cleanup()
```

## Enums and Constants

### `EventType`
Network event types:

```python
from src.network import EventType

EventType.PORT_SCAN
EventType.SERVICE_PROBE
EventType.BRUTE_FORCE_ATTEMPT
EventType.UNAUTHORIZED_ACCESS
EventType.DATA_EXFILTRATION
EventType.PORT_CLOSED
EventType.ACCESS_ALLOWED
EventType.ALERT_RAISED
EventType.IP_BLOCKED
```

### `ServiceType`
Network service types:

```python
from src.network import ServiceType

ServiceType.HTTP
ServiceType.HTTPS
ServiceType.SSH
ServiceType.FTP
ServiceType.DNS
ServiceType.SMTP
ServiceType.DATABASE
ServiceType.RDP
```

### `AlertSeverity`
Alert severity levels:

```python
from src.blue_team.detection_rules import AlertSeverity

AlertSeverity.LOW
AlertSeverity.MEDIUM
AlertSeverity.HIGH
AlertSeverity.CRITICAL
```

## Data Structures

### NetworkEvent
```python
@dataclass
class NetworkEvent:
    event_id: str
    timestamp: datetime
    event_type: EventType
    source_ip: str
    target_host: str
    target_port: int
    success: bool
    details: str
    team: str  # "RED" or "BLUE"
```

### Host
```python
@dataclass
class Host:
    host_id: str
    name: str
    services: Dict[str, Service]
    is_compromised: bool
    is_protected: bool
    blocked_ips: Set[str]
    failed_login_attempts: int
```

### Service
```python
@dataclass
class Service:
    name: str
    service_type: ServiceType
    port: int
    is_vulnerable: bool
    is_exposed: bool
    version: str
```

## Common Workflows

### Complete Simulation Flow

```python
from src.network import NetworkSimulator, Host, Service, ServiceType
from src.red_team import RedTeamAgent
from src.blue_team import BlueTeamAgent
from src.ai_engine import IntelligenceEngine

# Setup
network = NetworkSimulator()
intelligence = IntelligenceEngine()
red_team = RedTeamAgent(network)
blue_team = BlueTeamAgent(network)

# Add hosts
host = Host(host_id="host_001", name="Server")
host.add_service(Service("SSH", ServiceType.SSH, 22))
network.add_host(host)

# Simulation loop
for step in range(100):
    # Red Team attacks
    red_team.perform_reconnaissance()
    attacks = red_team.plan_attacks()
    for attack in attacks[:2]:
        red_team.execute_attack(attack)
    
    # Store events
    for event in network.get_events(team="RED"):
        intelligence.store_event(event.to_dict())
    
    # Blue Team defends
    threats = blue_team.monitor_network()
    for threat in threats:
        blue_team.respond_to_threat(threat)
    
    # Time advances
    network.advance_time(30)

# Analysis
stats = intelligence.export_simulation_data()
intelligence.close()
```

### Database Queries

```python
import sqlite3

conn = sqlite3.connect("data/simulation.db")
cursor = conn.cursor()

# All Red Team attacks
cursor.execute("SELECT * FROM events WHERE team='RED'")
red_events = cursor.fetchall()

# Successful attacks
cursor.execute("SELECT * FROM events WHERE team='RED' AND success=1")
successful = cursor.fetchall()

# Events on specific host
cursor.execute("SELECT * FROM events WHERE target_host=?", ("host_001",))
host_events = cursor.fetchall()

conn.close()
```

## Performance Tips

1. **Limit event storage:** Use `limit` parameter in get_events()
2. **Batch operations:** Store multiple events at once
3. **Close connections:** Always call `intelligence.close()`
4. **Use recent data:** Request last N events instead of all events
5. **Clear old databases:** Delete unused .db files regularly

## Error Handling

```python
try:
    sim = CyberDefenseSimulation()
    sim.run_simulation(100)
except KeyboardInterrupt:
    print("Simulation interrupted")
except Exception as e:
    print(f"Error: {e}")
finally:
    sim.cleanup()
```

---

For more information, see [docs/README.md](docs/README.md)
