"""
Streamlit Web Application

Interactive web dashboard for the cyber defense simulator.
Run with: streamlit run app.py
"""

import streamlit as st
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
from dashboards.streamlit_dashboard import run_dashboard


def init_session_state():
    """Initialize Streamlit session state."""
    if "network" not in st.session_state:
        st.session_state.network = NetworkSimulator()
        st.session_state.intelligence = IntelligenceEngine("data/simulation.db")
        st.session_state.red_team = RedTeamAgent(st.session_state.network)
        st.session_state.blue_team = BlueTeamAgent(st.session_state.network)
        st.session_state.sim_step = 0

        # Setup network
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
            st.session_state.network.add_host(host)


def run_simulation_step():
    """Execute one simulation step with action tracking."""
    st.session_state.sim_step += 1
    
    # Initialize step tracking
    if "step_actions" not in st.session_state:
        st.session_state.step_actions = []
    
    step_actions = {
        "step": st.session_state.sim_step,
        "red_recon": False,
        "red_attacks": 0,
        "red_successes": 0,
        "blue_defenses": 0,
        "timestamps": [],
    }

    # Red Team Phase - Create events
    if st.session_state.sim_step % 2 == 0:
        st.session_state.red_team.perform_reconnaissance()
        step_actions["red_recon"] = True
        attack_plans = st.session_state.red_team.plan_attacks()
        for attack in attack_plans[:2]:
            result = st.session_state.red_team.execute_attack(attack)
            step_actions["red_attacks"] += 1
            if result:
                step_actions["red_successes"] += 1

    # Blue Team Phase - BEFORE CLEARING EVENTS (so it can see Red Team activity)
    result = st.session_state.blue_team.execute_defense_cycle()
    if result:
        step_actions["blue_defenses"] += 1
    if st.session_state.sim_step % 10 == 0:
        st.session_state.blue_team.learn_and_adapt()

    # NOW store all events and clear
    red_events = st.session_state.network.get_events(team="RED")
    for event in red_events:
        try:
            st.session_state.intelligence.store_event(event.to_dict())
            step_actions["timestamps"].append(event.timestamp)
        except Exception:
            pass

    blue_events = st.session_state.network.get_events(team="BLUE")
    for event in blue_events:
        try:
            st.session_state.intelligence.store_event(event.to_dict())
            step_actions["timestamps"].append(event.timestamp)
        except Exception:
            pass
    
    # Clear events after storing
    st.session_state.network.events.clear()

    # Advance time
    st.session_state.network.advance_time(30)
    
    # Store step summary
    st.session_state.step_actions.append(step_actions)


def main():
    """Main Streamlit application."""
    init_session_state()
    
    # Run the dashboard - buttons are handled INSIDE the dashboard
    run_dashboard(
        st.session_state.network,
        st.session_state.red_team,
        st.session_state.blue_team,
        st.session_state.intelligence,
    )


if __name__ == "__main__":
    main()
