from services.config_loader import ConfigLoader
from services.tower_service import TowerService


def main():

    print("\n===== Relic Ring Protocol =====\n")

    loader = ConfigLoader("config/universe-config.json")

    universe = loader.load()

    print("\nGenerating Towers...\n")

    for planet in universe.nodes:

        TowerService.generate_towers(planet)

        print(
            f"{planet.id}: "
            f"{len(planet.towers)} towers generated"
        )

        for tower in planet.towers:

            print(
                f"   T{tower.index} "
                f"({tower.x:.2f}, {tower.y:.2f})"
            )

        print()
        

if __name__ == "__main__":
    main()