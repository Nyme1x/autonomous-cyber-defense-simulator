"""
Detection Rules for Blue Team

Implements rule-based detection of simulated attacks and anomalies.
Educational demonstration of security monitoring and alerting.
"""

from dataclasses import dataclass
from typing import Callable, List
from enum import Enum


class AlertSeverity(Enum):
    """Severity levels for security alerts."""
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"


@dataclass
class DetectionRule:
    """Represents a detection/monitoring rule.
    
    Attributes:
        rule_id: Unique identifier
        name: Human-readable name
        description: What the rule detects
        severity: Alert severity level
        threshold: Trigger threshold
        time_window: Time window for detection (seconds)
    """
    rule_id: str
    name: str
    description: str
    severity: AlertSeverity
    threshold: int
    time_window: int = 300  # Default 5 minutes


class DetectionEngine:
    """Analyzes network events for threats.
    
    Implements detection logic including:
    - Brute force detection (multiple failed attempts)
    - Port scan detection (rapid port access)
    - Unusual traffic patterns
    - Data exfiltration detection
    """

    def __init__(self):
        """Initialize detection engine."""
        self.rules = self._init_detection_rules()
        self.alerts: List[dict] = []

    def _init_detection_rules(self) -> List[DetectionRule]:
        """Initialize default detection rules."""
        return [
            DetectionRule(
                rule_id="rule_001",
                name="Brute Force Attack Detection",
                description="Detects multiple failed login attempts",
                severity=AlertSeverity.HIGH,
                threshold=5,
                time_window=300,
            ),
            DetectionRule(
                rule_id="rule_002",
                name="Port Scan Detection",
                description="Detects rapid port access patterns",
                severity=AlertSeverity.MEDIUM,
                threshold=10,
                time_window=60,
            ),
            DetectionRule(
                rule_id="rule_003",
                name="Unauthorized Access Attempt",
                description="Detects successful compromise attempts",
                severity=AlertSeverity.CRITICAL,
                threshold=1,
                time_window=300,
            ),
            DetectionRule(
                rule_id="rule_004",
                name="Data Exfiltration",
                description="Detects unusual data transfer patterns",
                severity=AlertSeverity.CRITICAL,
                threshold=1,
                time_window=300,
            ),
        ]

    def check_brute_force(self, events: List, host_id: str, time_window: int = 300) -> bool:
        """Check for brute force attack patterns.
        
        Args:
            events: List of network events
            host_id: Target host to check
            time_window: Time period to check in seconds
            
        Returns:
            True if brute force detected
        """
        from datetime import timedelta

        failed_attempts = 0
        reference_time = None

        recent_events = [
            e for e in events if e.target_host == host_id and not e.success
        ]

        for event in recent_events:
            if reference_time is None:
                reference_time = event.timestamp
                failed_attempts = 1
            elif (event.timestamp - reference_time).total_seconds() <= time_window:
                failed_attempts += 1
            else:
                reference_time = event.timestamp
                failed_attempts = 1

            if failed_attempts >= 5:
                return True

        return False

    def check_port_scan(self, events: List, host_id: str, time_window: int = 60) -> bool:
        """Check for port scan patterns.
        
        Args:
            events: List of network events
            host_id: Target host to check
            time_window: Time period to check in seconds
            
        Returns:
            True if port scan detected
        """
        from network.network_simulator import EventType
        from datetime import timedelta

        scan_events = [
            e
            for e in events
            if e.target_host == host_id and e.event_type == EventType.PORT_SCAN
        ]

        if not scan_events:
            return False

        # Check if multiple port accesses in short time from same source
        source_ips = {}
        for event in scan_events[-10:]:  # Check last 10 events
            if event.source_ip not in source_ips:
                source_ips[event.source_ip] = []
            source_ips[event.source_ip].append(event)

        for ip, ip_events in source_ips.items():
            if len(ip_events) >= 8:
                time_span = (ip_events[-1].timestamp - ip_events[0].timestamp).total_seconds()
                if time_span <= time_window:
                    return True

        return False

    def check_data_exfiltration(self, events: List, host_id: str) -> bool:
        """Check for data exfiltration attempts.
        
        Args:
            events: List of network events
            host_id: Target host to check
            
        Returns:
            True if exfiltration detected
        """
        from network.network_simulator import EventType

        exfil_events = [
            e
            for e in events
            if e.target_host == host_id and e.event_type == EventType.DATA_EXFILTRATION
        ]

        return len(exfil_events) > 0

    def analyze_events(self, events: List) -> List[dict]:
        """Analyze events and generate alerts.
        
        Args:
            events: List of network events to analyze
            
        Returns:
            List of detected threats
        """
        threats = []

        # Check all hosts
        unique_hosts = set(e.target_host for e in events)

        for host_id in unique_hosts:
            if self.check_brute_force(events, host_id):
                threats.append(
                    {
                        "severity": AlertSeverity.HIGH,
                        "type": "Brute Force Attack",
                        "target": host_id,
                        "description": f"Multiple failed login attempts detected on {host_id}",
                    }
                )

            if self.check_port_scan(events, host_id):
                threats.append(
                    {
                        "severity": AlertSeverity.MEDIUM,
                        "type": "Port Scan",
                        "target": host_id,
                        "description": f"Suspicious port scanning detected on {host_id}",
                    }
                )

            if self.check_data_exfiltration(events, host_id):
                threats.append(
                    {
                        "severity": AlertSeverity.CRITICAL,
                        "type": "Data Exfiltration",
                        "target": host_id,
                        "description": f"Data exfiltration attempt detected from {host_id}",
                    }
                )

        return threats
