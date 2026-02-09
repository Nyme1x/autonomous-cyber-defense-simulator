"""
Main Simulation Runner

Orchestrates the entire cyber defense simulation, managing interactions
between network, Red Team, Blue Team, and Intelligence Engine.
"""

from typing import Dict
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from network.network_simulator import (
    NetworkSimulator,
    Host,
    Service,
    ServiceType,
)
from red_team.red_team_agent import RedTeamAgent
from blue_team.blue_team_agent import BlueTeamAgent
from ai_engine.intelligence_engine import IntelligenceEngine


class CyberDefenseSimulation:
    """Main simulation orchestrator.
    
    Manages:
    - Network environment
    - Red Team agent
    - Blue Team agent
    - Intelligence/database layer
    - Simulation lifecycle
    """

    def __init__(self, db_path: str = "data/simulation.db"):
        """Initialize the simulation.
        
        Args:
            db_path: Path to SQLite database
        """
        self.network = NetworkSimulator()
        self.intelligence = IntelligenceEngine(db_path)
        self.red_team = RedTeamAgent(self.network)
        self.blue_team = BlueTeamAgent(self.network)
        self.sim_step = 0
        self.stored_event_ids = set()  # Track which events have been stored
        self._setup_network()

    def _setup_network(self) -> None:
        """Initialize the network with hosts and services."""
        # Create hosts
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
            {
                "host_id": "host_004",
                "name": "Mail Server",
                "services": [
                    Service("SMTP", ServiceType.SMTP, 25, is_vulnerable=False),
                    Service("IMAP", ServiceType.SMTP, 143, is_vulnerable=True),
                ],
            },
            {
                "host_id": "host_005",
                "name": "Internal Server",
                "services": [
                    Service("SSH", ServiceType.SSH, 22, is_vulnerable=True),
                    Service("DNS", ServiceType.DNS, 53, is_vulnerable=False),
                ],
            },
        ]

        for host_config in hosts_config:
            host = Host(
                host_id=host_config["host_id"],
                name=host_config["name"],
                is_protected=True,
                is_compromised=False,
            )
            for service in host_config["services"]:
                host.add_service(service)
            self.network.add_host(host)

    def run_simulation_step(self) -> Dict:
        """Execute one step of the simulation.
        
        Returns:
            Summary of actions taken in this step
        """
        self.sim_step += 1
        step_summary = {
            "step": self.sim_step,
            "red_actions": 0,
            "blue_actions": 0,
            "events_generated": 0,
        }

        # Red Team Phase: Reconnaissance and Attacks
        if self.sim_step % 2 == 0:  # Every other step
            self.red_team.perform_reconnaissance()
            step_summary["red_actions"] += 1

            attack_plans = self.red_team.plan_attacks()
            for attack in attack_plans[:2]:  # Execute up to 2 attacks per step
                self.red_team.execute_attack(attack)
                step_summary["red_actions"] += 1

        # Store NEW events in intelligence engine
        events = self.network.get_events(team="RED")
        for event in events:
            if event.event_id not in self.stored_event_ids:
                self.intelligence.store_event(event.to_dict())
                self.stored_event_ids.add(event.event_id)
        step_summary["events_generated"] = len([e for e in events if e.event_id not in self.stored_event_ids])

        if self.sim_step % 3 == 0:  # Blue Team responds every 3 steps
            # Blue Team Phase: Detection and Response
            defense_result = self.blue_team.execute_defense_cycle()
            step_summary["blue_actions"] = defense_result["threats_detected"]

            # Adapt based on current threat level
            if self.sim_step % 10 == 0:
                self.blue_team.learn_and_adapt()

        # Store NEW Blue Team events
        events = self.network.get_events(team="BLUE")
        for event in events:
            if event.event_id not in self.stored_event_ids:
                self.intelligence.store_event(event.to_dict())
                self.stored_event_ids.add(event.event_id)

        # Advance simulation time
        self.network.advance_time(30)  # 30 seconds per step

        return step_summary

    def run_simulation(self, steps: int = 50) -> None:
        """Run the simulation for multiple steps.
        
        Args:
            steps: Number of steps to simulate
        """
        print(f"\n{'='*60}")
        print(f"Starting Cyber Defense Simulation ({steps} steps)")
        print(f"{'='*60}\n")

        for i in range(steps):
            summary = self.run_simulation_step()

            if (i + 1) % 10 == 0 or i < 3:
                self._print_step_report(summary)

    def _print_step_report(self, summary: Dict) -> None:
        """Print a step report."""
        print(f"Step {summary['step']:3d}: "
              f"Red Actions={summary['red_actions']:2d} | "
              f"Blue Actions={summary['blue_actions']:2d} | "
              f"Events={summary['events_generated']:2d}")

    def get_final_report(self) -> Dict:
        """Get comprehensive final simulation report.
        
        Returns:
            Dictionary with simulation results
        """
        red_report = self.red_team.report_status()
        blue_report = self.blue_team.report_status()
        network_stats = self.network.get_network_statistics()
        intelligence_data = self.intelligence.export_simulation_data()

        return {
            "simulation_steps": self.sim_step,
            "red_team": red_report,
            "blue_team": blue_report,
            "network": network_stats,
            "intelligence": intelligence_data,
        }

    def print_final_report(self) -> None:
        """Print the final simulation report."""
        report = self.get_final_report()

        print(f"\n{'='*60}")
        print(f"FINAL SIMULATION REPORT")
        print(f"{'='*60}\n")

        print(f"Simulation Steps Completed: {report['simulation_steps']}")
        print()

        print("🔴 RED TEAM (OFFENSIVE)")
        print("-" * 40)
        red = report["red_team"]
        print(f"  Agent ID: {red['agent_id']}")
        print(f"  Total Attacks: {red['total_attacks']}")
        print(f"  Successful Attacks: {red['successful_attacks']}")
        print(f"  Success Rate: {red['success_rate']:.1f}%")
        print(f"  Hosts Compromised: {len(red['compromised_hosts'])}")
        if red['compromised_hosts']:
            print(f"    - {', '.join(red['compromised_hosts'])}")
        print()

        print("🔵 BLUE TEAM (DEFENSIVE)")
        print("-" * 40)
        blue = report["blue_team"]
        print(f"  Agent ID: {blue['agent_id']}")
        print(f"  Alerts Raised: {blue['alerts_raised']}")
        print(f"  Threats Blocked: {blue['threats_blocked']}")
        print(f"  IPs Blocked: {blue['ips_blocked']}")
        print()

        print("🖥️ NETWORK STATUS")
        print("-" * 40)
        net = report["network"]
        print(f"  Total Hosts: {net['total_hosts']}")
        print(f"  Healthy Hosts: {net['healthy_hosts']}")
        print(f"  Compromised Hosts: {net['compromised_hosts']}")
        print(f"  Total Services: {net['total_services']}")
        print(f"  Red Team Events: {net['red_team_events']}")
        print(f"  Blue Team Events: {net['blue_team_events']}")
        print()

        intel = report["intelligence"]
        det_rate = intel.get("detection_rate", 0)
        print("📊 INTELLIGENCE SUMMARY")
        print("-" * 40)
        print(f"  Detection Rate: {det_rate:.1f}%")
        print(f"  Red Team Success Rate: {intel['red_team_stats'].get('success_rate', 0):.1f}%")
        print()

    def cleanup(self) -> None:
        """Clean up resources."""
        self.intelligence.close()


def main():
    """Main entry point for the simulation."""
    import argparse

    parser = argparse.ArgumentParser(description="Cyber Defense Simulator")
    parser.add_argument("--steps", type=int, default=100, help="Number of simulation steps")
    parser.add_argument("--db", type=str, default="data/simulation.db", help="Database path")
    parser.add_argument("--dashboard", action="store_true", help="Launch Streamlit dashboard")

    args = parser.parse_args()

    # Create and run simulation
    sim = CyberDefenseSimulation(db_path=args.db)

    try:
        sim.run_simulation(steps=args.steps)
        sim.print_final_report()

        if args.dashboard:
            print("\n" + "=" * 60)
            print("Launching Streamlit Dashboard...")
            print("=" * 60)
            print("\nTo view the dashboard, the Streamlit app would be launched here.")
            print("In practice, you would run: streamlit run app.py")

    finally:
        sim.cleanup()


if __name__ == "__main__":
    main()
