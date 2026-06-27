class GraphConverter:

    @staticmethod
    def get_positions(universe):

        positions = {}

        for planet in universe.nodes:

            positions[planet.id] = (
                planet.x,
                planet.y
            )

        return positions