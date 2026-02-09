"""
Blue Team Agent

Autonomous defensive agent that monitors, detects, and responds to threats.
Purely educational - demonstrates security monitoring and response concepts.
"""

from typing import List, Dict, Set
from datetime import datetime
import random

from network.network_simulator import (
    NetworkSimulator,
    EventType,
)
from blue_team.detection_rules import DetectionEngine, AlertSeverity


class BlueTeamAgent:
    """Autonomous Blue Team agent for defense and incident response.
    
    This agent:
    - Monitors network events
    - Detects attacks using rule-based detection
    - Responds to threats automatically
    - Learns from past incidents
    - Adapts detection rules based on Red Team activity
    
    All operations are simulated and educational.
    """

    def __init__(self, network_simulator: NetworkSimulator, agent_id: str = "BT_001"):
        """Initialize the Blue Team agent.
        
        Args:
            network_simulator: The network simulation environment
            agent_id: Unique identifier for this agent
        """
        self.network = network_simulator
        self.agent_id = agent_id
        self.detection_engine = DetectionEngine()
        self.alerts_raised = 0
        self.threats_blocked = 0
        self.ips_blocked: Set[str] = set()
        self.ports_closed: Dict[str, int] = {}
        self.incidents_log: List[Dict] = []
        self.response_actions = []

    def monitor_network(self) -> List[Dict]:
        """Analyze network events and detect threats.
        
        Returns:
            List of detected threats
        """
        events = self.network.get_events()
        threats = self.detection_engine.analyze_events(events)
        
        # Also check for compromised hosts - a strong indicator of successful attacks
        for host in self.network.get_all_hosts():
            if host.is_compromised and host.host_id not in self.detection_log:
                # Found a compromised host - generate an alert
                threats.append({
                    "type": "Host Compromise Detected",
                    "target": host.host_id,
                    "severity": "CRITICAL",
                    "details": f"Host {host.name} has been compromised"
                })
                self.detection_log.add(host.host_id)
                self.alerts_raised += 1
        
        return threats

    def respond_to_threat(self, threat: Dict) -> None:
        """Execute defensive response to a detected threat.
        
        Args:
            threat: The threat to respond to
        """
        target_host = threat["target"]
        host = self.network.get_host(target_host)

        if not host:
            return

        self.incidents_log.append(
            {
                "timestamp": self.network.current_time,
                "threat_type": threat["type"],
                "target": target_host,
                "severity": threat["severity"],
                "action_taken": "Response initiated",
            }
        )

        # Response 1: Block attacking IPs
        if threat["type"] == "Brute Force Attack":
            # Block the source of the attack
            events = self.network.get_events(host_id=target_host)
            attacking_ips = set()

            for event in events[-50:]:  # Check recent events
                if not event.success:
                    attacking_ips.add(event.source_ip)

            for ip in attacking_ips:
                if ip not in self.ips_blocked:
                    host.add_blocked_ip(ip)
                    self.ips_blocked.add(ip)
                    self.network.log_event(
                        event_type=EventType.IP_BLOCKED,
                        source_ip=ip,
                        target_host=target_host,
                        target_port=22,
                        success=True,
                        details=f"Blocked IP {ip} due to brute force attack",
                        team="BLUE",
                    )
                    self.threats_blocked += 1
                    self.response_actions.append(
                        f"Blocked IP {ip} on {target_host}"
                    )

        # Response 2: Close vulnerable ports
        elif threat["type"] == "Port Scan":
            # Close some exposed services
            if host.services:
                service_to_close = random.choice(list(host.services.values()))
                service_to_close.is_exposed = False
                self.network.log_event(
                    event_type=EventType.PORT_CLOSED,
                    source_ip="defensive_measure",
                    target_host=target_host,
                    target_port=service_to_close.port,
                    success=True,
                    details=f"Closed port {service_to_close.port} to prevent scanning",
                    team="BLUE",
                )
                self.threats_blocked += 1
                self.response_actions.append(
                    f"Closed port {service_to_close.port} on {target_host}"
                )

        # Response 3: Raise alert and increase monitoring
        self.alerts_raised += 1
        self.network.log_event(
            event_type=EventType.ALERT_RAISED,
            source_ip="blue_team",
            target_host=target_host,
            target_port=0,
            success=True,
            details=f"Alert: {threat['description']}",
            team="BLUE",
        )

    def execute_defense_cycle(self) -> Dict:
        """Execute one complete defense cycle.
        
        Returns:
            Summary of defensive actions taken
        """
        threats = self.monitor_network()

        actions_taken = 0
        for threat in threats:
            self.respond_to_threat(threat)
            actions_taken += 1

        return {
            "threats_detected": len(threats),
            "actions_taken": actions_taken,
            "ips_blocked": len(self.ips_blocked),
            "alerts_raised": self.alerts_raised,
        }

    def learn_and_adapt(self) -> None:
        """Adapt detection rules based on recent attack patterns.
        
        This implements simple rule adaptation logic.
        """
        events = self.network.get_events()

        # Analyze attack frequency
        red_events = [e for e in events if e.team == "RED"]

        if len(red_events) > 100:
            # Many recent attacks - tighten detection thresholds
            for rule in self.detection_engine.rules:
                if rule.threshold > 2:
                    rule.threshold = max(2, rule.threshold - 1)

        elif len(red_events) < 10:
            # Few recent attacks - relax detection thresholds
            for rule in self.detection_engine.rules:
                rule.threshold = min(10, rule.threshold + 1)

    def report_status(self) -> dict:
        """Return status report for this Blue Team agent."""
        return {
            "agent_id": self.agent_id,
            "alerts_raised": self.alerts_raised,
            "threats_blocked": self.threats_blocked,
            "ips_blocked": len(self.ips_blocked),
            "blocked_ips": list(self.ips_blocked)[:5],  # Sample of blocked IPs
            "response_actions_log": self.response_actions[-10:],  # Last 10 actions
        }
