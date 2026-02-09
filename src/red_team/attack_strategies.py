"""
Attack Strategies for Red Team

Implements rule-based attack strategies for educational simulation.
All attacks are simulated and no real network access occurs.
"""

from enum import Enum
from dataclasses import dataclass
from typing import List


class AttackStrategy(Enum):
    """Enumeration of attack strategies."""
    RECONNAISSANCE = "reconnaissance"  # Port scanning, service probing
    BRUTE_FORCE = "brute_force"  # Password guessing
    EXPLOIT = "exploit"  # Target known vulnerabilities
    DATA_EXFILTRATION = "data_exfiltration"  # Extract data from compromised host
    LATERAL_MOVEMENT = "lateral_movement"  # Move through network


@dataclass
class AttackChain:
    """Represents a sequence of attack steps."""
    strategy: AttackStrategy
    target_host: str
    target_port: int
    difficulty: int  # 1-10, how hard to succeed
    success_probability: float  # Base probability of success
    description: str

    def __repr__(self) -> str:
        return f"AttackChain({self.strategy.value} on {self.target_host}:{self.target_port})"


class AttackPlanner:
    """Plans attack sequences based on reconnaissance and learning."""

    def __init__(self):
        """Initialize the attack planner."""
        self.discovered_hosts: List[str] = []
        self.discovered_services: dict = {}

    def add_discovered_host(self, host_id: str) -> None:
        """Record a discovered host."""
        if host_id not in self.discovered_hosts:
            self.discovered_hosts.append(host_id)

    def add_discovered_service(self, host_id: str, port: int, service_type: str) -> None:
        """Record a discovered service."""
        if host_id not in self.discovered_services:
            self.discovered_services[host_id] = []
        self.discovered_services[host_id].append({"port": port, "type": service_type})

    def plan_next_attack(self) -> AttackChain:
        """Generate next attack based on reconnaissance data."""
        # Simple rule-based planning
        if not self.discovered_hosts:
            return None

        target_host = self.discovered_hosts[0]
        services = self.discovered_services.get(target_host, [])

        if services:
            service = services[0]
            return AttackChain(
                strategy=AttackStrategy.BRUTE_FORCE,
                target_host=target_host,
                target_port=service["port"],
                difficulty=5,
                success_probability=0.3,
                description=f"Brute force attack on {service['type']}",
            )

        return None
