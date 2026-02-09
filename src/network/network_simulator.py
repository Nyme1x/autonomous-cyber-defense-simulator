"""
Network Simulator - Core Network Environment

This module implements a simplified simulated network environment with hosts,
services, and traffic events. It manages the network state and facilitates
interaction between Red and Blue Teams.

Educational Purpose: Demonstrates network architecture, service management,
and event-driven security monitoring concepts.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Set, Tuple
from enum import Enum
import time
from datetime import datetime


class ServiceType(Enum):
    """Enumeration of simulated service types."""
    HTTP = "http"
    HTTPS = "https"
    SSH = "ssh"
    FTP = "ftp"
    DNS = "dns"
    SMTP = "smtp"
    DATABASE = "database"
    RDP = "rdp"


class EventType(Enum):
    """Enumeration of network event types."""
    PORT_SCAN = "port_scan"
    SERVICE_PROBE = "service_probe"
    BRUTE_FORCE_ATTEMPT = "brute_force_attempt"
    UNAUTHORIZED_ACCESS = "unauthorized_access"
    DATA_EXFILTRATION = "data_exfiltration"
    PORT_CLOSED = "port_closed"
    ACCESS_ALLOWED = "access_allowed"
    ALERT_RAISED = "alert_raised"
    IP_BLOCKED = "ip_blocked"


@dataclass
class Service:
    """Represents a network service on a host.
    
    Attributes:
        name: Service identifier
        service_type: Type of service (e.g., HTTP, SSH)
        port: Port number the service runs on
        is_vulnerable: Whether the service can be compromised
        is_exposed: Whether the service is accessible
    """
    name: str
    service_type: ServiceType
    port: int
    is_vulnerable: bool = False
    is_exposed: bool = True
    version: str = "1.0"

    def __repr__(self) -> str:
        return f"Service({self.name}, {self.service_type.value}, port {self.port})"


@dataclass
class Host:
    """Represents a network host (computer/server).
    
    Attributes:
        host_id: Unique identifier for the host
        name: Human-readable host name
        services: Dictionary of services running on this host
        is_compromised: Whether the host has been compromised by Red Team
        is_protected: Whether the host has active Blue Team protection
        blocked_ips: Set of IPs currently blocked from accessing this host
    """
    host_id: str
    name: str
    services: Dict[str, Service] = field(default_factory=dict)
    is_compromised: bool = False
    is_protected: bool = True
    blocked_ips: Set[str] = field(default_factory=set)
    failed_login_attempts: int = 0

    def add_service(self, service: Service) -> None:
        """Add a service to this host."""
        self.services[service.name] = service

    def remove_service(self, service_name: str) -> None:
        """Remove a service from this host."""
        if service_name in self.services:
            del self.services[service_name]

    def add_blocked_ip(self, ip_address: str) -> None:
        """Block an IP address from accessing this host."""
        self.blocked_ips.add(ip_address)

    def is_ip_blocked(self, ip_address: str) -> bool:
        """Check if an IP is blocked."""
        return ip_address in self.blocked_ips

    def __repr__(self) -> str:
        return f"Host({self.host_id}, {self.name})"


@dataclass
class NetworkEvent:
    """Represents a network security event.
    
    Attributes:
        event_id: Unique event identifier
        timestamp: When the event occurred
        event_type: Type of event
        source_ip: Source of the event (attacker/scanner IP)
        target_host: Target host ID
        target_port: Target port
        success: Whether the event was successful
        details: Additional event details
        team: Which team generated the event ('RED' or 'BLUE')
    """
    event_id: str
    timestamp: datetime
    event_type: EventType
    source_ip: str
    target_host: str
    target_port: int
    success: bool
    details: str
    team: str = "RED"

    def to_dict(self) -> Dict:
        """Convert event to dictionary for database storage."""
        return {
            "event_id": self.event_id,
            "timestamp": self.timestamp.isoformat(),
            "event_type": self.event_type.value,
            "source_ip": self.source_ip,
            "target_host": self.target_host,
            "target_port": self.target_port,
            "success": self.success,
            "details": self.details,
            "team": self.team,
        }


class NetworkSimulator:
    """Main network simulation engine.
    
    Manages the simulated network environment, including:
    - Host and service inventory
    - Network events
    - State transitions
    - Event logging and retrieval
    
    This is purely for educational simulation - no real network traffic.
    """

    def __init__(self):
        """Initialize the network simulator."""
        self.hosts: Dict[str, Host] = {}
        self.events: List[NetworkEvent] = []
        self.event_counter: int = 0
        self.current_time: datetime = datetime.now()
        self.time_multiplier: float = 1.0  # For accelerating simulation

    def add_host(self, host: Host) -> None:
        """Add a host to the network."""
        self.hosts[host.host_id] = host

    def get_host(self, host_id: str) -> Host:
        """Retrieve a host by ID."""
        return self.hosts.get(host_id)

    def get_all_hosts(self) -> List[Host]:
        """Get all hosts in the network."""
        return list(self.hosts.values())

    def log_event(
        self,
        event_type: EventType,
        source_ip: str,
        target_host: str,
        target_port: int,
        success: bool,
        details: str,
        team: str = "RED",
    ) -> NetworkEvent:
        """Log a network event.
        
        Args:
            event_type: Type of event
            source_ip: Source IP address
            target_host: Target host ID
            target_port: Target port
            success: Whether the event succeeded
            details: Event details
            team: Team that triggered the event
            
        Returns:
            The created NetworkEvent
        """
        self.event_counter += 1
        event = NetworkEvent(
            event_id=f"evt_{self.event_counter:06d}",
            timestamp=self.current_time,
            event_type=event_type,
            source_ip=source_ip,
            target_host=target_host,
            target_port=target_port,
            success=success,
            details=details,
            team=team,
        )
        self.events.append(event)
        return event

    def get_events(
        self, team: str = None, host_id: str = None, limit: int = None
    ) -> List[NetworkEvent]:
        """Retrieve events with optional filtering.
        
        Args:
            team: Filter by team ('RED', 'BLUE', or None for all)
            host_id: Filter by target host
            limit: Maximum number of events to return
            
        Returns:
            List of matching events
        """
        filtered = self.events
        if team:
            filtered = [e for e in filtered if e.team == team]
        if host_id:
            filtered = [e for e in filtered if e.target_host == host_id]

        if limit:
            return filtered[-limit:]
        return filtered

    def advance_time(self, seconds: int) -> None:
        """Advance simulation time by given seconds."""
        from datetime import timedelta

        self.current_time += timedelta(seconds=seconds)

    def get_network_statistics(self) -> Dict:
        """Get overview statistics of network state."""
        total_hosts = len(self.hosts)
        compromised_hosts = sum(1 for h in self.hosts.values() if h.is_compromised)
        total_services = sum(len(h.services) for h in self.hosts.values())
        red_events = len([e for e in self.events if e.team == "RED"])
        blue_events = len([e for e in self.events if e.team == "BLUE"])

        return {
            "total_hosts": total_hosts,
            "compromised_hosts": compromised_hosts,
            "healthy_hosts": total_hosts - compromised_hosts,
            "total_services": total_services,
            "red_team_events": red_events,
            "blue_team_events": blue_events,
            "total_events": len(self.events),
        }

    def reset(self) -> None:
        """Reset the network simulation."""
        self.hosts.clear()
        self.events.clear()
        self.event_counter = 0
