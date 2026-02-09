"""
Demo Script 1: Basic Simulation Run

Simple demonstration of the cyber defense simulator showing:
- Network setup
- Red Team attacks
- Blue Team defense
- Final statistics
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from network.network_simulator import (
    NetworkSimulator,
    Host,
    Service,
    ServiceType,
)
from red_team.red_team_agent import RedTeamAgent
from blue_team.blue_team_agent import BlueTeamAgent
from ai_engine.intelligence_engine import IntelligenceEngine


def setup_network(network: NetworkSimulator) -> None:
    """Setup the simulated network."""
    print("\n📡 Setting up network infrastructure...")

    hosts_config = [
        {
            "host_id": "host_001",
            "name": "Web Server",
            "services": [
                Service("HTTP", ServiceType.HTTP, 80, is_vulnerable=True),
                Service("HTTPS", ServiceType.HTTPS, 443, is_vulnerable=False),
            ],
        },
        {
            "host_id": "host_002",
            "name": "Database Server",
            "services": [
                Service("MySQL", ServiceType.DATABASE, 3306, is_vulnerable=True),
                Service("SSH", ServiceType.SSH, 22, is_vulnerable=False),
            ],
        },
        {
            "host_id": "host_003",
            "name": "File Server",
            "services": [
                Service("FTP", ServiceType.FTP, 21, is_vulnerable=True),
                Service("SSH", ServiceType.SSH, 22, is_vulnerable=False),
            ],
        },
    ]

    for config in hosts_config:
        host = Host(
            host_id=config["host_id"],
            name=config["name"],
            is_protected=True,
            is_compromised=False,
        )
        for service in config["services"]:
            host.add_service(service)
        network.add_host(host)
        print(f"  ✓ Added {config['name']}")

    print(f"\n✅ Network ready with {len(network.get_all_hosts())} hosts")


def run_simulation_loop(
    network: NetworkSimulator,
    red_team: RedTeamAgent,
    blue_team: BlueTeamAgent,
    intelligence: IntelligenceEngine,
    steps: int = 50,
) -> None:
    """Run the main simulation loop."""
    print(f"\n🎬 Starting simulation ({steps} steps)...")
    print("-" * 60)

    for step in range(1, steps + 1):
        # Red Team action
        if step % 2 == 0:
            red_team.perform_reconnaissance()
            attacks = red_team.plan_attacks()
            for attack in attacks[:2]:
                red_team.execute_attack(attack)

        # Blue Team response
        if step % 3 == 0:
            blue_team.execute_defense_cycle()
            if step % 10 == 0:
                blue_team.learn_and_adapt()

        # Store events
        for event in network.get_events(team="RED"):
            intelligence.store_event(event.to_dict())
        for event in network.get_events(team="BLUE"):
            intelligence.store_event(event.to_dict())

        # Advance simulation time
        network.advance_time(30)

        if step % 10 == 0 or step < 4:
            red_events = len(network.get_events(team="RED"))
            blue_events = len(network.get_events(team="BLUE"))
            red_report = red_team.report_status()
            print(f"Step {step:3d}: Red={red_events:3d} events ({red_report['successful_attacks']:2d} successful) | "
                  f"Blue={blue_events:3d} events")

    print("-" * 60)
    print(f"✅ Simulation complete\n")


def print_results(
    red_team: RedTeamAgent,
    blue_team: BlueTeamAgent,
    network: NetworkSimulator,
    intelligence: IntelligenceEngine,
) -> None:
    """Print final simulation results."""
    print("\n" + "=" * 60)
    print("SIMULATION RESULTS")
    print("=" * 60 + "\n")

    # Red Team
    red_report = red_team.report_status()
    print("🔴 RED TEAM (Offensive)")
    print("-" * 40)
    print(f"Total Attacks: {red_report['total_attacks']}")
    print(f"Successful Attacks: {red_report['successful_attacks']}")
    if red_report['total_attacks'] > 0:
        sr = (red_report['successful_attacks'] / red_report['total_attacks']) * 100
        print(f"Success Rate: {sr:.1f}%")
    print(f"Hosts Compromised: {red_report['hosts_compromised']}")
    if red_report['compromised_hosts']:
        print(f"  └─ Targets: {', '.join(red_report['compromised_hosts'])}\n")

    # Blue Team
    blue_report = blue_team.report_status()
    print("🔵 BLUE TEAM (Defensive)")
    print("-" * 40)
    print(f"Alerts Raised: {blue_report['alerts_raised']}")
    print(f"Threats Blocked: {blue_report['threats_blocked']}")
    print(f"IPs Blocked: {blue_report['ips_blocked']}\n")

    # Network
    net_stats = network.get_network_statistics()
    print("🖥️ NETWORK STATUS")
    print("-" * 40)
    print(f"Total Hosts: {net_stats['total_hosts']}")
    print(f"Healthy Hosts: {net_stats['healthy_hosts']}")
    print(f"Compromised Hosts: {net_stats['compromised_hosts']}")
    print(f"Total Events: {net_stats['total_events']}\n")

    # Intelligence
    red_stats = intelligence.get_red_team_statistics()
    detection_rate = intelligence.get_detection_rate()
    print("📊 INTELLIGENCE")
    print("-" * 40)
    print(f"Detection Rate: {detection_rate:.1f}%")
    print(f"Red Team Success Rate: {red_stats['success_rate']:.1f}%\n")


def main():
    """Main demo function."""
    print("\n" + "=" * 60)
    print("EDUCATIONAL CYBER DEFENSE SIMULATOR - DEMO 1")
    print("Red Team vs Blue Team Security Concepts")
    print("=" * 60)

    # Initialize components
    network = NetworkSimulator()
    intelligence = IntelligenceEngine("data/demo1_simulation.db")
    red_team = RedTeamAgent(network, agent_id="RT_Demo01")
    blue_team = BlueTeamAgent(network, agent_id="BT_Demo01")

    try:
        # Setup and run
        setup_network(network)
        run_simulation_loop(network, red_team, blue_team, intelligence, steps=50)
        print_results(red_team, blue_team, network, intelligence)

        print("✅ Demo completed successfully!")
        print("\n📊 Data stored in: data/demo1_simulation.db")
        print("🔗 Create visualizations with: dashboards/visualization.py")
        print("🌐 Launch web dashboard with: streamlit run app.py\n")

    except KeyboardInterrupt:
        print("\n\n⚠️ Simulation interrupted by user")
    except Exception as e:
        print(f"\n\n❌ Error occurred: {e}")
        import traceback
        traceback.print_exc()
    finally:
        intelligence.close()


if __name__ == "__main__":
    main()
