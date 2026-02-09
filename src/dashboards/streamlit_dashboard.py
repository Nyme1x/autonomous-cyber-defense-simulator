"""
Streamlit Dashboard

Interactive web-based dashboard for real-time monitoring and analysis
of the cyber defense simulation.
"""

import streamlit as st
import pandas as pd
from typing import Dict, List
from datetime import datetime
import os
import time

# Set page configuration
st.set_page_config(
    page_title="Cyber Defense Simulator",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

def show_attack_animation(target_host: str, port: int, success: bool):
    """Show animated stick figure attack visualization."""
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        # Create animation container
        animation_placeholder = st.empty()
        
        # Frame 1: Initial
        with animation_placeholder.container():
            st.markdown("""
            <div style='text-align: center; font-size: 20px; padding: 20px; border: 2px solid #ff6b6b; border-radius: 10px; background-color: #2a2a2a;'>
                <pre>
    🧑‍💻        🖥️
     \\  →  / [Target: """ + target_host + """]
              [Port: """ + str(port) + """]
                </pre>
            </div>
            """, unsafe_allow_html=True)
        time.sleep(0.3)
        
        # Frame 2: Attack executing
        with animation_placeholder.container():
            st.markdown("""
            <div style='text-align: center; font-size: 20px; padding: 20px; border: 2px solid #ff6b6b; border-radius: 10px; background-color: #2a2a2a;'>
                <pre>
    🧑‍💻        🖥️
       \\\\\\ ⚔️  /
         \\\\     / [Exploiting...]
                </pre>
            </div>
            """, unsafe_allow_html=True)
        time.sleep(0.3)
        
        # Frame 3: Impact
        with animation_placeholder.container():
            if success:
                st.markdown("""
                <div style='text-align: center; font-size: 20px; padding: 20px; border: 3px solid #ff0000; border-radius: 10px; background-color: #330000;'>
                    <pre>
    🧑‍💻        💥
       \\\\       /  
         \\\\ X  /   [SUCCESS!]
           
        🔓 SYSTEM COMPROMISED 🔓
                    </pre>
                </div>
                """, unsafe_allow_html=True)
                st.success("✅ Attack Successful! Host compromised.", icon="✅")
            else:
                st.markdown("""
                <div style='text-align: center; font-size: 20px; padding: 20px; border: 3px solid #00d4ff; border-radius: 10px; background-color: #001a33;'>
                    <pre>
    🧑‍💻   🛡️  🖥️
       \\   /   /  
         X    [BLOCKED!]
          
        🔒 ATTACK DEFENDED 🔒
                    </pre>
                </div>
                """, unsafe_allow_html=True)
                st.info("🛡️ Attack Blocked by Defense System!", icon="ℹ️")
        
        time.sleep(0.5)
        animation_placeholder.empty()

# Dark theme styling
st.markdown(
    """
    <style>
        .main {
            background-color: #0a0e27;
            color: #e0e0e0;
        }
        .stMetricValue {
            font-size: 2em;
            font-weight: bold;
        }
        .header-title {
            font-size: 2.5em;
            font-weight: bold;
            background: linear-gradient(90deg, #ff0000, #00d4ff);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 20px;
        }
        .red-team-box {
            background-color: #1a0000;
            border-left: 4px solid #ff0000;
            padding: 15px;
            border-radius: 5px;
            margin: 10px 0;
        }
        .blue-team-box {
            background-color: #000a1a;
            border-left: 4px solid #00d4ff;
            padding: 15px;
            border-radius: 5px;
            margin: 10px 0;
        }
        .alert-critical {
            background-color: #330000;
            border-left: 4px solid #ff0000;
            padding: 10px;
            border-radius: 3px;
            margin: 5px 0;
        }
        .alert-high {
            background-color: #332200;
            border-left: 4px solid #ffaa00;
            padding: 10px;
            border-radius: 3px;
            margin: 5px 0;
        }
        .host-healthy {
            color: #00ff00;
            font-weight: bold;
        }
        .host-compromised {
            color: #ff0000;
            font-weight: bold;
        }
    </style>
""",
    unsafe_allow_html=True,
)


def run_dashboard(network_sim, red_team, blue_team, intelligence_engine):
    """Main Streamlit dashboard function.
    
    Args:
        network_sim: NetworkSimulator instance
        red_team: RedTeamAgent instance
        blue_team: BlueTeamAgent instance
        intelligence_engine: IntelligenceEngine instance
    """

    # Sidebar
    st.sidebar.markdown("# ⚙️ Simulation Control")
    
    # Help/Guide Tab
    with st.sidebar.expander("📖 How to Use", expanded=False):
        st.markdown("""
### What's Happening?
This simulator shows a cyber battle between two autonomous teams:

**🔴 RED TEAM (Attackers)**
- Performs reconnaissance on the network
- Plans and executes attacks on vulnerable services
- Tries to compromise hosts and maintain access
- **Goal:** Maximize successful compromises

**🔵 BLUE TEAM (Defenders)**
- Monitors network activity for suspicious events
- Detects attack patterns and anomalies
- Blocks threats and responds to incidents
- **Goal:** Minimize compromises and defend the network

### How to Use
1. **Run Simulation Step** - Executes one time step (Red attacks, Blue defends)
2. **Run 10 Steps** - Runs 10 consecutive steps for faster simulation
3. **Reset Simulation** - Clears all data and starts fresh
4. **Speed Slider** - Adjusts simulation speed (visual only)

### Reading the Dashboard
- **Key Metrics** - Overall statistics and detection rates
- **Team Performance** - Detailed stats for each team
- **Recent Events** - Timeline of all network activity
- **Host Details** - Status of each network host
- **Raw Logs** - JSON event data for analysis

### Key Concepts
- **Vulnerability** - A weakness in a service that can be exploited
- **Compromise** - When an attacker gains control of a host
- **Detection** - When Blue Team identifies suspicious activity
- **Success Rate** - Percentage of Red Team attacks that succeeded
        """)

    simulation_speed = st.sidebar.slider(
        "Simulation Speed", min_value=0.5, max_value=2.0, value=1.0, step=0.1
    )

    # Button 1: Run Single Step
    if st.sidebar.button("🔄 Run Simulation Step", use_container_width=True, key="run_step_btn"):
        from app import run_simulation_step
        with st.spinner("⚔️ Running simulation step..."):
            run_simulation_step()
        st.rerun()

    # Button 2: Run 10 Steps
    if st.sidebar.button("⚡ Run 10 Steps", use_container_width=True, key="run_10_btn"):
        from app import run_simulation_step
        progress_bar = st.progress(0, text="🎬 Running 10 simulation steps...")
        status_placeholder = st.empty()
        
        for step_num in range(10):
            run_simulation_step()
            progress = (step_num + 1) / 10
            progress_bar.progress(progress, text=f"🎬 Running step {step_num + 1}/10...")
            
            with status_placeholder.container():
                curr_step = st.session_state.step_actions[-1] if st.session_state.step_actions else {}
                col1, col2 = st.columns(2)
                with col1:
                    if curr_step.get("red_attacks", 0) > 0:
                        st.markdown(f"🔴 Red: {curr_step['red_attacks']} attacks ({curr_step['red_successes']} hit)")
                with col2:
                    if curr_step.get("blue_defenses", 0) > 0:
                        st.markdown(f"🔵 Blue: {curr_step['blue_defenses']} defenses")
        
        progress_bar.empty()
        status_placeholder.empty()
        st.success("✅ Completed 10 simulation steps!")
        st.rerun()

    # Button 3: Reset Simulation
    if st.sidebar.button("🔴 Reset Simulation", use_container_width=True, key="reset_btn"):
        with st.spinner("🔄 Resetting simulation..."):
            import os
            import sqlite3
            from network.network_simulator import NetworkSimulator, Host, Service, ServiceType
            from red_team.red_team_agent import RedTeamAgent
            from blue_team.blue_team_agent import BlueTeamAgent
            from ai_engine.intelligence_engine import IntelligenceEngine
            
            # Delete database file completely
            db_path = "data/simulation.db"
            if os.path.exists(db_path):
                os.remove(db_path)
            
            # Create fresh instances
            st.session_state.network = NetworkSimulator()
            st.session_state.intelligence = IntelligenceEngine("data/simulation.db")
            st.session_state.red_team = RedTeamAgent(st.session_state.network)
            st.session_state.blue_team = BlueTeamAgent(st.session_state.network)
            st.session_state.sim_step = 0
            st.session_state.step_actions = []
            
            # Re-setup network hosts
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
        
        st.success("✅ Simulation reset successfully!")
        st.rerun()
    
    # Show live action status if just ran
    if hasattr(st.session_state, 'step_actions') and st.session_state.step_actions:
        latest_action = st.session_state.step_actions[-1]
        st.sidebar.markdown("### 🎬 Last Action")
        st.sidebar.markdown(f"**Step:** {latest_action['step']}")
        if latest_action["red_recon"]:
            st.sidebar.markdown("🔍 Red Team scanned network")
        if latest_action["red_attacks"] > 0:
            st.sidebar.markdown(f"🎯 {latest_action['red_attacks']} attacks launched")
            st.sidebar.markdown(f"✅ {latest_action['red_successes']} successful")
        if latest_action["blue_defenses"] > 0:
            st.sidebar.markdown(f"🛡️ {latest_action['blue_defenses']} defense actions")
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 📊 Data Display Options")
    show_raw_logs = st.sidebar.checkbox("Show Raw Event Logs", value=False)
    show_host_status = st.sidebar.checkbox("Show Host Details", value=False)
    event_limit = st.sidebar.slider("Events to Display", min_value=10, max_value=100, value=50)

    # Main content
    st.markdown("<div class='header-title'>🛡️ Autonomous Cyber Defense Simulator</div>", unsafe_allow_html=True)
    st.markdown("*Educational Platform for Red Team vs Blue Team Security Concepts*")

    # Get current metrics
    network_stats = network_sim.get_network_statistics()
    red_stats = intelligence_engine.get_red_team_statistics()
    blue_stats = intelligence_engine.get_blue_team_statistics()
    detection_rate = intelligence_engine.get_detection_rate()

    # Key Metrics Row with animations
    st.markdown("## 📈 Key Metrics")
    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        attacks = red_stats.get("total_attacks", 0)
        st.metric(
            "🎯 Total Attacks",
            attacks,
            delta=None,
            delta_color="inverse",
        )

    with col2:
        successful = red_stats.get("successful_attacks", 0)
        emoji = "✅" if successful > 0 else "⭕"
        st.metric(
            f"{emoji} Successful Attacks",
            successful,
            delta=None,
            delta_color="inverse",
        )

    with col3:
        alerts = blue_stats.get("total_defensive_actions", 0)
        emoji = "🚨" if alerts > 0 else "🟢"
        st.metric(
            f"{emoji} Alerts Raised",
            alerts,
            delta=None,
        )

    with col4:
        compromised = network_stats.get("compromised_hosts", 0)
        healthy = network_stats.get("healthy_hosts", 0)
        emoji = "🔴" if compromised > 0 else "🟢"
        st.metric(
            f"{emoji} Hosts Compromised",
            compromised,
            delta=healthy,
        )

    with col5:
        emoji = "🎯" if detection_rate > 50 else "⚠️"
        st.metric(
            f"{emoji} Detection Rate",
            f"{detection_rate:.1f}%",
            delta=None,
        )

    # Red Team vs Blue Team Overview with live status
    st.markdown("---")
    st.markdown("## ⚔️ Team Performance Overview")

    col_red, col_blue = st.columns(2)

    with col_red:
        st.markdown("<div class='red-team-box'>", unsafe_allow_html=True)
        st.markdown("### 🔴 RED TEAM (Offensive)")
        red_report = red_team.report_status()
        st.markdown(f"**Agent ID:** {red_report['agent_id']}")
        st.markdown(f"**Total Attacks:** {red_report['total_attacks']} 🎯")
        st.markdown(f"**Successful Attacks:** {red_report['successful_attacks']} ✅")
        if red_report['total_attacks'] > 0:
            sr = (red_report['successful_attacks'] / red_report['total_attacks']) * 100
            st.markdown(f"**Success Rate:** {sr:.1f}% {'🔥' if sr > 50 else '❄️'}")
        compromised = len(red_report['compromised_hosts'])
        st.markdown(f"**Hosts Compromised:** {compromised} {'🚩' if compromised > 0 else '✨'}")
        st.markdown("</div>", unsafe_allow_html=True)

    with col_blue:
        st.markdown("<div class='blue-team-box'>", unsafe_allow_html=True)
        st.markdown("### 🔵 BLUE TEAM (Defensive)")
        blue_report = blue_team.report_status()
        st.markdown(f"**Agent ID:** {blue_report['agent_id']}")
        st.markdown(f"**Alerts Raised:** {blue_report['alerts_raised']} 🚨")
        st.markdown(f"**Threats Blocked:** {blue_report['threats_blocked']} 🛡️")
        st.markdown(f"**IPs Blocked:** {blue_report['ips_blocked']} 🚫")
        
        # Dropdown for Blue Team defensive actions
        with st.expander("📋 View Defensive Actions", expanded=False):
            if blue_report['alerts_raised'] > 0:
                st.markdown(f"✅ Detected and alerted on {blue_report['alerts_raised']} suspicious events")
            if blue_report['threats_blocked'] > 0:
                st.markdown(f"🛡️ Successfully blocked {blue_report['threats_blocked']} threats")
            if blue_report['ips_blocked'] > 0:
                st.markdown(f"🚫 Blacklisted {blue_report['ips_blocked']} malicious IPs")
            if blue_report['alerts_raised'] == 0 and blue_report['threats_blocked'] == 0:
                st.markdown("⏳ No defensive actions recorded yet")
        
        st.markdown("</div>", unsafe_allow_html=True)

    # Animated Activity Log
    st.markdown("---")
    st.markdown("## 🎬 Live Activity Log")
    
    if hasattr(st.session_state, 'step_actions') and st.session_state.step_actions:
        # Show recent steps with animations
        with st.expander("📜 View Recent Steps", expanded=True):
            recent_steps = st.session_state.step_actions[-5:]  # Show last 5 steps
            for step_info in reversed(recent_steps):
                step_num = step_info['step']
                
                # Animated step container with pop-up style
                with st.container():
                    st.markdown(f"### 🔄 Step {step_num}")
                    
                    col1, col2 = st.columns(2)
                    
                    # Red Team Animation
                    with col1:
                        st.markdown("**🔴 RED TEAM ACTIONS:**")
                        if step_info["red_recon"]:
                            st.markdown("```\n🔍 [Scanning Network]\n🔍 [Probing Services]\n🔍 [Identifying Vulnerabilities]\n```")
                        if step_info["red_attacks"] > 0:
                            for attack_idx in range(step_info["red_attacks"]):
                                is_success = attack_idx < step_info["red_successes"]
                                # Show attack animation
                                with st.expander(f"⚔️ Attack #{attack_idx + 1} - {'✅ SUCCESS' if is_success else '❌ BLOCKED'}", expanded=False):
                                    if is_success:
                                        st.markdown("""
                                        <div style='text-align: center; padding: 20px; border: 3px solid #ff0000; border-radius: 10px; background-color: #330000;'>
                                            <pre style='font-size: 16px;'>
    🧑‍💻 ATTACKER        🖥️ TARGET
       \\\\                /
        \\\\  ⚔️  💥  /
         \\\\           /
           ✓ EXPLOITED!
           
        🔓 SYSTEM COMPROMISED 🔓
                                            </pre>
                                        </div>
                                        """, unsafe_allow_html=True)
                                        st.success("✅ Attack Successful!", icon="✅")
                                    else:
                                        st.markdown("""
                                        <div style='text-align: center; padding: 20px; border: 3px solid #00d4ff; border-radius: 10px; background-color: #001a33;'>
                                            <pre style='font-size: 16px;'>
    🧑‍💻 ATTACKER    🛡️ DEFENSE  🖥️ TARGET
       \\\\            |          /
        \\\\  ⚔️  ×  /
           \\\\______/
             BLOCKED!
             
        🔒 ATTACK PREVENTED 🔒
                                            </pre>
                                        </div>
                                        """, unsafe_allow_html=True)
                                        st.info("🛡️ Attack Blocked!", icon="ℹ️")
                        else:
                            st.info("⏸️  No attacks this step")
                    
                    # Blue Team Animation
                    with col2:
                        st.markdown("**🔵 BLUE TEAM ACTIONS:**")
                        if step_info["blue_defenses"] > 0:
                            st.markdown("```\n👁️  [Monitoring Network]\n📊 [Analyzing Events]\n🛡️  [Executing Defense]\n```")
                            st.success(f"✅ {step_info['blue_defenses']} defense action(s) taken!")
                        else:
                            st.info("⏸️  No active defenses this step")
                    
                    st.divider()
    else:
        st.info("⏳ No steps run yet. Click 'Run Simulation Step' to start!")

    # Event Timeline
    st.markdown("---")
    st.markdown("## 📋 Recent Events")

    events = network_sim.get_events(limit=event_limit)

    if events:
        # Create dataframe for display
        event_data = []
        for event in events:
            event_data.append({
                "Time": event.timestamp.strftime("%H:%M:%S"),
                "Team": event.team,
                "Type": event.event_type.value,
                "Host": event.target_host,
                "Port": event.target_port,
                "Success": "✅" if event.success else "❌",
                "Details": event.details[:60] + "..." if len(event.details) > 60 else event.details,
            })

        df_events = pd.DataFrame(event_data)

        # Color code the dataframe
        def color_events(row):
            if row["Team"] == "RED":
                return ["color: #ff6b6b"] * len(row)
            else:
                return ["color: #00d4ff"] * len(row)

        st.dataframe(
            df_events,
            use_container_width=True,
            hide_index=True,
        )
    else:
        st.info("No events yet. Run the simulation to generate events.")

    # Network Status
    if show_host_status:
        st.markdown("---")
        st.markdown("## 🖥️ Network Host Status")

        hosts = network_sim.get_all_hosts()
        for host in hosts:
            status = "🔴 COMPROMISED" if host.is_compromised else "🟢 HEALTHY"
            col1, col2, col3 = st.columns([2, 2, 2])

            with col1:
                st.markdown(f"**{host.name}** ({host.host_id})")

            with col2:
                st.markdown(status)

            with col3:
                st.markdown(f"Services: {len(host.services)}")

    # Raw Logs
    if show_raw_logs:
        st.markdown("---")
        st.markdown("## 📝 Raw Event Data")

        events = network_sim.get_events(limit=20)
        event_list = []
        for event in events:
            event_list.append({
                "event_id": event.event_id,
                "timestamp": event.timestamp.isoformat(),
                "type": event.event_type.value,
                "source": event.source_ip,
                "target": event.target_host,
                "port": event.target_port,
                "success": event.success,
                "team": event.team,
            })

        st.json(event_list)

    # Footer
    st.markdown("---")
    st.markdown(
        "*Cyber Defense Simulator - Educational Platform | All simulations are virtual and educational*"
    )


if __name__ == "__main__":
    st.error("This module should be run via the main simulation runner.")
