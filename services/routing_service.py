import networkx as nx


class RoutingService:

    @staticmethod
    def find_lowest_latency_path(
            graph: nx.Graph,
            source: str,
            destination: str
    ) -> tuple[list, float]:

        path = nx.shortest_path(
            graph,
            source=source,
            target=destination,
            weight="latency_seconds"
        )

        total_latency = nx.path_weight(
            graph,
            path,
            weight="latency_seconds"
        )

        return path, total_latency
    
    @staticmethod
    def print_route_details(
            graph: nx.Graph,
            path: list
    ):

        print("\n===== ROUTE DETAILS =====")

        total = 0

        for i in range(len(path) - 1):
        
            source = path[i]
            destination = path[i + 1]

            edge = graph[source][destination]

            latency = edge["latency_seconds"]

            total += latency

            print(
                f"\n{source} → {destination}"
            )

            print(
                f"Distance : "
                f"{edge['distance_km']:.2f} km"
            )

            print(
                f"Latency : "
                f"{latency:.6f} s"
            )

            print(
                f"Tower Route : "
                f"T{edge['sender_tower']} "
                f"→ "
                f"T{edge['receiver_tower']}"
            )

        print(
            f"\nTOTAL LATENCY: "
            f"{total:.6f} s"
        )