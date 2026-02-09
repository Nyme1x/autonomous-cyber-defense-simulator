"""
Matplotlib-based Visualization

Static visualization components for the cyber defense simulator.
Generates charts for analysis and reporting.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
from typing import List, Dict
from datetime import datetime
import numpy as np


class SimulationVisualizer:
    """Generates visualization charts for simulation analysis."""

    def __init__(self, figsize: tuple = (14, 10)):
        """Initialize visualizer.
        
        Args:
            figsize: Default figure size for charts
        """
        self.figsize = figsize
        self.style = "dark_background"

    def plot_attack_timeline(
        self, events: List[Dict], save_path: str = None
    ) -> None:
        """Plot attack and defense events over time.
        
        Args:
            events: List of network events
            save_path: Path to save the figure
        """
        plt.style.use(self.style)
        fig, ax = plt.subplots(figsize=self.figsize)

        red_times = []
        blue_times = []

        for event in events:
            if isinstance(event.get("timestamp"), str):
                try:
                    t = datetime.fromisoformat(event["timestamp"])
                except:
                    continue
            else:
                t = event.get("timestamp")

            if event.get("team") == "RED":
                red_times.append(t)
            elif event.get("team") == "BLUE":
                blue_times.append(t)

        # Create timeline
        if red_times:
            red_y = [1] * len(red_times)
            ax.scatter(
                red_times,
                red_y,
                c="red",
                s=100,
                alpha=0.7,
                label="Red Team Attack",
                marker="X",
            )

        if blue_times:
            blue_y = [2] * len(blue_times)
            ax.scatter(
                blue_times,
                blue_y,
                c="cyan",
                s=100,
                alpha=0.7,
                label="Blue Team Defense",
                marker="o",
            )

        ax.set_ylim(0.5, 2.5)
        ax.set_yticks([1, 2])
        ax.set_yticklabels(["Red Team", "Blue Team"])
        ax.set_xlabel("Time", fontsize=12)
        ax.set_title("Attack and Defense Timeline", fontsize=14, fontweight="bold")
        ax.legend(loc="upper right")
        ax.grid(True, alpha=0.2)

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=150, facecolor="inherit")
        else:
            plt.show()

        plt.close()

    def plot_team_scores(self, red_stats: Dict, blue_stats: Dict, save_path: str = None) -> None:
        """Plot Red Team vs Blue Team performance.
        
        Args:
            red_stats: Red team statistics
            blue_stats: Blue team statistics
            save_path: Path to save the figure
        """
        plt.style.use(self.style)
        fig, axes = plt.subplots(1, 2, figsize=self.figsize)

        # Red Team Stats
        red_data = [
            red_stats.get("total_attacks", 0),
            red_stats.get("successful_attacks", 0),
        ]
        red_labels = ["Total Attacks", "Successful"]
        colors_red = ["#ff6b6b", "#ff0000"]

        axes[0].bar(red_labels, red_data, color=colors_red, alpha=0.8, edgecolor="white", linewidth=2)
        axes[0].set_title("Red Team Performance", fontsize=12, fontweight="bold")
        axes[0].set_ylabel("Count", fontsize=10)
        axes[0].grid(True, alpha=0.2, axis="y")

        # Add value labels on bars
        for i, v in enumerate(red_data):
            axes[0].text(i, v + 1, str(v), ha="center", va="bottom", fontweight="bold")

        # Blue Team Stats
        blue_data = [
            blue_stats.get("alerts_raised", 0),
            blue_stats.get("threats_blocked", 0),
        ]
        blue_labels = ["Alerts Raised", "Threats Blocked"]
        colors_blue = ["#00d4ff", "#0099cc"]

        axes[1].bar(blue_labels, blue_data, color=colors_blue, alpha=0.8, edgecolor="white", linewidth=2)
        axes[1].set_title("Blue Team Performance", fontsize=12, fontweight="bold")
        axes[1].set_ylabel("Count", fontsize=10)
        axes[1].grid(True, alpha=0.2, axis="y")

        # Add value labels on bars
        for i, v in enumerate(blue_data):
            axes[1].text(i, v + 1, str(v), ha="center", va="bottom", fontweight="bold")

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=150, facecolor="inherit")
        else:
            plt.show()

        plt.close()

    def plot_success_rates(self, red_stats: Dict, save_path: str = None) -> None:
        """Plot Red Team success rate.
        
        Args:
            red_stats: Red team statistics
            save_path: Path to save the figure
        """
        plt.style.use(self.style)
        fig, ax = plt.subplots(figsize=(8, 6))

        success_rate = red_stats.get("success_rate", 0)
        failure_rate = 100 - success_rate

        sizes = [success_rate, failure_rate]
        labels = [
            f"Successful Attacks\n{success_rate:.1f}%",
            f"Failed Attacks\n{failure_rate:.1f}%",
        ]
        colors = ["#ff0000", "#333333"]
        explode = (0.05, 0)

        ax.pie(
            sizes,
            explode=explode,
            labels=labels,
            colors=colors,
            autopct="%1.1f%%",
            shadow=True,
            startangle=90,
            textprops={"fontsize": 11, "weight": "bold"},
        )

        ax.set_title("Red Team Attack Success Rate", fontsize=14, fontweight="bold")

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=150, facecolor="inherit")
        else:
            plt.show()

        plt.close()

    def plot_host_status(self, hosts: List[Dict], save_path: str = None) -> None:
        """Plot network host status heatmap.
        
        Args:
            hosts: List of host status dictionaries
            save_path: Path to save the figure
        """
        plt.style.use(self.style)
        fig, ax = plt.subplots(figsize=(12, 6))

        host_names = [h.get("name", h.get("host_id", "Unknown")) for h in hosts]
        compromised = [1 if h.get("is_compromised") else 0 for h in hosts]
        protected = [1 if h.get("is_protected") else 0 for h in hosts]

        x = np.arange(len(host_names))
        width = 0.35

        bars1 = ax.bar(x - width / 2, compromised, width, label="Compromised", color="red", alpha=0.8)
        bars2 = ax.bar(x + width / 2, protected, width, label="Protected", color="cyan", alpha=0.8)

        ax.set_ylabel("Status", fontsize=11)
        ax.set_title("Network Host Protection Status", fontsize=13, fontweight="bold")
        ax.set_xticks(x)
        ax.set_xticklabels(host_names, rotation=45, ha="right")
        ax.legend()
        ax.set_ylim(0, 1.2)
        ax.grid(True, alpha=0.2, axis="y")

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=150, facecolor="inherit")
        else:
            plt.show()

        plt.close()

    def plot_port_heatmap(self, events: List[Dict], save_path: str = None) -> None:
        """Plot heatmap of targeted ports.
        
        Args:
            events: List of network events
            save_path: Path to save the figure
        """
        plt.style.use(self.style)
        fig, ax = plt.subplots(figsize=(10, 6))

        # Count events by port
        port_counts = {}
        for event in events:
            if event.get("team") == "RED":
                port = event.get("target_port", 0)
                port_counts[port] = port_counts.get(port, 0) + 1

        if not port_counts:
            ax.text(0.5, 0.5, "No attack events to display", ha="center", va="center", fontsize=12)
        else:
            ports = sorted(port_counts.keys())
            counts = [port_counts[p] for p in ports]

            bars = ax.barh(
                [str(p) for p in ports],
                counts,
                color=plt.cm.Reds(np.linspace(0.3, 0.9, len(ports))),
                edgecolor="white",
                linewidth=1.5,
            )

            # Add value labels
            for i, (bar, count) in enumerate(zip(bars, counts)):
                ax.text(count + 0.1, i, str(count), va="center", fontweight="bold")

            ax.set_xlabel("Attack Attempts", fontsize=11)
            ax.set_ylabel("Port Number", fontsize=11)
            ax.set_title("Most Targeted Ports", fontsize=13, fontweight="bold")
            ax.grid(True, alpha=0.2, axis="x")

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=150, facecolor="inherit")
        else:
            plt.show()

        plt.close()

    def create_summary_dashboard(
        self,
        red_stats: Dict,
        blue_stats: Dict,
        events: List[Dict],
        hosts: List[Dict],
        save_dir: str = None,
    ) -> None:
        """Create a comprehensive summary dashboard with multiple charts.
        
        Args:
            red_stats: Red team statistics
            blue_stats: Blue team statistics
            events: List of simulation events
            hosts: List of hosts
            save_dir: Directory to save charts
        """
        if save_dir:
            import os
            os.makedirs(save_dir, exist_ok=True)

        self.plot_attack_timeline(
            events,
            f"{save_dir}/timeline.png" if save_dir else None,
        )
        self.plot_team_scores(
            red_stats,
            blue_stats,
            f"{save_dir}/scores.png" if save_dir else None,
        )
        self.plot_success_rates(
            red_stats,
            f"{save_dir}/success_rate.png" if save_dir else None,
        )
        self.plot_port_heatmap(
            events,
            f"{save_dir}/port_heatmap.png" if save_dir else None,
        )
