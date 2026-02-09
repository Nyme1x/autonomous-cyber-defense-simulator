"""
Intelligence Engine

Stores simulation data and implements learning logic for both teams.
Tracks metrics, patterns, and enables case adaptation.
"""

import sqlite3
from typing import List, Dict, Tuple
from datetime import datetime
import json
from pathlib import Path


class IntelligenceEngine:
    """Central intelligence system for the simulation.
    
    Responsibilities:
    - Store attack and defense events in database
    - Track success/failure patterns
    - Compute team metrics and statistics
    - Provide intelligence for team adaptation
    - Enable replay and analysis
    
    Uses SQLite for persistent storage of simulation data.
    """

    def __init__(self, db_path: str = "data/simulation.db"):
        """Initialize the intelligence engine.
        
        Args:
            db_path: Path to SQLite database file
        """
        self.db_path = db_path
        self.conn = None
        self.init_database()

    def init_database(self) -> None:
        """Initialize SQLite database with required tables."""
        Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)

        self.conn = sqlite3.connect(self.db_path, check_same_thread=False)
        cursor = self.conn.cursor()

        # Events table - all network events
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS events (
                event_id TEXT PRIMARY KEY,
                timestamp TEXT NOT NULL,
                event_type TEXT NOT NULL,
                source_ip TEXT NOT NULL,
                target_host TEXT NOT NULL,
                target_port INTEGER NOT NULL,
                success BOOLEAN NOT NULL,
                details TEXT NOT NULL,
                team TEXT NOT NULL
            )
        """
        )

        # Incidents table - detected threats
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS incidents (
                incident_id TEXT PRIMARY KEY,
                timestamp TEXT NOT NULL,
                threat_type TEXT NOT NULL,
                target_host TEXT NOT NULL,
                severity TEXT NOT NULL,
                detected BOOLEAN NOT NULL,
                response_taken TEXT
            )
        """
        )

        # Metrics table - periodic team performance snapshots
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS metrics (
                metric_id TEXT PRIMARY KEY,
                timestamp TEXT NOT NULL,
                red_team_attacks INTEGER,
                red_team_successful INTEGER,
                blue_team_alerts INTEGER,
                blue_team_blocks INTEGER,
                compromised_hosts INTEGER,
                network_status TEXT
            )
        """
        )

        # Learning table - rules and adaptations
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS learning (
                learning_id TEXT PRIMARY KEY,
                timestamp TEXT NOT NULL,
                team TEXT NOT NULL,
                pattern TEXT NOT NULL,
                confidence REAL NOT NULL,
                action_taken TEXT
            )
        """
        )

        self.conn.commit()

    def store_event(self, event: Dict) -> None:
        """Store a network event in the database.
        
        Args:
            event: Event dictionary from NetworkEvent.to_dict()
        """
        if not self.conn:
            return

        cursor = self.conn.cursor()
        cursor.execute(
            """
            INSERT INTO events 
            (event_id, timestamp, event_type, source_ip, target_host, 
             target_port, success, details, team)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
            (
                event["event_id"],
                event["timestamp"],
                event["event_type"],
                event["source_ip"],
                event["target_host"],
                event["target_port"],
                event["success"],
                event["details"],
                event["team"],
            ),
        )
        self.conn.commit()

    def store_incident(
        self,
        incident_id: str,
        timestamp: datetime,
        threat_type: str,
        target_host: str,
        severity: str,
        detected: bool,
        response: str = None,
    ) -> None:
        """Store a detected incident."""
        if not self.conn:
            return

        cursor = self.conn.cursor()
        cursor.execute(
            """
            INSERT INTO incidents 
            (incident_id, timestamp, threat_type, target_host, severity, detected, response_taken)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
            (
                incident_id,
                timestamp.isoformat(),
                threat_type,
                target_host,
                severity,
                detected,
                response,
            ),
        )
        self.conn.commit()

    def store_metrics(
        self,
        metric_id: str,
        timestamp: datetime,
        red_attacks: int,
        red_successful: int,
        blue_alerts: int,
        blue_blocks: int,
        compromised_hosts: int,
        network_status: str,
    ) -> None:
        """Store a metrics snapshot."""
        if not self.conn:
            return

        cursor = self.conn.cursor()
        cursor.execute(
            """
            INSERT INTO metrics 
            (metric_id, timestamp, red_team_attacks, red_team_successful,
             blue_team_alerts, blue_team_blocks, compromised_hosts, network_status)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
            (
                metric_id,
                timestamp.isoformat(),
                red_attacks,
                red_successful,
                blue_alerts,
                blue_blocks,
                compromised_hosts,
                network_status,
            ),
        )
        self.conn.commit()

    def get_red_team_statistics(self) -> Dict:
        """Get aggregated Red Team statistics."""
        if not self.conn:
            return {}

        cursor = self.conn.cursor()
        cursor.execute(
            """
            SELECT COUNT(*) as total, SUM(CASE WHEN success=1 THEN 1 ELSE 0 END) as successful
            FROM events WHERE team='RED'
        """
        )
        result = cursor.fetchone()

        if result:
            total, successful = result
            successful = successful or 0
            return {
                "total_attacks": total or 0,
                "successful_attacks": successful,
                "success_rate": (
                    (successful / total * 100) if total > 0 else 0
                ),
            }
        return {"total_attacks": 0, "successful_attacks": 0, "success_rate": 0}

    def get_blue_team_statistics(self) -> Dict:
        """Get aggregated Blue Team statistics."""
        if not self.conn:
            return {}

        cursor = self.conn.cursor()
        cursor.execute(
            """
            SELECT COUNT(*) as total FROM events WHERE team='BLUE'
        """
        )
        result = cursor.fetchone()

        if result:
            total = result[0]
            return {
                "total_defensive_actions": total or 0,
            }
        return {"total_defensive_actions": 0}

    def get_events_by_host(self, host_id: str, limit: int = 100) -> List[Dict]:
        """Get events for a specific host."""
        if not self.conn:
            return []

        cursor = self.conn.cursor()
        cursor.execute(
            """
            SELECT * FROM events WHERE target_host=? 
            ORDER BY timestamp DESC LIMIT ?
        """,
            (host_id, limit),
        )

        columns = [desc[0] for desc in cursor.description]
        return [dict(zip(columns, row)) for row in cursor.fetchall()]

    def get_recent_events(self, limit: int = 100) -> List[Dict]:
        """Get most recent events."""
        if not self.conn:
            return []

        cursor = self.conn.cursor()
        cursor.execute(
            """
            SELECT * FROM events 
            ORDER BY timestamp DESC LIMIT ?
        """,
            (limit,),
        )

        columns = [desc[0] for desc in cursor.description]
        return [dict(zip(columns, row)) for row in cursor.fetchall()]

    def get_detection_rate(self) -> float:
        """Calculate detection rate (% of Red attacks detected by Blue)."""
        if not self.conn:
            return 0.0

        cursor = self.conn.cursor()
        cursor.execute(
            """
            SELECT COUNT(*) FROM events WHERE team='RED' AND success=1
        """
        )
        red_successful = cursor.fetchone()[0] or 0

        cursor.execute(
            """
            SELECT COUNT(*) FROM incidents WHERE detected=1
        """
        )
        detected = cursor.fetchone()[0] or 0

        if red_successful == 0:
            return 0.0

        return (detected / red_successful) * 100

    def get_attack_timeline(self) -> List[Dict]:
        """Get timeline data for visualization."""
        if not self.conn:
            return []

        cursor = self.conn.cursor()
        cursor.execute(
            """
            SELECT timestamp, team, COUNT(*) as count, 
                   SUM(CASE WHEN success=1 THEN 1 ELSE 0 END) as successful
            FROM events
            GROUP BY timestamp, team
            ORDER BY timestamp ASC
        """
        )

        columns = [desc[0] for desc in cursor.description]
        return [dict(zip(columns, row)) for row in cursor.fetchall()]

    def export_simulation_data(self) -> Dict:
        """Export complete simulation data."""
        return {
            "red_team_stats": self.get_red_team_statistics(),
            "blue_team_stats": self.get_blue_team_statistics(),
            "detection_rate": self.get_detection_rate(),
            "recent_events": self.get_recent_events(50),
            "attack_timeline": self.get_attack_timeline(),
        }

    def close(self) -> None:
        """Close database connection."""
        if self.conn:
            self.conn.close()

    def reset(self) -> None:
        """Clear all data from database."""
        if not self.conn:
            return

        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM events")
        cursor.execute("DELETE FROM incidents")
        cursor.execute("DELETE FROM metrics")
        cursor.execute("DELETE FROM learning")
        self.conn.commit()
