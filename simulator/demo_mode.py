from services.routing_service import RoutingService
from visualization.universe_visualizer import (
    UniverseVisualizer
)


class DemoMode:

    @staticmethod
    def run(graph):

        print("\n===== DEMO MODE =====")

        origin = "Aegis"
        destination = "Caelum"

        path, latency = (
            RoutingService.find_lowest_latency_path(
                graph,
                origin,
                destination
            )
        )

        print("\nBest Route")

        print(" -> ".join(path))

        print(
            f"\nTotal Latency: "
            f"{latency:.6f} s"
        )

        UniverseVisualizer.draw_universe(
            graph,
            active_path=path,
            title="Demo Mode"
        )