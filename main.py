# main.py

from services.config_loader import ConfigLoader


def main():
    print("\n===== Relic Ring Protocol =====\n")

    loader = ConfigLoader("config/universe-config.json")

    universe = loader.load()

    metadata = universe.universe_metadata

    print("Universe Metadata")
    print("-------------------")

    print(f"System Name : {metadata.system_name}")
    print(f"Speed of Light : {metadata.speed_of_light_kms} km/s")
    print(
        f"Max Hop Distance : "
        f"{metadata.max_void_hop_distance_km} km"
    )

    print("\nPlanets Loaded")
    print("-------------------")

    for planet in universe.nodes:

        print(
            f"{planet.id} | "
            f"Base-{planet.codex} | "
            f"Towers: {planet.active_towers}"
        )

    print(
        f"\nSuccessfully loaded "
        f"{len(universe.nodes)} planets."
    )


if __name__ == "__main__":
    main()