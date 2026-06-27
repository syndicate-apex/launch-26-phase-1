from services.config_loader import ConfigLoader
from services.routing_service import RoutingService
from services.tower_service import TowerService
from services.graph_service import GraphService
from visualization.universe_visualizer import UniverseVisualizer
from services.codex_service import CodexService
from services.tower_routing_service import TowerRoutingService
from models.packet import Packet
from simulator.transmission_simulator import (
    TransmissionSimulator
)
from visualization.packet_animation import PacketAnimation
from services.input_service import InputService


def main():

    print("\n===== Relic Ring Protocol =====\n")

    # ==========================================
    # Load Universe Configuration
    # ==========================================

    loader = ConfigLoader("config/universe-config.json")
    universe = loader.load()

    # ==========================================
    # Generate Towers
    # ==========================================

    for planet in universe.nodes:
        TowerService.generate_towers(planet)

    # ==========================================
    # Build Communication Graph
    # ==========================================

    graph = GraphService.build_graph(universe)

    print("\nCommunication Links")
    print("-" * 40)

    for source, destination, data in graph.edges(data=True):

        print(
            f"{source} <--> {destination}"
            f" | Distance: {data['distance_km']:.2f} km"
        )

    print("\nSummary")
    print("-" * 40)

    print(f"Nodes : {graph.number_of_nodes()}")
    print(f"Edges : {graph.number_of_edges()}")

    # ==========================================
    # Visualize Universe
    # ==========================================

    UniverseVisualizer.draw_universe(graph)

    # ==========================================
    # User Input
    # ==========================================

    origin, destination = (
        InputService.get_origin_destination(
            universe
        )
    )

    message = InputService.get_message()

    # ==========================================
    # TOWER ROUTING TEST
    # ==========================================

    print("\n===== TOWER ROUTING TEST =====")

    source_planet = next(
        planet for planet in universe.nodes
        if planet.id == origin
    )

    destination_planet = next(
        planet for planet in universe.nodes
        if planet.id == destination
    )

    source_tower, destination_tower = (
        TowerRoutingService.find_closest_tower_pair(
            source_planet,
            destination_planet
        )
    )

    print(
        f"Sender Tower : T{source_tower.index}"
    )

    print(
        f"Receiver Tower : T{destination_tower.index}"
    )

    hop_record = (
        TowerRoutingService.create_hop_record(
            source_planet,
            destination_planet,
            source_tower,
            destination_tower
        )
    )

    print("\nHop Record")
    print(hop_record)

    # ==========================================
    # SHORTEST PATH ROUTING TEST
    # ==========================================

    print("\n===== SHORTEST PATH ROUTING TEST =====")

    path, total_latency = (
        RoutingService.find_lowest_latency_path(
            graph,
            origin,
            destination
        )
    )

    print("\nBest Route:")
    print(" -> ".join(path))

    print(
        f"\nTotal Route Latency: "
        f"{total_latency:.6f} s"
    )

    RoutingService.print_route_details(
        graph,
        path
    )

    UniverseVisualizer.draw_universe(
        graph,
        active_path=path,
        title="Lowest Latency Route"
    )

    # ==========================================
    # PACKET SIMULATION TEST
    # ==========================================

    print("\n===== PACKET SIMULATION TEST =====")

    packet = Packet(
        origin_id=origin,
        destination_id=destination,
        current_id=origin,
        payload=message
    )

    TransmissionSimulator.transmit(
        packet=packet,
        path=path,
        universe=universe,
        graph=graph
    )

    PacketAnimation.animate(path)

    # ==========================================
    # CHAOS TEST
    # ==========================================

    print("\n===== CHAOS TEST =====")

    print("\nOriginal Route")
    print(" -> ".join(path))

    print(
        f"Latency : {total_latency:.6f} s"
    )

    # Select failed node dynamically

    failed_node = (
    InputService.get_failed_node(
        universe,
        origin,
        destination
        )
    )

    failed_graph = (
        RoutingService.disable_node(
            graph,
            failed_node
        )
    )

    print(
        f"\nRecomputing route after "
        f"{failed_node} failure..."
    )

    new_path, new_latency = (
        RoutingService.reroute_after_failure(
            failed_graph,
            origin,
            destination
        )
    )

    if new_path:

        print("\nNew Route")
        print(" -> ".join(new_path))

        print(
            f"Latency : "
            f"{new_latency:.6f} s"
        )

        # ==========================================
        # Route Details After Failure
        # ==========================================

        RoutingService.print_route_details(
            failed_graph,
            new_path
        )

        # ==========================================
        # Visualize New Network
        # ==========================================

        UniverseVisualizer.draw_universe(
            failed_graph,
            active_path=new_path,
            failed_nodes=[failed_node],
            title="Network After Node Failure"
        )

        # ==========================================
        # Packet Transmission After Failure
        # ==========================================
    
        print(
            "\n===== PACKET TRANSMISSION AFTER FAILURE ====="
        )
    
        rerouted_packet = Packet(
            origin_id=origin,
            destination_id=destination,
            current_id=origin,
            payload=message
        )
    
        TransmissionSimulator.transmit(
            packet=rerouted_packet,
            path=new_path,
            universe=universe,
            graph=failed_graph
        )
    
        PacketAnimation.animate(new_path)


if __name__ == "__main__":
    main()