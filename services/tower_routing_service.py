import math

from models.planet import Planet
from models.tower import Tower


class TowerRoutingService:

    @staticmethod
    def calculate_tower_distance(
            tower_1: Tower,
            tower_2: Tower
    ) -> float:
        """
        Calculate Euclidean distance between two towers.
        """

        return math.sqrt(
            (tower_2.x - tower_1.x) ** 2 +
            (tower_2.y - tower_1.y) ** 2
        )

    @staticmethod
    def find_closest_tower_pair(
            source: Planet,
            destination: Planet
    ) -> tuple[Tower, Tower]:
        """
        Find the closest pair of towers between two planets.
        """

        best_source_tower = None
        best_destination_tower = None

        minimum_distance = float("inf")

        for source_tower in source.towers:

            for destination_tower in destination.towers:

                distance = (
                    TowerRoutingService.calculate_tower_distance(
                        source_tower,
                        destination_tower
                    )
                )

                if distance < minimum_distance:

                    minimum_distance = distance

                    best_source_tower = source_tower
                    best_destination_tower = destination_tower

        return (
            best_source_tower,
            best_destination_tower
        )
    

    @staticmethod
    def create_hop_record(
            source: Planet,
            destination: Planet,
            source_tower: Tower,
            destination_tower: Tower
    ) -> dict:

        return {
            "source_planet": source.id,
            "destination_planet": destination.id,
            "sender_tower": source_tower.index,
            "receiver_tower": destination_tower.index
        }