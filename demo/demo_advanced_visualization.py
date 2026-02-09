"""
Demo Script 2: Advanced Visualization

Demonstrates how to generate comprehensive visualization of simulation results.
Creates charts and heatmaps from simulation data.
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
from dashboards.visualization import SimulationVisualizer


def setup_network(network: NetworkSimulator) -> None:
    """Setup the simulated network."""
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


def run_simulation(
    network: NetworkSimulator,
    red_team: RedTeamAgent,
    blue_team: BlueTeamAgent,
    intelligence: IntelligenceEngine,
    steps: int = 75,
) -> None:
    """Run the simulation."""
    print(f"\n🎬 Running simulation ({steps} steps)...")

    for step in range(1, steps + 1):
        if step % 2 == 0:
            red_team.perform_reconnaissance()
            attacks = red_team.plan_attacks()
            for attack in attacks[:2]:
                red_team.execute_attack(attack)

        if step % 3 == 0:
            blue_team.execute_defense_cycle()
            if step % 10 == 0:
                blue_team.learn_and_adapt()

        for event in network.get_events(team="RED"):
            intelligence.store_event(event.to_dict())
        for event in network.get_events(team="BLUE"):
            intelligence.store_event(event.to_dict())

        network.advance_time(30)

        if step % 20 == 0:
            print(f"  ✓ Step {step}")

    print("✅ Simulation complete\n")


def generate_visualizations(
    network: NetworkSimulator,
    red_team: RedTeamAgent,
    blue_team: BlueTeamAgent,
    intelligence: IntelligenceEngine,
) -> None:
    """Generate and save visualization charts."""
    print("\n📊 Generating visualizations...")

    # Create output directory
    Path("outputs/figures").mkdir(parents=True, exist_ok=True)

    visualizer = SimulationVisualizer(figsize=(12, 7))

    # Get data
    red_stats = intelligence.get_red_team_statistics()
    blue_stats = intelligence.get_blue_team_statistics()
    events = intelligence.get_recent_events(200)
    hosts_data = []
    for host in network.get_all_hosts():
        hosts_data.append({
            "host_id": host.host_id,
            "name": host.name,
            "is_compromised": host.is_compromised,
            "is_protected": host.is_protected,
        })

    # Generate visualizations
    print("\n  Generating charts:")

    print("    ✓ Attack timeline...")
    visualizer.plot_attack_timeline(events, "outputs/figures/timeline.png")

    print("    ✓ Team scores...")
    visualizer.plot_team_scores(red_stats, blue_stats, "outputs/figures/scores.png")

    print("    ✓ Success rates...")
    visualizer.plot_success_rates(red_stats, "outputs/figures/success_rate.png")

    print("    ✓ Port heatmap...")
    visualizer.plot_port_heatmap(events, "outputs/figures/port_heatmap.png")

    print("\n✅ Visualizations saved to outputs/figures/\n")


def main():
    """Main demo function."""
    print("\n" + "=" * 60)
    print("EDUCATIONAL CYBER DEFENSE SIMULATOR - DEMO 2")
    print("Advanced Visualization and Analysis")
    print("=" * 60)

    # Initialize
    network = NetworkSimulator()
    intelligence = IntelligenceEngine("data/demo2_simulation.db")
    red_team = RedTeamAgent(network, agent_id="RT_Demo02")
    blue_team = BlueTeamAgent(network, agent_id="BT_Demo02")

    try:
        # Setup and run
        setup_network(network)
        run_simulation(network, red_team, blue_team, intelligence, steps=75)

        # Generate visualizations
        generate_visualizations(network, red_team, blue_team, intelligence)

        # Print summary
        red_stats = intelligence.get_red_team_statistics()
        blue_stats = intelligence.get_blue_team_statistics()
        detection_rate = intelligence.get_detection_rate()

        print("📈 SIMULATION SUMMARY")
        print("-" * 40)
        print(f"Red Team Attacks: {red_stats['total_attacks']}")
        print(f"Red Team Success Rate: {red_stats['success_rate']:.1f}%")
        print(f"Blue Team Alerts: {blue_stats['total_defensive_actions']}")
        print(f"Detection Rate: {detection_rate:.1f}%\n")

        print("✅ Demo completed successfully!")
        print("📊 Charts saved to: outputs/figures/")
        print("💾 Database saved to: data/demo2_simulation.db\n")

    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        intelligence.close()


if __name__ == "__main__":
    main()
