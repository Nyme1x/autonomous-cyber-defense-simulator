"""
Demo Script 3: Interactive Analysis

Demonstrates how to query and analyze simulation results.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from ai_engine.intelligence_engine import IntelligenceEngine


def analyze_database(db_path: str = "data/demo2_simulation.db") -> None:
    """Analyze data from a simulation database."""
    print("\n" + "=" * 60)
    print("SIMULATION DATA ANALYSIS")
    print("=" * 60 + "\n")

    intelligence = IntelligenceEngine(db_path)

    # Get statistics
    red_stats = intelligence.get_red_team_statistics()
    blue_stats = intelligence.get_blue_team_statistics()
    detection_rate = intelligence.get_detection_rate()

    print("📊 RED TEAM ANALYSIS")
    print("-" * 40)
    print(f"Total Attacks: {red_stats['total_attacks']}")
    print(f"Successful Attacks: {red_stats['successful_attacks']}")
    print(f"Success Rate: {red_stats['success_rate']:.2f}%\n")

    print("🔵 BLUE TEAM ANALYSIS")
    print("-" * 40)
    print(f"Total Defensive Actions: {blue_stats['total_defensive_actions']}\n")

    print("🎯 OVERALL METRICS")
    print("-" * 40)
    print(f"Detection Rate: {detection_rate:.2f}%\n")

    # Get recent events
    print("📝 RECENT EVENTS")
    print("-" * 40)
    recent = intelligence.get_recent_events(limit=10)
    for i, event in enumerate(recent[:5], 1):
        print(f"{i}. [{event['team']}] {event['event_type']} "
              f"on {event['target_host']}:{event['target_port']} "
              f"- {'✓' if event['success'] else '✗'}")
    print()

    intelligence.close()


def main():
    """Main analysis demo."""
    print("\n" + "=" * 60)
    print("EDUCATIONAL CYBER DEFENSE SIMULATOR - DEMO 3")
    print("Interactive Data Analysis")
    print("=" * 60)

    try:
        # Try to analyze the latest demo database
        analyze_database("data/demo2_simulation.db")
        print("✅ Analysis complete!\n")

    except FileNotFoundError:
        print("\n⚠️ No database found.")
        print("Run demo_advanced_visualization.py first to generate data.\n")
    except Exception as e:
        print(f"\n❌ Error: {e}\n")


if __name__ == "__main__":
    main()
