import math
import networkx as nx

from models.universe import Universe
from models.planet import Planet

from services.latency_service import LatencyService
from services.tower_routing_service import TowerRoutingService

class GraphService:

    @staticmethod
    def calculate_void_distance(
        source: Planet,
        destination: Planet,
        coordinate_scale: float
    ) -> float:
        """
        Calculate void distance between two planets.
        """

        center_distance = math.sqrt(
            (destination.x - source.x) ** 2 +
            (destination.y - source.y) ** 2
        )

        center_distance_km = center_distance * coordinate_scale

        void_distance = (
            center_distance_km
            - (source.radius_km +
               source.atmosphere_thickness_km)
            - (destination.radius_km +
               destination.atmosphere_thickness_km)
        )

        return max(0, void_distance)

    @staticmethod
    def build_graph(universe: Universe) -> nx.Graph:

        graph = nx.Graph()

        metadata = universe.universe_metadata

        # Add nodes
        for planet in universe.nodes:

            graph.add_node(
                planet.id,
                planet=planet
            )

        # Add edges
        for i in range(len(universe.nodes)):

            for j in range(i + 1, len(universe.nodes)):

                source = universe.nodes[i]
                destination = universe.nodes[j]

                distance = GraphService.calculate_void_distance(
                    source,
                    destination,
                    metadata.coordinate_scale_unit_km
                )

                if distance <= metadata.max_void_hop_distance_km:

                    # Find best tower pair
                    source_tower, destination_tower = (
                        TowerRoutingService.find_closest_tower_pair(
                            source,
                            destination
                        )
                    )
                    
                    # Calculate hop latency
                    latency = (
                        LatencyService.calculate_total_hop_latency(
                            source=source,
                            destination=destination,
                            source_exit_tower=source_tower.index,
                            destination_entry_tower=destination_tower.index,
                            metadata=metadata
                        )
                    )
                    
                    graph.add_edge(
                        source.id,
                        destination.id,
                    
                        distance_km=distance,
                    
                        latency_seconds=latency["total"],
                    
                        sender_tower=source_tower.index,
                        receiver_tower=destination_tower.index
                    )
                    
        return graph