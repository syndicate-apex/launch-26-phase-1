from services.config_loader import ConfigLoader
from services.routing_service import RoutingService
from services.tower_service import TowerService
from services.graph_service import GraphService
from visualization.universe_visualizer import UniverseVisualizer
from services.codex_service import CodexService
from services.latency_service import LatencyService
from services.tower_routing_service import TowerRoutingService
from models.packet import Packet
from simulator.transmission_simulator import (
    TransmissionSimulator
)
from visualization.packet_animation import PacketAnimation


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
    # CODEX TRANSLATION TEST
    # ==========================================

    print("\n===== CODEX TRANSLATION TEST =====\n")

    message = "Hello World"

    print(f"Original Message : {message}")

    # Encode into Base 5
    encoded = CodexService.encode_payload(
        message,
        target_base=5
    )

    print("\nEncoded (Base 5):")
    print(encoded)

    # Decode back
    decoded = CodexService.decode_payload(
        encoded_payload=encoded,
        source_base=5
    )

    print("\nDecoded:")
    print(decoded)

    # ==========================================
    # LATENCY TEST
    # ==========================================

    print("\n===== LATENCY TEST =====")

    source = universe.nodes[0]       # Aegis
    destination = universe.nodes[1]  # Boreas

    # Automatically select closest tower pair
    source_tower, destination_tower = (
        TowerRoutingService.find_closest_tower_pair(
            source,
            destination
        )
    )

    latency = (
        LatencyService.calculate_total_hop_latency(
            source=source,
            destination=destination,
            source_exit_tower=source_tower.index,
            destination_entry_tower=destination_tower.index,
            metadata=universe.universe_metadata
        )
    )

    print(f"\nTransmission : {source.id} → {destination.id}")

    print(
        f"Sender Tower     : T{source_tower.index}"
    )

    print(
        f"Receiver Tower   : T{destination_tower.index}"
    )

    print(
        f"Source Internal  : "
        f"{latency['source_internal']:.6f} s"
    )

    print(
        f"Destination Internal : "
        f"{latency['destination_internal']:.6f} s"
    )

    print(
        f"Void Time        : "
        f"{latency['void_time']:.6f} s"
    )

    print(
        f"Total Latency    : "
        f"{latency['total']:.6f} s"
    )

    # ==========================================
    # TOWER ROUTING TEST
    # ==========================================

    print("\n===== TOWER ROUTING TEST =====")

    print(
        f"Sender Tower : T{source_tower.index}"
    )

    print(
        f"Receiver Tower : T{destination_tower.index}"
    )

    hop_record = (
        TowerRoutingService.create_hop_record(
            source,
            destination,
            source_tower,
            destination_tower
        )
    )

    print("\nHop Record")
    print(hop_record)


    print("\n===== SHORTEST PATH ROUTING TEST =====")

    origin = "Aegis"
    destination = "Caelum"
    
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

    print("\n===== PACKET SIMULATION TEST =====")

    origin = "Aegis"
    destination = "Caelum"

    path, total_latency = (
        RoutingService.find_lowest_latency_path(
            graph,
            origin,
            destination
        )
    )

    packet = Packet(
        origin_id=origin,
        destination_id=destination,
        current_id=origin,
        payload="Hello World"
    )

    TransmissionSimulator.transmit(
        packet=packet,
        path=path,
        universe=universe,
        graph=graph
    )

    PacketAnimation.animate(path)

    print("\n===== CHAOS TEST =====")

    origin = "Aegis"
    destination = "Caelum"

    print("\nOriginal Route")

    path, latency = (
        RoutingService.find_lowest_latency_path(
            graph,
            origin,
            destination
        )
    )

    print(" -> ".join(path))

    print(
        f"Latency : {latency:.6f} s"
    )

    # Simulate node failure

    failed_node = "Dawn"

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

        RoutingService.print_route_details(
            failed_graph,
            new_path
        )

        UniverseVisualizer.draw_universe(
            failed_graph,
            active_path=new_path,
            failed_nodes=["Dawn"],
            title="Network After Dawn Failure"
)


if __name__ == "__main__":
    main()