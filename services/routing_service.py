import networkx as nx
from copy import deepcopy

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

    
    @staticmethod
    def disable_node(
            graph: nx.Graph,
            node_id: str
    ) -> nx.Graph:
        """
        Create a copy of graph with one node removed.
        """

        updated_graph = deepcopy(graph)

        if node_id in updated_graph.nodes:
            updated_graph.remove_node(node_id)

            print(
                f"\nNode '{node_id}' has been disabled."
            )

        return updated_graph
    
    @staticmethod
    def disable_link(
            graph: nx.Graph,
            source: str,
            destination: str
    ) -> nx.Graph:
        """
        Remove a communication link.
        """

        updated_graph = deepcopy(graph)

        if updated_graph.has_edge(
                source,
                destination
        ):

            updated_graph.remove_edge(
                source,
                destination
            )

            print(
                f"\nLink {source}"
                f" <-> {destination}"
                f" disabled."
            )

        return updated_graph
    
    @staticmethod
    def reroute_after_failure(
            graph: nx.Graph,
            source: str,
            destination: str
    ):

        try:

            path, latency = (
                RoutingService.find_lowest_latency_path(
                    graph,
                    source,
                    destination
                )
            )

            return path, latency

        except nx.NetworkXNoPath:

            print(
                "\nNo available route found!"
            )

            return None, None

        except nx.NodeNotFound:

            print(
                "\nSource or destination unavailable!"
            )

            return None, None