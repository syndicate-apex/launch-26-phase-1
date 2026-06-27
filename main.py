# main.py

from services.config_loader import ConfigLoader


def main():
    print("\n===== Relic Ring Protocol =====\n")

    loader = ConfigLoader("config/universe-config.json")

    config = loader.load()

    metadata = config["universe_metadata"]
    planets = config["nodes"]

    print("Universe Metadata")
    print("-------------------")

    for key, value in metadata.items():
        print(f"{key}: {value}")

    print("\nPlanets Loaded")
    print("-------------------")

    for planet in planets:
        print(
            f"{planet['id']} | "
            f"Base-{planet['codex']} | "
            f"Towers: {planet['active_towers']}"
        )

    print(f"\nSuccessfully loaded {len(planets)} planets.")


if __name__ == "__main__":
    main()