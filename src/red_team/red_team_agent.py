"""
Red Team Agent

Autonomous agent that executes offensive operations against the network.
Purely educational - no real attacks or exploits.
"""

import random
from typing import List, Optional
from datetime import datetime

from network.network_simulator import (
    NetworkSimulator,
    EventType,
    Host,
)
from red_team.attack_strategies import AttackStrategy, AttackChain, AttackPlanner


class RedTeamAgent:
    """Autonomous Red Team agent that plans and executes attacks.
    
    This agent:
    - Performs reconnaissance on the network
    - Plans attack chains based on discovered information
    - Executes attacks and learns from outcomes
    - Adapts strategies based on Blue Team responses
    
    All operations are simulated and educational.
    """

    def __init__(self, network_simulator: NetworkSimulator, agent_id: str = "RT_001"):
        """Initialize the Red Team agent.
        
        Args:
            network_simulator: The network simulation environment
            agent_id: Unique identifier for this agent
        """
        self.network = network_simulator
        self.agent_id = agent_id
        self.attack_count = 0
        self.successful_attacks = 0
        self.compromised_hosts: List[str] = []
        self.planner = AttackPlanner()
        self.blocked_ips: set = set()  # IPs this agent has been using
        self.fake_source_ips: List[str] = self._generate_fake_ips(5)
        self.current_ip_index = 0

    def _generate_fake_ips(self, count: int) -> List[str]:
        """Generate fake source IP addresses for attack simulation."""
        return [f"192.168.{random.randint(1,255)}.{random.randint(1,255)}" for _ in range(count)]

    def _get_source_ip(self) -> str:
        """Get a source IP, rotating through fake IPs."""
        ip = self.fake_source_ips[self.current_ip_index]
        self.current_ip_index = (self.current_ip_index + 1) % len(self.fake_source_ips)
        return ip

    def perform_reconnaissance(self) -> None:
        """Scan the network for hosts and services.
        
        This is simulated port scanning and service discovery.
        """
        source_ip = self._get_source_ip()

        for host in self.network.get_all_hosts():
            if host.host_id in self.planner.discovered_hosts:
                continue

            # Simulate port scanning
            details = f"Port scan against {host.name}"
            self.network.log_event(
                event_type=EventType.PORT_SCAN,
                source_ip=source_ip,
                target_host=host.host_id,
                target_port=0,
                success=True,
                details=details,
                team="RED",
            )

            self.planner.add_discovered_host(host.host_id)

            # Discover services
            for service_name, service in host.services.items():
                if not host.is_ip_blocked(source_ip):
                    self.planner.add_discovered_service(
                        host.host_id, service.port, service.service_type.value
                    )

    def plan_attacks(self) -> List[AttackChain]:
        """Plan attack sequence based on reconnaissance."""
        attack_plans = []

        # Strategy 1: Brute force on discovered SSH
        for host_id in self.planner.discovered_hosts:
            host = self.network.get_host(host_id)
            if host and not host.is_compromised:
                services = self.planner.discovered_services.get(host_id, [])
                for service in services:
                    if service["type"] == "ssh" and random.random() < 0.7:
                        attack = AttackChain(
                            strategy=AttackStrategy.BRUTE_FORCE,
                            target_host=host_id,
                            target_port=service["port"],
                            difficulty=6,
                            success_probability=0.25,
                            description=f"SSH brute force on {host.name}",
                        )
                        attack_plans.append(attack)
                    elif service["type"] == "http" and random.random() < 0.5:
                        attack = AttackChain(
                            strategy=AttackStrategy.EXPLOIT,
                            target_host=host_id,
                            target_port=service["port"],
                            difficulty=5,
                            success_probability=0.3,
                            description=f"Web service exploitation on {host.name}",
                        )
                        attack_plans.append(attack)

        return attack_plans

    def execute_attack(self, attack: AttackChain) -> bool:
        """Execute a planned attack.
        
        Args:
            attack: The attack chain to execute
            
        Returns:
            Whether the attack was successful
        """
        source_ip = self._get_source_ip()
        host = self.network.get_host(attack.target_host)

        if not host:
            return False

        # Check if IP is blocked
        if host.is_ip_blocked(source_ip):
            self.network.log_event(
                event_type=attack.strategy == AttackStrategy.BRUTE_FORCE
                and EventType.BRUTE_FORCE_ATTEMPT
                or EventType.SERVICE_PROBE,
                source_ip=source_ip,
                target_host=attack.target_host,
                target_port=attack.target_port,
                success=False,
                details=f"Attack blocked (IP blocked): {attack.description}",
                team="RED",
            )
            return False

        self.attack_count += 1

        # Roll for success based on difficulty and probability
        base_success_chance = attack.success_probability
        # Reduce success chance if Blue Team has been active
        blue_events = len(self.network.get_events(team="BLUE", host_id=attack.target_host))
        effectiveness = max(0.05, base_success_chance - (blue_events * 0.05))

        success = random.random() < effectiveness

        event_type = (
            EventType.BRUTE_FORCE_ATTEMPT
            if attack.strategy == AttackStrategy.BRUTE_FORCE
            else EventType.SERVICE_PROBE
        )

        if success:
            event_type = EventType.UNAUTHORIZED_ACCESS
            self.successful_attacks += 1
            if attack.target_host not in self.compromised_hosts:
                self.compromised_hosts.append(attack.target_host)
            host.is_compromised = True

            details = f"SUCCESS: {attack.description}"
        else:
            host.failed_login_attempts += 1
            details = f"FAILED: {attack.description}"

        self.network.log_event(
            event_type=event_type,
            source_ip=source_ip,
            target_host=attack.target_host,
            target_port=attack.target_port,
            success=success,
            details=details,
            team="RED",
        )

        return success

    def report_status(self) -> dict:
        """Return status report for this Red Team agent."""
        return {
            "agent_id": self.agent_id,
            "total_attacks": self.attack_count,
            "successful_attacks": self.successful_attacks,
            "success_rate": (
                self.successful_attacks / self.attack_count
                if self.attack_count > 0
                else 0
            ),
            "hosts_compromised": len(self.compromised_hosts),
            "compromised_hosts": self.compromised_hosts,
        }
