class GraphConverter:

    @staticmethod
    def get_positions(graph):

        positions = {}

        for node, data in graph.nodes(data=True):

            planet = data["planet"]

            positions[node] = (
                planet.x,
                planet.y
            )

        return positions