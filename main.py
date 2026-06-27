from services.config_loader import ConfigLoader
from services.tower_service import TowerService
from services.graph_service import GraphService
from visualization.universe_visualizer import UniverseVisualizer
from services.codex_service import CodexService
from services.latency_service import LatencyService

def main():

    print("\n===== Relic Ring Protocol =====\n")

    loader = ConfigLoader("config/universe-config.json")
    universe = loader.load()

    # Generate towers
    for planet in universe.nodes:
        TowerService.generate_towers(planet)

    # Build network graph
    graph = GraphService.build_graph(universe)

    print("\nCommunication Links")
    print("------------------------")

    for source, destination, data in graph.edges(data=True):

        print(
            f"{source} <--> {destination}"
            f" | Distance: {data['distance_km']:.2f} km"
        )

    print("\nSummary")
    print("------------------------")

    print(f"Nodes : {graph.number_of_nodes()}")
    print(f"Edges : {graph.number_of_edges()}")
    UniverseVisualizer.draw_universe(graph)

    print("\n===== CODEX TRANSLATION TEST =====\n")

    message = "Hello World"
    
    print(f"Original Message : {message}")
    
    # Aegis -> Boreas (Base 5)
    encoded = CodexService.encode_payload(message, 5)
    
    print(f"\nEncoded (Base 5):")
    print(encoded)
    
    decoded = CodexService.decode_payload(
        encoded,
        5
    )
    
    print("\nDecoded:")
    print(decoded)

    print("\n===== LATENCY TEST =====")

    source = universe.nodes[0]      # Aegis
    destination = universe.nodes[1] # Boreas
    
    latency = (
        LatencyService.calculate_total_hop_latency(
            source,
            destination,
            source_exit_tower=2,
            destination_entry_tower=1,
            metadata=universe.universe_metadata
        )
    )
    
    print(f"\n{source.id} → {destination.id}")
    
    print(
        f"Source Internal: "
        f"{latency['source_internal']:.6f} s"
    )
    
    print(
        f"Destination Internal: "
        f"{latency['destination_internal']:.6f} s"
    )
    
    print(
        f"Void Time: "
        f"{latency['void_time']:.6f} s"
    )
    
    print(
        f"Total Latency: "
        f"{latency['total']:.6f} s"
    )
            
@staticmethod
def print_graph(graph):

    for source, destination, data in graph.edges(data=True):

        print(
            f"{source} <--> {destination}"
            f" ({data['distance_km']:.2f} km)"
        )

if __name__ == "__main__":
    main()