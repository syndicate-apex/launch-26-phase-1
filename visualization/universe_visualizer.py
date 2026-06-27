# visualization/universe_visualizer.py

import os
import matplotlib
# If there is no graphical display available, use the non-interactive Agg backend
if "DISPLAY" not in os.environ:
    matplotlib.use("Agg")

import matplotlib.pyplot as plt
import networkx as nx


class UniverseVisualizer:

    @staticmethod
    def draw_universe(
            graph: nx.Graph,
            active_path=None,
            failed_nodes=None,
            title="Zeta-26 Universe Network"
    ):

        plt.figure(figsize=(12, 8))

        positions = {}

        for node, data in graph.nodes(data=True):
            planet = data["planet"]
            positions[node] = (planet.x, planet.y)

        # Default node colors
        node_colors = []

        for node in graph.nodes():

            if failed_nodes and node in failed_nodes:
                node_colors.append("red")

            elif active_path and node in active_path:
                node_colors.append("green")

            else:
                node_colors.append("skyblue")

        # Edge colors
        edge_colors = []

        for edge in graph.edges():

            if active_path:

                found = False

                for i in range(len(active_path) - 1):

                    path_edge = (
                        active_path[i],
                        active_path[i + 1]
                    )

                    reverse_path_edge = (
                        active_path[i + 1],
                        active_path[i]
                    )

                    if edge == path_edge or edge == reverse_path_edge:
                        found = True

                if found:
                    edge_colors.append("green")
                else:
                    edge_colors.append("gray")

            else:
                edge_colors.append("gray")

        labels = {}

        for node, data in graph.nodes(data=True):

            planet = data["planet"]

            labels[node] = (
                f"{planet.id}\n"
                f"B:{planet.codex}\n"
                f"T:{planet.active_towers}"
            )

        nx.draw_networkx_nodes(
            graph,
            positions,
            node_color=node_colors,
            node_size=3000,
            edgecolors="black",
            linewidths=2
        )

        nx.draw_networkx_edges(
            graph,
            positions,
            edge_color=edge_colors,
            width=3
        )

        nx.draw_networkx_labels(
            graph,
            positions,
            labels,
            font_size=8,
            font_weight="bold"
        )

        plt.title(title)

        plt.grid(True)

        plt.tight_layout()

        # Handle showing or saving the plot depending on environment
        if "DISPLAY" not in os.environ:
            os.makedirs("output", exist_ok=True)
            filename = f"output/{title.lower().replace(' ', '_').replace('-', '_')}.png"
            plt.savefig(filename)
            print(f"\n[Visualization] Headless mode detected. Saved universe visualization to '{filename}'")
            plt.close()
        else:
            try:
                plt.show()
            except Exception as e:
                os.makedirs("output", exist_ok=True)
                filename = f"output/{title.lower().replace(' ', '_').replace('-', '_')}.png"
                plt.savefig(filename)
                print(f"\n[Visualization] Could not display plot GUI ({e}). Saved to '{filename}' instead.")
                plt.close()