import matplotlib.pyplot as plt
import networkx as nx


class UniverseVisualizer:

    @staticmethod
    def draw_universe(graph: nx.Graph):

        plt.figure(figsize=(10, 8))

        # Use actual universe coordinates
        positions = {}

        for node, data in graph.nodes(data=True):
            planet = data["planet"]

            positions[node] = (planet.x, planet.y)

        # Draw nodes
        nx.draw_networkx_nodes(
            graph,
            positions,
            node_size=2000,
            node_color="skyblue",
            edgecolors="black",  # black border around nodes
            linewidths=2
        )

        # Draw edges
        nx.draw_networkx_edges(
            graph,
            positions,
            width=2,
            edge_color="gray"
        )

        # Draw labels
        labels = {}
        for node, data in graph.nodes(data=True):
            planet = data.get("planet")
            if planet is None:
                labels[node] = str(node)
            else:
                labels[node] = (f"{planet.id}\nR: {planet.radius_km} km\nA: {planet.atmosphere_thickness_km} km\n"
                                f"Base-{planet.codex}\n"
                                f"Towers:{planet.active_towers}")

        nx.draw_networkx_labels(
            graph,
            positions,
            labels=labels,
            font_size=8,
            font_color="red"
        )

        plt.title("Zeta-26 Universe Network")

        plt.xlabel("X Coordinate")
        plt.ylabel("Y Coordinate")

        plt.grid(True)

        plt.tight_layout()

        plt.show()