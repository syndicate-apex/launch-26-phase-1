import math

from models.planet import Planet
from models.tower import Tower


class TowerService:

    @staticmethod
    def generate_towers(planet: Planet) -> Planet:
        """
        Generate equally spaced towers around a planet.
        """

        towers = []

        total_towers = planet.active_towers

        angle_step = 360 / total_towers

        for tower_index in range(total_towers):

            # Tower 0 starts at top (+Y axis)
            angle_deg = tower_index * angle_step

            # Convert so 0 degrees starts at top and moves clockwise
            angle_rad = math.radians(90 - angle_deg)

            tower_x = planet.x + math.cos(angle_rad)
            tower_y = planet.y + math.sin(angle_rad)

            towers.append(
                Tower(
                    index=tower_index,
                    x=tower_x,
                    y=tower_y
                )
            )

        planet.towers = towers

        return planet